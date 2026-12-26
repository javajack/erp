---
title: "E-SELL-REST: rules 241 to 243"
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
