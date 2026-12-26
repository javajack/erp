---
title: "E-CTL-MISC: rules 121 to 167"
description: "Rule catalogue for Link queries, trends, item variants and other shared controllers, part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [Link queries, trends, item variants and other shared controllers](/kb/trade/e-ctl-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-misc-121"></a>

### E-CTL-MISC-121 · Which transactions a trend report counts

`report` · trigger `called-by:get_base_query` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Only submitted documents (`docstatus` 1) are counted. Closed Sales Orders and Purchase Orders are excluded unless `include_closed_orders` is set. When based on Project, rows with an empty project are excluded. The user record permissions and the item filter apply.

**Evidence** [trends.py L105–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L105-L126) `get_conditions`

---

<a id="e-ctl-misc-122"></a>

### E-CTL-MISC-122 · Trend query skeleton

`report` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Each trend query joins the transaction to its items and any based-on tables, restricts to the company and to period dates between the fiscal year start and end inclusive, and applies the common conditions.

**Evidence** [trends.py L129–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L129-L141) `get_base_query`

---

<a id="e-ctl-misc-123"></a>

### E-CTL-MISC-123 · Trend data without grouping

`report` · trigger `called-by:trend reports` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Without a `group_by` filter the report runs one query over the fiscal year, selecting the based-on columns and the period figures, grouped by the based-on keys, and then appends one total row.

**Evidence** [trends.py L149–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L149-L152) `get_data`; [trends.py L230–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L230-L245) `get_data`

---

<a id="e-ctl-misc-124"></a>

### E-CTL-MISC-124 · Trend empty customer group label

`report` · trigger `called-by:get_data` · applies to Quotation · confidence high

For Quotation trends based on Customer Group, a row with an empty group is labelled No Customer Group for display only, after any detail queries have matched on the empty key.

**Evidence** [trends.py L154–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L154-L160) `get_data`; [trends.py L224–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L224-L240) `get_data`

---

<a id="e-ctl-misc-125"></a>

### E-CTL-MISC-125 · Trend grouped column choice

`report` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

With `group_by`, the breakdown column is the item code for Item, the customer for Customer (for a Quotation the text of `quotation_to`, a colon and `party_name`, so equal names of different party types stay apart), and the supplier for Supplier. A blank column is inserted in every based-on row at the position of the first group column.

**Evidence** [trends.py L162–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L162-L197) `get_data`

---

<a id="e-ctl-misc-126"></a>

### E-CTL-MISC-126 · Trend descriptive column offset

`data-model` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

The number of leading descriptive columns used to place detail figures is 3 when based on Customer or Supplier, 2 when based on Item and 1 otherwise.

**Evidence** [trends.py L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L181-L186) `get_data`

---

<a id="e-ctl-misc-127"></a>

### E-CTL-MISC-127 · Trend grouped detail rows

`calculation` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

For each based-on row, the distinct breakdown values are read for its first group key, and for each one a query grouped by company currency and breakdown value yields a detail row: the value in the group column, the company `default_currency` just before it, and the period and total figures in their columns; other cells are blank.

**Edge cases**

- Detail queries match only the first group key, so for a Quotation grouped by party, same-named parties of different types share the detail figures.

**Porting notes**

- One query per based-on row plus one per breakdown value: a performance hot spot.

**Evidence** [trends.py L199–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L199-L222) `get_data`

---

<a id="e-ctl-misc-128"></a>

### E-CTL-MISC-128 · Trend grouped grand total

`calculation` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

With grouping, the grand total is computed from the based-on rows only, not from the detail rows, so nothing is counted twice.

**Evidence** [trends.py L228–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L228-L229) `get_data`

---

<a id="e-ctl-misc-129"></a>

### E-CTL-MISC-129 · Trend record permission condition

`permission` · trigger `called-by:get_conditions` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

When the user record-level match conditions exist for the transaction type, only documents satisfying them are counted, applied as a sub-selection of permitted names; otherwise nothing is added.

**Evidence** [trends.py L248–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L248-L252) `get_permission_condition`

---

<a id="e-ctl-misc-130"></a>

### E-CTL-MISC-130 · Trend total row

`calculation` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

The total row sums every column declared as a string containing Float or Currency/currency, treating empty values as 0. The first cell is the quoted word Total, other columns are empty, and the column that is a Link to Currency shows the company currency.

**Evidence** [trends.py L259–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L259-L280) `calculate_total_row`

---

<a id="e-ctl-misc-131"></a>

### E-CTL-MISC-131 · Quoting of the total label

`report` · trigger `called-by:calculate_total_row` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence medium

The total label is wrapped in single quotes so that the report grid treats it as literal text.

**Open questions**

- Why the quotes are needed depends on the grid, which is outside this code.

**Evidence** [trends.py L256–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L256-L257) `calculate_total_row.wrap_in_quotes`; [trends.py L273–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L273-L273) `calculate_total_row`

---

<a id="e-ctl-misc-132"></a>

### E-CTL-MISC-132 · Month abbreviation for period titles

`report` · trigger `called-by:get_period_wise_columns` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Period column titles use the three-letter abbreviated month name of a date.

**Evidence** [trends.py L283–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L283-L284) `get_mon`

---

<a id="e-ctl-misc-133"></a>

### E-CTL-MISC-133 · Trend period figures

`calculation` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Each period contributes a quantity and an amount; the figures are sums of line `stock_qty` and `base_net_amount`. For Yearly there is one pair titled with the fiscal year. A final pair of totals over the whole query is always appended.

**Formula**

amount = sum(base_net_amount); quantity = sum(stock_qty)

**Evidence** [trends.py L287–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L287-L308) `period_wise_columns_query`

---

<a id="e-ctl-misc-134"></a>

### E-CTL-MISC-134 · Trend period column titles

`report` · trigger `called-by:period_wise_columns_query` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Monthly columns are titled with the month abbreviation; other periods with the first and last month abbreviations joined by a hyphen; each has a Qty (Float) and an Amt (Currency) column.

**Evidence** [trends.py L311–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L311-L326) `get_period_wise_columns`

---

<a id="e-ctl-misc-135"></a>

### E-CTL-MISC-135 · Trend period bucketing

`calculation` · trigger `called-by:period_wise_columns_query` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

A line counts in a period when its transaction date lies between the period start and end inclusive; a period with no lines stays blank and not zero.

**Evidence** [trends.py L329–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L329-L336) `get_period_wise_terms`

---

<a id="e-ctl-misc-136"></a>

### E-CTL-MISC-136 · Fiscal year split into periods

`calculation` · trigger `api:erpnext.controllers.trends.get_period_date_ranges, called-by:period_wise_columns_query, called-by:budget variance report` · applies to Fiscal Year · confidence high

Periods of 1 (Monthly), 3 (Quarterly), 6 (Half-Yearly) or 12 (Yearly) months are laid from the fiscal year start; each ends one day before the next begins and is capped at the year end, after which generation stops.

**Edge cases**

- At most 12 divided by the step periods are produced, so a fiscal year longer than twelve months is not fully covered.
- Passing `year_start_date` skips loading the year end, so that path fails.
- An unknown period name fails.

**Formula**

end = min(start + months - 1 day, year end); next start = end + 1 day

**Evidence** [trends.py L339–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L339-L360) `get_period_date_ranges`; [budget_variance_report.py L268–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L268-L268) `get_periods`

---

<a id="e-ctl-misc-137"></a>

### E-CTL-MISC-137 · Month names per period

`data-model` · trigger `called-by:period-based reports` · applies to Fiscal Year · confidence medium

For each period range the full month names from its start to its end are listed.

**Open questions**

- No caller was found in the application sources searched.

**Evidence** [trends.py L363–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L363-L375) `get_period_month_ranges`

---

<a id="e-ctl-misc-138"></a>

### E-CTL-MISC-138 · Party name of a quotation

`defaulting` · trigger `called-by:based_wise_columns_query` · applies to Quotation · confidence high

The party label follows `quotation_to`: Customer gives `customer_name`; Lead gives the company name or else `lead_name`; Prospect gives `party_name` itself; CRM Deal gives the `organization`, only when that table exists.

**Evidence** [trends.py L378–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L378-L406) `quotation_party_name_expr`

---

<a id="e-ctl-misc-139"></a>

### E-CTL-MISC-139 · Territory of a quotation party

`defaulting` · trigger `called-by:based_wise_columns_query` · applies to Quotation · confidence high

The territory is read from the Customer, Lead or Prospect master according to `quotation_to`; a CRM Deal has none.

**Evidence** [trends.py L409–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L409-L429) `quotation_territory_expr`

---

<a id="e-ctl-misc-140"></a>

### E-CTL-MISC-140 · Trend rows by item or item group

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Based on Item, rows are grouped by line item code and the Item master name, showing both. Based on Item Group, rows are grouped by the line `item_group`.

**Evidence** [trends.py L437–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L437-L462) `based_wise_columns_query`

---

<a id="e-ctl-misc-141"></a>

### E-CTL-MISC-141 · Trend rows by quotation party

`report` · trigger `called-by:get_columns` · applies to Quotation · confidence high

Based on Customer for quotations, rows show party, party name and territory and are grouped by `party_name` together with `quotation_to`.

**Evidence** [trends.py L464–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L464-L493) `based_wise_columns_query`

---

<a id="e-ctl-misc-142"></a>

### E-CTL-MISC-142 · Trend rows by customer

`report` · trigger `called-by:get_columns` · applies to Sales Order, Delivery Note, Sales Invoice · confidence high

For other sales documents, rows based on Customer show the customer with the current name and territory from the Customer master, not the values stored on the transaction.

**Evidence** [trends.py L494–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L494-L532) `based_wise_columns_query`

---

<a id="e-ctl-misc-143"></a>

### E-CTL-MISC-143 · Trend rows by customer group

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Based on Customer Group, rows group by the transaction `customer_group`. For quotations an absent group is folded with the empty one and the column is plain text.

**Evidence** [trends.py L534–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L534-L554) `based_wise_columns_query`

---

<a id="e-ctl-misc-144"></a>

### E-CTL-MISC-144 · Trend rows by supplier or supplier group

`report` · trigger `called-by:get_columns` · applies to Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Based on Supplier, rows show supplier, name and group from the Supplier master. Based on Supplier Group, rows group by the group currently on the master.

**Evidence** [trends.py L556–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L556-L604) `based_wise_columns_query`

---

<a id="e-ctl-misc-145"></a>

### E-CTL-MISC-145 · Trend rows by territory or project

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Based on Territory, rows group by the transaction `territory`. Based on Project, the header project is used for Sales Invoice, Delivery Note and Sales Order and the line project for Purchase Order, Purchase Invoice and Purchase Receipt; other types are refused.

**Refused when**

- Project basis is requested for a type not in those lists (the message names Quotation).

**Evidence** [trends.py L606–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L606-L637) `based_wise_columns_query`

---

<a id="e-ctl-misc-146"></a>

### E-CTL-MISC-146 · Trend company currency column

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Every basis adds the company `default_currency` as a Currency column and grouping key by joining the company of the transaction.

**Evidence** [trends.py L639–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L639-L653) `based_wise_columns_query`

---

<a id="e-ctl-misc-147"></a>

### E-CTL-MISC-147 · Trend group-by column

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Without `group_by` there is no extra column. A Quotation grouped by Customer shows a plain Party column; otherwise the column is a Link to the chosen type.

**Evidence** [trends.py L656–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L656-L673) `group_wise_column`

---

<a id="e-ctl-misc-148"></a>

### E-CTL-MISC-148 · Portal list page settings

`integration` · trigger `called-by:doctype portal list context` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

The portal list context supplies the default number format (`#,###.##` when unset), default currency, the symbols of enabled currencies, the transaction row template and the list function.

**Evidence** [website_list_for_contact.py L35–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L35-L49) `get_list_context`

**Tests cited** `TestWebsiteListForContact.test_get_list_context_currency_symbols`

---

<a id="e-ctl-misc-149"></a>

### E-CTL-MISC-149 · Web form lists use the portal lister

`integration` · trigger `hooks: webform_list_context` · applies to all · confidence high

A web form list uses the portal transaction lister only when its module belongs to the `erpnext` app.

**Evidence** [website_list_for_contact.py L52–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L52-L55) `get_webform_list_context`; [hooks.py L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L151-L151) `<module>`

---

<a id="e-ctl-misc-150"></a>

### E-CTL-MISC-150 · Custom web form list filtering

`permission` · trigger `called-by:web form list` · applies to all · confidence high

For each Link field other than `amended_from`, records are limited to those whose value is empty or among the transactions of the linked type that the user can see; the list itself applies user permissions and is ordered by creation.

**Evidence** [website_list_for_contact.py L58–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L58-L84) `get_webform_transaction_list`

---

<a id="e-ctl-misc-151"></a>

### E-CTL-MISC-151 · Which document states the portal lists

`state` · trigger `called-by:portal list` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

Supplier Quotation and Purchase Invoice lists include drafts and submitted records (`docstatus` below 2); all other types show submitted records only.

**Evidence** [website_list_for_contact.py L96–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L96-L102) `get_transaction_list`

---

<a id="e-ctl-misc-152"></a>

### E-CTL-MISC-152 · Portal list party restriction

`permission` · trigger `called-by:portal list` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

For a signed-in website user, and for any request for quotation list, the user parties are found. Customers take precedence (quotations require `quotation_to` Customer), else suppliers; with neither, a normal list is empty. Desk permissions are then bypassed for the party-filtered query.

**Edge cases**

- For a custom web form lookup with no party the filters are cleared and permissions are applied instead.

**Porting notes**

- Portal isolation rests entirely on the party filter once permissions are bypassed.

**Evidence** [website_list_for_contact.py L104–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L104-L129) `get_transaction_list`

---

<a id="e-ctl-misc-153"></a>

### E-CTL-MISC-153 · Portal list result shape

`integration` · trigger `called-by:portal list` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

Request for Quotation lists are handled by their own query; other types are read as names and, unless a custom lookup asked for names only, turned into portal rows.

**Evidence** [website_list_for_contact.py L120–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L120-L145) `get_transaction_list`

---

<a id="e-ctl-misc-154"></a>

### E-CTL-MISC-154 · Portal list paging and order

`report` · trigger `called-by:get_transaction_list` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

The base list is filtered, searched and paged with page length 20 by default, newest created first.

**Evidence** [website_list_for_contact.py L148–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L148-L175) `get_list_for_transactions`

---

<a id="e-ctl-misc-155"></a>

### E-CTL-MISC-155 · Portal search by item name

`report` · trigger `called-by:get_transaction_list` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

With search text and a type having an `items` table, every child row whose `item_name` contains the text is found and its parent added as an alternative match; a second filtered, paged query over those parents is appended to the results, so a record can appear twice and pages can exceed the page length.

**Porting notes**

- The item name search loads each matching child row of all parties one by one.

**Evidence** [website_list_for_contact.py L177–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L177-L198) `get_list_for_transactions`

---

<a id="e-ctl-misc-156"></a>

### E-CTL-MISC-156 · Portal requests for quotation of a supplier

`report` · trigger `called-by:get_transaction_list` · applies to Request for Quotation · confidence high

Submitted requests whose supplier rows name one of the user parties are listed once each, newest first, paged.

**Evidence** [website_list_for_contact.py L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L201-L213) `rfq_transaction_list`

**Tests cited** `TestWebsiteListForContact.test_rfq_transaction_list_returns_supplier_rfq`

---

<a id="e-ctl-misc-157"></a>

### E-CTL-MISC-157 · Portal row progress text

`calculation` · trigger `called-by:portal list` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

For each record the progress figure adds `per_billed` and `per_delivered` (the latter rounded to 2 decimals) when present; the text shows Billed or Delivered at exactly 100 and the percentage otherwise, comma separated. A status indicator is set when the type supports it and the item names are joined into a preview.

**Formula**

status_percent = per_billed + round(per_delivered, 2)

**Evidence** [website_list_for_contact.py L216–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L216-L246) `post_process`

---

<a id="e-ctl-misc-158"></a>

### E-CTL-MISC-158 · Portal rows expose only listed fields

`permission` · trigger `called-by:post_process` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

A portal row is a copy holding only the standard row fields, the web form list fields and the display values, so costs and margins are not sent to the portal.

**Evidence** [website_list_for_contact.py L249–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L249-L259) `get_portal_row`; [website_list_for_contact.py L16–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L16-L32) `<module>`

**Tests cited** `TestWebsiteListForContact.test_portal_list_returns_only_row_fields`

---

<a id="e-ctl-misc-159"></a>

### E-CTL-MISC-159 · Extra portal columns from a web form

`permission` · trigger `called-by:post_process` · applies to Web Form · confidence high

Extra fields are taken from the list columns of the web form named in the request only when it exists, is for this type, is `published` and has `show_list`; fields with a permission level, without a value or of type Password are left out.

**Evidence** [website_list_for_contact.py L262–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L262-L283) `get_web_form_list_fields`

**Tests cited** `TestWebsiteListForContact.test_web_form_list_returns_list_columns`

---

<a id="e-ctl-misc-160"></a>

### E-CTL-MISC-160 · Parties of a portal user

`permission` · trigger `called-by:get_transaction_list, called-by:has_website_permission` · applies to Customer, Supplier · confidence high

A user with the Supplier or Customer role gets the parties that list them as portal user. Otherwise a user with read permission on the type and on Customer gets all customers they can list, used for both sides.

**Evidence** [website_list_for_contact.py L286–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L286-L303) `get_customers_suppliers`

---

<a id="e-ctl-misc-161"></a>

### E-CTL-MISC-161 · Which party side applies to a document type

`permission` · trigger `called-by:get_customers_suppliers` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

A type with a `supplier` field is matched on suppliers only; otherwise a type with its customer field is matched on customers. The side that does not apply is returned as null.

**Evidence** [website_list_for_contact.py L289–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L289-L305) `get_customers_suppliers`

**Tests cited** `TestWebsiteListForContact.test_customer_portal_user_cannot_open_drop_ship_purchase_order`, `TestWebsiteListForContact.test_supplier_portal_user_still_sees_drop_ship_purchase_order`

---

<a id="e-ctl-misc-162"></a>

### E-CTL-MISC-162 · Portal user lookup

`data-model` · trigger `called-by:get_customers_suppliers` · applies to Portal User · confidence high

The parties of a user are the parents of Portal User rows for that user and the given parent type.

**Evidence** [website_list_for_contact.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L308-L316) `get_parents_for_user`

---

<a id="e-ctl-misc-163"></a>

### E-CTL-MISC-163 · Portal access to one record

`permission` · trigger `hooks: has_website_permission, called-by:payment request and portal pages` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request, Timesheet · confidence medium

Access through a customer or supplier is granted only to users with those roles: the record must exist with its customer among the user customers, or with its supplier among the user suppliers. The permission type is not examined.

**Edge cases**

- A request for quotation has a `suppliers` table and no `supplier` field, so the supplier side computed for it is null and this path denies it.

**Evidence** [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`; [hooks.py L392–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L392-L403) `<module>`

**Tests cited** `TestWebsiteListForContact.test_website_permission_for_customer_and_supplier_portal_user`, `TestWebsiteListForContact.test_website_permission_respects_user_permissions`

---

<a id="e-ctl-misc-164"></a>

### E-CTL-MISC-164 · Customer match filter for portal access

`data-model` · trigger `called-by:has_website_permission` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note · confidence high

The record is matched by name and customer field in the user customers; a Quotation must also have `quotation_to` Customer.

**Evidence** [website_list_for_contact.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L337-L344) `get_customer_filter`

---

<a id="e-ctl-misc-165"></a>

### E-CTL-MISC-165 · Customer field per type

`data-model` · trigger `called-by:portal permission and lists` · applies to Quotation, all · confidence high

The customer field is `party_name` for Quotation and `customer` for every other type.

**Evidence** [website_list_for_contact.py L347–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L347-L351) `get_customer_field_name`

---

<a id="e-ctl-misc-166"></a>

### E-CTL-MISC-166 · Role for new portal users

`permission` · trigger `called-by:add_role_for_user` · applies to Customer, Supplier, User · confidence high

For a newly added portal user row whose User lacks the role (Supplier or Customer), a System Manager saving adds the role and is told; other savers are only asked to add it. Existing rows are not revisited.

**Evidence** [website_list_for_contact.py L354–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L354-L374) `add_role_for_portal_user`; [supplier.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L131-L133) `Supplier.add_role_for_user`; [customer.py L362–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L362-L364) `Customer.add_role_for_user`

---

<a id="e-ctl-misc-167"></a>

### E-CTL-MISC-167 · Linking portal users to their contacts

`automation` · trigger `called-by:Supplier.on_update, called-by:Customer.on_update` · applies to Customer, Supplier, Contact · confidence high

When the set of portal users is non-empty and differs from the saved one, contacts matching any of them by `user`, main email or any contact email (emails compared in lower case) get a link to the party unless already linked; they are saved ignoring permissions.

**Evidence** [website_list_for_contact.py L377–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L377-L434) `link_portal_users_to_contacts`; [supplier.py L126–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L126-L129) `Supplier.on_update`

---
