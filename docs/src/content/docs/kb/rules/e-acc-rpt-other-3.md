---
title: "E-ACC-RPT-OTHER: rules 245 to 284"
description: "Rule catalogue for Registers, margin, tax and other accounting reports, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Registers, margin, tax and other accounting reports](/kb/accounting/e-acc-rpt-other/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-other-245"></a>

### E-ACC-RPT-OTHER-245 · POS view rows

`calculation` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

The POS view joins three sets: one line per invoice from the invoice lines (supplying warehouse and cost center), one payment row per invoice (supplying the mode of payment, empty when there is none), and the submitted invoices with base net total, base taxes and base paid amount less base change. It applies the report's invoice filters and sums the three amounts by owner, posting date and warehouse. Payment entries and journal entries are not counted here.

**Edge cases**

- Which line's warehouse and cost center and which payment row's mode are taken is not defined by the query.
- Payment mode and cost center are not part of the grouping, so a group shows one of them arbitrarily.

**Porting notes**

- The query selects ungrouped columns, which a strict database rejects; aggregate from lines and payment rows deliberately instead.

**Evidence** [sales_payment_summary.py L52–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L52-L68) `get_pos_sales_payment_data`; [sales_payment_summary.py L129–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L129-L163) `get_pos_invoice_data`

**Tests cited** `TestSalesPaymentSummary.test_pos_view_deducts_change_from_payments`, `TestSalesPaymentSummary.test_pos_view_includes_foreign_currency_invoices`, `TestSalesPaymentSummary.test_sales_and_taxes_are_in_company_currency`

---

<a id="e-acc-rpt-other-246"></a>

### E-ACC-RPT-OTHER-246 · Summary rows by owner and date

`report` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

Outside the POS view there is one row per owner and posting date with the summed base net total and base taxes of the matching submitted invoices. Without `payment_detail` the row lists that owner and date's payment modes joined by commas, and its payments figure is the sum of the collected amounts of those modes (0 when none). With `payment_detail` the sales row has a blank mode and 0 payments, and each mode follows on its own row with 0 sales, 0 taxes and its collected amount.

**Edge cases**

- Detail rows carry one more value than the columns.
- No ordering is applied to the invoice groups.

**Evidence** [sales_payment_summary.py L71–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L71-L105) `get_sales_payment_data`; [sales_payment_summary.py L166–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L166-L184) `get_sales_invoice_data`

**Tests cited** `TestSalesPaymentSummary.test_sales_and_taxes_are_in_company_currency`, `TestSalesPaymentSummary.test_journal_entry_payment_on_a_later_day_is_reported_against_the_invoice`

---

<a id="e-acc-rpt-other-247"></a>

### E-ACC-RPT-OTHER-247 · Invoice filters of the payment summary

`report` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

The payment summary reads submitted Sales Invoices. It filters by From Date and To Date (inclusive), company, customer, owner and the POS flag, each only when given; restricted users are limited further ([E-ACC-RPT-OTHER-248](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-248)).

**Edge cases**

- An unticked POS flag does not exclude POS invoices.

**Evidence** [sales_payment_summary.py L108–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L108-L121) `get_conditions`; [sales_payment_summary.py L223–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L223-L231) `get_invoices`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-248"></a>

### E-ACC-RPT-OTHER-248 · Payment summary limited to permitted invoices

`permission` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

A user counts as restricted when the user has no read permission on Sales Invoice, or when record-level match conditions exist for that type. For such a user the names of submitted invoices of the company and date range that the permission-checked list returns (with no row limit) are fetched once and every invoice query of the report is limited to them. When the list is empty, a single empty name is used so that nothing matches.

**Porting notes**

- The permitted list is cached in the filters and passed as one `in` list.

**Evidence** [sales_payment_summary.py L311–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L311-L315) `is_restricted_user`; [sales_payment_summary.py L318–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L318-L328) `get_permitted_invoices`; [sales_payment_summary.py L122–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L122-L126) `get_conditions`

**Tests cited** `TestSalesPaymentSummary.test_rows_are_limited_to_permitted_invoices`, `TestSalesPaymentSummary.test_unrestricted_user_gets_no_invoice_name_filter`

---

<a id="e-acc-rpt-other-249"></a>

### E-ACC-RPT-OTHER-249 · Payment modes attributed to sales

`report` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

For the matching invoices, the payment modes of an owner and invoice posting date are gathered from three places: the invoice payment rows, the modes of submitted payment entries that have a reference row naming the invoice, and the voucher types of submitted journal entries that reference the Sales Invoice, excluding Exchange Gain Or Loss entries. An empty mode reads as an empty text, and identical owner, date and mode combinations are listed once. With no matching invoices nothing is read.

**Edge cases**

- Payments are reported on the invoice posting date, not the payment date, whatever the payment date is.
- The payment entry reference is matched by name only, without checking the referenced document type.

**Evidence** [sales_payment_summary.py L187–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L187-L220) `get_mode_of_payments`

**Tests cited** `TestSalesPaymentSummary.test_get_mode_of_payments`

---

<a id="e-acc-rpt-other-250"></a>

### E-ACC-RPT-OTHER-250 · Amounts collected per payment mode

`calculation` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence high

Collected amounts per owner, invoice posting date and mode add three sources for the matching invoices: the base amounts of invoice payment rows; the allocated amounts of submitted payment entries referring to the invoice, times the source exchange rate for a Receive entry and otherwise the target rate; and the credit amounts of submitted journal entry rows referencing the invoice (not Exchange Gain Or Loss entries), labelled with the voucher type. All three are summed, including equal figures. No date filter applies to the payments themselves and nothing is rounded here.

**Edge cases**

- Journal debit rows against an invoice are not subtracted.

**Porting notes**

- Invoice names are pasted into the SQL text; a port should bind them as parameters.

**Formula**

collected = sum(base amount) + sum(allocated amount * exchange rate) + sum(journal credit)

**Evidence** [sales_payment_summary.py L234–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L234-L279) `get_mode_of_payment_details`

**Tests cited** `TestSalesPaymentSummary.test_get_mode_of_payments_details`, `TestSalesPaymentSummary.test_equal_payments_from_different_sources_are_all_summed`, `TestSalesPaymentSummary.test_foreign_currency_receipt_is_reported_at_the_amount_received`

---

<a id="e-acc-rpt-other-251"></a>

### E-ACC-RPT-OTHER-251 · Change given is deducted from cash

`calculation` · trigger `report:Sales Payment Summary` · applies to Sales Payment Summary report · confidence medium

For matching invoices that have a positive `base_change_amount` and a payment row of type Cash, the change is summed by owner, posting date and mode of payment. Each sum is subtracted from the collected amount with the same owner, date and mode. The change is not subtracted from payment rows of other types.

**Edge cases**

- An invoice with several Cash rows of one mode has its change counted once per row.

**Evidence** [sales_payment_summary.py L281–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.py#L281-L308) `get_mode_of_payment_details`

---

<a id="e-acc-rpt-other-252"></a>

### E-ACC-RPT-OTHER-252 · Ledger view needs a customer

`validation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The Sales Register refuses a From Date later than the To Date, and refuses the ledger view (`include_payments`) without a customer. It then reads the invoices and, in the ledger view, appends the customer's payment entries and journal entries.

**Refused when**

- The ledger view is requested without a customer.
- The From Date is later than the To Date.

**Evidence** [sales_register.py L28–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L28-L31) `execute`; [sales_register.py L34–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L34-L43) `_execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-other-253"></a>

### E-ACC-RPT-OTHER-253 · Empty sales register and its reuse

`report` · trigger `report:Sales Register, report:Electronic Invoice Register` · applies to Sales Register report, Electronic Invoice Register report · confidence high

When neither invoices nor payment rows are found, the user is told that no record was found and only the columns are returned. The Electronic Invoice Register runs this same computation with the same filters and no extra columns, after checking the date order and requiring a company.

**Refused when**

- No invoices or payments match: a message says no record was found.
- The Electronic Invoice Register is run without a company.

**Evidence** [sales_register.py L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L45-L51) `_execute`; [electronic_invoice_register.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/electronic_invoice_register/electronic_invoice_register.py#L10-L17) `execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-254"></a>

### E-ACC-RPT-OTHER-254 · Identity fields of a sales register row

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Each sales row shows voucher type and number, date, customer and name, receivable account (`debit_to`), project, owner, remarks and the company currency. Customer group, territory and tax id come from the current Customer record and are blank if none is found. Payment modes ([E-ACC-RPT-OTHER-271](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-271)), sales orders, delivery notes, cost centers and warehouses are distinct values joined by commas. Extra columns a caller asks for are selected from the invoice and copied onto the row.

**Edge cases**

- The joined lists of orders, notes, cost centers and warehouses come from sets, so their order is not fixed.

**Evidence** [sales_register.py L61–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L61-L109) `_execute`; [utils.py L251–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L251-L263) `get_party_details`; [utils.py L238–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L238-L248) `get_values_for_columns`; [utils.py L222–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L222-L235) `get_query_columns`

---

<a id="e-acc-rpt-other-255"></a>

### E-ACC-RPT-OTHER-255 · Income and unrealized columns of a sales row

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Each income account column shows the amount collected for the voucher and that account, 0 when none, and forced to 0 when the invoice is to an internal customer whose represented company is the invoicing company. Each unrealized profit and loss column shows the internal amount or 0. Net total is the sum of the income columns, or the voucher's `base_net_total` when that sum is 0, which includes every such internal invoice.

**Formula**

net total = sum(income columns) or base net total

**Evidence** [sales_register.py L112–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L112-L129) `_execute`

---

<a id="e-acc-rpt-other-256"></a>

### E-ACC-RPT-OTHER-256 · Tax and total columns of a sales row

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Each tax account that is not also an income account gets the collected tax of the voucher (0 when none), rounded to the precision of the sales tax row field `tax_amount` in company currency, or 2 when none is found. The tax total is the sum of these rounded figures. Grand total and rounded total are the voucher's base grand total and base rounded total. Taxes of internal invoices are not forced to 0.

**Evidence** [sales_register.py L132–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L132-L161) `_execute`

**Tests cited** `TestItemWiseSalesRegister.test_sales_register_ignores_tax_rows_from_other_doctype`

---

<a id="e-acc-rpt-other-257"></a>

### E-ACC-RPT-OTHER-257 · Debit, credit, outstanding and balance

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

A Sales Invoice row takes its debit ([E-ACC-RPT-OTHER-258](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-258)), its credit ([E-ACC-RPT-OTHER-260](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-260)) and its outstanding, converted to company currency ([E-ACC-RPT-OTHER-259](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-259)) and rounded to the precision of `outstanding_amount` or 2. Payment and journal rows use their own debit and credit and have no outstanding. Rows are sorted by posting date, keeping their earlier order within a date. In the ledger view the opening row is first and each later row's balance is the previous balance plus its debit less its credit.

**Formula**

balance = previous balance + debit - credit

**Evidence** [sales_register.py L146–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L146-L186) `_execute`; [sales_register.py L66–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L66-L78) `_execute`

**Tests cited** `TestItemWiseSalesRegister.test_ledger_view_matches_party_gl`

---

<a id="e-acc-rpt-other-258"></a>

### E-ACC-RPT-OTHER-258 · Receivable debit of an invoice

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The debit shown for a sales invoice is `base_rounded_total` when both `base_rounding_adjustment` and `base_rounded_total` are non-zero, else `base_grand_total`. Unlike the purchase register, internal transfers are not zeroed.

**Evidence** [sales_register.py L189–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L189-L194) `get_receivable_debit`

**Tests cited** `TestItemWiseSalesRegister.test_ledger_view_debits_grand_total_without_rounding_adjustment`

---

<a id="e-acc-rpt-other-259"></a>

### E-ACC-RPT-OTHER-259 · Outstanding in company currency for sales

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The outstanding amount is held in the party account currency. When that currency equals the company currency it is used as it is; otherwise it is multiplied by the invoice conversion rate, or by 1 when the rate is empty. A missing outstanding reads as 0.

**Formula**

outstanding = outstanding amount * conversion rate

**Evidence** [sales_register.py L197–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L197-L202) `get_outstanding_in_company_currency`

**Tests cited** `TestItemWiseSalesRegister.test_outstanding_currency_conversion`

---

<a id="e-acc-rpt-other-260"></a>

### E-ACC-RPT-OTHER-260 · Receivable credit settled by the invoice itself

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The credit a sales invoice posts to its own receivable is the loyalty amount redeemed (`loyalty_amount`), for POS and non-POS invoices alike. For POS invoices only, it also adds the base paid amount less the base change amount plus the base write-off amount. Empty values read as 0.

**Formula**

credit = loyalty amount + (if POS: paid - change + write off)

**Evidence** [sales_register.py L205–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L205-L210) `get_in_invoice_receivable_credit`

**Tests cited** `TestItemWiseSalesRegister.test_ledger_view_nets_pos_paid_invoice`

---

<a id="e-acc-rpt-other-261"></a>

### E-ACC-RPT-OTHER-261 · Columns of the sales register

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Voucher, date, customer and name lead; then income account columns, tax columns, Net Total, unrealized columns, Tax Total and remarks. Outside the ledger view extra caller columns, customer group, territory, tax id, receivable account, payment mode, project, owner, sales order, delivery note, cost center, warehouse, currency, grand total, rounded total and outstanding are shown; the ledger view shows receivable account, debit, credit and balance instead.

**Evidence** [sales_register.py L213–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L213-L325) `get_columns`; [sales_register.py L326–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L326-L381) `get_columns`

---

<a id="e-acc-rpt-other-262"></a>

### E-ACC-RPT-OTHER-262 · Account columns of the sales register

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Account columns are built only when there are records. Income accounts are the distinct accounts on submitted lines of the listed invoices, ordered by name. Tax accounts are the distinct accounts on their submitted sales tax rows of any category, plus, in the ledger view, the accounts of advance tax rows of Payment Entries with charge type On Paid Amount or Actual. Unrealized accounts are those set on the listed submitted invoices to internal customers. A tax account that is also an income account has no tax column.

**Edge cases**

- In the ledger view the tax accounts are merged as a set, so their column order is not fixed.

**Evidence** [sales_register.py L384–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L384-L458) `get_account_columns`; [utils.py L266–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L266-L286) `get_taxes_query`

---

<a id="e-acc-rpt-other-263"></a>

### E-ACC-RPT-OTHER-263 · Sales invoices listed

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The invoice rows are submitted Sales Invoices, filtered by customer, by `customer_group` with its descendants as recorded on the invoice (read without permission checks on the tree), by owner and payment mode ([E-ACC-RPT-OTHER-264](/kb/rules/e-acc-rpt-other-3/#e-acc-rpt-other-264)) and by the common register filters ([E-ACC-RPT-OTHER-222](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-222)). The user's permission conditions on Sales Invoice apply. They are read newest first by posting date and name.

**Edge cases**

- Unlike the purchase ledger view, the ledger view here does not restrict invoices to the party accounts.

**Evidence** [sales_register.py L461–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L461-L524) `get_invoices`

**Tests cited** `TestItemWiseSalesRegister.test_customer_group_filter_includes_child_groups`, `TestItemWiseSalesRegister.test_group_filters_need_no_access_to_the_tree`

---

<a id="e-acc-rpt-other-264"></a>

### E-ACC-RPT-OTHER-264 · Owner and payment mode filters

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The `owner` filter keeps invoices created by that user. The `mode_of_payment` filter joins the payment rows of the invoice and keeps each invoice once when any row has that mode.

**Evidence** [sales_register.py L527–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L527-L537) `get_conditions`

---

<a id="e-acc-rpt-other-265"></a>

### E-ACC-RPT-OTHER-265 · Payment and journal rows of the sales ledger view

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

In the ledger view the Sales Register adds the customer's payment entries and journal entries against any of the customer's party accounts, the advance account included. The customer group, owner and mode of payment filters and the invoice permission conditions of the invoice query are not passed to these rows.

**Evidence** [sales_register.py L540–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L540-L549) `get_payments`; [sales_register.py L41–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L41-L43) `_execute`

---

<a id="e-acc-rpt-other-266"></a>

### E-ACC-RPT-OTHER-266 · Income amounts per invoice and account

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

For the listed invoices, the base net amounts of the lines are summed for each invoice and income account; an empty sum reads as 0.

**Evidence** [sales_register.py L552–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L552-L566) `get_invoice_income_map`

---

<a id="e-acc-rpt-other-267"></a>

### E-ACC-RPT-OTHER-267 · Unrealized amount of internal sales invoices

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

For the listed invoices to an internal customer (`is_internal_customer`) whose company equals the represented company, the invoice's `base_net_total` is recorded against its unrealized profit and loss account. Invoices without that account are skipped.

**Evidence** [sales_register.py L569–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L569-L584) `get_internal_invoice_map`

---

<a id="e-acc-rpt-other-268"></a>

### E-ACC-RPT-OTHER-268 · Sales tax amounts per account

`calculation` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

Sales tax amounts after discount, in company currency, are summed per invoice and account from the sales tax rows. In the ledger view the advance taxes of payment entries ([E-ACC-RPT-OTHER-229](/kb/rules/e-acc-rpt-other-2/#e-acc-rpt-other-229)) are added to the list. An amount on an account that is also an income account is added into the invoice's figure for that income account; any other amount becomes its tax column value.

**Edge cases**

- A payment entry has no income figures, so an advance tax on an account that is also an income account would make the lookup by voucher name fail and stop the report.

**Evidence** [sales_register.py L587–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L587-L612) `get_invoice_tax_map`

---

<a id="e-acc-rpt-other-269"></a>

### E-ACC-RPT-OTHER-269 · Orders and delivery notes of a sales row

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

The report reads the invoice lines that name a sales order or a delivery note. Sales orders are collected from them. A line's delivery note is the one on the line; when it has none but names a sales order, it is every submitted Delivery Note that has a line for the line's `so_detail`. Only the first non-empty delivery note list found for an invoice is kept.

**Edge cases**

- Only the delivery note list of the first line that has one is kept for an invoice.

**Porting notes**

- One query runs per line without a delivery note.

**Evidence** [sales_register.py L615–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L615-L647) `get_invoice_so_dn_map`

---

<a id="e-acc-rpt-other-270"></a>

### E-ACC-RPT-OTHER-270 · Cost centers and warehouses of a sales row

`report` · trigger `report:Sales Register` · applies to Sales Register report · confidence high

For each listed invoice the report collects the cost centers and the warehouses of its lines, skipping empty values.

**Evidence** [sales_register.py L650–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L650-L672) `get_invoice_cc_wh_map`

---

<a id="e-acc-rpt-other-271"></a>

### E-ACC-RPT-OTHER-271 · Payment modes of invoices

`report` · trigger `called-by:_execute, concat_mode_of_payments, item-wise sales register` · applies to Sales Register report, POS Register report, Item-wise Sales Register report · confidence high

The distinct payment modes of each named invoice are read from its payment rows and listed per invoice; with no invoice names nothing is queried. The Sales Register, the POS Register and the item-wise sales register use this lookup.

**Evidence** [sales_register.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L675-L689) `get_mode_of_payments`; [pos_register.py L118–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.py#L118-L119) `concat_mode_of_payments`; [item_wise_sales_register.py L46–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L46-L46) `_execute`

---

<a id="e-acc-rpt-other-272"></a>

### E-ACC-RPT-OTHER-272 · Tax withholding report needs a date range

`validation` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

The withholding report copies the filters, then before building anything requires both From Date and To Date and refuses a From Date later than the To Date. The TDS Computation Summary and the India versions of both reports inherit this check.

**Refused when**

- From Date or To Date is missing.
- The From Date is later than the To Date.

**Evidence** [tax_withholding_details.py L15–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L15-L19) `TaxWithholdingDetailsReport.__init__`; [tax_withholding_details.py L22–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L22-L30) `TaxWithholdingDetailsReport.run`; [tax_withholding_details.py L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L29-L30) `TaxWithholdingDetailsReport.validate_filters`; [utils.py L23–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L23-L32) `validate_mandatory_date_range`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [tds_computation_summary.py L10–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L10-L25) `TDSComputationSummaryReport`; [tax_withholding_details_india.py L11–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L11-L11) `TaxWithholdingDetailsIndiaReport`

---

<a id="e-acc-rpt-other-273"></a>

### E-ACC-RPT-OTHER-273 · Withholding entries selected

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

The report reads submitted Tax Withholding Entry records whose withholding date lies in the date range (both ends included), that name a withholding document and whose status is not Duplicate. Company, party type and party narrow them when given. Each entry supplies party, tax id (empty text when none), category, taxable amount (shown as `total_amount`), tax rate, withholding amount (as `tax_amount`), taxable document and date, withholding document, and the withholding date as `transaction_date`.

**Evidence** [tax_withholding_details.py L80–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L80-L113) `TaxWithholdingDetailsReport.get_entries_query`

**Tests cited** `TestTaxWithholdingDetails.test_tax_withholding_for_customers`, `TestTaxWithholdingDetails.test_single_account_for_multiple_categories`, `TestTaxWithholdingDetails.test_date_filters_in_multiple_tax_withholding_rules`

---

<a id="e-acc-rpt-other-274"></a>

### E-ACC-RPT-OTHER-274 · Entries of parties the user cannot read are removed

`permission` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

Entries without a party are kept. For entries with a party, a party type on which the user has no read permission is dropped entirely, and otherwise only the parties returned by the permission-checked list of that type are kept. When no entry remains the report returns no rows and reads nothing further.

**Evidence** [tax_withholding_details.py L32–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L32-L40) `TaxWithholdingDetailsReport.get_data`; [tax_withholding_details.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L42-L46) `TaxWithholdingDetailsReport.remove_entries_of_restricted_parties`; [tax_withholding_details.py L48–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L48-L60) `TaxWithholdingDetailsReport.get_permitted_parties`

**Tests cited** `TestTaxWithholdingDetails.test_rows_limited_to_permitted_parties`

---

<a id="e-acc-rpt-other-275"></a>

### E-ACC-RPT-OTHER-275 · Party name and type on withholding rows

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

For the Customer and Supplier parties among the entries, the report adds the party's name (`customer_name` or `supplier_name`) as `party_name` and its customer or supplier type as `party_entity_type`. Other party types get neither.

**Evidence** [tax_withholding_details.py L115–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L115-L133) `TaxWithholdingDetailsReport.fetch_party_details`; [tax_withholding_details.py L135–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L135-L156) `TaxWithholdingDetailsReport.get_party_query`

---

<a id="e-acc-rpt-other-276"></a>

### E-ACC-RPT-OTHER-276 · Reference document amounts on withholding rows

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

For the referenced documents of each entry the report reads extra fields. Purchase Invoices give `grand_total`, `base_total`, and the supplier invoice number (`bill_no`) and date (`bill_date`). Sales Invoices give `grand_total` and `base_total`. Payment Entries show `paid_amount_after_tax` as grand total and `base_paid_amount` as base total. Journal Entries show `total_debit` as both. Other document types and entries without a reference get nothing.

**Edge cases**

- For invoices `base_total` is that field itself, not the base grand total.

**Evidence** [tax_withholding_details.py L158–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L158-L176) `TaxWithholdingDetailsReport.fetch_additional_doc_info`; [tax_withholding_details.py L178–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L178-L192) `TaxWithholdingDetailsReport.get_doc_info_query`; [tax_withholding_details.py L194–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L194-L200) `TaxWithholdingDetailsReport.get_purchase_invoice_fields`; [tax_withholding_details.py L202–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L202-L203) `TaxWithholdingDetailsReport.get_sales_invoice_fields`; [tax_withholding_details.py L205–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L205-L209) `TaxWithholdingDetailsReport.get_payment_entry_fields`; [tax_withholding_details.py L211–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L211-L212) `TaxWithholdingDetailsReport.get_journal_entry_fields`

---

<a id="e-acc-rpt-other-277"></a>

### E-ACC-RPT-OTHER-277 · Ordering of withholding rows

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report, TDS Computation Summary report · confidence high

Each entry is merged with the details of its referenced document (matched on type and number) and of its party; a later source overrides an equal key. Rows are sorted by withholding category, then withholding date, then withholding document, with empty values read as empty text.

**Evidence** [tax_withholding_details.py L62–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L62-L78) `TaxWithholdingDetailsReport.build_rows`

---

<a id="e-acc-rpt-other-281"></a>

### E-ACC-RPT-OTHER-281 · Columns of the withholding details report

`report` · trigger `report:Tax Withholding Details` · applies to Tax Withholding Details report · confidence high

The columns are, in order: tax withholding category, tax id, party name, party, party type, supplier invoice number, supplier invoice date, tax rate, taxable amount, tax amount, total in company currency (`base_total`), grand total in transaction currency, reference date (`taxable_date`), transaction type, reference, date of transaction (`transaction_date`) and withholding document. The three party labels use the `party_type` filter value, or the word Party when the filter is absent. The amount columns name no currency field.

**Evidence** [tax_withholding_details.py L214–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L214-L304) `TaxWithholdingDetailsReport.get_columns`

---

<a id="e-acc-rpt-other-282"></a>

### E-ACC-RPT-OTHER-282 · Summary dates must lie in one fiscal year

`validation` · trigger `report:TDS Computation Summary` · applies to TDS Computation Summary report · confidence high

The TDS Computation Summary first applies the date checks of the withholding details report. It then looks up the fiscal year of the From Date and of the To Date and refuses the run when they differ. Otherwise it stores that year in the filters as `fiscal_year`. The lookup is made without a company, so it takes the enabled fiscal year containing the date, the one with the latest start date first.

**Refused when**

- A date is in no enabled fiscal year.
- The From Date and To Date fall in different fiscal years.

**Edge cases**

- The company filter does not narrow the fiscal years considered.

**Evidence** [tds_computation_summary.py L24–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L24-L32) `TDSComputationSummaryReport.validate_filters`; [utils.py L115–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L115-L145) `get_fiscal_years`; [utils.py L154–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L154-L166) `_get_fiscal_years`

---

<a id="e-acc-rpt-other-283"></a>

### E-ACC-RPT-OTHER-283 · Summary grouping by party, category and rate

`calculation` · trigger `report:TDS Computation Summary` · applies to TDS Computation Summary report · confidence high

The summary takes the rows of the withholding details report, after its party permission filtering, and groups them by party type, party, withholding category and tax rate, so that different rates for one party and category stay on separate rows. For each group it adds up the taxable amount (`total_amount`) and the tax amount (`tax_amount`), reading empty values as 0. Tax id, party name, party type label and the other descriptive fields come from the first row of the group. Groups are listed in the order they first appear among the detail rows, and nothing is rounded.

**Steps**

1. Read the detail rows.
2. Start a group with the descriptive fields and zero totals when its key is first seen.
3. Add each row's two amounts to its group.

**Edge cases**

- With no detail rows the result is empty.

**Formula**

total_amount = sum(total_amount); tax_amount = sum(tax_amount), per (party_type, party, category, rate)

**Evidence** [tds_computation_summary.py L34–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L34-L35) `TDSComputationSummaryReport.get_data`; [tds_computation_summary.py L37–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L37-L52) `TDSComputationSummaryReport.group_rows`; [tds_computation_summary.py L11–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L11-L22) `TDSComputationSummaryReport`

**Tests cited** `TestTDSComputationSummary.test_amounts_at_different_rates_get_separate_rows`

---

<a id="e-acc-rpt-other-284"></a>

### E-ACC-RPT-OTHER-284 · Columns of the TDS summary

`report` · trigger `report:TDS Computation Summary` · applies to TDS Computation Summary report · confidence high

The columns are tax id, party, party name, tax withholding category, party type, tax rate, total taxable amount and tax amount. The party labels use the `party_type` filter value, or the word Party when it is absent. The two amounts are shown as plain numbers, not as currency values. The India version of the summary inserts its income tax columns after the first column.

**Evidence** [tds_computation_summary.py L54–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L54-L92) `TDSComputationSummaryReport.get_columns`; [tax_withholding_details_india.py L47–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tax_withholding_details_india/tax_withholding_details_india.py#L47-L49) `TaxWithholdingDetailsIndiaReport.get_columns`; [tds_computation_summary_india.py L12–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/report/tds_computation_summary_india/tds_computation_summary_india.py#L12-L16) `TDSComputationSummaryIndiaReport`

---
