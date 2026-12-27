---
title: "E-ACC-RPT-OTHER: rules 001 to 121"
description: "Rule catalogue for Registers, margin, tax and other accounting reports, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Registers, margin, tax and other accounting reports](/kb/accounting/e-acc-rpt-other/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-other-001"></a>

### E-ACC-RPT-OTHER-001 · Accounting dimension filters added to a report

`defaulting` · trigger `client` · applies to Reports that call add_dimensions · confidence high

A report script may ask for accounting dimension filters to be added through `add_dimensions`, giving a position in its filter list. The browser asks the server for the dimensions of the user (`get_dimensions_for_user`) and, for each returned dimension whose field name is not already a filter, inserts a multi-select filter at that position, labelled with the dimension label and offering records of the dimension document type. Dimensions already present are left as they are.

**Porting notes**

- The filters arrive asynchronously after the report definition is loaded, so a new client must wait for them or load dimensions up front.

**Evidence** [utils.js L332–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L332-L358) `<module>`; [sales_register.js L83–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.js#L83-L83) `<module>`

---

<a id="e-acc-rpt-other-002"></a>

### E-ACC-RPT-OTHER-002 · Filters of Asset Depreciation Ledger

`report` · trigger `client` · applies to Asset Depreciation Ledger report · confidence high

The Asset Depreciation Ledger report asks for company (mandatory, defaulting to the user default company), From Date (mandatory, default one month before today) and To Date (mandatory, default today). Optional filters are `asset`, `asset_category`, `cost_center` and `finance_book`. The checkbox `include_default_book_assets` is ticked by default.

**Evidence** [asset_depreciation_ledger.js L4–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.js#L4-L59) `<module>`

---

<a id="e-acc-rpt-other-003"></a>

### E-ACC-RPT-OTHER-003 · Filters of Asset Depreciations and Balances

`report` · trigger `client` · applies to Asset Depreciations and Balances report · confidence high

The report asks for company (mandatory, user default) and From Date and To Date (both mandatory, defaulting to the start and end of the fiscal year containing today). `group_by` offers Asset Category (default) or Asset. The `asset_category` filter is shown only when grouping by Asset Category, the `asset` filter only when grouping by Asset, and `finance_book` is optional.

**Evidence** [asset_depreciations_and_balances.js L4–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.js#L4-L56) `<module>`

---

<a id="e-acc-rpt-other-004"></a>

### E-ACC-RPT-OTHER-004 · Filters of Billed Items To Be Received

`report` · trigger `client` · applies to Billed Items To Be Received report · confidence high

The Billed Items To Be Received report asks for a company (mandatory, defaulting to the system default company) and an As on Date (`posting_date`, mandatory, default today). The optional filter `purchase_invoice` narrows the report to one Purchase Invoice.

**Evidence** [billed_items_to_be_received.js L4–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.js#L4-L28) `<module>`

---

<a id="e-acc-rpt-other-005"></a>

### E-ACC-RPT-OTHER-005 · Filters of Delivered Items To Be Billed

`report` · trigger `client` · applies to Delivered Items To Be Billed report · confidence high

The Delivered Items To Be Billed report asks for a company (mandatory, defaulting to the system default company) and an As on Date (`posting_date`, mandatory, default today). The optional filter `delivery_note` narrows the report to one Delivery Note.

**Evidence** [delivered_items_to_be_billed.js L4–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/delivered_items_to_be_billed/delivered_items_to_be_billed.js#L4-L28) `<module>`

---

<a id="e-acc-rpt-other-006"></a>

### E-ACC-RPT-OTHER-006 · Filters of Received Items To Be Billed

`report` · trigger `client` · applies to Received Items To Be Billed report · confidence high

The Received Items To Be Billed report asks for a company (mandatory, defaulting to the system default company) and an As on Date (`posting_date`, mandatory, default today). The optional filter `purchase_receipt` narrows the report to one Purchase Receipt.

**Evidence** [received_items_to_be_billed.js L4–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/received_items_to_be_billed/received_items_to_be_billed.js#L4-L28) `<module>`

---

<a id="e-acc-rpt-other-007"></a>

### E-ACC-RPT-OTHER-007 · Filters of the incorrectly cleared cheques report

`report` · trigger `client` · applies to Cheques and Deposits Incorrectly cleared report · confidence high

The report asks for company (mandatory, user default), an optional `finance_book`, a bank account (`account`, mandatory) and a report date (`report_date`, mandatory, default today). The account defaults to the `default_bank_account` of the user default company, or is empty when there is no default company. The account picker uses `get_account_list` and offers only accounts of the selected company whose type is Bank or Cash, that are not groups and not disabled.

**Evidence** [cheques_and_deposits_incorrectly_cleared.js L4–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.js#L4-L50) `<module>`

---

<a id="e-acc-rpt-other-008"></a>

### E-ACC-RPT-OTHER-008 · Filters of Custom Financial Statement

`report` · trigger `client` · applies to Custom Financial Statement report · confidence high

The Custom Financial Statement report starts from the shared financial statement definition (`erpnext.financial_statements`), adds accounting dimension filters at position 10 (see [E-ACC-RPT-OTHER-001](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-001)), and appends three filters. `report_template` is mandatory and offers only templates that are not disabled. `show_account_details` offers Summary (default) or Account Breakdown and is shown only once a template is chosen. `include_default_book_entries` is ticked by default. Hidden columns are included when the report is exported (`export_hidden_cols`).

**Evidence** [custom_financial_statement.js L4–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/custom_financial_statement/custom_financial_statement.js#L4-L35) `<module>`

---

<a id="e-acc-rpt-other-009"></a>

### E-ACC-RPT-OTHER-009 · Filters and tree display of Day Book

`report` · trigger `client` · applies to Day Book report · confidence high

The Day Book report asks for company (mandatory, user default), From Date and To Date (both mandatory, default today), an optional `voucher_type`, and the checkboxes `detailed` and `show_remarks`, which start unticked. Rows are shown as a tree keyed by `voucher` with parent `parent_voucher`, expanded to an initial depth of 1.

**Evidence** [day_book.js L4–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/day_book/day_book.js#L4-L49) `<module>`

---

<a id="e-acc-rpt-other-010"></a>

### E-ACC-RPT-OTHER-010 · Filters of Gross and Net Profit Report

`report` · trigger `client` · applies to Gross and Net Profit Report report · confidence high

The Gross and Net Profit Report starts from the shared financial statement definition (`erpnext.financial_statements`), adds accounting dimension filters at position 10 (see [E-ACC-RPT-OTHER-001](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-001)) and appends the checkbox `accumulated_values`, which starts unticked.

**Evidence** [gross_and_net_profit_report.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.js#L4-L14) `<module>`

---

<a id="e-acc-rpt-other-011"></a>

### E-ACC-RPT-OTHER-011 · Main filters and grouping choices of Gross Profit

`report` · trigger `client` · applies to Gross Profit report · confidence high

The Gross Profit report asks for company (mandatory, user default) and From Date and To Date (mandatory, defaulting to the start and end of the current fiscal year). `group_by` offers Invoice (default), Item Code, Item Group, Brand, Warehouse, Customer, Customer Group, Territory, Sales Person, Project, Cost Center, Monthly and Payment Term. The checkbox `include_returned_invoices`, for stand-alone returns, is ticked by default.

**Evidence** [gross_profit.js L4–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.js#L4-L93) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-012"></a>

### E-ACC-RPT-OTHER-012 · Narrowing filters of Gross Profit

`report` · trigger `client` · applies to Gross Profit report · confidence high

Optional filters narrow the Gross Profit report to one `sales_invoice`, `item_group` or `sales_person`, to one `warehouse` offered only from the selected company, and to several cost centers (`cost_center`) and projects (`project`), whose choices are also limited to the company. Accounting dimension filters are added at position 15 (see [E-ACC-RPT-OTHER-001](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-001)).

**Evidence** [gross_profit.js L28–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.js#L28-L87) `<module>`; [gross_profit.js L117–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.js#L117-L117) `<module>`

---

<a id="e-acc-rpt-other-013"></a>

### E-ACC-RPT-OTHER-013 · Tree and row display of Gross Profit

`report` · trigger `client` · applies to Gross Profit report · confidence high

Gross Profit rows are shown as a tree keyed by `parent` with parent `parent_invoice`, expanded to an initial depth of 3. In the `sales_invoice` column, when the column is declared as a link to Item and the row is at indent 0, the value is linked as a Sales Invoice instead. Rows at indent 0, and rows whose second cell reads Total, are shown in bold.

**Evidence** [gross_profit.js L95–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.js#L95-L114) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-014"></a>

### E-ACC-RPT-OTHER-014 · Filters of Inactive Sales Items

`report` · trigger `client` · applies to Inactive Sales Items report · confidence high

The Inactive Sales Items report requires a `territory`. It optionally takes an `item`, offering only items that are not templates (`has_variants` 0), and an `item_group`. `based_on` offers Sales Order (default) or Sales Invoice, and `days` since the last order offers 30 (default), 60 or 90.

**Evidence** [inactive_sales_items.js L4–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/inactive_sales_items/inactive_sales_items.js#L4-L41) `<module>`

---

<a id="e-acc-rpt-other-015"></a>

### E-ACC-RPT-OTHER-015 · Filters of Invalid Ledger Entries

`report` · trigger `client` · applies to Invalid Ledger Entries report · confidence high

The Invalid Ledger Entries report asks for company (mandatory, user default), a start date (`from_date`, mandatory, default one month before today) and an end date (`to_date`, mandatory, default today). It optionally takes several accounts of the company (`account`) and a voucher number (`voucher_no`).

**Evidence** [invalid_ledger_entries.js L4–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/invalid_ledger_entries/invalid_ledger_entries.js#L4-L51) `<module>`

---

<a id="e-acc-rpt-other-016"></a>

### E-ACC-RPT-OTHER-016 · Filters of Item-wise Purchase Register

`report` · trigger `client` · applies to Item-wise Purchase Register report · confidence high

The Item-wise Purchase Register asks for From Date (mandatory, default one month before today) and To Date (mandatory, default today). Optional filters are `item_code`, `item_group`, `supplier`, `company` (pre-filled with the user default but not mandatory), `mode_of_payment` and `group_by`, which offers none, Supplier, Item Group, Item or Invoice.

**Evidence** [item_wise_purchase_register.js L4–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.js#L4-L57) `<module>`

---

<a id="e-acc-rpt-other-017"></a>

### E-ACC-RPT-OTHER-017 · Filters of Item-wise Sales Register

`report` · trigger `client` · applies to Item-wise Sales Register report · confidence high

The Item-wise Sales Register asks for From Date (mandatory, default one month before today) and To Date (mandatory, default today). Optional filters are `customer`, `company` (pre-filled with the user default but not mandatory), `mode_of_payment`, `warehouse`, `brand`, `item_code`, `item_group`, `income_account` and `group_by`, which offers none, Customer Group, Customer, Item Group, Item, Territory or Invoice. The warehouse and income account pickers are limited to the selected company; the account picker applies no account type restriction.

**Evidence** [item_wise_sales_register.js L4–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.js#L4-L89) `<module>`

---

<a id="e-acc-rpt-other-018"></a>

### E-ACC-RPT-OTHER-018 · Cell display in Item-wise Purchase Register

`report` · trigger `client` · applies to Item-wise Purchase Register report · confidence high

In the Item-wise Purchase Register, a `purchase_receipt` cell that holds several receipt names separated by commas is split and each name is linked on its own. Cells of rows flagged `bold` are shown in bold.

**Evidence** [item_wise_purchase_register.js L58–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_purchase_register/item_wise_purchase_register.js#L58-L73) `<module>`

---

<a id="e-acc-rpt-other-019"></a>

### E-ACC-RPT-OTHER-019 · Cell display in Item-wise Sales Register

`report` · trigger `client` · applies to Item-wise Sales Register report · confidence high

In the Item-wise Sales Register, a `delivery_note` cell that holds several delivery note names separated by commas is split and each name is linked on its own. Cells of rows flagged `bold` are shown in bold.

**Evidence** [item_wise_sales_register.js L90–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.js#L90-L105) `<module>`

---

<a id="e-acc-rpt-other-020"></a>

### E-ACC-RPT-OTHER-020 · Filters of Payment Period Based On Invoice Date

`report` · trigger `client` · applies to Payment Period Based On Invoice Date report · confidence high

The report requires a company (user default). From Date defaults to the start of the current fiscal year and To Date to today, and neither is mandatory. `payment_type` offers Incoming (default) or Outgoing. `party_type` is limited to Customer or Supplier, and `party` is picked from the chosen party type.

**Refused when**

- A party is entered while no party type is selected: the user is asked to select the party type first.

**Porting notes**

- The values of `payment_type` are passed through translation in the script, so the server may receive translated text; a port should send stable codes.

**Evidence** [payment_period_based_on_invoice_date.js L4–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.js#L4-L58) `<module>`; [payment_period_based_on_invoice_date.js L6–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.js#L6-L59) `<module>`

---

<a id="e-acc-rpt-other-021"></a>

### E-ACC-RPT-OTHER-021 · Filters of POS Register

`report` · trigger `client` · applies to POS Register report · confidence high

The POS Register asks for company (mandatory, user default), From Date (mandatory, default one month before today) and To Date (mandatory, default today). Optional filters are `pos_profile`, cashier (`owner`), `customer`, `mode_of_payment`, the checkbox `is_return` and `group_by`, which offers none, POS Profile (default), Cashier, Payment Method or Customer. Cells of rows flagged `bold` are shown in bold.

**Edge cases**

- The group-by choice starts as POS Profile, so a user who wants to filter on `pos_profile` has to change the grouping first, because the server refuses that combination.

**Evidence** [pos_register.js L4–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/pos_register/pos_register.js#L4-L74) `<module>`

---

<a id="e-acc-rpt-other-022"></a>

### E-ACC-RPT-OTHER-022 · Filters of Purchase Invoice Trends

`report` · trigger `client` · applies to Purchase Invoice Trends report · confidence high

Purchase Invoice Trends uses the shared purchase trend filters: company (mandatory, user default), `period` (Monthly by default, or Quarterly, Half-Yearly, Yearly), `fiscal_year` (default current), `based_on` (Item by default, or Item Group, Supplier, Supplier Group, Project), `group_by` (none, Item or Supplier) and a multi-select `item_code`. It adds `period_based_on`, which offers Posting Date (`posting_date`, default) or Billing Date (`bill_date`). On a dashboard `based_on` is read-only.

**Evidence** [purchase_invoice_trends.js L4–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_invoice_trends/purchase_invoice_trends.js#L4-L18) `<module>`; [purchase_trends_filters.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/purchase_trends_filters.js#L4-L66) `<module>`

---

<a id="e-acc-rpt-other-023"></a>

### E-ACC-RPT-OTHER-023 · Filters of Sales Invoice Trends

`report` · trigger `client` · applies to Sales Invoice Trends report · confidence high

Sales Invoice Trends uses the shared sales trend filters unchanged: company (user default, not marked mandatory), `period` (Monthly by default, or Quarterly, Half-Yearly, Yearly), `based_on` (Item by default, or Item Group, Customer, Customer Group, Territory, Project), `group_by` (none, Item or Customer), `fiscal_year` (default current) and a multi-select `item_code`. On a dashboard `based_on` is read-only. It offers no choice of date basis.

**Evidence** [sales_invoice_trends.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_invoice_trends/sales_invoice_trends.js#L4-L4) `<module>`; [sales_trends_filters.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_trends_filters.js#L4-L66) `<module>`

---

<a id="e-acc-rpt-other-024"></a>

### E-ACC-RPT-OTHER-024 · Filters of Purchase Register

`report` · trigger `client` · applies to Purchase Register report · confidence high

The Purchase Register has a From Date (default one month before today) and a To Date (default today), neither mandatory. Optional filters are `supplier`, `supplier_group`, `company` (pre-filled with the user default), `mode_of_payment`, `cost_center`, `warehouse` and `item_group`. The checkbox `include_payments`, labelled as a ledger view, is off by default. Accounting dimension filters are added at position 7 (see [E-ACC-RPT-OTHER-001](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-001)).

**Edge cases**

- The screen marks none of these filters as required.

**Evidence** [purchase_register.js L4–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.js#L4-L71) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-025"></a>

### E-ACC-RPT-OTHER-025 · Filters of Sales Register

`report` · trigger `client` · applies to Sales Register report · confidence high

The Sales Register has a From Date (default one month before today) and a To Date (default today), neither mandatory. Optional filters are `customer`, `customer_group`, `company` (pre-filled with the user default), `mode_of_payment`, `owner`, `cost_center`, `warehouse`, `brand` and `item_group`. The checkbox `include_payments`, labelled as a ledger view, is off by default. Accounting dimension filters are added at position 7 (see [E-ACC-RPT-OTHER-001](/kb/rules/e-acc-rpt-other-1/#e-acc-rpt-other-001)).

**Edge cases**

- The screen marks none of these filters as required.

**Evidence** [sales_register.js L4–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.js#L4-L83) `<module>`

---

<a id="e-acc-rpt-other-027"></a>

### E-ACC-RPT-OTHER-027 · Filters of Sales Payment Summary

`report` · trigger `client` · applies to Sales Payment Summary report · confidence high

The Sales Payment Summary requires From Date and To Date (both default today) and a company (user default). It optionally takes an `owner` and the checkboxes `is_pos`, to show only point-of-sale records, and `payment_detail`, to show payment details; both start unticked.

**Evidence** [sales_payment_summary.js L3–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.js#L3-L45) `<module>`; [sales_payment_summary.js L4–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_payment_summary/sales_payment_summary.js#L4-L46) `<module>`

---

<a id="e-acc-rpt-other-028"></a>

### E-ACC-RPT-OTHER-028 · Filters of Tax Withholding Details

`report` · trigger `client` · applies to Tax Withholding Details report · confidence high

Tax Withholding Details takes a company (pre-filled from the default, not mandatory), a `party_type` (empty by default, or Supplier or Customer), a `party`, and From Date (mandatory, default one month before today) and To Date (mandatory, default today). Changing the party type clears the party. The party picker offers only parties that have a non-empty `tax_withholding_category`.

**Refused when**

- A party is entered while no party type is selected: the user is asked to select the party type first.

**Evidence** [tax_withholding_details.js L4–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.js#L4-L60) `<module>`; [tax_withholding_details.js L6–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.js#L6-L61) `<module>`

---

<a id="e-acc-rpt-other-029"></a>

### E-ACC-RPT-OTHER-029 · Filters of TDS Computation Summary

`report` · trigger `client` · applies to TDS Computation Summary report · confidence high

TDS Computation Summary takes a company (pre-filled from the default, not mandatory), a mandatory `party_type` (Supplier by default, or Customer), a `party`, and From Date (mandatory, default one month before today) and To Date (mandatory, default today). Changing the party type clears the party. The party picker offers only parties that have a non-empty `tax_withholding_category`.

**Refused when**

- A party is entered while no party type is selected: the user is asked to select the party type first.

**Evidence** [tds_computation_summary.js L4–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.js#L4-L61) `<module>`; [tds_computation_summary.js L6–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.js#L6-L62) `<module>`

---

<a id="e-acc-rpt-other-030"></a>

### E-ACC-RPT-OTHER-030 · Value bucket for each asset disposal status

`data-model` · trigger `called-by:report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

The Asset Depreciations and Balances report sorts the value of a disposed asset into a column chosen by its disposal status. Sold goes to `value_of_sold_asset`, Scrapped to `value_of_scrapped_asset` and Capitalized to `value_of_capitalized_asset`.

**Evidence** [asset_depreciations_and_balances.py L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L13-L17) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-031"></a>

### E-ACC-RPT-OTHER-031 · Scope constants of the discount mismatch check

`data-model` · trigger `called-by:report:Calculated Discount Mismatch` · applies to POS Invoice, Purchase Invoice, Sales Invoice, Purchase Order, Supplier Quotation, Quotation, Sales Order, Delivery Note, Purchase Receipt · confidence high

The Calculated Discount Mismatch report is scoped to nine document types: POS Invoice, Purchase Invoice, Sales Invoice, Purchase Order, Supplier Quotation, Quotation, Sales Order, Delivery Note and Purchase Receipt. It also fixes a last-modified date threshold of 2025-05-30 (`LAST_MODIFIED_DATE_THRESHOLD`); how the threshold is compared is left to the report function rules. The report script itself defines no filters or other behaviour, because its whole definition is commented out.

**Evidence** [calculated_discount_mismatch.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L13-L26) `<module>`; [calculated_discount_mismatch.js L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.js#L1-L14) `<module>`

---

<a id="e-acc-rpt-other-032"></a>

### E-ACC-RPT-OTHER-032 · Link fields for unbilled Delivery Notes

`data-model` · trigger `called-by:non-billed item reports` · applies to Delivery Note, Sales Invoice · confidence high

For Delivery Notes, the unbilled-items logic pairs them with Sales Invoice. An invoice row points to the delivery row through `dn_detail`, and both point to the order line through `so_detail`; a delivery row points to the invoice row it came from through `si_detail`. The invoice flag `update_billed_amount_in_delivery_note` is the billing flag. Returns link back through `dn_detail`, the returned quantity is read from `stock_qty`, and billing is measured by quantity (`billed_by_qty`).

**Evidence** [non_billed_report.py L15–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L15-L37) `<module>`

---

<a id="e-acc-rpt-other-033"></a>

### E-ACC-RPT-OTHER-033 · Link fields for unbilled Purchase Receipts

`data-model` · trigger `called-by:non-billed item reports` · applies to Purchase Receipt, Purchase Invoice · confidence high

For Purchase Receipts, the unbilled-items logic pairs them with Purchase Invoice. An invoice row points to the receipt row through `pr_detail`; the receipt row names its order line as `purchase_order_item` and the invoice row as `po_detail`. The billing flag is `update_billed_amount_in_purchase_receipt`. Returns link back through `purchase_receipt_item`, the returned quantity is read from `stock_qty`, and returns from the rejected warehouse are marked by `return_qty_from_rejected_warehouse`. Unlike Delivery Notes, no invoiced-row link and no quantity-based billing are configured.

**Evidence** [non_billed_report.py L15–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L15-L37) `<module>`

---

<a id="e-acc-rpt-other-034"></a>

### E-ACC-RPT-OTHER-034 · Amount columns of Sales Partners Commission

`data-model` · trigger `called-by:report:Sales Partners Commission` · applies to Sales Partners Commission report · confidence high

The Sales Partners Commission report treats three fields as its money figures (`AMOUNT_FIELDS`): the invoiced amount (`invoiced_amount`), the amount eligible for commission (`amount_eligible_for_commission`) and the total commission (`total_commission`).

**Evidence** [sales_partners_commission.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_partners_commission/sales_partners_commission.py#L10-L10) `<module>`

---

<a id="e-acc-rpt-other-035"></a>

### E-ACC-RPT-OTHER-035 · Date range check and report shape

`validation` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

Running the Asset Depreciation Ledger first refuses a From Date that is later than the To Date (the two are compared as date-times, and only when both are given). It then returns the columns and the depreciation rows built from the filters. No company permission check is made here.

**Refused when**

- The From Date is later than the To Date.

**Evidence** [asset_depreciation_ledger.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L12-L15) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-other-036"></a>

### E-ACC-RPT-OTHER-036 · Which ledger rows count as depreciation

`report` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

The ledger takes general ledger entries of the company whose posting date lies from `from_date` to `to_date` inclusive, that are not cancelled, are booked against an Asset (`against_voucher_type`) and hit any account whose account type is Depreciation. The optional `asset` filter limits them to that asset. When `asset_category` or `cost_center` is given, they are further limited to submitted assets (`docstatus` 1) that match. Entries are ordered by asset and then posting date, and each amount is debit minus credit in account currency. With no matching entry the report is empty. Entries are not summed: each ledger entry gives its own row. An asset with no depreciation entry in the date range does not appear in the report at all, even if it has earlier depreciation or a cost adjustment.

**Porting notes**

- The queries ignore record permissions.

**Evidence** [asset_depreciation_ledger.py L18–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L18-L58) `get_data`

**Tests cited** `TestAssetDepreciationLedger.test_cost_center_filter`

---

<a id="e-acc-rpt-other-037"></a>

### E-ACC-RPT-OTHER-037 · Finance book selection

`validation` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

The finance book is chosen from the filters and the company default finance book (`default_finance_book`). When `include_default_book_assets` is ticked and the company has a default book, that default is used, and choosing a different `finance_book` is refused. Otherwise the selected `finance_book` is used, or none. With a book chosen, entries of that book or with a blank or unset finance book are counted; with none, only entries with a blank or unset book.

**Settings**

- Company `default_finance_book` decides the book used when `include_default_book_assets` is ticked.

**Refused when**

- Include Default FB Assets is ticked and a finance book other than the company default is selected: the user is told to untick the box first.

**Evidence** [asset_depreciation_ledger.py L101–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L101-L117) `get_finance_book_filters`

**Tests cited** `TestAssetDepreciationLedger.test_accumulated_depreciation_is_of_the_selected_finance_book`

---

<a id="e-acc-rpt-other-038"></a>

### E-ACC-RPT-OTHER-038 · Running accumulated depreciation per asset

`calculation` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

For each asset the running accumulated depreciation starts at the asset opening accumulated depreciation (`opening_accumulated_depreciation`, 0 when empty) plus the net depreciation booked before the From Date. Each entry adds its amount (a reversal is negative and so reduces it). The opening figure shown on the row is the accumulated figure minus that row amount. The row also carries the entry date (`depreciation_date`) and voucher (`depreciation_entry`). An entry whose asset record is not found is left out.

**Formula**

accumulated = opening + net before From Date + sum of amounts so far; row opening = accumulated - row amount

**Evidence** [asset_depreciation_ledger.py L60–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L60-L98) `get_data`

**Tests cited** `TestAssetDepreciationLedger.test_reversal_is_deducted_from_accumulated_depreciation`

---

<a id="e-acc-rpt-other-039"></a>

### E-ACC-RPT-OTHER-039 · Depreciation booked before the From Date

`calculation` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

The depreciation booked before the period uses the same filters as the main query, including the finance book choice, but replaces the date range with a posting date strictly before `from_date`. Debit minus credit is summed per asset.

**Evidence** [asset_depreciation_ledger.py L120–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L120-L137) `get_depreciation_before_from_date`

---

<a id="e-acc-rpt-other-040"></a>

### E-ACC-RPT-OTHER-040 · Value after depreciation

`calculation` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

The value after depreciation on a row is the net purchase amount of the asset (`net_purchase_amount`) plus the cost adjustments dated on or before the row posting date, minus the accumulated depreciation after that row.

**Formula**

value_after = net_purchase_amount + sum of adjustments dated &lt;= row date - accumulated

**Evidence** [asset_depreciation_ledger.py L85–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L85-L93) `get_data`; [asset_depreciation_ledger.py L200–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L200-L201) `get_cost_adjustment_till`

**Tests cited** `TestAssetDepreciationLedger.test_value_after_depreciation_includes_revaluation`

---

<a id="e-acc-rpt-other-041"></a>

### E-ACC-RPT-OTHER-041 · Which entries are cost adjustments

`calculation` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

Cost adjustments are general ledger entries of the company on any account of type Fixed Asset, posted on or before `to_date` (with no lower limit), not cancelled, matching the finance book choice. They are the entries booked against the listed assets, plus the stock consumed by their repairs. The entry whose voucher is the scrap journal of the asset (`journal_entry_for_scrap`) is left out. The amount is debit minus credit in account currency.

**Evidence** [asset_depreciation_ledger.py L140–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L140-L158) `get_cost_adjustments`; [asset_depreciation_ledger.py L186–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L186-L197) `get_fixed_asset_entries`

**Tests cited** `TestAssetDepreciationLedger.test_revaluation_on_scrap_date_is_included`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-042"></a>

### E-ACC-RPT-OTHER-042 · Repair stock counted as cost adjustment

`calculation` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

Stock consumed in asset repairs is booked against the Stock Entry rather than the asset. For every submitted Asset Repair of the listed assets, the fixed asset ledger entries of voucher type Asset Repair that are booked against a Stock Entry are taken and reassigned to the repaired asset. With no submitted repair nothing is added.

**Evidence** [asset_depreciation_ledger.py L161–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L161-L183) `get_repair_stock_entries`

**Tests cited** `TestAssetDepreciationLedger.test_value_after_depreciation_includes_repair_stock`

---

<a id="e-acc-rpt-other-043"></a>

### E-ACC-RPT-OTHER-043 · Asset details shown in the ledger

`data-model` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

Each row carries from the Asset record its name, `asset_name`, `net_purchase_amount`, `opening_accumulated_depreciation`, `asset_category`, current `status`, `depreciation_method`, `purchase_date`, `cost_center` and the scrap journal reference.

**Evidence** [asset_depreciation_ledger.py L204–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L204-L223) `get_assets_details`

---

<a id="e-acc-rpt-other-044"></a>

### E-ACC-RPT-OTHER-044 · Access checks and opening date

`validation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

The report first checks that the user may see the company, then that From Date is not later than To Date. The opening column date is the day before `from_date`.

**Refused when**

- The user may not select Company, or has Company user permissions that do not include the requested company: the report is refused.
- The From Date is later than the To Date.

**Edge cases**

- An empty company value (missing or an empty text) is not checked at all. A user with no User Permission on Company needs only select permission on the Company document type.

**Evidence** [asset_depreciations_and_balances.py L20–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L20-L26) `execute`; [trial_balance.py L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L51-L66) `validate_company_permission`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-other-045"></a>

### E-ACC-RPT-OTHER-045 · Grouping switch

`report` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Rows are built per asset category when `group_by` is Asset Category and per asset when it is Asset. For any other value no rows are returned.

**Evidence** [asset_depreciations_and_balances.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L29-L33) `get_data`

---

<a id="e-acc-rpt-other-046"></a>

### E-ACC-RPT-OTHER-046 · Closing figures per category

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

One row is built for each category found by the cost query, merged with the depreciation figures of the same category. Closing cost is opening cost plus new purchases minus sold, scrapped and capitalized values plus the adjustment during the period. Closing accumulated depreciation is opening plus depreciation of the period minus the depreciation eliminated by disposal and by reversal. Net asset value at each end is cost minus accumulated depreciation. Missing figures count as 0.

**Edge cases**

- The category list comes from the cost query alone, so a category that appears only in the depreciation figures is not listed.
- No total row is built here, and the values are not rounded.

**Formula**

closing cost = opening cost + new - sold - scrapped - capitalized + adjustment; closing depreciation = opening depreciation + period depreciation - eliminated by disposal - eliminated by reversal; net = cost - depreciation

**Evidence** [asset_depreciations_and_balances.py L36–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L36-L82) `get_group_by_asset_category_data`

**Tests cited** `TestAssetDepreciationsAndBalancesReport.test_cost_columns_add_up_with_a_value_adjustment`, `TestAssetDepreciationsAndBalancesReport.test_asset_scrapped_on_to_date_is_subtracted_once`

---

<a id="e-acc-rpt-other-047"></a>

### E-ACC-RPT-OTHER-047 · Cost movement per category

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Opening cost sums `net_purchase_amount` of assets bought before `from_date` and not disposed before it. New purchases sum assets bought on or after `from_date`. An asset disposed within the period (disposal date from `from_date` to `to_date` inclusive) is counted as sold, scrapped or capitalized according to its status Sold, Scrapped or Capitalized. Only submitted assets of the company bought on or before `to_date` count, and assets consumed by a submitted Asset Capitalization posted before `from_date` are excluded. Sums are grouped by asset category. The `asset_category` filter limits the category, and `finance_book` keeps assets that have a depreciation schedule for that book. Record permissions are not applied in this grouping.

**Edge cases**

- The `asset` filter is not applied to the category cost figures.
- The finance book schedule test matches any Asset Depreciation Schedule of that book, with no condition on its document status.

**Evidence** [asset_depreciations_and_balances.py L85–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L85-L183) `get_asset_categories_for_grouped_by_category`

---

<a id="e-acc-rpt-other-048"></a>

### E-ACC-RPT-OTHER-048 · Depreciation movement per category from the ledger

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Depreciation figures come from ledger entries booked against the asset on the depreciation expense account of its category for the company (`depreciation_expense_account`), or else the company one. Opening accumulated depreciation is debit minus credit before `from_date` for assets not disposed before it. Depreciation of the period is the debit dated within the period and not after disposal. Reversal elimination is the credit on the same dates. For an asset disposed within the period, the disposal elimination is debit minus credit dated up to the disposal date. Entries must not be cancelled, the asset must be submitted and bought on or before `to_date`, and the finance book condition and the finance book schedule filter apply. The `asset_category` filter, when given, limits these figures to that category.

**Edge cases**

- These queries do not exclude assets capitalized before the period, although the cost queries do.
- The ledger entries are joined to the Asset Category Account row of the category for the company, so a category with no such row contributes no ledger figures.
- Opening entries are not filtered out of these depreciation sums.

**Evidence** [asset_depreciations_and_balances.py L186–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L186-L282) `get_assets_for_grouped_by_category`; [asset_depreciations_and_balances.py L317–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L317-L330) `get_assets_for_grouped_by_category`

**Tests cited** `TestAssetDepreciationsAndBalancesReport.test_depreciation_reversed_before_from_date_is_netted_in_opening`

---

<a id="e-acc-rpt-other-049"></a>

### E-ACC-RPT-OTHER-049 · Opening accumulated depreciation of imported assets

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

The opening accumulated depreciation stored on the asset (`opening_accumulated_depreciation`) is added to the opening accumulated figure of its category unless the asset was disposed before `from_date`. When the asset was disposed within the period, the same amount is also added to the depreciation eliminated by disposal. Categories with no ledger entries still get a row with zeros for the other figures. The `asset_category` filter and the finance book schedule filter also limit this stored opening amount.

**Evidence** [asset_depreciations_and_balances.py L284–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L284-L315) `get_assets_for_grouped_by_category`; [asset_depreciations_and_balances.py L332–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L332-L360) `get_assets_for_grouped_by_category`; [asset_depreciations_and_balances.py L317–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L317-L323) `get_assets_for_grouped_by_category`

---

<a id="e-acc-rpt-other-050"></a>

### E-ACC-RPT-OTHER-050 · Finance book condition for asset figures

`report` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Ledger entries with no finance book are always counted, together with those of the selected `finance_book` or, when none is selected, of the company default book (`default_finance_book`).

**Settings**

- Company `default_finance_book` is used when no book is selected.

**Evidence** [asset_depreciations_and_balances.py L363–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L363-L368) `get_finance_book_condition`

**Tests cited** `TestAssetDepreciationsAndBalancesReport.test_depreciation_without_finance_book_filter_shows_only_the_default_book`

---

<a id="e-acc-rpt-other-051"></a>

### E-ACC-RPT-OTHER-051 · Value adjustments per category

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Value adjustments are ledger entries booked against the asset on the fixed asset account of its category for the company (`fixed_asset_account`), not cancelled, not opening entries (`is_opening` No), of submitted assets bought on or before `to_date`, under the finance book condition. The sums are grouped by asset category.

**Edge cases**

- A category with no Asset Category Account row for the company gets no adjustments.
- Unlike the other figures, the adjustment query does not itself restrict assets to those with a depreciation schedule of the selected finance book, and does not exclude assets capitalized before the period.

**Evidence** [asset_depreciations_and_balances.py L371–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L371-L399) `get_asset_value_adjustment_map_by_category`

**Tests cited** `TestAssetDepreciationsAndBalancesReport.test_value_adjustment_of_another_finance_book_is_excluded`

---

<a id="e-acc-rpt-other-052"></a>

### E-ACC-RPT-OTHER-052 · Value adjustments per asset

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Value adjustments are ledger entries booked against the asset on the fixed asset account of its category for the company (`fixed_asset_account`), not cancelled, not opening entries (`is_opening` No), of submitted assets bought on or before `to_date`, under the finance book condition. The sums are grouped by asset.

**Edge cases**

- A category with no Asset Category Account row for the company gets no adjustments.
- Unlike the other figures, the adjustment query does not itself restrict assets to those with a depreciation schedule of the selected finance book, and does not exclude assets capitalized before the period.

**Evidence** [asset_depreciations_and_balances.py L717–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L717-L745) `get_asset_value_adjustment_map`

---

<a id="e-acc-rpt-other-053"></a>

### E-ACC-RPT-OTHER-053 · Adjustment columns and their conditions

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Three kinds of adjustment sum (debit minus credit) are taken. Before the period: entries dated before `from_date` for assets not disposed before it. Up to the end: entries dated on or before `to_date` for such assets, leaving out Sales Invoice and Asset Capitalization vouchers and the scrap journal of the asset. Per disposal status: the up-to-the-end entries of assets disposed on or before `to_date` with status Sold, Scrapped or Capitalized.

**Edge cases**

- The voucher type and scrap journal exclusions are applied to the up-to-the-end sum but not to the before-period sum.

**Evidence** [asset_depreciations_and_balances.py L748–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L748-L773) `get_value_adjustment_columns`; [asset_depreciations_and_balances.py L776–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L776-L778) `get_adjustment_sum`; [asset_depreciations_and_balances.py L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L13-L17) `<module>`

**Tests cited** `TestAssetDepreciationsAndBalancesReport.test_value_adjustment_of_asset_disposed_in_the_period_is_shown`

---

<a id="e-acc-rpt-other-054"></a>

### E-ACC-RPT-OTHER-054 · How adjustments change the row

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

The adjustment during the period is the up-to-the-end sum minus the before-period sum. The before-period sum is added to the opening cost. For each disposal column, the adjustments of assets disposed that way are added to the disposed value, so the disposal removes the adjusted cost.

**Formula**

adjustment = up-to-end sum - before-period sum; opening cost += before-period sum; disposed value of a status += adjustment of that status

**Evidence** [asset_depreciations_and_balances.py L781–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L781-L788) `apply_value_adjustments`

---

<a id="e-acc-rpt-other-055"></a>

### E-ACC-RPT-OTHER-055 · Closing figures per asset

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

In the per-asset grouping one row is built for each asset returned by the cost query, merged with its depreciation figures and value adjustments. Closing cost, closing accumulated depreciation and net asset values are computed by the same formulas as in the category grouping.

**Evidence** [asset_depreciations_and_balances.py L402–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L402-L441) `get_group_by_asset_data`

---

<a id="e-acc-rpt-other-056"></a>

### E-ACC-RPT-OTHER-056 · Cost movement per asset

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Opening cost sums `net_purchase_amount` of assets bought before `from_date` and not disposed before it. New purchases sum assets bought on or after `from_date`. An asset disposed within the period (disposal date from `from_date` to `to_date` inclusive) is counted as sold, scrapped or capitalized according to its status Sold, Scrapped or Capitalized. Only submitted assets of the company bought on or before `to_date` count, and assets consumed by a submitted Asset Capitalization posted before `from_date` are excluded. Sums are grouped by asset, and only assets the user is permitted to read are listed. The `asset` and `finance_book` filters apply; the asset category filter is not applied here.

**Evidence** [asset_depreciations_and_balances.py L444–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L444-L539) `get_asset_details_for_grouped_by_category`

**Tests cited** `TestAssetDepreciationsAndBalancesReport.test_group_by_asset_shows_only_permitted_assets`

---

<a id="e-acc-rpt-other-057"></a>

### E-ACC-RPT-OTHER-057 · Depreciation movement per asset from the ledger

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Depreciation figures come from ledger entries booked against the asset on the depreciation expense account of its category for the company (`depreciation_expense_account`), or else the company one. Opening accumulated depreciation is debit minus credit before `from_date` for assets not disposed before it. Depreciation of the period is the debit dated within the period and not after disposal. Reversal elimination is the credit on the same dates. For an asset disposed within the period, the disposal elimination is debit minus credit dated up to the disposal date. These rules are applied per asset, with the `asset` filter, the finance book condition and the finance book schedule filter.

**Edge cases**

- The ledger entries are joined to the Asset Category Account row of the category for the company, so a category with no such row contributes no ledger figures.
- Opening entries are not filtered out of these depreciation sums.

**Evidence** [asset_depreciations_and_balances.py L542–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L542-L638) `get_assets_for_grouped_by_asset`; [asset_depreciations_and_balances.py L673–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L673-L684) `get_assets_for_grouped_by_asset`

---

<a id="e-acc-rpt-other-058"></a>

### E-ACC-RPT-OTHER-058 · Opening accumulated depreciation per asset

`calculation` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

Per asset, `opening_accumulated_depreciation` is added to the opening accumulated figure unless the asset was disposed before `from_date`, and to the disposal elimination when it was disposed within the period. Assets with no ledger entry still get a record with zeros. The `asset` filter and the finance book schedule filter also limit this stored opening amount.

**Evidence** [asset_depreciations_and_balances.py L640–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L640-L671) `get_assets_for_grouped_by_asset`; [asset_depreciations_and_balances.py L686–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L686-L714) `get_assets_for_grouped_by_asset`; [asset_depreciations_and_balances.py L673–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L673-L684) `get_assets_for_grouped_by_asset`

---

<a id="e-acc-rpt-other-059"></a>

### E-ACC-RPT-OTHER-059 · Columns of the balances report

`report` · trigger `report:Asset Depreciations and Balances` · applies to Asset Depreciations and Balances report · confidence high

The leading columns are the asset category, or the asset and its name, according to `group_by`. Then follow cost on the day before From Date, new purchases, sold, scrapped, consumed in capitalization, adjustment during the period and cost on To Date; accumulated depreciation on the opening date, of the period, eliminated by disposal, on To Date and eliminated by reversal; and net asset value at both dates. All figures are currency columns.

**Evidence** [asset_depreciations_and_balances.py L791–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciations_and_balances/asset_depreciations_and_balances.py#L791-L910) `get_columns`

---

<a id="e-acc-rpt-other-060"></a>

### E-ACC-RPT-OTHER-060 · Company permission and report shape

`permission` · trigger `report:Billed Items To Be Received` · applies to Billed Items To Be Received report · confidence high

The report first checks that the user may see the company, then returns its columns and the invoice rows still awaiting receipt.

**Refused when**

- The user may not select Company, or has Company user permissions that do not include the requested company: the report is refused.

**Edge cases**

- An empty company value (missing or an empty text) is not checked at all. A user with no User Permission on Company needs only select permission on the Company document type.

**Evidence** [billed_items_to_be_received.py L14–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L14-L19) `execute`; [trial_balance.py L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L51-L66) `validate_company_permission`

---

<a id="e-acc-rpt-other-061"></a>

### E-ACC-RPT-OTHER-061 · Which invoice rows are listed as not received

`report` · trigger `report:Billed Items To Be Received` · applies to Billed Items To Be Received report · confidence high

Rows come from submitted, non-return Purchase Invoices of the company dated on or before the as-on date (`posting_date`) that do not update stock (`update_stock` 0) and are not opening entries. The item must be a stock item or a fixed asset. A row is listed only while its invoiced quantity is greater than the received quantity plus the returned quantity. `purchase_invoice` narrows to one invoice. Rows are ordered by invoice date and row number and show supplier, currency, item, unit, quantity, received and returned quantity, rate and amount.

**Edge cases**

- A row is listed only when its `item_code` matches an Item record, so free-text rows without an item never appear.
- Rows are sorted by posting date and then row number only, so rows of different invoices with the same date can interleave.

**Evidence** [billed_items_to_be_received.py L22–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L22-L87) `get_data`

**Tests cited** `TestBilledItemsToBeReceived.test_billed_but_not_received_item_appears`, `TestBilledItemsToBeReceived.test_stock_updating_invoice_is_excluded`, `TestBilledItemsToBeReceived.test_service_rows_are_not_listed`, `TestBilledItemsToBeReceived.test_fully_received_invoice_drops_off`

---

<a id="e-acc-rpt-other-062"></a>

### E-ACC-RPT-OTHER-062 · Net received and returned quantity of an invoice row

`calculation` · trigger `report:Billed Items To Be Received` · applies to Billed Items To Be Received report · confidence high

The received quantity is the quantity received by receipts made from the invoice row, minus returns against those receipts, plus the share allocated from a receipt the invoice was made from, minus the stock quantity sent back by debit notes. The returned quantity is the quantity cancelled by debit notes. Missing parts count as 0. Returns against receipts are the negated `received_qty` of submitted return Purchase Receipts posted on or before the as-on date, linked to the original receipt row.

**Formula**

received = from invoice receipts - their returns + allocated from earlier receipt - stock sent back by debit notes

**Evidence** [billed_items_to_be_received.py L27–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L27-L39) `get_data`; [billed_items_to_be_received.py L192–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L192-L217) `get_receipt_returns_as_on`

**Tests cited** `TestBilledItemsToBeReceived.test_stock_returned_by_debit_note_is_pending_again`

---

<a id="e-acc-rpt-other-063"></a>

### E-ACC-RPT-OTHER-063 · Quantity received from receipts made from the invoice

`calculation` · trigger `report:Billed Items To Be Received` · applies to Billed Items To Be Received report · confidence high

The quantity received against an invoice row is the sum of `received_qty` of submitted Purchase Receipt rows linked to it through `purchase_invoice_item`, for receipts posted on or before the as-on date.

**Porting notes**

- The receipt quantity is summed as stored, with no unit conversion in this query.

**Evidence** [billed_items_to_be_received.py L90–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L90-L102) `get_received_as_on`

**Tests cited** `TestBilledItemsToBeReceived.test_receipt_after_as_on_date_is_pending`

---

<a id="e-acc-rpt-other-064"></a>

### E-ACC-RPT-OTHER-064 · Debit note quantities per invoice row

`calculation` · trigger `report:Billed Items To Be Received` · applies to Billed Items To Be Received report · confidence high

Submitted debit notes (`is_return` 1) posted on or before the as-on date are summed per original invoice row. The cancelled quantity is the negated return quantity converted through the debit note unit factor into the unit of the original row. The stock quantity sent back is the negated `received_qty`, converted the same way, only for debit notes that update stock. The billing-only quantity is the cancelled quantity of debit notes that do not update stock.

**Formula**

quantity = sum(-debit note quantity * debit note unit factor) / original unit factor

**Evidence** [billed_items_to_be_received.py L105–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L105-L143) `get_returned_as_on`; [billed_items_to_be_received.py L115–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L115-L116) `get_returned_as_on.in_invoice_uom`

**Tests cited** `TestBilledItemsToBeReceived.test_debit_note_settles_pending_qty`, `TestBilledItemsToBeReceived.test_debit_note_in_another_uom_is_counted_in_invoice_uom`

---

<a id="e-acc-rpt-other-065"></a>

### E-ACC-RPT-OTHER-065 · Sharing one receipt row among several invoices

`calculation` · trigger `report:Billed Items To Be Received` · applies to Billed Items To Be Received report · confidence high

For invoices made from a receipt (`pr_detail`), the net received quantity of the receipt row (received minus returns) is handed to the invoice rows billing it in order of posting date, invoice name and row number. Each row claims its quantity minus the billing-only debit note quantity. A row gets its whole claim if enough remains, the remainder if only part remains, and 0 otherwise. Only submitted, non-return invoices and submitted receipts dated on or before the as-on date take part.

**Edge cases**

- The queue of claiming invoice rows has no condition on `update_stock` or on opening entries, so invoices that the report itself does not list still claim received quantity.

**Porting notes**

- Relies on a window running total ordered within each receipt row.

**Formula**

allocated = max(0, min(claim, received - returns - claims of earlier rows))

**Evidence** [billed_items_to_be_received.py L146–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L146-L179) `get_receipt_first_received_as_on`; [billed_items_to_be_received.py L182–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L182-L189) `get_billed_through`; [billed_items_to_be_received.py L192–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L192-L217) `get_receipt_returns_as_on`; [billed_items_to_be_received.py L70–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L70-L78) `get_data`

**Tests cited** `TestBilledItemsToBeReceived.test_receipt_return_counted_once_across_invoices_of_one_receipt_row`, `TestBilledItemsToBeReceived.test_rebilled_receipt_row_is_received_by_replacement_invoice`

---

<a id="e-acc-rpt-other-066"></a>

### E-ACC-RPT-OTHER-066 · Columns of the depreciation ledger

`data-model` · trigger `report:Asset Depreciation Ledger` · applies to Asset Depreciation Ledger report · confidence high

The Asset Depreciation Ledger shows these columns in order: asset, asset name, depreciation date, purchase amount (`net_purchase_amount`), opening accumulated depreciation, depreciation amount, accumulated depreciation amount, value after depreciation, depreciation entry, asset category, cost center, current status and purchase date. The amount columns are currency columns with no currency option set. The depreciation entry column is declared as a link to Journal Entry.

**Evidence** [asset_depreciation_ledger.py L226–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/asset_depreciation_ledger/asset_depreciation_ledger.py#L226-L300) `get_columns`

---

<a id="e-acc-rpt-other-067"></a>

### E-ACC-RPT-OTHER-067 · Receipt returns per invoice or receipt row

`calculation` · trigger `report:Billed Items To Be Received` · applies to Billed Items To Be Received report · confidence high

For the Billed Items To Be Received report, the system sums the quantity sent back by Purchase Receipt returns. Only submitted return receipts posted on or before the as-on date count, and each return row is joined to the original receipt row named in its `purchase_receipt_item`. The summed value is the negated `received_qty` of the return rows, used as stored with no unit-of-measure conversion. The sum is grouped by a chosen field of the original row: its invoice row (`purchase_invoice_item`) when netting receipts made from an invoice, or the original receipt row itself (`name`) when netting invoices made from a receipt. Original rows where that field is empty are left out.

**Conditions**

- The return receipt is submitted (`docstatus` 1), has `is_return` set and `posting_date` on or before `as_on_date`.
- The grouping field of the original row is not empty.

**Evidence** [billed_items_to_be_received.py L192–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L192-L217) `get_receipt_returns_as_on`; [billed_items_to_be_received.py L29–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L29-L32) `get_data`; [billed_items_to_be_received.py L158–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L158-L162) `get_receipt_first_received_as_on`

**Tests cited** `TestBilledItemsToBeReceived.test_receipt_return_reopens_invoice_made_from_receipt`, `TestBilledItemsToBeReceived.test_receipt_return_reopens_invoice_received_later`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-068"></a>

### E-ACC-RPT-OTHER-068 · Report entry point

`report` · trigger `report:Calculated Discount Mismatch` · applies to Calculated Discount Mismatch report · confidence high

The report takes no filters into account: whatever is passed, every run examines all affected document types, which are POS Invoice, Purchase Invoice, Sales Invoice, Purchase Order, Supplier Quotation, Quotation, Sales Order, Delivery Note and Purchase Receipt.

**Evidence** [calculated_discount_mismatch.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L29-L33) `execute`; [calculated_discount_mismatch.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L13-L25) `<module>`; [calculated_discount_mismatch.py L76–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L76-L82) `get_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-069"></a>

### E-ACC-RPT-OTHER-069 · Candidate transactions with a percentage discount

`permission` · trigger `report:Calculated Discount Mismatch` · applies to Calculated Discount Mismatch report · confidence high

For each affected document type on which the user has permission, the report lists, subject to the user's record permissions and with no row limit of its own, the documents that are draft or submitted (`docstatus` below 2), have `additional_discount_percentage` above 0, have a `discount_amount` other than 0, and were modified after the fixed threshold date 2025-05-30. A type on which the user has no permission contributes nothing and causes no error. When no type yields a document, the report is empty.

**Evidence** [calculated_discount_mismatch.py L161–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L161-L181) `get_transactions_with_discount_percentage`; [calculated_discount_mismatch.py L75–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L75-L85) `get_data`; [calculated_discount_mismatch.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L26-L26) `<module>`

**Tests cited** `TestCalculatedDiscountMismatch.test_unreadable_transactions_are_hidden`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-070"></a>

### E-ACC-RPT-OTHER-070 · Version history that is examined

`report` · trigger `report:Calculated Discount Mismatch` · applies to Calculated Discount Mismatch report · confidence high

The report reads the change history (Version) records of the candidate documents that were created after the threshold date 2025-05-30 and whose stored data contains the quoted name `discount_amount` or `additional_discount_percentage`. They are read newest first and grouped per document, so result rows follow the order of each document's newest matching version. When there is no such record, the report is empty; a candidate with no matching record is never listed.

**Evidence** [calculated_discount_mismatch.py L87–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L87-L111) `get_data`; [calculated_discount_mismatch.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L26-L26) `<module>`; [calculated_discount_mismatch.py L117–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L117-L118) `get_data`; [calculated_discount_mismatch.py L119–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L119-L128) `get_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-071"></a>

### E-ACC-RPT-OTHER-071 · Flagging a tampered discount amount

`report` · trigger `report:Calculated Discount Mismatch` · applies to Calculated Discount Mismatch report · confidence high

For each candidate document the matching versions are read newest first. The search ends without listing the document at the first version whose stored text mentions `additional_discount_percentage`. A version with no list of changed values, or with no change of `discount_amount`, is passed over. At the first change of `discount_amount`, the new value is compared as text with the current amount formatted the way that field is displayed in the document currency; if they are equal the document is listed once with its type, name, current percentage, current amount, currency and the previous amount as the suspected amount. If they differ the document is not listed. In both cases the search for that document ends.

**Evidence** [calculated_discount_mismatch.py L113–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L113-L158) `get_data`

**Tests cited** `TestCalculatedDiscountMismatch.test_tampered_discount_is_flagged`, `TestCalculatedDiscountMismatch.test_consistent_discount_is_not_flagged`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-072"></a>

### E-ACC-RPT-OTHER-072 · Reading a formatted amount from history

`calculation` · trigger `report:Calculated Discount Mismatch` · applies to Calculated Discount Mismatch report · confidence high

A value that is not text is used as a number. A text value has the currency symbol (the stored symbol, or else the currency code) and surrounding spaces removed, then the thousands separator of the site number format, and the decimal separator, when the format has one, replaced by a point, before conversion to a number.

**Porting notes**

- Change history stores amounts as formatted text, so parsing depends on the current number format of the site.

**Evidence** [calculated_discount_mismatch.py L184–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L184-L194) `parse_formatted_amount`

**Tests cited** `TestCalculatedDiscountMismatch.test_amounts_parse_in_formats_without_decimal_separator`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-073"></a>

### E-ACC-RPT-OTHER-073 · Report rows from incorrectly cleared vouchers

`report` · trigger `report:Cheques and Deposits Incorrectly cleared` · applies to Cheques and Deposits Incorrectly cleared report · confidence high

The Cheques and Deposits Incorrectly cleared report lists vouchers on the chosen bank `account` that were posted after the report date (`report_date`) but already carry a clearance date on or before it; a voucher with no clearance date is therefore never listed. The queries select by the account and do not filter on company. Each row shows voucher type, voucher, posting date, clearance date, debit and credit, with empty amounts turned into 0. Rows are not sorted: Journal Entry lines come first, then Payment Entries, then paid Purchase Invoices.

**Evidence** [cheques_and_deposits_incorrectly_cleared.py L16–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L16-L19) `execute`; [cheques_and_deposits_incorrectly_cleared.py L22–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L22-L24) `build_data`; [cheques_and_deposits_incorrectly_cleared.py L27–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L27-L37) `build_voucher_dict`; [cheques_and_deposits_incorrectly_cleared.py L57–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L57-L65) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`; [cheques_and_deposits_incorrectly_cleared.py L80–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L80-L89) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`

---

<a id="e-acc-rpt-other-074"></a>

### E-ACC-RPT-OTHER-074 · Incorrectly cleared journal lines

`report` · trigger `report:Cheques and Deposits Incorrectly cleared` · applies to Cheques and Deposits Incorrectly cleared report · confidence high

A journal line is listed when the Journal Entry is submitted, the line is on the chosen bank `account`, the posting date is after `report_date`, the clearance date is on or before it, the entry is not an opening entry, and its finance book is empty or the selected one. Debit and credit are in account currency, one row per line.

**Evidence** [cheques_and_deposits_incorrectly_cleared.py L41–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L41-L66) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`; [bank_reconciliation_statement.py L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L355-L360) `get_finance_book_condition`

---

<a id="e-acc-rpt-other-075"></a>

### E-ACC-RPT-OTHER-075 · Incorrectly cleared payment entries

`report` · trigger `report:Cheques and Deposits Incorrectly cleared` · applies to Cheques and Deposits Incorrectly cleared report · confidence high

A submitted Payment Entry is listed when it pays from or to the chosen account, was posted after `report_date` and was cleared on or before it. Money received into the account (`paid_to`) is a debit of `received_amount_after_tax`, and money paid out of it (`paid_from`) is a credit of `paid_amount_after_tax`. No finance book condition applies.

**Evidence** [cheques_and_deposits_incorrectly_cleared.py L68–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L68-L87) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`

**Tests cited** `TestChequesAndDepositsIncorrectlyCleared.test_payment_entry_direction_follows_bank_side`

---

<a id="e-acc-rpt-other-076"></a>

### E-ACC-RPT-OTHER-076 · Incorrectly cleared paid purchase invoices

`report` · trigger `report:Cheques and Deposits Incorrectly cleared` · applies to Cheques and Deposits Incorrectly cleared report · confidence high

A submitted Purchase Invoice marked paid (`is_paid`) from the chosen account (`cash_bank_account`), posted after `report_date` and with a clearance date on or before it, is listed. The amount is `base_paid_amount` when the `account_currency` of the chosen account equals the `default_currency` of the company in the filters, and `paid_amount` otherwise. A positive amount is shown as a credit; a negative amount (a return) is shown as a debit of its absolute value; the other side is 0.

**Evidence** [cheques_and_deposits_incorrectly_cleared.py L92–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L92-L113) `get_paid_purchase_invoices`; [bank_reconciliation_statement.py L363–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L363-L367) `get_amount_in_bank_currency`

**Tests cited** `TestChequesAndDepositsIncorrectlyCleared.test_paid_purchase_invoice_is_listed`, `TestChequesAndDepositsIncorrectlyCleared.test_paid_purchase_invoice_amount_in_bank_currency`, `TestChequesAndDepositsIncorrectlyCleared.test_paid_purchase_return_is_listed_as_debit`

---

<a id="e-acc-rpt-other-077"></a>

### E-ACC-RPT-OTHER-077 · Columns of the incorrectly cleared report

`report` · trigger `report:Cheques and Deposits Incorrectly cleared` · applies to Cheques and Deposits Incorrectly cleared report · confidence high

The columns are payment document type, payment document, debit, credit, posting date and clearance date. Debit and credit are declared to be formatted in `account_currency`, but the rows built for the report carry no such field.

**Porting notes**

- Because no row supplies the currency named by the columns, the framework falls back to its default formatting; a port should carry the bank account currency on each row.

**Evidence** [cheques_and_deposits_incorrectly_cleared.py L116–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L116-L148) `get_columns`; [cheques_and_deposits_incorrectly_cleared.py L27–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cheques_and_deposits_incorrectly_cleared/cheques_and_deposits_incorrectly_cleared.py#L27-L37) `build_voucher_dict`

---

<a id="e-acc-rpt-other-078"></a>

### E-ACC-RPT-OTHER-078 · Custom statement runs only with a template

`report` · trigger `report:Custom Financial Statement` · applies to Custom Financial Statement report · confidence high

The report produces output only when a `report_template` is given, by handing all filters to the financial report engine. Without a template it returns nothing.

**Evidence** [custom_financial_statement.py L10–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/custom_financial_statement/custom_financial_statement.py#L10-L12) `execute`

**Tests cited** `TestCustomFinancialStatement.test_no_template_returns_nothing`

---

<a id="e-acc-rpt-other-079"></a>

### E-ACC-RPT-OTHER-079 · Day Book filter checks

`validation` · trigger `report:Day Book` · applies to Day Book report · confidence high

The Day Book is refused when no company is given, or when the From Date is later than the To Date; equal dates are allowed. A missing date is not refused: the date parser turns an empty value into the current date, both in this check and in the ledger query.

**Refused when**

- No company is selected: the user is told that the company is mandatory.
- The From Date is later than the To Date: the user is told that the From Date must be before the To Date.

**Evidence** [day_book.py L14–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/day_book/day_book.py#L14-L17) `execute`; [day_book.py L20–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/day_book/day_book.py#L20-L24) `validate_filters`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-acc-rpt-other-080"></a>

### E-ACC-RPT-OTHER-080 · Ledger legs read by the Day Book

`report` · trigger `report:Day Book` · applies to Day Book report · confidence high

The Day Book reads general ledger entries of the company that are not cancelled, dated within the period inclusive, with a blank finance book or the company default book, optionally of one `voucher_type`, restricted by the user permission conditions on ledger entries. They are summed per voucher, account and party, keeping the earliest posting date and creation time and one remark (the greatest text), and ordered by date and then creation. With none the report is empty.

**Settings**

- Company `default_finance_book` decides which finance book entries are shown; there is no filter for another book.

**Evidence** [day_book.py L84–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/day_book/day_book.py#L84-L117) `get_legs`; [day_book.py L28–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/day_book/day_book.py#L28-L30) `get_data`

---

<a id="e-acc-rpt-other-081"></a>

### E-ACC-RPT-OTHER-081 · Leg balance and particulars

`calculation` · trigger `report:Day Book` · applies to Day Book report · confidence high

Each leg balance is its summed debit minus its summed credit, rounded to the precision of the `debit` field of GL Entry. The particulars of a leg are the party's name when the party type is Customer, Supplier or Employee and a name is found, otherwise the party identifier, otherwise the account. The name lookup is built from all Customer, Supplier and Employee records, without applying the user's record permissions.

**Formula**

balance = round(debit - credit, precision)

**Evidence** [day_book.py L32–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/day_book/day_book.py#L32-L43) `get_data`; [general_ledger.py L374–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L374-L385) `get_party_name_map`

---

<a id="e-acc-rpt-other-082"></a>

### E-ACC-RPT-OTHER-082 · Choosing the leg that describes a voucher

`report` · trigger `report:Day Book` · applies to Day Book report · confidence high

The leg that describes a voucher is the one with the largest absolute balance among the legs that have a party, even if that balance is zero or small. Only when no leg has a party is it chosen among the legs with a positive balance, and when there are none of those either, among all legs. On a tie the first leg in ledger query order is taken.

**Evidence** [day_book.py L78–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/day_book/day_book.py#L78-L81) `get_main_leg`

---

<a id="e-acc-rpt-other-083"></a>

### E-ACC-RPT-OTHER-083 · Voucher rows and detail lines

`report` · trigger `report:Day Book` · applies to Day Book report · confidence high

Legs are grouped by voucher type and voucher number, and vouchers keep the order in which their first leg was read. Each voucher gives one row with the posting date, particulars and remarks of its describing leg only, and that leg's balance (not a voucher total) as debit when positive or credit when negative; a zero balance leaves both empty. Only when `detailed` is ticked are all legs, including the describing one, listed beneath it one level indented with particulars, `account` and debit or credit; legs with a zero balance are skipped. Detail rows carry no date or remarks and point to the voucher row through `parent_voucher`.

**Evidence** [day_book.py L45–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/day_book/day_book.py#L45-L75) `get_data`

**Tests cited** `TestDayBook.test_one_row_per_voucher_with_ledger_lines`

---

<a id="e-acc-rpt-other-084"></a>

### E-ACC-RPT-OTHER-084 · Columns of the Day Book

`report` · trigger `report:Day Book` · applies to Day Book report · confidence high

Columns are date, particulars, voucher type, voucher number, debit and credit, followed by remarks only when `show_remarks` is ticked.

**Evidence** [day_book.py L120–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/day_book/day_book.py#L120-L143) `get_columns`

---

<a id="e-acc-rpt-other-085"></a>

### E-ACC-RPT-OTHER-085 · Delivered but unbilled items: arguments to the shared query

`report` · trigger `report:Delivered Items To Be Billed` · applies to Delivered Items To Be Billed report · confidence high

The Delivered Items To Be Billed report passes the shared unbilled-items routine these arguments: document type Delivery Note, party field `customer`, date field `posting_date`, ordering by `name` descending, and `delivery_note` as the filter that narrows the result to one document. The rows are whatever that routine returns for the report filters; its company permission check, qualification conditions and amount calculations apply to this report.

**Evidence** [delivered_items_to_be_billed.py L11–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/delivered_items_to_be_billed/delivered_items_to_be_billed.py#L11-L15) `execute`; [delivered_items_to_be_billed.py L83–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/delivered_items_to_be_billed/delivered_items_to_be_billed.py#L83-L91) `get_args`; [non_billed_report.py L40–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L40-L42) `get_ordered_to_be_billed_data`

---

<a id="e-acc-rpt-other-086"></a>

### E-ACC-RPT-OTHER-086 · Columns of Delivered Items To Be Billed

`report` · trigger `report:Delivered Items To Be Billed` · applies to Delivered Items To Be Billed report · confidence high

The columns are delivery note, date, customer and customer name, item code, amount, billed amount, returned amount, pending amount, item name, description and project. The four money columns are in the company default currency. The project is taken from the Delivery Note header, not from the item row. The report is configured to add a total row.

**Evidence** [delivered_items_to_be_billed.py L18–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/delivered_items_to_be_billed/delivered_items_to_be_billed.py#L18-L80) `get_column`; [non_billed_report.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/non_billed_report.py#L188-L191) `get_project_field`; [delivered_items_to_be_billed.json L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/delivered_items_to_be_billed/delivered_items_to_be_billed.json#L2-L2) `<module>`

**Tests cited** `TestDeliveredItemsToBeBilled.test_unbilled_delivery_note_appears`

---

<a id="e-acc-rpt-other-087"></a>

### E-ACC-RPT-OTHER-087 · Income and expense inputs

`report` · trigger `report:Gross and Net Profit Report` · applies to Gross and Net Profit Report report · confidence high

The report builds its periods from the fiscal year or date range filters and the periodicity, splitting on fiscal years when `accumulated_values` is on. It reads Income balances with a credit sign and Expense balances with a debit sign per period from the financial statements routine, ignoring period closing entries and, when accumulating, not carrying accumulated values across fiscal years. No section total rows are requested. Accounts with no value in any period are left out unless `show_zero_values` is set.

**Settings**

- The report filter `show_zero_values` keeps accounts with no value.

**Edge cases**

- When the company has no account at all of the Income or Expense type, the financial statements routine returns no list; the report then iterates over that empty value and fails.

**Evidence** [gross_and_net_profit_report.py L14–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L14-L53) `execute`; [financial_statements.py L365–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L365-L367) `get_data`; [financial_statements.py L407–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L407-L412) `get_data`

**Tests cited** `TestGrossAndNetProfitReport.test_date_range_across_fiscal_years_counts_both_years`

---

<a id="e-acc-rpt-other-088"></a>

### E-ACC-RPT-OTHER-088 · Layout of gross, non-gross and net profit

`report` · trigger `report:Gross and Net Profit Report` · applies to Gross and Net Profit Report report · confidence high

When any account is included in gross profit, the gross section comes first; otherwise a single line says nothing is included in gross. Then follow a blank line, the income accounts not included in gross, a blank line, the expense accounts not included in gross, and, when there is one, the net profit line.

**Evidence** [gross_and_net_profit_report.py L55–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L55-L90) `execute`

**Tests cited** `TestGrossAndNetProfitReport.test_gross_profit_excludes_non_gross_accounts`, `TestGrossAndNetProfitReport.test_nothing_included_in_gross_when_no_entries`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-089"></a>

### E-ACC-RPT-OTHER-089 · Gross section rows

`report` · trigger `report:Gross and Net Profit Report` · applies to Gross and Net Profit Report report · confidence high

The gross section consists of a heading, a blank line, the gross income account rows, a blank line, the gross expense account rows, a blank line and the Gross Profit line. A side that has no accounts is replaced by one empty row. The result of the profit routine is appended as it is, so when profit is zero in every period an empty value, not a zero line, takes the place of the Gross Profit line.

**Edge cases**

- When gross income minus gross expense is zero in every period, the profit routine returns nothing and that empty value is still appended to the rows.

**Evidence** [gross_and_net_profit_report.py L93–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L93-L122) `get_gross_rows`; [gross_and_net_profit_report.py L205–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L205-L206) `get_profit`

---

<a id="e-acc-rpt-other-090"></a>

### E-ACC-RPT-OTHER-090 · Selecting accounts by the include-in-gross flag

`report` · trigger `report:Gross and Net Profit Report` · applies to Gross and Net Profit Report report · confidence high

An account row is kept when its `include_in_gross` equals the wanted flag (1 for the gross section, 0 for the rest) or when it is a group. Groups that then have no child in the list are removed repeatedly until none remains, group totals are recomputed, and a deep copy is returned.

**Evidence** [gross_and_net_profit_report.py L125–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L125-L134) `get_revenue`; [gross_and_net_profit_report.py L137–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L137-L151) `remove_parent_with_no_child`

---

<a id="e-acc-rpt-other-091"></a>

### E-ACC-RPT-OTHER-091 · Recomputing group totals after filtering

`calculation` · trigger `report:Gross and Net Profit Report` · applies to Gross and Net Profit Report report · confidence high

Rows are processed from last to first. A group period value becomes the sum of its direct children for that period. The total of each non-group account is added to itself and every ancestor, and each row total is replaced by the accumulated figure.

**Evidence** [gross_and_net_profit_report.py L154–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L154-L166) `adjust_account_totals`; [gross_and_net_profit_report.py L169–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L169-L178) `set_total`

---

<a id="e-acc-rpt-other-092"></a>

### E-ACC-RPT-OTHER-092 · Gross profit line

`calculation` · trigger `report:Gross and Net Profit Report` · applies to Gross and Net Profit Report report · confidence high

For each period gross profit is the value of the first gross income row minus the value of the first gross expense row, with missing rows or values counting as 0 and no rounding applied. The `total` of the line adds the periods whose profit is not zero. The line carries the presentation currency or, without one, the company default currency, is marked to warn when negative, and is returned only when at least one period is not zero.

**Edge cases**

- Only the first row of each list is read, so further root accounts in a list are not added.
- The `total` adds every period value even when the periods hold accumulated balances.

**Porting notes**

- The routine accepts a `consolidated` flag that makes the period itself the value key; the Gross and Net Profit Report does not pass it, and no other caller was found in the application.

**Formula**

profit per period = first income row - first expense row

**Evidence** [gross_and_net_profit_report.py L181–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L181-L206) `get_profit`

---

<a id="e-acc-rpt-other-093"></a>

### E-ACC-RPT-OTHER-093 · Net profit line

`calculation` · trigger `report:Gross and Net Profit Report` · applies to Gross and Net Profit Report report · confidence high

Net profit for each period is total income minus total expense, where each total sums the root rows (indent 0) of the gross and non-gross lists; missing values count as 0 and no rounding is applied. The `total` adds the periods that are not zero, and the line is returned only when at least one period is not zero. It is marked to warn when negative and carries the presentation currency or the company default currency.

**Edge cases**

- The `total` adds every period value even when the periods hold accumulated balances.

**Formula**

net = (gross income + other income) - (gross expense + other expense)

**Evidence** [gross_and_net_profit_report.py L209–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L209-L252) `get_net_profit`

**Tests cited** `TestGrossAndNetProfitReport.test_net_profit_equals_gross_when_all_included`, `TestGrossAndNetProfitReport.test_net_profit_shown_when_nothing_is_included_in_gross`

---

<a id="e-acc-rpt-other-094"></a>

### E-ACC-RPT-OTHER-094 · Gross Profit entry and grouping column sets

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The Gross Profit report refuses a From Date later than the To Date, takes the company default currency as the report currency, computes the figures and then lays out the columns of the grouping chosen in `group_by`. Invoice: invoice or item, customer, customer group, customer name, posting date, item code, item name, item group, brand, description, warehouse, quantity, selling rate, buying rate, selling amount, buying amount, gross profit, percentage, project. Item code: item code, item name, brand, description, then the seven figure columns (quantity, two rates, two amounts, profit, percentage). Warehouse, brand, item group, customer group and monthly: that one field and the seven figures. Customer: customer, customer group, customer name and the seven figures. Sales person: sales person, `allocated_amount` and the seven figures. Project, cost center, territory and payment term: that field, selling amount, buying amount, profit and percentage only. Invoice grouping is assembled differently from all the other groupings.

**Refused when**

- The From Date is later than the To Date: the user is told that the From Date must be before the To Date.

**Evidence** [gross_profit.py L24–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L24-L34) `execute`; [gross_profit.py L35–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L35-L167) `execute`; [gross_profit.py L169–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L169-L177) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-other-095"></a>

### E-ACC-RPT-OTHER-095 · Columns of Gross Profit

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The columns follow the column set of the chosen grouping, in order. Selling rate is titled average selling rate (`avg._selling_rate`), buying rate valuation rate (`valuation_rate`) and selling amount `selling_amount`; the rates, amounts, `allocated_amount` and gross profit are currency columns in the row currency, quantity is a number and the percentage (`gross_profit_%`) a percent. The customer name column is left out when both Buying Settings `supp_master_name` is Supplier Name and Selling Settings `cust_master_name` is Customer Name. A hidden `currency` column is added at the end.

**Settings**

- Buying Settings `supp_master_name` and Selling Settings `cust_master_name` control the customer name column.

**Evidence** [gross_profit.py L292–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L292-L297) `get_columns`; [gross_profit.py L359–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L359-L400) `get_columns`; [gross_profit.py L422–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L422-L428) `get_columns`; [gross_profit.py L472–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L472-L489) `get_columns`

---

<a id="e-acc-rpt-other-096"></a>

### E-ACC-RPT-OTHER-096 · Invoice grouping layout

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

When grouped by Invoice, the first column is renamed `sales_invoice`, declared as a link to Item and widened to 300. The item code column is removed and the item name column is moved to second place, with the position adjusted for whether the customer name column is present. Every row of the invoice tree is output with its tree level (`indent`), its `parent_invoice`, the report currency and its values stored under the displayed field names (for example the selling rate under `avg._selling_rate` and the selling amount under `selling_amount`).

**Settings**

- Buying Settings `supp_master_name` and Selling Settings `cust_master_name` decide which column positions are moved.

**Evidence** [gross_profit.py L180–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L180-L213) `get_data_when_grouped_by_invoice`; [gross_profit.py L492–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L492-L515) `get_column_names`

**Tests cited** `TestGrossProfit.test_gross_profit_groupby_invoices`

---

<a id="e-acc-rpt-other-097"></a>

### E-ACC-RPT-OTHER-097 · Invoice grouping total row

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

In Invoice grouping a Total row is appended that sums the selling amount (`base_amount`) and buying amount of the item rows only (indent 1), counting missing values as 0, so invoice header rows and deeper component rows are not counted. Gross profit is selling minus buying, or selling plus the absolute buying amount when the buying total is negative, and is not rounded. The percentage is profit divided by the absolute selling total times 100, rounded to the default `currency_precision` (3 when that is not set or 0), and is 0 when the selling total is zero. The quantity and both rates of the Total row are left empty.

**Formula**

gp = selling - buying (selling + |buying| when buying &lt; 0); gp% = round(gp / |selling| * 100, precision)

**Evidence** [gross_profit.py L197–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L197-L239) `get_data_when_grouped_by_invoice`

---

<a id="e-acc-rpt-other-098"></a>

### E-ACC-RPT-OTHER-098 · Grouped rows and their total

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For every grouping other than Invoice, each grouped result becomes one row holding the values of the grouping's columns followed by the report currency; the customer name is left out under the same two master naming settings as the columns. A Total row sums the grouped selling and buying amounts, counting missing values as 0. Its profit is selling minus buying, or selling plus the absolute buying amount when buying is negative, not rounded. Its percentage is profit over the absolute selling total times 100 (0 when selling is zero), rounded to the default `currency_precision`, or 3. The word Total sits in the first column, and quantity, rate and other columns of that row are empty.

**Settings**

- Selling Settings `cust_master_name` and Buying Settings `supp_master_name` hide the customer name.

**Formula**

gp = selling - buying (selling + |buying| when buying &lt; 0); gp% = round(gp / |selling| * 100, precision)

**Evidence** [gross_profit.py L242–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L242-L263) `get_data_when_not_grouped_by_invoice`; [gross_profit.py L271–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L271-L289) `get_data_when_not_grouped_by_invoice`

**Tests cited** `TestGrossProfit.test_sales_person_wise_gross_profit`

---

<a id="e-acc-rpt-other-099"></a>

### E-ACC-RPT-OTHER-099 · Sales person total counts each invoice line once

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

When grouped by Sales Person, an invoice line shared among several people appears under each of them, so the Total row does not sum the grouped rows. It sums the selling and buying amounts held per invoice item row, where each processed line stores its amounts under its invoice item and a repeated line overwrites the earlier entry instead of adding to it.

**Evidence** [gross_profit.py L265–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L265-L269) `get_data_when_not_grouped_by_invoice`; [gross_profit.py L647–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L647-L651) `GrossProfitGenerator.process`

**Tests cited** `TestGrossProfit.test_sales_person_total_counts_shared_invoice_once`

---

<a id="e-acc-rpt-other-100"></a>

### E-ACC-RPT-OTHER-100 · Order of preparation before profit is computed

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

On construction the generator starts with empty caches, then loads the invoice lines, the drop-ship buying rates, the delivery note figures, the product bundles and the bundle deliveries; it builds the invoice tree only when grouping by Invoice; it then loads non-stock items and returned invoices, allocates returns that lack a line link, and computes the figures. The grouping test reads `group_by` as an attribute of the object passed in, not of the generator's wrapped copy. The helper `get_invoiced_item_gross_margin` passes a plain dictionary, which has no such attribute, so by the code that helper would fail; no caller of it was found.

**Evidence** [gross_profit.py L519–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L519-L538) `GrossProfitGenerator.__init__`; [utils.py L200–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L200-L215) `get_invoiced_item_gross_margin`

---

<a id="e-acc-rpt-other-101"></a>

### E-ACC-RPT-OTHER-101 · Columns of Billed Items To Be Received

`report` · trigger `report:Billed Items To Be Received` · applies to Billed Items To Be Received report · confidence medium

The report shows, in this order, the Purchase Invoice, supplier, posting date, item code, item name, unit of measure, invoiced quantity (`qty`), received quantity (`received_qty`), returned quantity (`returned_qty`), rate and amount. The `rate` and `amount` columns are declared as currency columns without naming a currency source, although the values are the invoice row values of invoices that carry their own `currency`.

**Porting notes**

- A currency column with no currency source is formatted by the framework default, so a foreign-currency invoice amount may be labelled with the wrong currency.

**Evidence** [billed_items_to_be_received.py L220–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L220-L251) `get_columns`; [billed_items_to_be_received.py L55–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/billed_items_to_be_received/billed_items_to_be_received.py#L55-L68) `get_data`

---

<a id="e-acc-rpt-other-102"></a>

### E-ACC-RPT-OTHER-102 · Columns of Calculated Discount Mismatch

`report` · trigger `report:Calculated Discount Mismatch` · applies to Calculated Discount Mismatch report · confidence high

The columns are transaction type (`doctype`), transaction name linking to that type (`docname`), the discount percentage in the transaction (`actual_discount_percentage`), the discount amount in the transaction (`actual_discount_amount`) and the suspected discount amount (`suspected_discount_amount`). Both amount columns are formatted in the row's `currency`.

**Evidence** [calculated_discount_mismatch.py L36–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/calculated_discount_mismatch/calculated_discount_mismatch.py#L36-L72) `get_columns`

---

<a id="e-acc-rpt-other-103"></a>

### E-ACC-RPT-OTHER-103 · Columns of Gross and Net Profit Report

`report` · trigger `report:Gross and Net Profit Report` · applies to Gross and Net Profit Report · confidence high

The columns come from the financial statements column builder: the account, a hidden account name and account number, a hidden currency when a company is given, and one currency column per period. A Total column is added only when the periodicity is not Yearly and values are not accumulated (or the periods are grouped by a dimension).

**Evidence** [gross_and_net_profit_report.py L53–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_and_net_profit_report/gross_and_net_profit_report.py#L53-L53) `execute`; [financial_statements.py L865–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L865-L904) `get_columns`; [financial_statements.py L906–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L906-L940) `get_columns`

---

<a id="e-acc-rpt-other-104"></a>

### E-ACC-RPT-OTHER-104 · Rows processed and selling amount

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Figures are computed line by line with a currency precision taken from the default `currency_precision` (3 when unset or 0) and a float precision from `float_precision` (2 when unset or 0). The loaded lines are processed in reverse of their list order, so earlier invoices of a query pass come first and, in the invoice tree, lines come before their header. Each line's item row identity is remembered before anything changes it, and is used to match returns. When grouping by Monthly, each line is labelled with the month and year of its posting date. A line with no value for the grouping field is skipped entirely. The selling amount is `base_net_amount` rounded to currency precision.

**Formula**

selling = round(base_net_amount, currency_precision)

**Evidence** [gross_profit.py L540–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L540-L563) `GrossProfitGenerator.process`

---

<a id="e-acc-rpt-other-105"></a>

### E-ACC-RPT-OTHER-105 · Which product bundle applies to a line

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For a line whose invoice updates stock, the candidate packed items are those of the line's own parent document. Otherwise, for a line made from a delivery note row (`dn_detail`), they are the packed items of that Delivery Note, and the line takes the delivery row as its item row from then on, whether or not the note has packed items. Otherwise there are none. For a row in the invoice tree that has no parent of its own, a packed item matching both its item code and item row overrides its warehouse and selling amount with the packed item warehouse and amount.

**Evidence** [gross_profit.py L565–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L565-L584) `GrossProfitGenerator.process`

---

<a id="e-acc-rpt-other-106"></a>

### E-ACC-RPT-OTHER-106 · Choosing how the buying amount is found

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The buying amount is chosen per line. In invoice grouping, the invoice header row takes the accumulated buying amount and also the accumulated selling amount of its level 1 lines (replacing its own invoice total), and the accumulators are reset. Otherwise a debit note line has buying amount 0 and, outside invoice grouping, quantity 0. Otherwise the cost comes, in this order, from the product bundle of the item, from delivery notes made from the invoice line, from delivery notes linked through the sales order line, or from the ordinary single-item costing; these four results are rounded to currency precision.

**Evidence** [gross_profit.py L586–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L586-L611) `GrossProfitGenerator.process`; [gross_profit.py L628–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L628-L630) `GrossProfitGenerator.process`

**Tests cited** `TestGrossProfit.test_original_invoice_unaffected_by_rate_adjustment_debit_note`, `TestGrossProfit.test_debit_note_qty_not_inflated_in_grouped_report`

---

<a id="e-acc-rpt-other-107"></a>

### E-ACC-RPT-OTHER-107 · Unit rates and return netting per line

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

With a non-zero quantity, the valuation rate is buying over quantity and the selling rate is selling over quantity, both at float precision; a supplier-delivered line has no valuation rate. With zero quantity both rates are 0 on item rows. Returns are then netted into item rows, and in invoice grouping the netted amounts of level 1 lines are accumulated for the header.

**Evidence** [gross_profit.py L614–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L614-L630) `GrossProfitGenerator.process`; [gross_profit.py L732–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L732-L735) `GrossProfitGenerator.is_not_invoice_row`

---

<a id="e-acc-rpt-other-108"></a>

### E-ACC-RPT-OTHER-108 · Gross profit and percentage per line

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Gross profit of a line is selling minus buying, or selling plus the absolute buying amount when the buying amount is negative, rounded to currency precision. The percentage is profit over the absolute selling amount times 100, also rounded to currency precision, or 0 when there is no selling amount. The line is added to its group, and its selling and buying amounts are stored per invoice item row (a later line with the same row overwrites them). When at least one group exists, the groups are then merged.

**Formula**

gp = selling - buying (selling + |buying| if buying &lt; 0); gp% = gp / |selling| * 100

**Evidence** [gross_profit.py L633–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L633-L654) `GrossProfitGenerator.process`

---

<a id="e-acc-rpt-other-109"></a>

### E-ACC-RPT-OTHER-109 · Netting a return into its original line

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence medium

Returns are netted only into item rows. The returns recorded for the line's invoice (`parent`) and original item row are applied in order while they still have quantity. If the line quantity is at least the returned quantity, the negative return quantity and its amount (rounded to currency precision) are added to the line and the return is emptied. Otherwise the line quantity and amount are moved into the return, the line becomes zero and the rest of the return stays for a later line. When any return was recorded for the row, the buying amount is then recomputed: for a supplier-delivered line from the drop-ship rate if one exists (else left unchanged), otherwise as quantity times valuation rate, rounded to currency precision. The unit rates are not recalculated here, and a line without returns is not touched.

**Edge cases**

- Grouping by Sales Person or Payment Term joins one invoice line to several sales team or payment schedule rows. The returned quantity is consumed as it is applied, so it nets against whichever copy is processed first and is not netted again from the other copies.

**Porting notes**

- The return records are mutated while lines are processed, so the result depends on line order.

**Open questions**

- Whether returns are meant to net only once across sales person or payment term copies of a line is not stated in the code.

**Evidence** [gross_profit.py L656–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L656-L681) `GrossProfitGenerator.update_return_invoices`; [gross_profit.py L625–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L625-L626) `GrossProfitGenerator.process`; [gross_profit.py L1234–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1234-L1248) `GrossProfitGenerator.prepare_invoice_query`

**Tests cited** `TestGrossProfit.test_return_keeps_buying_amount_of_unreturned_row`, `TestGrossProfit.test_return_remainder_stays_available_for_next_row`, `TestGrossProfit.test_profit_for_later_period_return`

---

<a id="e-acc-rpt-other-110"></a>

### E-ACC-RPT-OTHER-110 · Merging lines into one row per group

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For every grouping other than Invoice and Payment Term, the first line processed for a group becomes its row and keeps its descriptive values; each further line adds its quantity (rounded to float precision), buying amount and selling amount (rounded to currency precision) and, for Sales Person, allocated amount. Every group, including one with a single line, then has its profit and rates recalculated. Grouping by Invoice adds no grouped row.

**Edge cases**

- A helper elsewhere that asks for invoice grouping and reads the grouped rows would find none (see the open questions of this chunk).

**Evidence** [gross_profit.py L705–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L705-L722) `GrossProfitGenerator.get_average_rate_based_on_group_by`

---

<a id="e-acc-rpt-other-111"></a>

### E-ACC-RPT-OTHER-111 · Payment term grouping scales amounts by portion

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For each line in a payment term group the portion is 100 for a return or a line with neither `invoice_portion` nor `payment_amount`; else `invoice_portion` when non-zero; else `payment_amount` times 100 divided by the line's `base_net_amount` when the payment amount is non-zero; else 0. Selling amount, buying amount and gross profit are multiplied by the portion and divided by 100 and added up without rounding; quantity is added unscaled, rounded to float precision. Profit, percentage and rates are then recalculated from the scaled amounts.

**Edge cases**

- A line with a zero `base_net_amount` and only a payment amount would cause a division by zero.

**Porting notes**

- The fallback portion divides the whole invoice payment term amount by a single line amount, which gives a meaningful share only for single-line invoices.

**Formula**

amount = sum(line amount * portion / 100)

**Evidence** [gross_profit.py L683–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L683-L704) `GrossProfitGenerator.get_average_rate_based_on_group_by`; [gross_profit.py L724–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L724-L730) `GrossProfitGenerator.set_average_based_on_payment_term_portion`

**Tests cited** `TestGrossProfit.test_payment_term_group_keeps_invoice_without_schedule`

---

<a id="e-acc-rpt-other-112"></a>

### E-ACC-RPT-OTHER-112 · Average rates and margin of a group

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For a merged row, gross profit is selling minus buying (selling plus absolute buying when buying is negative) at currency precision, the percentage is over the absolute selling amount or 0, and the valuation and selling rates are amounts divided by quantity at float precision, or 0 when the quantity is zero.

**Evidence** [gross_profit.py L737–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L737-L743) `GrossProfitGenerator.set_average_rate`; [gross_profit.py L745–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L745-L756) `GrossProfitGenerator.set_average_gross_profit`

---

<a id="e-acc-rpt-other-113"></a>

### E-ACC-RPT-OTHER-113 · Return invoices collected for netting

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The lines of all submitted return invoices posted between the From Date and To Date, of the selected company when one is given, are read with their stock quantity and base net amount, without the other report filters or user permission conditions. Those that name the original line (`sales_invoice_item`) are keyed by original invoice (`return_against`) and that line; those without the link are keyed by original invoice and item code for later allocation.

**Edge cases**

- A return posted after the To Date is not netted.

**Evidence** [gross_profit.py L758–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L758-L793) `GrossProfitGenerator.get_returned_invoice_items`

**Tests cited** `TestGrossProfit.test_profit_for_later_period_return`

---

<a id="e-acc-rpt-other-114"></a>

### E-ACC-RPT-OTHER-114 · Allocating returns that have no line link

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Before returns without a line link are allocated, candidate lines are collected per invoice and item code from the lines that are not returns, have a parent invoice and are not skipped; each item row is counted once. A line can take its quantity minus what linked returns already take, not below 0; lines with nothing left are dropped. Lines with no linked return are used first. The unlinked returns of each invoice and item are then allocated one after another against the same candidates.

**Evidence** [gross_profit.py L795–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L795-L810) `GrossProfitGenerator.allocate_legacy_return_items`; [gross_profit.py L812–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L812-L822) `GrossProfitGenerator.get_legacy_return_targets`

**Tests cited** `TestGrossProfit.test_legacy_return_prefers_item_without_linked_return`, `TestGrossProfit.test_legacy_return_ignores_skipped_group_rows`, `TestGrossProfit.test_monthly_group_allocates_legacy_return`

---

<a id="e-acc-rpt-other-115"></a>

### E-ACC-RPT-OTHER-115 · Splitting one unlinked return across lines

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The return quantity is spread over the candidate lines in order, taking from each the smaller of what it can take and what remains, keeping the sign of the return. The return amount is shared in proportion to quantity. A return of zero quantity is ignored, and quantity that fits no line is left unallocated.

**Formula**

share of amount = remaining amount * allocated quantity / remaining quantity

**Evidence** [gross_profit.py L824–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L824-L845) `GrossProfitGenerator.allocate_legacy_return_item`

**Tests cited** `TestGrossProfit.test_legacy_return_remainder_spills_into_linked_item`

---

<a id="e-acc-rpt-other-116"></a>

### E-ACC-RPT-OTHER-116 · Lines skipped for lack of a group value

`report` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

Grouping by Invoice or Monthly keeps every line. Any other grouping skips a line whose grouping field is empty or zero, so such a line appears in no group and in no amount of that report.

**Evidence** [gross_profit.py L847–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L847-L852) `GrossProfitGenerator.skip_row`

---

<a id="e-acc-rpt-other-117"></a>

### E-ACC-RPT-OTHER-117 · Buying amount of a product bundle

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The buying amount of a bundle line is the sum of the single-item costs of those packed items whose `parent_detail_docname` is the line's item row. Each is costed for its packed quantity times the billed share, using the packed warehouse (not a delivered warehouse) and its serial and batch bundle, and otherwise the values of the invoice line. With no matching packed item the cost is 0. The sum is rounded to currency precision. Only packed item rows of submitted documents (`docstatus` 1) are available for this.

**Formula**

cost = sum over packed items of cost(item, packed quantity * share)

**Evidence** [gross_profit.py L854–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L854-L867) `GrossProfitGenerator.get_buying_amount_from_product_bundle`; [gross_profit.py L1480–1505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1480-L1505) `GrossProfitGenerator.load_product_bundle`

**Tests cited** `TestGrossProfit.test_bundled_delivery_note_with_different_warehouses`

---

<a id="e-acc-rpt-other-118"></a>

### E-ACC-RPT-OTHER-118 · Share of a delivered bundle that a line bills

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

A line not made from a delivery note bills the whole bundle (share 1). A line made from a delivery row bills its quantity over the delivered stock quantity of that row, or the whole when that quantity is zero.

**Evidence** [gross_profit.py L920–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L920-L926) `GrossProfitGenerator.get_billed_share_of_bundle`

**Tests cited** `TestGrossProfit.test_bundle_delivery_note_billed_in_parts`

---

<a id="e-acc-rpt-other-119"></a>

### E-ACC-RPT-OTHER-119 · Bundle cost when delivery followed the invoice

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

For a bundle line delivered by delivery notes made from the invoice, the cost is the sum, over each such delivery row, of the cost of all its packed quantities (billed share 1), independent of the invoice line quantity.

**Evidence** [gross_profit.py L869–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L869-L885) `GrossProfitGenerator.get_buying_amount_from_delivered_bundles`

**Tests cited** `TestGrossProfit.test_bundle_invoiced_before_delivery`

---

<a id="e-acc-rpt-other-120"></a>

### E-ACC-RPT-OTHER-120 · Bundle cost when delivery came through the sales order

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

When invoice and delivery are linked only through the sales order line, a unit cost is computed once per order line, using the first invoice line that needs it, and then reused. It is the total bundle cost of the deliveries divided by their total delivered stock quantity. If the net delivered quantity is zero, only deliveries with positive quantity are used; with nothing delivered the unit cost is 0. The line cost is its quantity times the unit cost, rounded to currency precision.

**Formula**

cost = round(quantity * total delivery cost / delivered quantity, precision)

**Evidence** [gross_profit.py L887–918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L887-L918) `GrossProfitGenerator.get_buying_amount_from_so_delivered_bundles`

**Tests cited** `TestGrossProfit.test_bundle_so_partial_billing`, `TestGrossProfit.test_sales_order_with_fully_returned_delivery_uses_valuation_rate`

---

<a id="e-acc-rpt-other-121"></a>

### E-ACC-RPT-OTHER-121 · Cost from the stock ledger of the delivering voucher

`calculation` · trigger `report:Gross Profit` · applies to Gross Profit report · confidence high

The stock ledger of the item and warehouse (not cancelled, newest first) is searched for the voucher row. The unit cost is the change of stock value against the preceding entry divided by the absolute quantity of the entry, multiplied by the line quantity. When there is no earlier stock value (or it is zero), the line quantity is multiplied by the incoming rate at the line date, zero valuation allowed. A voucher not in the ledger costs 0. Only stock ledger entries of the company given in the report filters are searched.

**Edge cases**

- A matched ledger entry with zero quantity would cause a division by zero when a previous stock value exists.

**Formula**

cost = |previous stock value - stock value| * quantity / |entry quantity|

**Evidence** [gross_profit.py L928–939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L928-L939) `GrossProfitGenerator.calculate_buying_amount_from_sle`; [gross_profit.py L1437–1465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1437-L1465) `GrossProfitGenerator.get_stock_ledger_entries`; [gross_profit.py L1081–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/gross_profit/gross_profit.py#L1081-L1101) `GrossProfitGenerator.get_average_buying_rate`

**Tests cited** `TestGrossProfit.test_valuation_rate_without_previous_sle`

---
