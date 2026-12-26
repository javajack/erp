---
title: "E-ACC-RPT-OTHER: rules 241 to 272"
description: "Rule catalogue for Registers, margin, tax and other accounting reports, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Registers, margin, tax and other accounting reports](/kb/accounting/e-acc-rpt-other/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-other-241"></a>

### E-ACC-RPT-OTHER-241 · Amounts collected per payment mode

`calculation` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

Collected amounts per owner, date and mode add invoice payment base amounts, payment entry allocated amounts converted at the source rate for Receive and otherwise the target rate, and journal credits labelled with their voucher type. All sources are kept even when equal.

**Formula**

paid = base amount + allocated amount * exchange rate + journal credit

**Evidence** [sales_payment_summary.py L234–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L234-L279) `get_mode_of_payment_details`

**Tests cited** `TestSalesPaymentSummary.test_get_mode_of_payments_details`, `TestSalesPaymentSummary.test_equal_payments_from_different_sources_are_all_summed`, `TestSalesPaymentSummary.test_foreign_currency_receipt_is_reported_at_the_amount_received`

---

<a id="e-acc-rpt-other-242"></a>

### E-ACC-RPT-OTHER-242 · Change given is deducted from cash

`calculation` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence medium

Change of invoices with a positive base change amount and a Cash payment row is summed by owner, date and mode and subtracted from the collected amount of the matching mode.

**Edge cases**

- An invoice with several Cash rows of one mode has its change counted once per row.

**Evidence** [sales_payment_summary.py L281–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L281-L308) `get_mode_of_payment_details`

---

<a id="e-acc-rpt-other-243"></a>

### E-ACC-RPT-OTHER-243 · Ledger view needs a customer

`validation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

After the date range check, asking for payments (`include_payments`) without a customer is refused. With a customer, the payment and journal rows are added to the invoices.

**Refused when**

- The ledger view is requested without a customer.
- The From Date is later than the To Date.

**Evidence** [sales_register.py L28–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L28-L31) `execute`; [sales_register.py L34–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L34-L43) `_execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-other-244"></a>

### E-ACC-RPT-OTHER-244 · Reuse of the sales register and empty result

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

With nothing matching, a message says no record was found and only columns are returned. The Electronic Invoice Register reuses this same computation with extra columns.

**Refused when**

- No invoices or payments match: a message says no record was found.

**Evidence** [sales_register.py L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L45-L51) `_execute`; [electronic_invoice_register.py L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/electronic_invoice_register/electronic_invoice_register.py#L1-L17) `execute`

---

<a id="e-acc-rpt-other-245"></a>

### E-ACC-RPT-OTHER-245 · Identity fields of a sales register row

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Each row shows voucher, date, customer, receivable account, project, owner, remarks and company currency. Customer group, territory and tax id come from the current Customer record. Payment modes, sales orders, delivery notes, cost centers and warehouses are distinct values joined by commas. Extra columns from a caller are copied from the invoice.

**Evidence** [sales_register.py L61–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L61-L109) `_execute`; [utils.py L251–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L251-L263) `get_party_details`; [utils.py L238–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L238-L248) `get_values_for_columns`; [utils.py L222–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L222-L235) `get_query_columns`

---

<a id="e-acc-rpt-other-246"></a>

### E-ACC-RPT-OTHER-246 · Income and unrealized columns of a sales row

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Each income account column shows the invoice amount on that account, forced to 0 for an internal customer whose represented company is the invoicing company. Unrealized profit and loss columns show the internal amount. Net total is the sum of income columns, or the base net total when the sum is zero.

**Evidence** [sales_register.py L112–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L112-L129) `_execute`

---

<a id="e-acc-rpt-other-247"></a>

### E-ACC-RPT-OTHER-247 · Tax and total columns of a sales row

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Each tax account that is not an income account is rounded to the tax amount precision (default 2) and added into the tax total. Grand and rounded totals are the base figures of the invoice.

**Evidence** [sales_register.py L132–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L132-L161) `_execute`

**Tests cited** `TestItemWiseSalesRegister.test_sales_register_ignores_tax_rows_from_other_doctype`

---

<a id="e-acc-rpt-other-248"></a>

### E-ACC-RPT-OTHER-248 · Debit, credit, outstanding and balance

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Sales Invoice rows derive debit, credit and outstanding (rounded to the outstanding amount precision, default 2) from the invoice; payment and journal rows use their own debit and credit. Rows are sorted by posting date. In the ledger view the opening row comes first and the balance runs from it, adding debit less credit.

**Formula**

balance = previous balance + debit - credit

**Evidence** [sales_register.py L146–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L146-L186) `_execute`; [sales_register.py L66–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L66-L78) `_execute`

**Tests cited** `TestItemWiseSalesRegister.test_ledger_view_matches_party_gl`

---

<a id="e-acc-rpt-other-249"></a>

### E-ACC-RPT-OTHER-249 · Receivable debit of an invoice

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The debit is the base rounded total when the invoice has a rounding adjustment and a rounded total, else the base grand total.

**Evidence** [sales_register.py L189–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L189-L194) `get_receivable_debit`

**Tests cited** `TestItemWiseSalesRegister.test_ledger_view_debits_grand_total_without_rounding_adjustment`

---

<a id="e-acc-rpt-other-250"></a>

### E-ACC-RPT-OTHER-250 · Outstanding in company currency for sales

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

When the party account currency is the company currency the outstanding is used as is, otherwise it is multiplied by the conversion rate (1 when empty).

**Formula**

outstanding = outstanding amount * conversion rate

**Evidence** [sales_register.py L197–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L197-L202) `get_outstanding_in_company_currency`

**Tests cited** `TestItemWiseSalesRegister.test_outstanding_currency_conversion`

---

<a id="e-acc-rpt-other-251"></a>

### E-ACC-RPT-OTHER-251 · Receivable credit settled by the invoice itself

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The credit is the loyalty amount redeemed, plus for POS invoices only the base paid amount less base change plus the base write-off amount.

**Formula**

credit = loyalty amount + paid - change + write off

**Evidence** [sales_register.py L205–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L205-L210) `get_in_invoice_receivable_credit`

**Tests cited** `TestItemWiseSalesRegister.test_ledger_view_nets_pos_paid_invoice`

---

<a id="e-acc-rpt-other-252"></a>

### E-ACC-RPT-OTHER-252 · Columns of the sales register

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Voucher, date, customer and name lead; then income account columns, tax columns, Net Total, unrealized columns, Tax Total and remarks. Outside the ledger view extra caller columns, customer group, territory, tax id, receivable account, payment mode, project, owner, sales order, delivery note, cost center, warehouse, currency, grand total, rounded total and outstanding are shown; the ledger view shows receivable account, debit, credit and balance instead.

**Evidence** [sales_register.py L213–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L213-L325) `get_columns`; [sales_register.py L326–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L326-L381) `get_columns`

---

<a id="e-acc-rpt-other-253"></a>

### E-ACC-RPT-OTHER-253 · Account columns of the sales register

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Income accounts come from submitted lines of the listed invoices, tax accounts from their sales tax rows (plus advance tax accounts in the ledger view), and unrealized accounts from invoices to internal customers. A tax account that is also an income account has no tax column.

**Evidence** [sales_register.py L384–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L384-L458) `get_account_columns`

---

<a id="e-acc-rpt-other-254"></a>

### E-ACC-RPT-OTHER-254 · Sales invoices listed

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Submitted Sales Invoices are read, filtered by customer and by `customer_group` with its descendants as recorded on the invoice, under user permission conditions, newest first by posting date and name.

**Edge cases**

- Unlike the purchase ledger view, the ledger view here does not restrict invoices to the party accounts.

**Evidence** [sales_register.py L461–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L461-L524) `get_invoices`

**Tests cited** `TestItemWiseSalesRegister.test_customer_group_filter_includes_child_groups`, `TestItemWiseSalesRegister.test_group_filters_need_no_access_to_the_tree`

---

<a id="e-acc-rpt-other-255"></a>

### E-ACC-RPT-OTHER-255 · Owner and payment mode filters

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

`owner` matches the invoice creator. `mode_of_payment` keeps each invoice once when any of its payment rows has that mode.

**Evidence** [sales_register.py L527–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L527-L537) `get_conditions`

---

<a id="e-acc-rpt-other-256"></a>

### E-ACC-RPT-OTHER-256 · Payment and journal rows of the sales ledger view

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The sales ledger view adds payment entries and journal entries of the customer against its party accounts, advance accounts included.

**Evidence** [sales_register.py L540–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L540-L549) `get_payments`

---

<a id="e-acc-rpt-other-257"></a>

### E-ACC-RPT-OTHER-257 · Income amounts per invoice and account

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Base net amounts of sales invoice lines are summed for each invoice and income account.

**Evidence** [sales_register.py L552–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L552-L566) `get_invoice_income_map`

---

<a id="e-acc-rpt-other-258"></a>

### E-ACC-RPT-OTHER-258 · Unrealized amount of internal sales invoices

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

For invoices to an internal customer whose represented company is the invoicing company, the unrealized profit and loss column takes the base net total.

**Evidence** [sales_register.py L569–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L569-L584) `get_internal_invoice_map`

---

<a id="e-acc-rpt-other-259"></a>

### E-ACC-RPT-OTHER-259 · Sales tax amounts per account

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Tax amounts after discount of sales tax rows are summed per invoice and account, plus advance taxes in the ledger view. An amount on an account that is also an income account is added into the income column, otherwise it fills the tax column.

**Evidence** [sales_register.py L587–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L587-L612) `get_invoice_tax_map`

---

<a id="e-acc-rpt-other-260"></a>

### E-ACC-RPT-OTHER-260 · Orders and delivery notes of a sales row

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Sales orders come from the invoice lines. The delivery note of a line is the one on the line, else all submitted delivery notes of its sales order line.

**Edge cases**

- Only the delivery note list of the first line that has one is kept for an invoice.

**Evidence** [sales_register.py L615–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L615-L647) `get_invoice_so_dn_map`

---

<a id="e-acc-rpt-other-261"></a>

### E-ACC-RPT-OTHER-261 · Cost centers and warehouses of a sales row

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The non-empty cost centers and warehouses of the invoice lines are collected.

**Evidence** [sales_register.py L650–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L650-L672) `get_invoice_cc_wh_map`

---

<a id="e-acc-rpt-other-262"></a>

### E-ACC-RPT-OTHER-262 · Payment modes of invoices

`report` · trigger `report:Sales Register` · applies to Sales Register report, POS Register report, Item-wise Sales Register report · confidence high

The distinct payment modes of each invoice are read from its payment rows.

**Evidence** [sales_register.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L675-L689) `get_mode_of_payments`

---

<a id="e-acc-rpt-other-263"></a>

### E-ACC-RPT-OTHER-263 · Tax withholding report needs a date range

`validation` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

Both From Date and To Date are required and must be in order before any columns or data are produced.

**Refused when**

- From Date or To Date is missing.
- The From Date is later than the To Date.

**Evidence** [tax_withholding_details.py L15–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L15-L19) `TaxWithholdingDetailsReport.__init__`; [tax_withholding_details.py L22–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L22-L30) `TaxWithholdingDetailsReport.run`; [tax_withholding_details.py L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L29-L30) `TaxWithholdingDetailsReport.validate_filters`; [utils.py L23–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L23-L32) `validate_mandatory_date_range`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-other-264"></a>

### E-ACC-RPT-OTHER-264 · Withholding entries selected

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

Submitted Tax Withholding Entry records are read whose withholding date is in the range, that have a withholding document and whose status is not Duplicate, optionally by company, party type and party.

**Evidence** [tax_withholding_details.py L80–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L80-L113) `TaxWithholdingDetailsReport.get_entries_query`

**Tests cited** `TestTaxWithholdingDetails.test_tax_withholding_for_customers`, `TestTaxWithholdingDetails.test_single_account_for_multiple_categories`, `TestTaxWithholdingDetails.test_date_filters_in_multiple_tax_withholding_rules`

---

<a id="e-acc-rpt-other-265"></a>

### E-ACC-RPT-OTHER-265 · Entries of parties the user cannot read are removed

`permission` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

Entries naming a party are kept only when the user may read that party type and the party record; entries with no party are kept. With no entries left the report is empty.

**Evidence** [tax_withholding_details.py L32–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L32-L40) `TaxWithholdingDetailsReport.get_data`; [tax_withholding_details.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L42-L46) `TaxWithholdingDetailsReport.remove_entries_of_restricted_parties`; [tax_withholding_details.py L48–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L48-L60) `TaxWithholdingDetailsReport.get_permitted_parties`

**Tests cited** `TestTaxWithholdingDetails.test_rows_limited_to_permitted_parties`

---

<a id="e-acc-rpt-other-266"></a>

### E-ACC-RPT-OTHER-266 · Party name and type on withholding rows

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

For Customer and Supplier parties the party name and the customer or supplier type are added; other party types get none.

**Evidence** [tax_withholding_details.py L115–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L115-L133) `TaxWithholdingDetailsReport.fetch_party_details`; [tax_withholding_details.py L135–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L135-L156) `TaxWithholdingDetailsReport.get_party_query`

---

<a id="e-acc-rpt-other-267"></a>

### E-ACC-RPT-OTHER-267 · Reference document amounts on withholding rows

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

For referenced Purchase Invoices, Sales Invoices, Payment Entries and Journal Entries the grand total and company-currency total are added. Purchase Invoices also give the supplier bill number and date. Payment Entries use paid amount after tax and base paid amount; Journal Entries use total debit for both. Other document types get nothing.

**Evidence** [tax_withholding_details.py L158–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L158-L176) `TaxWithholdingDetailsReport.fetch_additional_doc_info`; [tax_withholding_details.py L178–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L178-L192) `TaxWithholdingDetailsReport.get_doc_info_query`; [tax_withholding_details.py L194–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L194-L200) `TaxWithholdingDetailsReport.get_purchase_invoice_fields`; [tax_withholding_details.py L202–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L202-L203) `TaxWithholdingDetailsReport.get_sales_invoice_fields`; [tax_withholding_details.py L205–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L205-L209) `TaxWithholdingDetailsReport.get_payment_entry_fields`; [tax_withholding_details.py L211–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L211-L212) `TaxWithholdingDetailsReport.get_journal_entry_fields`

---

<a id="e-acc-rpt-other-268"></a>

### E-ACC-RPT-OTHER-268 · Ordering of withholding rows

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

Each entry is merged with its document and party details and rows are sorted by category, withholding date and withholding document.

**Evidence** [tax_withholding_details.py L62–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L62-L78) `TaxWithholdingDetailsReport.build_rows`

---

<a id="e-acc-rpt-other-269"></a>

### E-ACC-RPT-OTHER-269 · Columns of the withholding details report

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report · confidence high

Columns are category, tax id, party name, party, party type, supplier invoice number and date, rate, taxable amount, tax amount, company and transaction currency totals, reference date, transaction type, reference, transaction date and withholding document. Party labels use the chosen party type, else Party.

**Evidence** [tax_withholding_details.py L214–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L214-L304) `TaxWithholdingDetailsReport.get_columns`

---

<a id="e-acc-rpt-other-270"></a>

### E-ACC-RPT-OTHER-270 · Summary dates must lie in one fiscal year

`validation` · trigger `report:TDS Computation Summary` · applies to TDS Computation Summary report · confidence high

After the date checks of the details report, From Date and To Date must fall in the same fiscal year, which is then recorded in the filters.

**Refused when**

- The From Date and To Date fall in different fiscal years.

**Evidence** [tds_computation_summary.py L24–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L24-L32) `TDSComputationSummaryReport.validate_filters`

---

<a id="e-acc-rpt-other-271"></a>

### E-ACC-RPT-OTHER-271 · Summary grouping by party, category and rate

`calculation` · trigger `report:TDS Computation Summary` · applies to TDS Computation Summary report · confidence high

The detail rows are grouped by party type, party, category and rate, summing taxable amount and tax amount; descriptive fields come from the first row of each group.

**Evidence** [tds_computation_summary.py L34–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L34-L35) `TDSComputationSummaryReport.get_data`; [tds_computation_summary.py L37–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L37-L52) `TDSComputationSummaryReport.group_rows`; [tds_computation_summary.py L11–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L11-L22) `TDSComputationSummaryReport`

**Tests cited** `TestTDSComputationSummary.test_amounts_at_different_rates_get_separate_rows`

---

<a id="e-acc-rpt-other-272"></a>

### E-ACC-RPT-OTHER-272 · Columns of the TDS summary

`report` · trigger `report:TDS Computation Summary` · applies to TDS Computation Summary report · confidence high

Columns are tax id, party, party name, category, party type, rate, total taxable amount and tax amount.

**Evidence** [tds_computation_summary.py L54–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L54-L92) `TDSComputationSummaryReport.get_columns`

---
