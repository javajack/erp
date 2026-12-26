---
title: "E-CTL-MISC: rules 124 to 179"
description: "Rule catalogue for Link queries, trends, item variants and other shared controllers, part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [Link queries, trends, item variants and other shared controllers](/kb/trade/e-ctl-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-misc-124"></a>

### E-CTL-MISC-124 · Trend empty customer group label

`report` · trigger `called-by:get_data` · applies to Quotation · confidence high

For Quotation trends based on Customer Group, the bucket whose group is empty (quotations to leads or prospects) is labelled No Customer Group. The label replaces the key only for display: with grouping it is applied after the detail queries of that row have matched on the raw empty key.

**Evidence** [trends.py L156–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L156-L160) `get_data`; [trends.py L224–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L224-L226) `get_data`; [trends.py L237–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L237-L240) `get_data`

**Tests cited** `TestQuotationTrends.test_based_on_customer_group_labels_non_customer_quotations`

---

<a id="e-ctl-misc-125"></a>

### E-CTL-MISC-125 · Trend grouped column choice

`report` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

With `group_by`, the breakdown value is the line `item_code` for Item, the header `customer` for Customer (for a Quotation the text made of `quotation_to`, a colon, a space and `party_name`, so equal names of different party types stay apart) and the header `supplier` for Supplier. The main query is grouped by the basis keys as without grouping, and an empty cell is inserted into each of its rows at the position of the group column.

**Evidence** [trends.py L162–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L162-L197) `get_data`

**Tests cited** `TestQuotationTrends.test_group_by_customer_breaks_down_every_party`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-127"></a>

### E-CTL-MISC-127 · Trend grouped detail rows

`calculation` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

With grouping, each basis row is followed by its detail rows. The distinct breakdown values are read for the rows whose first grouping key equals that of the basis row. For each value a query filtered on the value and that key, grouped by company currency and value, gives a detail row: the value goes into the group column, the company `default_currency` into the column just before it, and the period and total figures into their columns, the other cells staying blank.

**Steps**

1. Set the number of leading descriptive positions: 3 when based on Customer or Supplier, 2 when based on Item, 1 otherwise; period figures are copied that many positions to the right of their position in the detail query result.
2. Query the distinct breakdown values of the basis key.
3. For each value, run the figure query and fill the blank row.
4. Append the detail rows directly after the basis row.

**Edge cases**

- Only the first grouping key is matched, so for a Quotation based on Customer, parties of different types with the same name get the same, combined detail rows.

**Porting notes**

- One query per basis row plus one per breakdown value: a performance hot spot.

**Open questions**

- A basis key or breakdown value that is empty is compared by equality; whether such rows yield detail lines depends on how the query builder renders a comparison with null.

**Evidence** [trends.py L178–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L178-L186) `get_data`; [trends.py L199–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L199-L222) `get_data`

**Tests cited** `TestSalesOrderTrends.test_group_by_single_group_value_not_zeroed`, `TestSalesOrderTrends.test_group_by_swapped_roles_based_on_customer_group_by_item`, `TestPurchaseInvoiceTrends.test_group_by_item_under_supplier`

---

<a id="e-ctl-misc-128"></a>

### E-CTL-MISC-128 · Trend grouped grand total

`calculation` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

With grouping, the grand total row is computed from the basis rows only and not from the detail rows, so no amount is counted twice. It is appended after the last detail row.

**Evidence** [trends.py L228–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L228-L229) `get_data`

**Tests cited** `TestQuotationTrends.test_group_by_chart_matches_table_total_with_mixed_group_sizes`, `TestSalesOrderTrends.test_total_row_not_double_counted_in_chart`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-129"></a>

### E-CTL-MISC-129 · Trend record permission condition

`permission` · trigger `called-by:get_conditions` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

The trend queries build the user's permission condition for the transaction type. When it is not empty, only documents whose name is in the set selected from that type under the condition are counted; when it is empty, nothing is added.

**Open questions**

- The permission condition string is produced with percent signs doubled for hand-written SQL; its behaviour inside the query builder for conditions containing a percent sign was not checked.

**Evidence** [trends.py L248–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L248-L252) `get_permission_condition`; [trends.py L118–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L118-L120) `get_conditions`

---

<a id="e-ctl-misc-130"></a>

### E-CTL-MISC-130 · Trend total row

`calculation` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

The total row sums, over the given rows, every column that is declared as text containing Float or Currency/currency (the period and total columns), empty cells counting as 0. The first cell holds the word Total wrapped in single quotes, the other non-summed cells are empty, and the column declared as a Link to Currency shows the company currency.

**Edge cases**

- With no data rows every summed column is 0.
- The company currency cell is empty when no company currency was determined.
- No rounding is applied to the sums.

**Open questions**

- Why the label is quoted depends on the report grid, which is outside this code.

**Formula**

total(column) = sum of row value, or 0 when the value is empty

**Evidence** [trends.py L255–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L255-L280) `calculate_total_row`; [trends.py L256–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L256-L257) `calculate_total_row.wrap_in_quotes`

**Tests cited** `TestSalesOrderTrends.test_chart_currency_matches_company_currency`

---

<a id="e-ctl-misc-133"></a>

### E-CTL-MISC-133 · Trend period figures

`calculation` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Each period contributes a quantity and an amount column, being the sum of line `stock_qty` (stock units) and the sum of line `base_net_amount` (company currency, after discounts, before tax). For the Yearly period there is a single pair titled with the fiscal year, summing all counted lines. A final pair of the same two sums over all counted lines is always appended as the totals.

**Edge cases**

- If the periods do not cover the whole fiscal year ([E-CTL-MISC-136](/kb/rules/e-ctl-misc-2/#e-ctl-misc-136)), lines outside them appear only in the totals.
- No rounding is applied.

**Formula**

period quantity = sum(stock_qty); period amount = sum(base_net_amount); total = the same sums over every line of the fiscal year query

**Evidence** [trends.py L287–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L287-L308) `period_wise_columns_query`

**Tests cited** `TestPurchaseInvoiceTrends.test_yearly_item_qty_and_amount`, `TestQuotationTrends.test_yearly_item_amount_and_total`

---

<a id="e-ctl-misc-134"></a>

### E-CTL-MISC-134 · Trend period column titles

`report` · trigger `called-by:period_wise_columns_query` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Monthly columns are titled with the translated three-letter month name of the period start; Quarterly and Half-Yearly columns with the names of the start and end months joined by a hyphen. Each period has a Qty column (number) followed by an Amt column (currency).

**Evidence** [trends.py L311–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L311-L326) `get_period_wise_columns`; [trends.py L283–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L283-L284) `get_mon`

---

<a id="e-ctl-misc-135"></a>

### E-CTL-MISC-135 · Trend period bucketing

`calculation` · trigger `called-by:period_wise_columns_query` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

A line counts towards a period when the document's period date ([E-CTL-MISC-120](/kb/rules/e-ctl-misc-1/#e-ctl-misc-120)) lies between the period start and end inclusive. A period with no matching line shows an empty value rather than zero.

**Evidence** [trends.py L329–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L329-L336) `get_period_wise_terms`

**Tests cited** `TestPurchaseInvoiceTrends.test_monthly_bucket`, `TestPurchaseInvoiceTrends.test_quarterly_bucket`, `TestQuotationTrends.test_monthly_lands_in_june_bucket`

---

<a id="e-ctl-misc-136"></a>

### E-CTL-MISC-136 · Fiscal year split into periods

`calculation` · trigger `api:erpnext.controllers.trends.get_period_date_ranges, called-by:period_wise_columns_query, called-by:budget variance report` · applies to Fiscal Year · confidence high

Periods of 1 (Monthly), 3 (Quarterly), 6 (Half-Yearly) or 12 (Yearly) months are laid from the fiscal year start; each ends one day before the next begins and is capped at the year end, after which generation stops. The split is also callable from the browser: given a period name and a fiscal year, it reads the cached start and end dates of that year and returns the list of start and end date pairs, without any permission check of its own.

**Edge cases**

- At most 12 divided by the step periods are produced, so a fiscal year longer than twelve months is not fully covered.
- Passing `year_start_date` skips loading the year end, so that path fails.
- An unknown period name fails.
- The method is callable by any signed-in user and checks no permission on the Fiscal Year whose dates it reads.

**Formula**

end = min(start + months - 1 day, year end); next start = end + 1 day

**Evidence** [trends.py L339–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L339-L360) `get_period_date_ranges`; [budget_variance_report.py L268–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L268-L268) `get_periods`

---

<a id="e-ctl-misc-137"></a>

### E-CTL-MISC-137 · Month names per period

`data-model` · trigger `called-by:period-based reports` · applies to Fiscal Year · confidence medium

For each period range of a fiscal year, this helper lists the full month names obtained by starting at the period start date and stepping one month at a time while the date is not after the period end.

**Edge cases**

- A final partial month is named only if the stepped date still falls within the period.

**Open questions**

- No caller was found in the application sources searched.

**Evidence** [trends.py L363–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L363-L375) `get_period_month_ranges`

---

<a id="e-ctl-misc-138"></a>

### E-CTL-MISC-138 · Party name of a quotation

`defaulting` · trigger `called-by:based_wise_columns_query` · applies to Quotation · confidence high

In Quotation trends based on Customer, the party name is resolved according to `quotation_to`: for Customer it is the master `customer_name`; for Lead the `company_name`, or `lead_name` when the company name is empty; for Prospect the `party_name` itself; for CRM Deal the deal `organization`, a branch added only when the CRM Deal table exists. Any other case gives an empty name.

**Evidence** [trends.py L378–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L378-L406) `quotation_party_name_expr`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-139"></a>

### E-CTL-MISC-139 · Territory of a quotation party

`defaulting` · trigger `called-by:based_wise_columns_query` · applies to Quotation · confidence high

In Quotation trends based on Customer, the territory is read from the current Customer, Lead or Prospect master according to `quotation_to`, not from the quotation. For a CRM Deal or any other type it is empty.

**Evidence** [trends.py L409–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L409-L429) `quotation_territory_expr`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-140"></a>

### E-CTL-MISC-140 · Trend rows by item or item group

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Based on Item, rows are grouped by the line `item_code` and the current `item_name` of the Item master, joined on the code, and show both. Based on Item Group, rows are grouped by the `item_group` stored on the line.

**Edge cases**

- Lines without a matching Item record are left out of an Item-based report.

**Evidence** [trends.py L437–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L437-L462) `based_wise_columns_query`

---

<a id="e-ctl-misc-141"></a>

### E-CTL-MISC-141 · Trend rows by quotation party

`report` · trigger `called-by:get_columns` · applies to Quotation · confidence high

Based on Customer, Quotation trends show Party, Party Name and Territory columns and group by `party_name` together with `quotation_to`, so two parties of different types with the same name stay on separate rows. No master table is joined; name and territory are looked up per row ([E-CTL-MISC-138](/kb/rules/e-ctl-misc-2/#e-ctl-misc-138), [E-CTL-MISC-139](/kb/rules/e-ctl-misc-2/#e-ctl-misc-139)).

**Evidence** [trends.py L464–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L464-L493) `based_wise_columns_query`

**Tests cited** `TestQuotationTrends.test_based_on_customer_groups_amount_by_party`, `TestQuotationTrends.test_lead_quotation_label_resolves_through_quotation_to`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-142"></a>

### E-CTL-MISC-142 · Trend rows by customer

`report` · trigger `called-by:get_columns` · applies to Sales Order, Sales Invoice, Delivery Note · confidence high

For sales documents other than Quotation, rows based on Customer are grouped by the header `customer` and show the `customer_name` and `territory` currently on the Customer master, joined on the customer, not the values stored on each transaction.

**Edge cases**

- A customer whose transactions carry different stored names or territories still appears on one row.
- Documents whose customer record does not exist are left out.

**Evidence** [trends.py L494–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L494-L532) `based_wise_columns_query`

**Tests cited** `TestSalesOrderTrends.test_customer_labels_come_from_the_master_not_a_stored_snapshot`, `TestSalesOrderTrends.test_customer_with_divergent_stored_territory_stays_one_row`

---

<a id="e-ctl-misc-143"></a>

### E-CTL-MISC-143 · Trend rows by customer group

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Based on Customer Group, rows are grouped by the `customer_group` stored on the transaction and shown as a link column. For Quotation an absent group is turned into an empty string, so both form one bucket, and the column is plain text.

**Evidence** [trends.py L534–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L534-L554) `based_wise_columns_query`

---

<a id="e-ctl-misc-144"></a>

### E-CTL-MISC-144 · Trend rows by supplier or supplier group

`report` · trigger `called-by:get_columns` · applies to Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Based on Supplier, rows are grouped by the header `supplier` and show the `supplier_name` and `supplier_group` currently on the Supplier master. Based on Supplier Group, rows are grouped by the group currently on the Supplier master of each document.

**Edge cases**

- Documents whose supplier record does not exist are left out.
- Moving a supplier to another group restates its history in this report.

**Evidence** [trends.py L556–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L556-L604) `based_wise_columns_query`

**Tests cited** `TestPurchaseInvoiceTrends.test_based_on_supplier`

---

<a id="e-ctl-misc-145"></a>

### E-CTL-MISC-145 · Trend rows by territory or project

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Based on Territory, rows are grouped by the `territory` stored on the transaction. Based on Project, the header project is used for Sales Invoice, Delivery Note and Sales Order and the line project for Purchase Order, Purchase Invoice and Purchase Receipt; any other type is refused.

**Refused when**

- Project basis is requested for a type outside those lists (Quotation in practice): the user is told project-wise data is not available for Quotation.

**Evidence** [trends.py L606–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L606-L637) `based_wise_columns_query`

---

<a id="e-ctl-misc-146"></a>

### E-CTL-MISC-146 · Trend company currency column

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Whatever the basis, the report adds the `default_currency` of each document's company as a Currency column and as a further grouping key, by joining Company on the header company.

**Evidence** [trends.py L639–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L639-L653) `based_wise_columns_query`

---

<a id="e-ctl-misc-147"></a>

### E-CTL-MISC-147 · Trend group-by column

`report` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Without `group_by` there is no extra column. A Quotation grouped by Customer gets a plain text column labelled Party; every other grouping gets a column labelled with the chosen value that links to that document type, its field name being the type name in lower-case underscore form.

**Evidence** [trends.py L656–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L656-L673) `group_wise_column`

---

<a id="e-ctl-misc-148"></a>

### E-CTL-MISC-148 · Portal list page settings

`integration` · trigger `called-by:get_list_context of the portal document types` · applies to Sales Order, Quotation, Sales Invoice, Purchase Order, Purchase Invoice, Delivery Note, Supplier Quotation, Request for Quotation, Material Request, Project · confidence high

The shared portal list context supplies the system default number format (`#,###.##` when unset), the system default currency, a map of enabled currency names to symbols, the common transaction row template and the portal transaction lister as the list function.

**Evidence** [website_list_for_contact.py L35–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L35-L49) `get_list_context`; [sales_order.py L1251–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1251-L1254) `get_list_context`

**Tests cited** `TestWebsiteListForContact.test_get_list_context_currency_symbols`

---

<a id="e-ctl-misc-149"></a>

### E-CTL-MISC-149 · Web form lists use the portal lister

`integration` · trigger `hooks: webform_list_context` · applies to Web Form · confidence high

The application registers this function as the web form list context hook. It returns the custom web form lister only when the module of the document type belongs to the `erpnext` app, and nothing otherwise, leaving the framework default.

**Conditions**

- The framework consults the hook only for a custom document type shown through a web form whose module is not itself custom, and only the first registered hook is called.

**Evidence** [website_list_for_contact.py L52–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L52-L55) `get_webform_list_context`; [hooks.py L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L151-L151) `<module>`; [list.py L151–156](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/www/list.py#L151-L156) `get_list_context`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-150"></a>

### E-CTL-MISC-150 · Custom web form list filtering

`permission` · trigger `called-by:web form list` · applies to Web Form · confidence high

For every Link field of the listed type except `amended_from`, the web form list adds a condition that the field is empty or among the names returned by the portal transaction lister for the linked type. The resulting list is searched with the typed text, applies the user's own permissions, takes the requested offset and page length, and is ordered by `creation` whatever order the caller asked for.

**Conditions**

- The filters are extended in place and must be a list; a missing filter set becomes an empty list.

**Evidence** [website_list_for_contact.py L58–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L58-L84) `get_webform_transaction_list`

---

<a id="e-ctl-misc-151"></a>

### E-CTL-MISC-151 · Which document states the portal lists

`state` · trigger `called-by:get_transaction_list (portal lists and web form link lookups)` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

Before any party filtering, the portal lister sets a document status condition that overrides any status filter from the request: Supplier Quotation and Purchase Invoice include drafts and submitted records (`docstatus` below 2), and every other type includes submitted records only (`docstatus` 1). A missing filter set starts empty.

**Edge cases**

- Cancelled documents are never listed through this filter.
- Drafts of other types, such as sales orders, are not listed.
- Requests for quotation use their own query ([E-CTL-MISC-156](/kb/rules/e-ctl-misc-2/#e-ctl-misc-156)), which applies its own status condition.
- In a names-only web form lookup by a website user with no party, this status condition is cleared together with all other filters ([E-CTL-MISC-178](/kb/rules/e-ctl-misc-2/#e-ctl-misc-178)).

**Evidence** [website_list_for_contact.py L99–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L99-L102) `get_transaction_list`; [website_list_for_contact.py L127–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L127-L129) `get_transaction_list`

---

<a id="e-ctl-misc-152"></a>

### E-CTL-MISC-152 · Portal list party restriction

`permission` · trigger `called-by:get_transaction_list` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

When the signed-in user is not Guest and is a website user, or the type is Request for Quotation (whoever asks), the lister resolves the user's parties ([E-CTL-MISC-160](/kb/rules/e-ctl-misc-2/#e-ctl-misc-160)), using Request for Quotation Supplier as the lookup type for requests. Customers take precedence: the list is filtered on `customer` in them, or for Quotation on `quotation_to` Customer and `party_name` in them. Otherwise suppliers filter on `supplier`. With neither, a normal list is empty, while a names-only (`custom`) lookup goes on ([E-CTL-MISC-178](/kb/rules/e-ctl-misc-2/#e-ctl-misc-178)). A Request for Quotation is then answered by its own supplier query ([E-CTL-MISC-156](/kb/rules/e-ctl-misc-2/#e-ctl-misc-156)), which ignores the request filters. For other types the party-filtered query ignores desk permissions, but a `custom` lookup with no party keeps desk permissions and clears every filter.

**Conditions**

- Website user means the user account type is Website User.
- For types other than Request for Quotation, party filter keys overwrite request filters on the same fields, and the other filters are kept, except in a `custom` lookup by a user with no party.

**Edge cases**

- For a user who is neither a website user nor asking for requests for quotation (including Guest), no party filter is added and normal permissions apply.

**Porting notes**

- Portal isolation rests entirely on the party filter once permissions are bypassed.

**Evidence** [website_list_for_contact.py L96–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L96-L129) `get_transaction_list`; [user.py L430–431](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L430-L431) `is_website_user`; [list.py L57–88](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/www/list.py#L57-L88) `get_list_data_for_context`

**Tests cited** `TestWebsiteListForContact.test_portal_list_returns_only_row_fields`, `TestWebsiteListForContact.test_customer_portal_list_leaves_out_drop_ship_purchase_order`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-ctl-misc-153"></a>

### E-CTL-MISC-153 · Portal list result shape

`integration` · trigger `portal list function (get_list of the portal list context), web form link lookups` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

Request for Quotation requests from the party branch are answered by their own supplier query, which uses only the parties, offset and page length. For other types the lister reads names with the prepared filters; in custom mode it returns those names, and otherwise turns each into a portal row ([E-CTL-MISC-157](/kb/rules/e-ctl-misc-2/#e-ctl-misc-157), [E-CTL-MISC-158](/kb/rules/e-ctl-misc-2/#e-ctl-misc-158)).

**Edge cases**

- Search text, request filters and requested order have no effect on the request for quotation list.
- In custom mode a request for quotation lookup still returns processed rows, not bare names.

**Evidence** [website_list_for_contact.py L120–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L120-L145) `get_transaction_list`; [website_list_for_contact.py L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L48-L48) `get_list_context`

---

<a id="e-ctl-misc-154"></a>

### E-CTL-MISC-154 · Portal list paging and order

`report` · trigger `called-by:get_transaction_list` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

The base portal query reads record names with the prepared filters, the offset, the page length (20 by default) and the permission-bypass flag, always ordered by creation time newest first, whatever order the caller asked for. It uses the framework web list query: with search text on a type that defines search fields, any of its name or text-like search fields may contain the text; on a type without search fields the name must contain it.

**Conditions**

- The order argument of the caller is used only by the item name search ([E-CTL-MISC-155](/kb/rules/e-ctl-misc-2/#e-ctl-misc-155)).

**Evidence** [website_list_for_contact.py L148–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L148-L175) `get_list_for_transactions`; [list.py L194–222](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/www/list.py#L194-L222) `get_list`

---

<a id="e-ctl-misc-155"></a>

### E-CTL-MISC-155 · Portal search by item name

`report` · trigger `called-by:get_transaction_list` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

When there is search text and the type has an `items` table field with a child type, every row of that child type whose `item_name` contains the text is found, across all parents and without permission checks, and each row's parent is added as an alternative name match. If there is at least one, a second query with the same filters, offset, page length, permission flag and the caller's order appends its matches to the first result.

**Edge cases**

- Matches are not de-duplicated, so a record can appear twice and a page can exceed the page length.
- For a type without search fields, the first query adds the name condition to the shared filter set, so the second query also requires the name to contain the text.
- Without search text, an items field or any matching row, the second query is skipped.

**Porting notes**

- Every matching child row is loaded one by one: cost grows with all parties' data, not the user's.

**Open questions**

- Whether the portal list types define search fields was not checked type by type.

**Evidence** [website_list_for_contact.py L177–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L177-L198) `get_list_for_transactions`; [list.py L197–210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/www/list.py#L197-L210) `get_list`

---

<a id="e-ctl-misc-156"></a>

### E-CTL-MISC-156 · Portal requests for quotation of a supplier

`report` · trigger `called-by:get_transaction_list` · applies to Request for Quotation · confidence high

The request for quotation list reads the supplier rows of requests whose `supplier` is one of the user's parties and whose row status is submitted (`docstatus` 1). It returns each parent request once, ordered by the latest row creation time, newest first, with the page length and offset, and then builds portal rows for them.

**Conditions**

- It is reached for every user asking for this type; a user who has no parties and is not in custom mode gets an empty list before this query.

**Edge cases**

- Drafts and cancelled requests are not listed.

**Evidence** [website_list_for_contact.py L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L201-L213) `rfq_transaction_list`; [website_list_for_contact.py L115–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L115-L122) `get_transaction_list`

**Tests cited** `TestWebsiteListForContact.test_rfq_transaction_list_returns_supplier_rfq`

---

<a id="e-ctl-misc-157"></a>

### E-CTL-MISC-157 · Portal row progress percentage and text

`calculation` · trigger `called-by:get_transaction_list, rfq_transaction_list` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

For each listed record the full document is loaded and a progress figure starts at 0. A non-zero `per_billed` is added unrounded and described as Billed when it equals 100 exactly, otherwise as the raw percentage Billed. A non-zero `per_delivered` is added rounded to 2 decimals with the system rounding method and described as Delivered when that rounded value is 100, otherwise as the raw percentage Delivered. The descriptions are joined with a comma.

**Edge cases**

- A record both billed and delivered has the two percentages added together, so the progress figure can exceed one hundred.
- Zero or missing figures add neither value nor text.

**Formula**

status_percent = (per_billed or 0) + round(per_delivered, 2)

**Evidence** [website_list_for_contact.py L216–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L216-L237) `post_process`; [website_list_for_contact.py L242–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L242-L242) `post_process`; [data.py L1155–1157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1155-L1157) `flt`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-158"></a>

### E-CTL-MISC-158 · Portal rows expose only listed fields

`permission` · trigger `called-by:post_process` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

A portal row is a new unsaved document of the same type that receives only the standard row fields (`name`, `docstatus`, `status`, `modified`, `currency`, `grand_total`, `rounded_total`, `disable_rounded_total`), the web form list fields ([E-CTL-MISC-159](/kb/rules/e-ctl-misc-2/#e-ctl-misc-159)) and the display values (indicator colour and title, progress percentage and text, item preview). The full document, with its items, costs and margins, is not returned.

**Evidence** [website_list_for_contact.py L249–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L249-L259) `get_portal_row`; [website_list_for_contact.py L16–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L16-L32) `<module>`

**Tests cited** `TestWebsiteListForContact.test_portal_list_returns_only_row_fields`

---

<a id="e-ctl-misc-159"></a>

### E-CTL-MISC-159 · Extra portal columns from a web form

`permission` · trigger `called-by:post_process` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

Extra portal fields come from the list columns of the web form named by `web_form_name` in the request. None are added when no name is given, the web form does not exist, its `doc_type` differs from the listed type, it is not `published`, or `show_list` is off. A column is kept only if it is a field of the type with permission level 0 that holds a value and is not of type Password.

**Evidence** [website_list_for_contact.py L262–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L262-L283) `get_web_form_list_fields`; [website_list_for_contact.py L218–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L218-L218) `post_process`

**Tests cited** `TestWebsiteListForContact.test_web_form_list_returns_list_columns`

---

<a id="e-ctl-misc-160"></a>

### E-CTL-MISC-160 · Parties of a portal user

`permission` · trigger `called-by:get_transaction_list, has_website_permission, project portal list, request for quotation portal page` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation, Project, Timesheet · confidence high

A user holding the Supplier or Customer role gets as suppliers and customers the parties that list them as a portal user ([E-CTL-MISC-162](/kb/rules/e-ctl-misc-2/#e-ctl-misc-162)); holding either role triggers both lookups. A user without these roles who may read both the looked-up type and Customer gets the names of all customers they can list, used as both the customer and the supplier set. Anyone else gets empty sets. Only the side that applies to the document type is then returned, and the other side is null ([E-CTL-MISC-161](/kb/rules/e-ctl-misc-2/#e-ctl-misc-161)).

**Edge cases**

- In the second branch the supplier side holds customer names, so a supplier filter matches only records whose supplier name equals a customer name; this affects desk users listing requests for quotation.

**Evidence** [website_list_for_contact.py L286–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L286-L305) `get_customers_suppliers`; [website_list_for_contact.py L104–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L104-L107) `get_transaction_list`

**Tests cited** `TestSupplierPortal.test_portal_user_can_access_supplier_data`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-ctl-misc-161"></a>

### E-CTL-MISC-161 · Which party side applies to a document type

`permission` · trigger `called-by:get_customers_suppliers` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

Which party side is used depends on the fields of the document type. A type with a `supplier` field is matched on suppliers only, even if it also has a customer field. Otherwise a type with its customer field ([E-CTL-MISC-165](/kb/rules/e-ctl-misc-2/#e-ctl-misc-165)) is matched on customers. The side that does not apply is returned as null, and a type with neither field gets two nulls.

**Edge cases**

- A drop-shipping Purchase Order, which carries both a supplier and a customer, is visible to the supplier and not to the customer.

**Evidence** [website_list_for_contact.py L289–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L289-L305) `get_customers_suppliers`

**Tests cited** `TestWebsiteListForContact.test_customer_portal_user_cannot_open_drop_ship_purchase_order`, `TestWebsiteListForContact.test_supplier_portal_user_still_sees_drop_ship_purchase_order`

---

<a id="e-ctl-misc-162"></a>

### E-CTL-MISC-162 · Portal user lookup

`data-model` · trigger `called-by:get_customers_suppliers, timesheet portal list, issue portal list` · applies to Customer, Supplier, Portal User · confidence high

The parties of a user are the parent records of the Portal User rows carrying that user and the requested parent type. When no user is given the signed-in user is used.

**Edge cases**

- No condition on whether the party record is disabled is applied.

**Evidence** [website_list_for_contact.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L308-L316) `get_parents_for_user`

---

<a id="e-ctl-misc-163"></a>

### E-CTL-MISC-163 · Portal access to one record

`permission` · trigger `hooks: has_website_permission; called-by:payment request creation from the portal, order, project, material request and issue portal pages` · applies to Sales Order, Quotation, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Delivery Note, Timesheet · confidence medium

The shared check refuses a user who has neither the Supplier nor the Customer role. Otherwise it allows access when the type's customer side applies and the record matches the user's customers ([E-CTL-MISC-164](/kb/rules/e-ctl-misc-2/#e-ctl-misc-164)), or when the supplier side applies and the record's `supplier` is one of the user's suppliers; else it refuses. The permission type and document status are not examined by this function.

**Conditions**

- Users without these roles fall through to the normal desk permission check in the callers, so their user permissions apply.
- The portal payment request caller additionally requires a submitted document.

**Edge cases**

- The code has a branch matching `suppliers` for Request for Quotation, but that type has no `supplier` field, so its supplier side is null and the branch is not reached.
- Drafts and cancelled documents pass the check; callers must restrict status themselves.

**Evidence** [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`; [payment_request.py L936–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L936-L938) `get_portal_payment_args`; [order.py L78–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L78-L81) `get_permitted_doc`; [hooks.py L392–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L392-L403) `<module>`

**Tests cited** `TestWebsiteListForContact.test_website_permission_respects_user_permissions`, `TestWebsiteListForContact.test_website_permission_for_customer_and_supplier_portal_user`

---

<a id="e-ctl-misc-164"></a>

### E-CTL-MISC-164 · Customer match filter for portal access

`data-model` · trigger `called-by:has_website_permission` · applies to Sales Order, Quotation, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Delivery Note, Timesheet · confidence high

For the customer side, the record must be found by its own name with its customer field ([E-CTL-MISC-165](/kb/rules/e-ctl-misc-2/#e-ctl-misc-165)) among the user's customers; a Quotation must in addition have `quotation_to` Customer, so a quotation to a lead or prospect with the same party name does not match.

**Evidence** [website_list_for_contact.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L337-L344) `get_customer_filter`; [website_list_for_contact.py L327–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L327-L328) `has_website_permission`

---

<a id="e-ctl-misc-165"></a>

### E-CTL-MISC-165 · Customer field per type

`data-model` · trigger `called-by:get_customers_suppliers, get_customer_filter` · applies to Sales Order, Quotation, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Delivery Note, Timesheet, Request for Quotation, Project · confidence high

The customer field of a document type is `party_name` for Quotation and `customer` for every other type.

**Evidence** [website_list_for_contact.py L347–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L347-L351) `get_customer_field_name`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-166"></a>

### E-CTL-MISC-166 · Role for new portal users

`permission` · trigger `called-by:Customer.validate, Supplier.validate (through add_role_for_user)` · applies to Customer, Supplier, User · confidence high

On validating a Customer or Supplier, each portal user row that is new is checked: if the User lacks the matching role (Customer or Supplier), a saver holding System Manager adds the role to the User record and is told so; any other saver is only asked, in a non-blocking alert, to add it. Rows saved earlier are not checked again.

**Edge cases**

- If the role is already present nothing happens.
- Removing a portal user row does not remove the role.

**Evidence** [website_list_for_contact.py L354–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L354-L374) `add_role_for_portal_user`; [supplier.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L131-L133) `Supplier.add_role_for_user`; [customer.py L362–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L362-L364) `Customer.add_role_for_user`; [customer.py L212–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L212-L212) `Customer.validate`; [supplier.py L172–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L172-L172) `Supplier.validate`

---

<a id="e-ctl-misc-167"></a>

### E-CTL-MISC-167 · Linking portal users to their contacts

`automation` · trigger `on_update of Customer and Supplier` · applies to Customer, Supplier, Contact · confidence high

After a Customer or Supplier is saved, nothing is done if it has no portal users, or if a previous version exists and its set of portal users is the same. Otherwise every contact whose `user`, main `email_id` or any Contact Email address matches one of all the portal users (the email addresses lower-cased before comparing) and that has no dynamic link to the party yet gets one appended and is saved ignoring permissions.

**Steps**

1. Collect the non-empty users of the portal user rows.
2. Compare with the set before the save.
3. Find distinct matching contacts.
4. Skip contacts already linked to this party.
5. Append the link to each remaining contact and save it.

**Edge cases**

- Removing a portal user does not remove any contact link.
- If no contact matches, none is created here.
- A new party is processed because there is no previous version.

**Evidence** [website_list_for_contact.py L377–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L377-L434) `link_portal_users_to_contacts`; [supplier.py L126–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L126-L129) `Supplier.on_update`; [customer.py L346–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L346-L360) `Customer.on_update`

**Tests cited** `TestSupplierPortal.test_portal_user_contact_link`

---

<a id="e-ctl-misc-168"></a>

### E-CTL-MISC-168 · Raw-SQL pickers refuse a user without access to the type

`permission` · trigger `api:erpnext.controllers.queries.employee_query, lead_query, tax_account_query, item_query, bom` · applies to Employee, Lead, Account, Item, BOM · confidence high

The employee, lead, tax account, item and BOM pickers add the framework permission condition of their document type to their own SQL. For a user with neither read nor select role permission on the type, that condition keeps only documents shared with the user, and when nothing is shared the picker fails with a permission error. Otherwise the user's owner rule, user permissions and permission query hooks limit the rows. The employee picker skips the condition in the case of [E-CTL-MISC-055](/kb/rules/e-ctl-misc-1/#e-ctl-misc-055).

**Refused when**

- The user has no read or select permission on the type and no document of it is shared with the user: a permission error is raised.

**Evidence** [queries.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L51-L51) `employee_query`; [queries.py L126–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L126-L126) `lead_query`; [queries.py L155–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L155-L155) `tax_account_query.get_accounts`; [queries.py L342–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L342-L342) `item_query`; [queries.py L414–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L414-L414) `bom`; [query.py L1719–1729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1719-L1729) `Engine.get_permission_conditions`; [query.py L1734–1740](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1734-L1740) `Engine.get_permission_conditions`

---

<a id="e-ctl-misc-169"></a>

### E-CTL-MISC-169 · Quick-entry variant: what is validated and saved

`integration` · trigger `api:erpnext.controllers.item_variant.create_variant_doc_for_quick_entry` · applies to Item · confidence high

This adds to [E-CTL-MISC-042](/kb/rules/e-ctl-misc-1/#e-ctl-misc-042). For a manufacturer-based template the keys of `args` become arguments of the variant lookup, so that with a `manufacturer` a new variant is saved to the database at once ([E-CTL-MISC-012](/kb/rules/e-ctl-misc-1/#e-ctl-misc-012)), unlike the attribute path, which saves nothing. On the attribute path the built variant is named by its `item_code` and the values checked are those in `args` as sent, not the attribute rows built from them ([E-CTL-MISC-015](/kb/rules/e-ctl-misc-1/#e-ctl-misc-015)), and the template image is never applied.

**Edge cases**

- An entry of `args` that is not a template attribute is validated too and, having no defined values, is refused unless renaming of attribute values is allowed.

**Evidence** [item_variant.py L630–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L630-L641) `create_variant_doc_for_quick_entry`; [item_variant.py L127–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L127-L137) `validate_item_variant_attributes`

---

<a id="e-ctl-misc-170"></a>

### E-CTL-MISC-170 · When the batch picker is asked for inward or expired batches

`integration` · trigger `client` · applies to Purchase Receipt, Purchase Invoice, Stock Entry, Stock Reconciliation, Sales Invoice, Delivery Note · confidence high

The callers decide the batch picker's flags. The serial and batch selector sets `is_inward` for a non-return Purchase Receipt or Purchase Invoice and for a Stock Entry row without source warehouse, and `include_expired_batches` for Stock Reconciliation and for Stock Entry with purpose Material Receipt, Material Transfer or Material Issue. The Stock Entry row picker sets `is_inward` when the row has only a target warehouse, and `include_expired_batches` for those three purposes. The general transaction form sets `is_inward` only for returns of Sales Invoice and Delivery Note and sends no posting time, so no time bound applies there; on a Purchase Receipt, and on a Purchase Invoice that updates stock, it does not use this picker.

**Evidence** [serial_no_batch_selector.js L478–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L478-L500) `<module>`; [serial_no_batch_selector.js L527–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L527-L532) `<module>`; [stock_entry.js L89–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L89-L98) `<module>`; [transaction.js L3255–3279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3255-L3279) `<module>`; [queries.py L570–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L570-L571) `get_batch_no`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-171"></a>

### E-CTL-MISC-171 · Blanket order picker filters sent by the form

`defaulting` · trigger `client` · applies to Quotation, Sales Order, Purchase Order · confidence high

On a transaction item row with a `blanket_order` field, the form asks the picker for orders of the form company and currency and of the row `item_code`. For Sales Order and Quotation the order type is Selling and the party is the `customer`, or `party_name` when there is no customer; for every other form the type is Purchasing and the party is the `supplier`. The form also sends `quotation_to`.

**Evidence** [transaction.js L325–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L325-L340) `<module>`; [queries.py L768–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L768-L781) `get_blanket_orders`

---

<a id="e-ctl-misc-172"></a>

### E-CTL-MISC-172 · Account used to filter a dimension field on a form

`defaulting` · trigger `client` · applies to Accounting Dimension Filter · confidence high

When a form restricts a dimension field, it collects the Link fields of the row that point to Account and uses the first of them that has a value as the `account` filter, or an empty string when none has one. The `dimension` filter is the dimension field name and the `company` filter is the document company. The same request is used for header fields and for child table rows.

**Evidence** [queries.js L189–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L189-L206) `<module>`; [dimension_tree_filter.js L56–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/dimension_tree_filter.js#L56-L79) `<module>`; [queries.py L849–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L849-L849) `get_filtered_dimensions`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-173"></a>

### E-CTL-MISC-173 · Item rows switch to the stock-aware warehouse picker

`defaulting` · trigger `client` · applies to Sales Order, Delivery Note, Sales Invoice · confidence high

On an item row warehouse field, the form offers non-group warehouses of the document company or with no company. When the row has an `item_code`, it also routes the search to the warehouse picker and adds a Bin condition on that item, so that quantities of the item are shown. Without an item the standard link search is used.

**Evidence** [queries.js L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L180-L187) `<module>`; [queries.js L240–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L240-L250) `<module>`; [sales_order.js L233–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L233-L244) `<module>`; [queries.py L936–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L936-L940) `warehouse_query`

---

<a id="e-ctl-misc-174"></a>

### E-CTL-MISC-174 · Tax template picker filters sent by the form

`defaulting` · trigger `client` · applies to Item Tax Template · confidence high

On a row without an `item_code` the form uses the normal link search, limited to the document company if there is one. With an item it calls the tax template picker with the item, its `item_group`, its `base_net_rate`, a `valid_from` bound equal to the transaction date, else bill date, else posting date, and the tax category and company when the document has them.

**Evidence** [transaction.js L3283–3301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3283-L3301) `<module>`; [queries.py L1112–1114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1112-L1114) `get_tax_template`

---

<a id="e-ctl-misc-176"></a>

### E-CTL-MISC-176 · Trend report filter choices and defaults

`defaulting` · trigger `client` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

The sales and purchase trend forms default the company to the user default, the period to Monthly (choices Monthly, Quarterly, Half-Yearly, Yearly), the basis to Item and the fiscal year to the one containing today, with grouping empty. Sales forms offer the bases Item, Item Group, Customer, Customer Group, Territory and Project and grouping by Item or Customer. Purchase forms offer Item, Item Group, Supplier, Supplier Group and Project and grouping by Item or Supplier, and mark the company as required.

**Conditions**

- The Purchase Invoice Trends form adds a `period_based_on` choice defaulting to `posting_date`, with `bill_date` as the alternative.

**Evidence** [sales_trends_filters.js L4–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_trends_filters.js#L4-L55) `<module>`; [purchase_trends_filters.js L4–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/purchase_trends_filters.js#L4-L55) `<module>`; [purchase_invoice_trends.js L7–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_invoice_trends/purchase_invoice_trends.js#L7-L16) `<module>`; [trends.py L62–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L66) `validate_filters`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-177"></a>

### E-CTL-MISC-177 · Web form link restriction sees only the first page of submitted linked records

`permission` · trigger `called-by:get_webform_transaction_list` · applies to Web Form · confidence high

The allowed values of each linked type come from the portal lister called in custom mode with its defaults: at most 20 records from offset 0, restricted to document status 1 (below 2 for Supplier Quotation and Purchase Invoice). Records of the linked type beyond the first page are therefore not accepted, and the listed records pointing to them are hidden.

**Conditions**

- For a website user the linked list is further restricted to the user's customers or suppliers and read without permission checks; a user with neither is checked with normal permissions and no filters.

**Edge cases**

- A linked master type that is not submittable has no records with document status 1, so only empty values pass, except in the branch that clears the filters.

**Evidence** [website_list_for_contact.py L69–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L69-L73) `get_webform_transaction_list`; [website_list_for_contact.py L87–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L87-L139) `get_transaction_list`

---

<a id="e-ctl-misc-178"></a>

### E-CTL-MISC-178 · Name-only lookup with no party falls back to the user's own permissions

`permission` · trigger `called-by:get_webform_transaction_list` · applies to Web Form · confidence high

When the lister is called in custom mode (names only, for a web form link restriction) and the website user has no customer and no supplier for the type, the list is not returned empty. All filters, including the document status condition, are cleared and the query runs with the user's normal permissions.

**Conditions**

- The custom flag is set only by the web form lister.

**Edge cases**

- A linked type that has neither a customer nor a supplier field, such as a master record type, always takes this branch for a website user, so all records the user may read are accepted, subject to the page length.

**Evidence** [website_list_for_contact.py L109–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L109-L129) `get_transaction_list`; [website_list_for_contact.py L293–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L293-L305) `get_customers_suppliers`; [website_list_for_contact.py L71–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L71-L71) `get_webform_transaction_list`

---

<a id="e-ctl-misc-179"></a>

### E-CTL-MISC-179 · Portal row indicator and item preview

`report` · trigger `called-by:get_transaction_list, rfq_transaction_list` · applies to Sales Order, Quotation, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Request for Quotation · confidence high

While building a portal row, the document computes its status indicator if its type provides `set_indicator`, and the non-empty `item_name` values of all its item rows are joined with commas into an item preview.

**Conditions**

- Every listed type is assumed to have an `items` table.

**Porting notes**

- One full document load per listed record.

**Evidence** [website_list_for_contact.py L219–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L219-L246) `post_process`

---
