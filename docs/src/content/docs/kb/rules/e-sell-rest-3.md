---
title: "E-SELL-REST: rules 241 to 250"
description: "Rule catalogue for Remaining selling documents and reports, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Remaining selling documents and reports](/kb/trade/e-sell-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-sell-rest-241"></a>

### E-SELL-REST-241 · Sales orders of the reported quotations

`report` · trigger `called-by:territory_wise_sales.get_data` · applies to Sales Order · confidence high

Submitted sales orders with a line referencing one of the quotations (`prevdoc_docname`) are read, one row per such line, with the order grand total.

**Evidence** [territory_wise_sales.py L196–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L196-L220) `get_sales_orders`

---

<a id="e-sell-rest-242"></a>

### E-SELL-REST-242 · Sales invoices of the reported orders

`report` · trigger `called-by:territory_wise_sales.get_data` · applies to Sales Invoice · confidence high

Submitted sales invoices with a line referencing one of the orders are read, one row per such line, with the invoice grand total.

**Edge cases**

- Return invoices are included with their negative totals; the whole invoice total counts even when only some lines come from these orders.

**Evidence** [territory_wise_sales.py L223–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L223-L247) `get_sales_invoice`

---

<a id="e-sell-rest-243"></a>

### E-SELL-REST-243 · Each document counted once in a total

`calculation` · trigger `called-by:territory_wise_sales.get_data` · applies to Quotation, Sales Order, Sales Invoice, Opportunity · confidence high

A total adds each document name once even when it appears on several rows; an empty list totals 0.

**Evidence** [territory_wise_sales.py L250–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.py#L250-L263) `_get_total`

**Tests cited** `TestTerritoryWiseSales.test_order_and_billing_amount_counted_once`, `TestTerritoryWiseSales.test_order_from_merged_quotations_counted_once`

---

<a id="e-sell-rest-244"></a>

### E-SELL-REST-244 · Who may send SMS, number clean-up and gateway requirement

`integration` · trigger `SMS Center send action with a message and at least one number` · applies to SMS Center, SMS Settings · confidence high

The framework send function lets a System Manager, or a user holding one of the roles listed in SMS Settings (`allowed_roles`), send SMS; anyone else is refused. If an installed app registers a `send_sms` hook, the last registered handler takes over. Otherwise spaces, hyphens and round brackets are removed from each number, entries that are empty before this clean-up are skipped, and the message is sent through the configured gateway; without a gateway address only a notice is shown.

**Conditions**

- A message and a non-empty number list reach the framework function

**Steps**

1. Check the sender role
2. Delegate to the hook handler if one is registered
3. Clean the numbers and require at least one to remain
4. Send through the gateway when `sms_gateway_url` is set, otherwise ask to update SMS Settings

**Settings**

- SMS Settings `allowed_roles`
- SMS Settings `sms_gateway_url`

**Refused when**

- The sender has neither System Manager nor an allowed SMS role: permission error, nothing is sent.
- No number remains after clean-up: refused with a request for valid mobile numbers.

**Edge cases**

- Clean-up and the gateway requirement do not apply when a hook handler replaces the send.
- An entry made up only of the removed characters becomes an empty text but is still kept in the list and counts as a number.

**Porting notes**

- SMS Center access alone is not enough to send; the sending permission is configured separately.

**Evidence** [sms_center.py L177–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L177-L185) `SMSCenter.send_sms`; [sms_settings.py L32–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/sms_settings/sms_settings.py#L32-L47) `validate_receiver_nos`; [sms_settings.py L73–80](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/sms_settings/sms_settings.py#L73-L80) `check_sms_permission`; [sms_settings.py L83–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/sms_settings/sms_settings.py#L83-L86) `send_sms`; [sms_settings.py L89–112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/sms_settings/sms_settings.py#L89-L112) `_send_sms`

---

<a id="e-sell-rest-245"></a>

### E-SELL-REST-245 · Items tab on Customer and Supplier: visibility and restriction maintenance

`automation` · trigger `client: Items tab of the Customer and Supplier forms` · applies to Customer, Supplier, Party Specific Item · confidence high

The party Items tab is shown when the user can read either the order history (read on Item and on Sales Order or Purchase Order) or Party Specific Item. The frequently bought list needs the former and the restriction list the latter. Adding a restriction needs create permission and removing one needs delete permission; inherited group rules cannot be removed from the party.

**Steps**

1. Lists load only while the Items tab is active, once per form refresh; the frequent list shows pages of 5 and the restriction list pages of 10.
2. Add opens a dialog with basis Item (default), Item Group or Brand and a mandatory value, then inserts a record with the party type and party of the form; changing the basis clears the value. For basis Item the value lookup is the party item search ([E-SELL-REST-063](/kb/rules/e-sell-rest-1/#e-sell-rest-063)), which offers only items that are not disabled and lists them by the party order history; the Item Group and Brand lookups get no filter.
3. Remove asks for confirmation and deletes the rule record.
4. Clicking the covered count of a brand or item group rule lists its non-disabled items, including sub-groups for an item group.

**Porting notes**

- The dialog saves through the generic insert, so the duplicate check of the record applies.

**Evidence** [party_items.js L1–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L1-L39) `<module>`; [party_items.js L40–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L40-L78) `<module>`; [party_items.js L129–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L129-L211) `<module>`; [party_items.js L263–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L263-L282) `<module>`; [customer.js L259–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L259-L282) `<module>`; [supplier.js L191–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L191-L213) `<module>`; [party_specific_item.py L114–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L114-L130) `party_item_query`; [party_items.js L292–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/party_items.js#L292-L297) `<module>`

---

<a id="e-sell-rest-248"></a>

### E-SELL-REST-248 · Request handling of the payment terms customer and item lookup

`validation` · trigger `api:erpnext.selling.report.payment_terms_status_for_sales_order.payment_terms_status_for_sales_order.get_customers_or_items` · applies to Customer, Item · confidence medium

Beyond what [E-SELL-REST-147](/kb/rules/e-sell-rest-2/#e-sell-rest-147) describes, the lookup is wrapped by a search-input sanitizer before it runs: the search field name is sanitized, `start` and `page_len` are converted to whole numbers, and a document type that does not exist returns an empty list. A group filter is skipped only when its value is exactly an empty string; any other value, including a missing (null) one, is passed to the group expansion ([E-SELL-REST-146](/kb/rules/e-sell-rest-2/#e-sell-rest-146)), which fails for a name that matches no group.

**Refused when**

- A group filter value that is not an existing group makes the lookup fail.

**Open questions**

- Whether the client sends null or an empty string when no group is chosen depends on framework code that was not checked.

**Evidence** [__init__.py L1588–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1588-L1598) `validate_and_sanitize_search_inputs`; [payment_terms_status_for_sales_order.py L97–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L97-L114) `get_customers_or_items`; [payment_terms_status_for_sales_order.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.py#L83-L85) `get_descendants_of`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-249"></a>

### E-SELL-REST-249 · Time span of the Lost Quotations report

`calculation` · trigger `report:Lost Quotations` · applies to Quotation · confidence high

The lost-quotation period comes from the framework time span function and is calendar based, not fiscal: This Week, This Month, This Quarter and This Year cover the whole current calendar week, month, quarter or year, including days after today. Last Week, Last Month, Last Quarter and Last Year cover the whole previous one. Last 6 months runs from the start of the quarter that contains the day 6 months ago to the end of the quarter that contains the day 3 months ago. A value the function does not know yields no range, and the report then fails.

**Edge cases**

- Because it is built from whole quarters ending 3 months ago, Last 6 months does not include the current quarter.

**Evidence** [data.py L925–949](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L925-L949) `get_timespan_date_range`; [data.py L957–964](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L957-L964) `get_timespan_date_range`; [data.py L1005–1006](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1005-L1006) `get_timespan_date_range`; [lost_quotations.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/lost_quotations/lost_quotations.py#L15-L15) `execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-250"></a>

### E-SELL-REST-250 · Quantity measure and the value field of header analyses

`calculation` · trigger `called-by:Analytics queries` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice · confidence high

This adds to [E-SELL-REST-176](/kb/rules/e-sell-rest-2/#e-sell-rest-176). For analyses that read document headers, the Value measure reads `base_net_total`, one entry per document. Any other measure reads `stock_qty` from the document's item lines, so the query returns one entry per item line, each carrying the parent's party, group, territory or order type and bucketing date; the periodic summing then adds them.

**Evidence** [sales_analytics.py L219–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L219-L222) `Analytics.value_field`; [sales_analytics.py L460–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L460-L465) `Analytics.get_periodic_data`

**Audit** round 3 (after the re-read): faithful

---
