---
title: "E-MISC: rules 373 to 493"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 4 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 6 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-misc-373"></a>

### E-MISC-373 · Electronic Invoice Register report

`report` · trigger `report:Electronic Invoice Register` · applies to Electronic Invoice Register · confidence high

The Electronic Invoice Register refuses a from date later than the to date, then requires a company, and returns exactly what the sales register produces for the same filters. In the browser the from date defaults to one month before today, the to date to today and the company to the user default.

**Refused when**

- Refused when the from date is after the to date.
- Refused when no company is selected.

**Evidence** [electronic_invoice_register.py L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/electronic_invoice_register/electronic_invoice_register.py#L11-L17) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [electronic_invoice_register.js L4–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/electronic_invoice_register/electronic_invoice_register.js#L4-L35) `<module>`

**Tests cited** `TestElectronicInvoiceRegister.test_company_is_required`

---

<a id="e-misc-374"></a>

### E-MISC-374 · IRS 1099 defaults and access

`permission` · trigger `report:IRS 1099` · applies to IRS 1099 report · confidence high

When the IRS 1099 report gets no filters at all, the fiscal year containing today and the default company are used. The user needs permission on the company, which is checked before the country check. In the browser company and fiscal year are required and default to the user company and the current fiscal year.

**Refused when**

- Refused when the user may not access the company.

**Edge cases**

- The defaults apply only when the whole filter set is empty.

**Evidence** [irs_1099.py L15–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L15-L22) `execute`; [irs_1099.js L4–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.js#L4-L30) `<module>`

**Tests cited** `TestIRS1099.test_company_permission`

---

<a id="e-misc-375"></a>

### E-MISC-375 · IRS 1099 is for United States companies

`validation` · trigger `report:IRS 1099` · applies to IRS 1099 report · confidence high

The report is available only for a company whose `country` is United States.

**Refused when**

- Refused for a company outside the United States.

**Evidence** [irs_1099.py L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L51-L57) `validate_company_region`

**Tests cited** `TestIRS1099.test_company_outside_united_states`

---

<a id="e-misc-376"></a>

### E-MISC-376 · IRS 1099 supplier totals

`report` · trigger `report:IRS 1099` · applies to IRS 1099 report · confidence high

Payments are inner joined with Supplier and only suppliers with `irs_1099` set are shown, optionally limited to one `supplier_group`. Amounts are summed per supplier, shown with supplier group and `tax_id`, ordered by supplier in descending order. No minimum amount applies and no rounding is done. Columns are supplier group, supplier, tax id and total payments. The payments being summed are limited to the chosen company and fiscal year ([E-MISC-377](/kb/rules/e-misc-4/#e-misc-377)).

**Evidence** [irs_1099.py L24–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L24-L48) `execute`; [irs_1099.py L103–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L103-L121) `get_columns`

---

<a id="e-misc-377"></a>

### E-MISC-377 · Which payments count for IRS 1099

`calculation` · trigger `called-by:execute` · applies to IRS 1099 report · confidence high

Two sources are added together. Ledger rows of party type Supplier for the company and `fiscal_year` that are not cancelled and come from a payment voucher give debit minus credit. Submitted Purchase Invoices marked `is_paid` with a posting date inside the fiscal year give their `base_paid_amount`. Amounts are in company currency.

**Formula**

payments = sum(debit - credit of payment voucher rows) + sum(base_paid_amount of paid purchase invoices)

**Evidence** [irs_1099.py L60–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L60-L89) `get_payments`

**Tests cited** `TestIRS1099.test_total_payments_are_net_payments`, `TestIRS1099.test_payments_made_on_paid_invoices`, `TestIRS1099.test_total_payments_in_company_currency`

---

<a id="e-misc-378"></a>

### E-MISC-378 · Payment vouchers for IRS 1099

`calculation` · trigger `called-by:get_payments` · applies to IRS 1099 report · confidence high

A ledger row is a payment voucher when it comes from a Payment Entry, or from a Journal Entry that has at least one account line of type Bank or Cash. Invoices and debit notes are therefore left out.

**Evidence** [irs_1099.py L92–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L92-L100) `is_payment_voucher`

**Tests cited** `TestIRS1099.test_journal_entries_through_bank_or_cash_only`

---

<a id="e-misc-379"></a>

### E-MISC-379 · Payer address for the 1099 form

`report` · trigger `called-by:get_payer_address_html` · applies to IRS 1099 report · confidence medium

The payer address is one Address flagged as a company address, preferring type Postal, then Billing, displayed in the standard address format; without one the result is empty. The company passed in does not restrict the search. No caller was found in the application.

**Porting notes**

- With several companies the address of another company can be chosen.

**Evidence** [irs_1099.py L124–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L124-L146) `get_payer_address_html`

---

<a id="e-misc-380"></a>

### E-MISC-380 · Street and city lines of a party address

`report` · trigger `called-by:get_street_address_html` · applies to IRS 1099 report · confidence medium

The helper searches address links by party name only, preferring Postal then Billing, and returns two strings. The first holds `address_line1` and, when present, `address_line2`, each ended by a line break tag. The second holds city followed by a comma, state, and postal code, each omitted when empty, then a line break tag. Without a match both strings are empty. No caller was found in the application.

**Porting notes**

- The query does not join the address table to the link table and ignores the party type, so the ordering has no effect and the address is effectively arbitrary.

**Evidence** [irs_1099.py L149–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L149-L184) `get_street_address_html`

---

<a id="e-misc-381"></a>

### E-MISC-381 · UAE VAT 201 preconditions

`validation` · trigger `report:UAE VAT 201` · applies to UAE VAT 201 · confidence high

The from date may not be later than the to date. A company is required and the user needs permission on it, and it must be in the United Arab Emirates.

**Refused when**

- Refused when the dates are reversed.
- Refused when no company is given.
- Refused when the user may not access the company.
- Refused when the company is not in the United Arab Emirates.

**Evidence** [uae_vat_201.py L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L13-L17) `execute`; [uae_vat_201.py L26–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L26-L29) `validate_company`; [uae_vat_201.py L32–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L32-L38) `validate_company_region`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestUaeVat201.test_validate_company_region`, `TestUaeVat201.test_company_permission`

---

<a id="e-misc-382"></a>

### E-MISC-382 · UAE VAT 201 layout

`report` · trigger `report:UAE VAT 201` · applies to UAE VAT 201 · confidence high

The report has columns number, legend, amount and VAT amount. Both amount headers name AED, while every row carries the default currency of the chosen company as its `currency`. It lists an output section (boxes 1 to 5) and then an input section (boxes 9 and 10). In the browser company (limited to the United Arab Emirates), from date (default three months before today) and to date (default today) are required.

**Evidence** [uae_vat_201.py L18–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L18-L23) `execute`; [uae_vat_201.py L41–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L41-L60) `get_columns`; [uae_vat_201.py L63–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L63-L68) `get_data`; [uae_vat_201.py L169–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L169-L171) `append_data`; [uae_vat_201.py L150–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L150-L166) `append_vat_on_expenses`; [uae_vat_201.py L19–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L19-L23) `execute`; [uae_vat_201.js L4–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.js#L4-L37) `<module>`

**Tests cited** `TestUaeVat201.test_uae_vat_201_report`

---

<a id="e-misc-383"></a>

### E-MISC-383 · UAE VAT 201 output boxes

`report` · trigger `called-by:get_data` · applies to UAE VAT 201 · confidence high

After the box 1 lines the report adds box 2, tourist tax refunds with amount and VAT shown as negatives; box 3, reverse charge supplies with their VAT; box 4, zero rated supplies, and box 5, exempt supplies, both without a VAT figure; then a blank line.

**Evidence** [uae_vat_201.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L71-L99) `append_vat_on_sales`

---

<a id="e-misc-384"></a>

### E-MISC-384 · UAE VAT 201 standard rated supplies by emirate

`report` · trigger `called-by:append_vat_on_sales` · applies to UAE VAT 201 · confidence high

Box 1 has one line per emirate in the order Abu Dhabi, Dubai, Sharjah, Ajman, Umm Al Quwain, Ras Al Khaimah and Fujairah, numbered 1a to 1g. An emirate with data shows its amount and VAT; one without shows 0 for both.

**Evidence** [uae_vat_201.py L117–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L117-L133) `append_emiratewise_expenses`; [uae_vat_201.py L239–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L239-L241) `get_emirates`; [uae_vat_201.py L102–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L102-L114) `standard_rated_expenses_emiratewise`; [uae_vat_201.py L174–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L174-L181) `get_total_emiratewise`

---

<a id="e-misc-385"></a>

### E-MISC-385 · UAE VAT 201 supplies without an emirate

`report` · trigger `called-by:append_emiratewise_expenses` · applies to UAE VAT 201 · confidence high

Standard rated amounts and VAT whose `vat_emirate` is not one of the seven emirates, including blank, are each summed into an extra line numbered 1 so that they are not left out of box 1. An emirate key found only among the VAT figures is included with amount 0. No line is added when there are none.

**Evidence** [uae_vat_201.py L136–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L136-L147) `append_supplies_without_emirate`; [uae_vat_201.py L184–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L184-L198) `get_emiratewise_standard_rated_amount`; [uae_vat_201.py L174–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L174-L181) `get_total_emiratewise`

**Tests cited** `TestUaeVat201.test_uae_vat_201_supplies_without_emirate`

---

<a id="e-misc-386"></a>

### E-MISC-386 · Standard rated amount per emirate

`calculation` · trigger `called-by:get_total_emiratewise` · applies to UAE VAT 201 · confidence high

For each `vat_emirate` the net amount is the sum of `base_net_amount` of the item lines of submitted Sales Invoices that are neither exempt (`is_exempt`) nor zero rated (`is_zero_rated`), within the company and date filters.

**Evidence** [uae_vat_201.py L184–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L184-L198) `get_emiratewise_standard_rated_amount`; [uae_vat_201.py L512–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L512-L521) `get_sales_conditions`

---

<a id="e-misc-387"></a>

### E-MISC-387 · Output VAT per emirate

`calculation` · trigger `called-by:get_total_emiratewise` · applies to UAE VAT 201 · confidence high

VAT per emirate is the sum of item-wise tax amounts, already in company currency, on submitted Sales Invoices, for items not exempt and not zero rated, and only for tax rows whose account is listed in the company UAE VAT Account settings. Only invoices within the report's company and posting date filters count ([E-MISC-388](/kb/rules/e-misc-4/#e-misc-388)).

**Evidence** [uae_vat_201.py L201–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L201-L236) `get_emiratewise_vat_amount`; [uae_vat_201.py L512–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L512-L521) `get_sales_conditions`

**Tests cited** `TestUaeVat201.test_uae_vat_201_mixed_invoice_excludes_exempt_and_zero_rated_vat`, `TestUaeVat201.test_uae_vat_201_sales_vat_in_foreign_currency`

---

<a id="e-misc-388"></a>

### E-MISC-388 · Date and company filters of the VAT report

`calculation` · trigger `called-by:report queries` · applies to UAE VAT 201 · confidence high

Each figure of the report applies the company, a posting date on or after the from date and on or before the to date, each only when given.

**Evidence** [uae_vat_201.py L244–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L244-L253) `get_filters`; [uae_vat_201.py L339–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L339-L348) `get_conditions_join`; [uae_vat_201.py L499–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L499-L509) `get_conditions`; [uae_vat_201.py L512–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L512-L521) `get_sales_conditions`

---

<a id="e-misc-389"></a>

### E-MISC-389 · Reverse charge supplies, box 3

`calculation` · trigger `called-by:append_vat_on_sales` · applies to UAE VAT 201 · confidence high

The amount is the sum of `base_total` of submitted Purchase Invoices with `reverse_charge` equal to Y, or 0. The VAT is the reverse charge VAT of those invoices, computed from their tax rows. Only invoices within the report's company and posting date filters count ([E-MISC-388](/kb/rules/e-misc-4/#e-misc-388)).

**Evidence** [uae_vat_201.py L256–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L256-L273) `get_reverse_charge_total`; [uae_vat_201.py L276–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L276-L278) `get_reverse_charge_tax`

---

<a id="e-misc-390"></a>

### E-MISC-390 · Recoverable reverse charge, box 10

`calculation` · trigger `called-by:append_vat_on_expenses` · applies to UAE VAT 201 · confidence high

The amount is the sum of `base_total` of submitted reverse charge Purchase Invoices with `recoverable_reverse_charge` above 0, or 0. The VAT is the recoverable share of their reverse charge VAT. Only invoices within the report's company and posting date filters count ([E-MISC-388](/kb/rules/e-misc-4/#e-misc-388)).

**Evidence** [uae_vat_201.py L281–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L281-L299) `get_reverse_charge_recoverable_total`; [uae_vat_201.py L302–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L302-L304) `get_reverse_charge_recoverable_tax`

---

<a id="e-misc-391"></a>

### E-MISC-391 · Reverse charge VAT from tax rows

`calculation` · trigger `called-by:boxes 3 and 10` · applies to UAE VAT 201 · confidence high

The VAT is the sum of `base_tax_amount_after_discount_amount` of tax rows of submitted Purchase Invoices with `reverse_charge` Y whose `category` is Total or Valuation and Total and whose account is a configured UAE VAT account of the company. For the recoverable figure each row is multiplied by `recoverable_reverse_charge` / 100 and only invoices with a percentage above 0 count. Debit notes carry negative amounts and so reduce the total. Whether a row adds or deducts is not looked at; the sum is 0 when nothing matches. Only invoices within the report's company and posting date filters count ([E-MISC-388](/kb/rules/e-misc-4/#e-misc-388)).

**Formula**

VAT = sum(base tax amount x recoverable percent / 100)

**Evidence** [uae_vat_201.py L307–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L307-L336) `get_reverse_charge_vat`

**Tests cited** `TestUaeVat201.test_uae_vat_201_reverse_charge_debit_note`

---

<a id="e-misc-392"></a>

### E-MISC-392 · Standard rated expenses, box 9 amount

`calculation` · trigger `called-by:append_vat_on_expenses` · applies to UAE VAT 201 · confidence high

The amount is the sum of `base_net_amount` of Purchase Invoice item lines that carry a non-zero UAE VAT amount, on submitted invoices whose `recoverable_standard_rated_expenses` is not 0. Only invoices within the report's company and posting date filters count ([E-MISC-388](/kb/rules/e-misc-4/#e-misc-388)).

**Evidence** [uae_vat_201.py L351–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L351-L368) `get_standard_rated_expenses_total`; [uae_vat_201.py L371–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L371-L390) `get_purchase_items_with_vat`

**Tests cited** `TestUaeVat201.test_uae_vat_201_standard_rated_expenses_exclude_lines_without_vat`

---

<a id="e-misc-393"></a>

### E-MISC-393 · Recoverable VAT on expenses, box 9 tax

`calculation` · trigger `called-by:append_vat_on_expenses` · applies to UAE VAT 201 · confidence high

The VAT is the sum of the header field `recoverable_standard_rated_expenses` over submitted Purchase Invoices where that field is not 0, or 0 when there is none. Only invoices within the report's company and posting date filters count ([E-MISC-388](/kb/rules/e-misc-4/#e-misc-388)).

**Evidence** [uae_vat_201.py L393–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L393-L410) `get_standard_rated_expenses_tax`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-misc-394"></a>

### E-MISC-394 · Tourist tax refunds, box 2

`calculation` · trigger `called-by:append_vat_on_sales` · applies to UAE VAT 201 · confidence high

Over submitted Sales Invoices with a non-zero `tourist_tax_return`, the amount is the sum of `base_total` and the VAT is the sum of `tourist_tax_return`; each is 0 when none. Only invoices within the report's company and posting date filters count ([E-MISC-388](/kb/rules/e-misc-4/#e-misc-388)).

**Evidence** [uae_vat_201.py L413–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L413-L426) `get_tourist_tax_return_total`; [uae_vat_201.py L429–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L429-L446) `get_tourist_tax_return_tax`

---

<a id="e-misc-395"></a>

### E-MISC-395 · Zero rated and exempt supplies

`calculation` · trigger `called-by:append_vat_on_sales` · applies to UAE VAT 201 · confidence high

Zero rated supplies are the sum of `base_net_amount` of items flagged `is_zero_rated` on submitted Sales Invoices, and exempt supplies the same for `is_exempt`, within the company and posting date filters ([E-MISC-388](/kb/rules/e-misc-4/#e-misc-388)); 0 when none. An item with both flags counts in both.

**Evidence** [uae_vat_201.py L449–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L449-L471) `get_zero_rated_total`; [uae_vat_201.py L474–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L474-L496) `get_exempt_total`; [uae_vat_201.py L499–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L499-L509) `get_conditions`

---

<a id="e-misc-396"></a>

### E-MISC-396 · VAT Audit Report entry and scope

`report` · trigger `report:VAT Audit Report` · applies to VAT Audit Report · confidence high

The from date may not be later than the to date. The report works through Purchase Invoices and then Sales Invoices; a type without matching invoices is skipped.

**Refused when**

- Refused when the dates are reversed.

**Evidence** [vat_audit_report.py L16–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L16-L19) `execute`; [vat_audit_report.py L23–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L23-L43) `VATAuditReport.__init__`; [vat_audit_report.py L29–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L29-L43) `VATAuditReport.run`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-misc-397"></a>

### E-MISC-397 · VAT Audit Report company checks

`validation` · trigger `report:VAT Audit Report` · applies to VAT Audit Report · confidence high

When a company is chosen it must be in South Africa and the user needs permission on it.

**Refused when**

- Refused when the company is not in South Africa.
- Refused when the user may not access the company.

**Evidence** [vat_audit_report.py L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L45-L51) `VATAuditReport.validate_company_region`; [vat_audit_report.py L29–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L29-L32) `VATAuditReport.run`

**Tests cited** `TestVATAuditReport.test_user_permissions`

---

<a id="e-misc-398"></a>

### E-MISC-398 · VAT accounts of the audit report

`validation` · trigger `report:VAT Audit Report` · applies to VAT Audit Report · confidence high

The accounts considered are the `account` values of South Africa VAT Account rows whose parent is the chosen company. When there are none, the report is refused with a link to South Africa VAT Settings, except while tests or a migration run. With no company chosen the lookup finds nothing and is refused the same way.

**Settings**

- South Africa VAT Settings accounts of the company.

**Refused when**

- Refused when no VAT account is configured.

**Evidence** [vat_audit_report.py L53–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L53-L61) `VATAuditReport.get_sa_vat_accounts`

---

<a id="e-misc-399"></a>

### E-MISC-399 · Invoices included in the VAT audit

`report` · trigger `called-by:run` · applies to VAT Audit Report · confidence high

Submitted invoices with `is_opening` No, within the company and posting date filters and the user restrictions, are read without a row limit, newest posting date first, with the party and the payable or receivable account.

**Evidence** [vat_audit_report.py L63–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L63-L83) `VATAuditReport.get_invoice_data`; [vat_audit_report.py L85–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L85-L93) `VATAuditReport.get_invoice_filters`; [vat_audit_report.py L95–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L95-L103) `VATAuditReport.get_invoice_items`

---

<a id="e-misc-400"></a>

### E-MISC-400 · Tax lines selected for the VAT audit

`calculation` · trigger `called-by:run` · applies to VAT Audit Report · confidence high

Item-wise tax details of the invoices of one type are taken only where the tax row account is one of the VAT accounts; purchases also read `add_deduct_tax`. For tax rows of charge type Actual the rate is replaced by the rate derived for the whole row (rule [E-MISC-401](/kb/rules/e-misc-4/#e-misc-401)). A detail whose rate is 0 is left out unless its item line is flagged `is_zero_rated`. Which invoices are read is decided by the company, date, opening and permission filters of [E-MISC-399](/kb/rules/e-misc-4/#e-misc-399).

**Evidence** [vat_audit_report.py L105–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L105-L135) `VATAuditReport.get_items_based_on_tax_rate`; [item_wise_sales_register.py L705–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L705-L726) `get_tax_details_query`

**Tests cited** `TestVATAuditReport.test_vat_charged_as_actual_amount`, `TestVATAuditReport.test_actual_vat_is_one_rate_per_invoice`

---

<a id="e-misc-401"></a>

### E-MISC-401 · Rate of an Actual tax row

`calculation` · trigger `called-by:get_items_based_on_tax_rate` · applies to VAT Audit Report · confidence high

For each Actual tax row the rate is its total tax amount divided by its total taxable amount times 100, rounded to 2 decimals, so that its items are not split into different rates by rounding. Rows with a taxable amount of 0 get no rate and count as 0.

**Formula**

rate = round(sum(amount) / sum(taxable amount) x 100, 2)

**Evidence** [vat_audit_report.py L260–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L260-L272) `get_actual_tax_rates`; [vat_audit_report.py L128–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L128-L131) `VATAuditReport.get_items_based_on_tax_rate`

---

<a id="e-misc-402"></a>

### E-MISC-402 · Totals per invoice, rate and direction

`calculation` · trigger `called-by:get_items_based_on_tax_rate` · applies to VAT Audit Report · confidence high

Amounts are accumulated per invoice by rate and by whether the tax is a deduction (`add_deduct_tax` Deduct), so input and output VAT stay apart. Every detail adds its tax amount; the taxable amount of an item line is counted only once per group. Gross is net plus tax.

**Formula**

gross = net + tax

**Evidence** [vat_audit_report.py L137–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L137-L151) `VATAuditReport.add_item_tax`

**Tests cited** `TestVATAuditReport.test_reverse_charge_shows_input_and_output_vat`

---

<a id="e-misc-403"></a>

### E-MISC-403 · Net amount of deducted tax lines

`calculation` · trigger `called-by:add_item_tax` · applies to VAT Audit Report · confidence high

For a deducted tax the net amount is the absolute taxable amount with the sign of the item line `base_net_amount`, because stored deductions may be negated or not.

**Evidence** [vat_audit_report.py L153–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L153-L157) `VATAuditReport.get_deducted_net_amount`

**Tests cited** `TestVATAuditReport.test_reverse_charge_return_stays_negative`, `TestVATAuditReport.test_reverse_charge_credit_line_reduces_supplies`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-404"></a>

### E-MISC-404 · VAT audit rows per invoice

`report` · trigger `called-by:get_data` · applies to VAT Audit Report · confidence high

Each invoice with qualifying tax gives one row per rate and direction with its account, date as day-month-year, document, party type (Customer for sales, Supplier for purchases), party, remarks, net, tax and gross amounts. Invoices without qualifying tax are omitted.

**Evidence** [vat_audit_report.py L185–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L185-L213) `VATAuditReport.get_consolidated_data`; [vat_audit_report.py L215–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L215-L257) `VATAuditReport.get_columns`

---

<a id="e-misc-405"></a>

### E-MISC-405 · VAT audit sections and subtotals

`report` · trigger `called-by:run` · applies to VAT Audit Report · confidence high

For each invoice type the rows are grouped by exact rate, in the order the rates are first met, under a heading Purchases or Sales with the rate truncated to a whole number. Added and deducted tax of the same rate share one section. Each section ends with a total of gross, tax and net amounts and a blank line. The browser requires company (limited to South Africa), from date (default two months before today) and to date (default today).

**Evidence** [vat_audit_report.py L159–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L159-L183) `VATAuditReport.get_data`; [vat_audit_report.js L4–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.js#L4-L37) `<module>`; [vat_audit_report.py L192–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L192-L211) `VATAuditReport.get_consolidated_data`

**Tests cited** `TestVATAuditReport.test_vat_audit_report`

---

<a id="e-misc-406"></a>

### E-MISC-406 · South African setup fields

`data-model` · trigger `country fixtures installation` · applies to Item, Sales Invoice Item, Purchase Invoice Item · confidence high

The South African country setup adds the check field `is_zero_rated` to Item, and to Sales Invoice Item and Purchase Invoice Item with a fetch from the item. The invoice row field has no fetch-only-if-empty flag, so the value of the item is what the row receives.

**Evidence** [setup.py L15–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/south_africa/setup.py#L15-L38) `make_custom_fields`; [setup.py L10–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/south_africa/setup.py#L10-L12) `setup`

---

<a id="e-misc-407"></a>

### E-MISC-407 · South African setup permissions

`permission` · trigger `country fixtures installation` · applies to South Africa VAT Settings, South Africa VAT Account, VAT Audit Report · confidence high

Accounts Manager, Accounts User and System Manager may read, write and create the South African VAT settings and accounts. When the VAT Audit Report has no custom role yet it is given to Accounts User, Accounts Manager and Auditor.

**Evidence** [setup.py L41–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/south_africa/setup.py#L41-L55) `add_permissions`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-408"></a>

### E-MISC-408 · Turkey setup does nothing

`automation` · trigger `country fixtures installation` · applies to Company · confidence high

The country setup for Turkey adds no fields, permissions or records.

**Evidence** [setup.py L1–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/turkey/setup.py#L1-L2) `setup`

---

<a id="e-misc-409"></a>

### E-MISC-409 · UAE country setup

`automation` · trigger `country fixtures installation` · applies to Company · confidence high

Company setup for the United Arab Emirates creates the custom fields, enables the tax invoice print formats, assigns roles to the VAT return report and sets VAT settings permissions.

**Evidence** [setup.py L10–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L10-L14) `setup`

---

<a id="e-misc-410"></a>

### E-MISC-410 · UAE item and party fields

`data-model` · trigger `called-by:setup` · applies to Item, Customer, Supplier, Address, transaction items · confidence high

The UAE setup adds to Item the fields `tax_code`, `is_zero_rated` and `is_exempt`, to Customer and Supplier an Arabic name, and to Address the selection `emirate` of the seven emirates. Item rows of Sales, POS and Purchase Invoices, Sales and Purchase Orders, Delivery Notes, Purchase Receipts, Quotations and Supplier Quotations get a read-only `tax_code` fetched from the item and hidden `tax_rate`, `tax_amount` and `total_amount`. Sales Invoice and POS Invoice rows also get `delivery_date`, `is_zero_rated` (fetched from the item only when empty) and `is_exempt` (fetched from the item). The fields are created with validation skipped.

**Evidence** [setup.py L17–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L17-L34) `make_custom_fields`; [setup.py L134–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L134-L183) `make_custom_fields`; [setup.py L185–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L185-L246) `make_custom_fields`; [setup.py L246–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L246-L246) `make_custom_fields`

---

<a id="e-misc-411"></a>

### E-MISC-411 · UAE purchase document fields

`data-model` · trigger `called-by:setup` · applies to Purchase Invoice, Purchase Order, Purchase Receipt · confidence high

Purchase Invoice, Purchase Order and Purchase Receipt get a collapsible VAT section with `permit_no`, the company tax registration number `company_trn` fetched from the company tax id, the Arabic supplier name, `recoverable_standard_rated_expenses` (currency, default 0), `reverse_charge` with the values Y or N (default N) and `recoverable_reverse_charge` (percent, default 100.000). The percentage is displayed only when `reverse_charge` is Y; the display condition does not clear its value.

**Evidence** [setup.py L36–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L36-L97) `make_custom_fields`; [setup.py L228–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L228-L230) `make_custom_fields`

---

<a id="e-misc-412"></a>

### E-MISC-412 · UAE sales document fields

`data-model` · trigger `called-by:setup` · applies to Sales Invoice, POS Invoice, Sales Order, Delivery Note · confidence high

Sales Invoice, POS Invoice, Sales Order and Delivery Note get the VAT section with `permit_no`, `company_trn` fetched from the company tax id, the Arabic customer name, the selection `vat_emirate` (blank or one of the seven emirates) fetched from the emirate of the company address, and `tourist_tax_return` (currency, default 0). Quotation gets none of these header fields.

**Evidence** [setup.py L99–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L99-L132) `make_custom_fields`; [setup.py L231–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L231-L234) `make_custom_fields`; [setup.py L36–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L36-L51) `make_custom_fields`

---

<a id="e-misc-413"></a>

### E-MISC-413 · UAE print formats and report roles

`permission` · trigger `called-by:setup` · applies to Print Format, UAE VAT 201 · confidence high

The Simplified, Detailed and standard Tax Invoice print formats are reloaded and enabled. When UAE VAT 201 has no custom role yet it is given to Accounts User, Accounts Manager and Auditor.

**Evidence** [setup.py L249–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L249-L257) `add_print_formats`; [setup.py L260–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L260-L267) `add_custom_roles_for_reports`

---

<a id="e-misc-414"></a>

### E-MISC-414 · UAE VAT settings permissions

`permission` · trigger `called-by:setup` · applies to UAE VAT Settings, UAE VAT Account · confidence high

Accounts Manager, Accounts User and System Manager may read, write and create UAE VAT Settings and UAE VAT Account.

**Evidence** [setup.py L270–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L270-L276) `add_permissions`

---

<a id="e-misc-415"></a>

### E-MISC-415 · UAE item tax data: when it applies

`calculation` · trigger `regional override of update_itemised_tax_data` · applies to transaction documents of UAE and Saudi companies · confidence high

For companies of the United Arab Emirates and Saudi Arabia, when the itemised tax breakup is built, item tax figures are written only if the document has items and the item row type has a `tax_rate` field.

**Evidence** [utils.py L9–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L9-L17) `update_itemised_tax_data`; [hooks.py L720–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L720-L726) `<module>`; [taxes_and_totals.py L1469–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1469-L1473) `get_itemised_tax_breakup_html`

---

<a id="e-misc-416"></a>

### E-MISC-416 · UAE item tax rate and amount

`calculation` · trigger `regional override of update_itemised_tax_data` · applies to transaction documents of UAE and Saudi companies · confidence high

For each item row of a UAE or Saudi Arabian document, the tax entries are looked up by `item_code`, or by item name when there is no code. Tax rows whose category is Valuation are left out of these entries, so they add neither rate nor amount. Each remaining rate is rounded to the `tax_rate` precision, its amount is `net_amount` times that rate divided by 100 rounded to the `tax_amount` precision, and rates and amounts are summed. `tax_rate`, `tax_amount` and `total_amount` (net amount plus tax amount) are then written at their field precision; a row with no entry gets 0.

**Conditions**

- The document has items and the item row type has a `tax_rate` field; otherwise nothing is written ([E-MISC-415](/kb/rules/e-misc-4/#e-misc-415)).

**Edge cases**

- Entries are grouped by item and tax description, so tax rows sharing a description count one rate, and rows of the same item share the same rates.

**Formula**

tax_amount = sum(round(net_amount x rate / 100)); total_amount = net_amount + tax_amount

**Evidence** [utils.py L42–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L42-L57) `update_itemised_tax_data`; [taxes_and_totals.py L1522–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1522-L1554) `get_itemised_tax`; [utils.py L9–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L9-L15) `update_itemised_tax_data`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-misc-417"></a>

### E-MISC-417 · Zero rating of export lines

`defaulting` · trigger `regional override of update_itemised_tax_data` · applies to transaction documents of UAE and Saudi companies · confidence high

A row with no tax rate, or already flagged zero rated, has `is_zero_rated` set to true for an export and otherwise to the `is_zero_rated` flag of the Item, so a manually set flag on a non export row is replaced by the item value.

**Evidence** [utils.py L52–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L52-L53) `update_itemised_tax_data`

---

<a id="e-misc-418"></a>

### E-MISC-418 · Deciding whether a sale is an export

`calculation` · trigger `called-by:update_itemised_tax_data` · applies to Sales Invoice · confidence high

Only a Sales Invoice can be an export. It is one when the country of the customer address differs from the company country. Without a customer address it is not an export, and when the document also has no tax total an alert asks for the address.

**Evidence** [utils.py L19–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L19-L38) `update_itemised_tax_data.determine_if_export`; [utils.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L40-L40) `update_itemised_tax_data`

---

<a id="e-misc-419"></a>

### E-MISC-419 · Currency of a tax account

`defaulting` · trigger `called-by:make_gl_entry` · applies to Account · confidence high

The account currency is the `account_currency` of the Account, or the default currency of its company when blank; without an account nothing is returned. The answer is cached for the request.

**Evidence** [utils.py L60–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L60-L74) `get_account_currency`; [utils.py L65–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L65-L72) `get_account_currency.generator`

---

<a id="e-misc-420"></a>

### E-MISC-420 · UAE VAT accounts of a company

`validation` · trigger `called-by:reverse charge processing` · applies to UAE VAT Settings · confidence high

The VAT accounts are those listed under the company in UAE VAT Account. Outside tests an empty list is refused and the user is asked to configure UAE VAT Settings.

**Refused when**

- Refused when the company has no VAT account configured.

**Evidence** [utils.py L77–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L77-L88) `get_tax_accounts`

---

<a id="e-misc-421"></a>

### E-MISC-421 · Reverse charge removes VAT from the supplier total

`calculation` · trigger `validate (document event)` · applies to Purchase Invoice · confidence high

During validation of a Purchase Invoice of a United Arab Emirates company that has a non-zero `total_taxes_and_charges` and `reverse_charge` Y, the tax rows of category Total or Valuation and Total that are on a configured VAT account and have a non-zero company currency amount are summed in both currencies. The sum is subtracted from taxes and charges added and from total taxes, in transaction and company currency, so the supplier is not owed the VAT. Whether a row adds or deducts is not looked at.

**Edge cases**

- Nothing changes outside the United Arab Emirates, when total taxes are 0 or when `reverse_charge` is not Y.
- A row marked Deduct is summed with the same sign as an Add row.

**Formula**

total_taxes = total_taxes - VAT on configured accounts

**Evidence** [utils.py L91–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L91-L120) `update_grand_total_for_rcm`; [hooks.py L482–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L482-L487) `<module>`

---

<a id="e-misc-422"></a>

### E-MISC-422 · Totals after removing reverse charge VAT

`calculation` · trigger `called-by:update_grand_total_for_rcm` · applies to Purchase Invoice · confidence high

The summed VAT is subtracted from `grand_total` and `base_grand_total`. When the document has a `rounded_total` field: with rounding disabled the outstanding amount becomes the grand total; otherwise the rounded total is recomputed from the grand total by the smallest currency fraction, the rounding adjustment is rounded total minus grand total, and the outstanding amount is the rounded total, or the grand total when that is 0. The amounts in words and the payment schedule are then rebuilt.

**Edge cases**

- The company currency rounded total and rounding adjustment are not recomputed here.
- The outstanding amount is set from the transaction currency total.

**Formula**

rounding_adjustment = rounded_total - grand_total

**Evidence** [utils.py L123–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L123-L143) `update_totals`

---

<a id="e-misc-423"></a>

### E-MISC-423 · Ledger rows for reverse charge VAT

`posting` · trigger `regional override of make_regional_gl_entries` · applies to Purchase Invoice · confidence high

For a UAE Purchase Invoice with `reverse_charge` Y, each tax row of category Total or Valuation and Total adds a further ledger row on its VAT account. Other companies keep the ledger rows unchanged.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | VAT account when the tax was deducted | VAT account when the tax was added | base tax amount after discount | with the invoice ledger rows |

**Evidence** [utils.py L146–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L146-L159) `make_regional_gl_entries`; [hooks.py L720–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L720-L723) `<module>`; [purchase_invoice.py L1122–1122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1122-L1122) `PurchaseInvoice.get_gl_entries`

---

<a id="e-misc-424"></a>

### E-MISC-424 · Direction and currency of a reverse charge row

`posting` · trigger `called-by:make_regional_gl_entries` · applies to Purchase Invoice · confidence high

A reverse charge tax row is posted only when its company currency amount after discount is not zero and its account is a configured VAT account. It is a credit when `add_deduct_tax` is Add and a debit otherwise, on that account, with the tax row cost center, the posting date and the supplier as the against party. The account currency amount is the company currency amount when the account is in company currency, else the transaction currency amount.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | UAE VAT account of the tax row when the row deducts | UAE VAT account of the tax row when the row adds | tax amount after discount, in company currency | not handled by this function |

**Evidence** [utils.py L162–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L162-L183) `make_gl_entry`

---

<a id="e-misc-425"></a>

### E-MISC-425 · No recoverable expenses under reverse charge

`validation` · trigger `validate (document event)` · applies to Purchase Invoice · confidence high

For a UAE company, a Purchase Invoice with `reverse_charge` Y may not also carry a non-zero `recoverable_standard_rated_expenses`.

**Refused when**

- Refused when both reverse charge and recoverable standard rated expenses are set.

**Evidence** [utils.py L186–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L186-L194) `validate_returns`; [hooks.py L482–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L482-L487) `<module>`

---

<a id="e-misc-426"></a>

### E-MISC-426 · United States setup runs once

`automation` · trigger `country fixtures installation` · applies to Company · confidence high

The company independent fixtures for the United States are installed only while at most one United States company exists, that is for the first one.

**Evidence** [setup.py L8–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_states/setup.py#L8-L16) `setup`; [setup.py L14–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_states/setup.py#L14-L16) `setup_company_independent_fixtures`

---

<a id="e-misc-427"></a>

### E-MISC-427 · United States fields and print format

`data-model` · trigger `called-by:setup_company_independent_fixtures` · applies to Supplier, Customer, Sales Order, Sales Invoice, Quotation · confidence high

Supplier gets the `irs_1099` flag; Customer, Quotation, Sales Order and Sales Invoice get `exempt_from_sales_tax`. The IRS 1099 Form print format is reloaded and enabled.

**Evidence** [setup.py L19–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_states/setup.py#L19-L62) `make_custom_fields`; [setup.py L65–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_states/setup.py#L65-L67) `add_print_formats`

**Tests cited** `TestUnitedStates.test_irs_1099_custom_field`

---

<a id="e-misc-428"></a>

### E-MISC-428 · Settings sent to a signed-in session

`defaulting` · trigger `boot_session hook` · applies to desk session · confidence high

At boot, for every user except Guest, system defaults sent to the client take `territory`, `customer_group` and `use_legacy_js_reactivity` from Selling Settings; `allow_stale`, `over_billing_allowance`, `disable_include_dimensions` and `default_ageing_range` from Accounts Settings; `bill_for_rejected_quantity_in_purchase_invoice` and `set_valuation_rate_for_rejected_materials` from Buying Settings; `disable_serial_no_and_batch_selector` and `pick_serial_and_batch_based_on` from Stock Settings; `enable_operations_and_job_cards` from Manufacturing Settings; `allow_sales_order_creation_for_expired_quotation` from Selling Settings; `demo_company` from Global Defaults; and the hook list `repost_allowed_doctypes`. The check settings are coerced to integers; the over billing allowance, territory, customer group, picking basis, demo company and ageing range are passed as stored.

**Evidence** [boot.py L29–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L29-L62) `boot_session`; [boot.py L69–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L69-L87) `boot_session`; [hooks.py L115–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L115-L115) `<module>`

---

<a id="e-misc-429"></a>

### E-MISC-429 · Default quotation validity at boot

`defaulting` · trigger `boot_session hook` · applies to Quotation · confidence high

The default validity of quotations is `default_valid_till` of CRM Settings as a whole number, never below 0.

**Settings**

- CRM Settings `default_valid_till`.

**Evidence** [boot.py L65–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L65-L67) `boot_session`

---

<a id="e-misc-430"></a>

### E-MISC-430 · Company, party type and fiscal year data at boot

`defaulting` · trigger `boot_session hook` · applies to desk session · confidence high

The session receives every Company, the account type of every Party Type (empty when none) and, when one exists for today and the default company, the current fiscal year. Missing fiscal years raise no error.

**Evidence** [boot.py L73–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L73-L81) `boot_session`

---

<a id="e-misc-431"></a>

### E-MISC-431 · Companies visible to the client

`permission` · trigger `called-by:boot_session` · applies to Company · confidence high

All companies are sent with name, currency, country, letter head and perpetual inventory flag, without permission filtering. Cost center, default terms, default bank account and exchange gain or loss account are added only for companies the user may read.

**Evidence** [boot.py L90–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L90-L99) `get_boot_companies`; [boot.py L102–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L102-L107) `get_readable_company_defaults`; [boot.py L12–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L12-L26) `<module>`

---

<a id="e-misc-432"></a>

### E-MISC-432 · Disabled price lists are not offered as defaults

`defaulting` · trigger `called-by:boot_session` · applies to Price List · confidence high

At boot, for the selling and then the buying price list default, the value is taken from the system defaults, or from the user defaults when the system default is empty. When it is text naming a price list that is not enabled, the key is removed from both the system and the user defaults. When the system default is enabled, a different user default is not checked.

**Evidence** [boot.py L110–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L110-L119) `remove_disabled_price_list_defaults`

**Tests cited** `TestBoot.test_boot_session_drops_disabled_price_list_default`

---

<a id="e-misc-433"></a>

### E-MISC-433 · Tree page shortcuts

`data-model` · trigger `boot_session hook` · applies to desk session · confidence high

The session gets page entries routing to the trees of accounts, cost centers, item groups, customer groups, territories and sales persons.

**Evidence** [boot.py L122–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L122-L132) `update_page_info`

---

<a id="e-misc-434"></a>

### E-MISC-434 · Employee of the signed-in user

`defaulting` · trigger `extend_bootinfo hook` · applies to Employee · confidence high

At boot the employee linked to the user through `user_id` is stored in the session data and sent to the client; without one it is an empty string.

**Evidence** [boot.py L135–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L135-L142) `bootinfo`; [hooks.py L786–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L786-L789) `<module>`

---

<a id="e-misc-435"></a>

### E-MISC-435 · Fiscal year list filter

`report` · trigger `filters_config hook` · applies to Date fields · confidence high

List filters offer a Fiscal Year option for date, datetime and date range fields, whose choices depend on the company.

**Evidence** [filters.py L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/filters.py#L1-L11) `get_filters_config`; [hooks.py L118–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L118-L118) `<module>`

---

<a id="e-misc-436"></a>

### E-MISC-436 · Open document counters

`report` · trigger `notification_config hook` · applies to desk notifications · confidence high

The desk counters are configured per document type. Status Open: Issue, Warranty Claim, Project, Lead, Contact, Opportunity, Job Applicant, Patient Appointment. Task: status Open or Overdue. `docstatus` 0: Quotation, Journal Entry, Payment Entry, Leave Application, Expense Claim, Stock Entry, Request for Quotation, Supplier Quotation, BOM, Lab Test, Sample Collection, Patient Encounter. Status not Completed or Closed and `docstatus` below 2: Sales Order, Delivery Note, Purchase Order, Purchase Receipt. `outstanding_amount` above 0 and `docstatus` below 2: Sales Invoice, Purchase Invoice. Material Request: `docstatus` below 2, status not Stopped and `per_ordered` below 100. Work Order: status Draft, Not Started or In Process. Timesheet: status Draft.

**Evidence** [notifications.py L8–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/notifications.py#L8-L44) `get_notification_config`; [hooks.py L116–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L116-L116) `<module>`

---

<a id="e-misc-437"></a>

### E-MISC-437 · Counters for drafts and sales targets

`report` · trigger `notification_config hook` · applies to desk notifications · confidence high

Every other submittable document type is counted by its drafts (`docstatus` 0). Companies with a `monthly_sales_target` above 0 show progress of `total_monthly_sales` against it.

**Evidence** [notifications.py L46–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/notifications.py#L46-L61) `get_notification_config`

---

<a id="e-misc-438"></a>

### E-MISC-438 · Help page content

`integration` · trigger `website page: help` · applies to portal pages · confidence high

The help page is not cached. It shows the get started sections stored as JSON in Support Settings, the first 3 forum topics when `show_latest_forum_posts` is on and a `forum_url` is set, and the first 3 Issues visible to a signed-in user; guests see none.

**Settings**

- Support Settings `get_started_sections`, `show_latest_forum_posts`, `forum_url`.

**Evidence** [help.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/help.py#L8-L29) `get_context`

---

<a id="e-misc-439"></a>

### E-MISC-439 · Fetching latest forum posts

`integration` · trigger `called-by:help page` · applies to portal pages · confidence high

Forum topics are requested from `forum_url`, a slash and `get_latest_query`, with a timeout of 10 seconds. A request or HTTP error gives no topics. The topics are found by walking the comma separated keys of `response_key_list`; each gets a link made of the forum URL, `post_route_string` and the value of its `post_route_key`, joined by slashes. The configured title and description keys are passed to the page.

**Edge cases**

- A reply that is not JSON, or that lacks the configured keys, is not caught and makes the page fail.

**Evidence** [help.py L32–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/help.py#L32-L52) `get_forum_posts`; [help.py L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/help.py#L5-L5) `<module>`

---

<a id="e-misc-440"></a>

### E-MISC-440 · Portal page of a material request: access

`permission` · trigger `website page: material-requests` · applies to Material Request · confidence high

The page needs a text name of an existing Material Request on which the user has read permission or website permission. A missing and a forbidden record give the same refusal, and non text input is refused.

**Refused when**

- Refused when the name is missing, not text or unknown.
- Refused when the user may not see the request.

**Evidence** [material_request_info.py L34–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/material_request_info.py#L34-L44) `get_permitted_doc`; [material_request_info.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/material_request_info.py#L12-L15) `get_context`; [hooks.py L249–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L249-L256) `<module>`

**Tests cited** `TestMaterialRequestInfo.test_page_gives_one_refusal_for_missing_and_unreadable_records`, `TestMaterialRequestInfo.test_page_refuses_a_name_that_is_not_a_string`

---

<a id="e-misc-441"></a>

### E-MISC-441 · Portal page of a material request: content

`report` · trigger `website page: material-requests` · applies to Material Request · confidence high

The page shows the status indicator, the default print format set by property setter or else Standard, and the item rows enriched with extra information.

**Evidence** [material_request_info.py L12–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/material_request_info.py#L12-L31) `get_context`

---

<a id="e-misc-442"></a>

### E-MISC-442 · Work orders and issued quantity per requested item

`calculation` · trigger `called-by:material request page` · applies to Material Request · confidence high

Each item row of the portal material request gets `customer_provided` from the item; `work_orders`, the Work Orders that require that item with `consumed_qty` 0 and a status other than Completed, Cancelled or Stopped, ordered by name; and `delivered_qty`, the sum of `transfer_qty` of submitted Stock Entry rows for this material request and item, 0 when none.

**Edge cases**

- The work orders are matched by item only, not by this material request, and draft work orders are included.

**Evidence** [material_request_info.py L47–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/material_request_info.py#L47-L74) `get_more_items_info`

**Tests cited** `TestMaterialRequestInfo.test_delivered_qty_sums_submitted_stock_entry_details`, `TestMaterialRequestInfo.test_delivered_qty_is_zero_when_no_stock_entry`, `TestMaterialRequestInfo.test_excluded_status_work_order_is_filtered_out`

---

<a id="e-misc-443"></a>

### E-MISC-443 · Portal order pages: allowed types and access

`permission` · trigger `website page: order` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice · confidence high

The portal order page serves only Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order and Purchase Invoice. The user needs read permission or website permission on the record. Refusals carry no detail.

**Refused when**

- Refused for any other document type.
- Refused when the user may not see the record.

**Evidence** [order.py L74–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L74-L83) `get_permitted_doc`; [order.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L13-L21) `<module>`

**Tests cited** `TestOrder.test_refused_and_missing_documents_render_the_same_page`

---

<a id="e-misc-444"></a>

### E-MISC-444 · Portal order page display data

`report` · trigger `website page: order` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice · confidence high

The page shows the indicator, parents, title and the default print format or Standard, and looks up a Payment Request by the reference name. A user without website permission gets field level read restrictions applied. A security token is issued only when a pay or purchase invoice button is shown.

**Porting notes**

- The payment request lookup does not filter by document type.

**Evidence** [order.py L24–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L24-L48) `get_context`; [order.py L70–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L70-L71) `get_context`

**Tests cited** `TestOrder.test_desk_user_does_not_see_fields_above_their_permlevel`

---

<a id="e-misc-445"></a>

### E-MISC-445 · Loyalty points and buttons on portal orders

`calculation` · trigger `website page: order` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice · confidence high

On the portal order page, a record with a customer who has a `loyalty_program` shows the current loyalty points truncated to a whole number, else 0. For a record with a supplier, the flag for the Make Purchase Invoice button is set when the user may create Purchase Invoices; the page template offers the button only on a Purchase Order.

**Evidence** [order.py L50–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L50-L68) `get_context`; [order.html L24–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.html#L24-L33) `<module>`

**Tests cited** `TestOrder.test_make_purchase_invoice_is_a_post_form`

---

<a id="e-misc-446"></a>

### E-MISC-446 · When the portal pay button appears

`permission` · trigger `called-by:order page` · applies to Sales Order, Sales Invoice · confidence high

The button needs the payments app, a submitted Sales Order or Sales Invoice, and either website permission or both the right to create Payment Requests and read the document. The amount must be above 0.

**Evidence** [order.py L94–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L94-L107) `get_payment_details`; [payment_request.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L36-L36) `<module>`; [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`

**Tests cited** `TestOrder.test_pay_button_matches_portal_payment_permissions`, `TestOrder.test_pay_button_is_hidden_for_purchase_documents`, `TestOrder.test_pay_button_is_a_post_form_to_make_payment_request`

---

<a id="e-misc-447"></a>

### E-MISC-447 · Amount offered for payment

`calculation` · trigger `called-by:get_payment_details` · applies to Sales Order, Sales Invoice · confidence high

For an order it is the rounded total or grand total less the advance paid, the advance being converted by the conversion rate when the party currency differs. For an invoice it is the outstanding amount, divided by the conversion rate in the same case. It is rounded to currency precision and is 0 when not positive.

**Formula**

order amount = (rounded_total or grand_total) - advance

**Evidence** [payment_request.py L1055–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1055-L1099) `get_amount`; [order.py L94–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L94-L107) `get_payment_details`

---

<a id="e-misc-448"></a>

### E-MISC-448 · Public attachments of a portal document

`report` · trigger `no caller found (helper in the order page module)` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice · confidence medium

The helper `get_attachments` of the order page lists the name, file name, URL and privacy flag of the Files attached to a given document that are not private. No caller was found in the order page template.

**Open questions**

- Which template calls this helper is not established.

**Evidence** [order.py L86–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L86-L91) `get_attachments`

---

<a id="e-misc-449"></a>

### E-MISC-449 · Partner directory page

`report` · trigger `website page: partners` · applies to Sales Partner · confidence high

The public page lists every Sales Partner flagged `show_in_website`, ordered by name.

**Evidence** [partners.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/partners.py#L10-L17) `get_context`

---

<a id="e-misc-450"></a>

### E-MISC-450 · Who may see a project on the portal

`permission` · trigger `called-by:project page and its methods` · applies to Project · confidence high

A website user with website permission on the project is allowed; anyone else needs ordinary permission on the Project. The row of the user in the project users table, when present, is returned for the visibility flags.

**Refused when**

- Refused when the user has neither website nor ordinary permission.

**Evidence** [projects.py L126–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L126-L133) `validate_and_get_project_user`

**Tests cited** `TestProjectsPage.test_raises_permission_error_for_user_without_access`, `TestProjectsPage.test_allows_customer_portal_user_for_own_customer_projects`

---

<a id="e-misc-451"></a>

### E-MISC-451 · Project portal page content

`report` · trigger `website page: projects` · applies to Project · confidence high

The project portal page first checks access, then shows the tasks, filtered by the `search` text on the subject. Timesheets, filtered by the same text on activity type, are loaded only for a project user without `hide_timesheets`, and attachments only for a project user with `view_attachments`. A user who is not in the project users table gets neither.

**Evidence** [projects.py L12–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L12-L29) `get_context`

---

<a id="e-misc-452"></a>

### E-MISC-452 · Project task list

`report` · trigger `called-by:project page` · applies to Project · confidence high

Tasks of the project, filtered by subject when searching, are read 100 at a time from the `start` offset without permission filtering. Group tasks get as children the tasks of the same page naming them as parent, and only tasks without a parent are returned. The `item_status` argument, which the load-more method passes on, is never applied to the query, so open and completed requests return the same tasks.

**Edge cases**

- The open or completed choice is accepted but not applied, so both views show the same tasks.
- A child whose parent is outside the page is not shown.

**Evidence** [projects.py L32–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L32-L59) `get_tasks`; [projects.py L62–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L62-L75) `get_task_html`

---

<a id="e-misc-453"></a>

### E-MISC-453 · Loading more project tasks

`integration` · trigger `api:erpnext.templates.pages.projects.get_task_html` · applies to Project · confidence high

The method checks project access and returns the rendered task list from the start offset.

**Evidence** [projects.py L62–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L62-L75) `get_task_html`; [projects.js L41–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.js#L41-L50) `<module>`

---

<a id="e-misc-454"></a>

### E-MISC-454 · Project timesheet list

`report` · trigger `called-by:project page` · applies to Project · confidence high

Up to 10 Timesheet Detail rows of the project are read from the `start` offset without permission filtering, optionally filtered by activity type, and each is extended with the name, status and modification data of its Timesheet. That header lookup applies the same `start` offset to its single matching record, so for any `start` above 0 it finds nothing. The load-more method returns the rows only to a project user whose timesheets are not hidden, without a search filter.

**Refused when**

- The load-more method refuses a user who is not in the project users table or whose timesheets are hidden.

**Edge cases**

- The header lookup also skips the start offset, so on later pages the header data is missing.

**Evidence** [projects.py L78–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L78-L100) `get_timesheets`; [projects.py L103–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L103-L115) `get_timesheet_html`

**Tests cited** `TestProjectsPage.test_customer_portal_user_not_in_project_users_cannot_load_timesheets`

---

<a id="e-misc-455"></a>

### E-MISC-455 · Loading more project timesheets

`permission` · trigger `api:erpnext.templates.pages.projects.get_timesheet_html` · applies to Project · confidence high

Timesheets are returned only to a project user whose timesheets are not hidden.

**Refused when**

- Refused when the user is not a project user or timesheets are hidden.

**Evidence** [projects.py L103–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L103-L115) `get_timesheet_html`

---

<a id="e-misc-456"></a>

### E-MISC-456 · Public attachments of a project

`report` · trigger `called-by:project page` · applies to Project · confidence high

Non private files attached to the Project are listed with name, address and size.

**Evidence** [projects.py L118–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L118-L123) `get_attachments`

---

<a id="e-misc-457"></a>

### E-MISC-457 · Supplier RFQ page: submitted only

`validation` · trigger `website page: rfq` · applies to Request for Quotation, Supplier Quotation · confidence high

The portal quotation page loads the document named by the `doctype` and `name` of the request and refuses it unless it is submitted (`docstatus` 1). This check does not itself restrict the document type.

**Refused when**

- Refused when the request is not submitted.

**Evidence** [rfq.py L12–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L12-L17) `get_context`

**Tests cited** `TestRFQPage.test_draft_rfq_page_is_not_permitted`

---

<a id="e-misc-458"></a>

### E-MISC-458 · Supplier of the portal user

`defaulting` · trigger `called-by:rfq page` · applies to Request for Quotation, Supplier Quotation · confidence high

The parties of the user are determined from the Request for Quotation Supplier definition: a user with the Customer or Supplier role gets the suppliers that list the user as Portal User; another user with read permission on that type and on Customer gets the names of the listed customers instead. The first of these invited on the request is chosen, else the first one, else an empty value, which the access check then refuses.

**Evidence** [rfq.py L35–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L35-L44) `get_supplier`; [website_list_for_contact.py L286–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L286-L305) `get_customers_suppliers`; [website_list_for_contact.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L308-L316) `get_parents_for_user`

**Tests cited** `TestRFQPage.test_portal_user_of_several_suppliers_sees_each_suppliers_rfqs`

---

<a id="e-misc-459"></a>

### E-MISC-459 · Only invited suppliers may see an RFQ

`permission` · trigger `called-by:rfq page` · applies to Request for Quotation, Supplier Quotation · confidence high

A supplier has access when the request lists it in Request for Quotation Supplier; otherwise the page is refused.

**Refused when**

- Refused when the chosen supplier is not invited.

**Evidence** [rfq.py L47–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L47-L55) `check_supplier_has_docname_access`; [rfq.py L58–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L58-L61) `unauthorized_user`; [rfq.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L22-L22) `get_context`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-460"></a>

### E-MISC-460 · Currency and price list on the supplier quotation form

`defaulting` · trigger `website page: rfq` · applies to Request for Quotation, Supplier Quotation · confidence high

The currency is the supplier default currency or the company currency, with its symbol and number format, and the price list is the supplier default price list or empty.

**Evidence** [rfq.py L64–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L64-L73) `update_supplier_details`

---

<a id="e-misc-461"></a>

### E-MISC-461 · Data given to the quotation form

`report` · trigger `website page: rfq` · applies to Request for Quotation, Supplier Quotation · confidence high

The form receives the request name and, per item, its name, position and quantity with the rate preset to 0.

**Evidence** [rfq.py L28–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L28-L32) `get_portal_doc`; [rfq.py L12–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L12-L25) `get_context`

---

<a id="e-misc-462"></a>

### E-MISC-462 · Existing quotations of the supplier

`report` · trigger `called-by:rfq page` · applies to Request for Quotation, Supplier Quotation · confidence high

The distinct non cancelled Supplier Quotations of this supplier that refer to the request are listed newest first with status and formatted date; nothing is returned when there are none.

**Evidence** [rfq.py L76–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L76-L91) `get_link_quotation`

---

<a id="e-misc-463"></a>

### E-MISC-463 · Documentation search page

`report` · trigger `website page: search_help` · applies to portal pages · confidence high

With a query the text is sanitised and escaped and the result sections are shown; without one the page is only a search box. It is not cached.

**Evidence** [search_help.py L9–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L9-L21) `get_context`

---

<a id="e-misc-464"></a>

### E-MISC-464 · Searching the configured help sources

`integration` · trigger `api:erpnext.templates.pages.search_help.get_help_results_sections` · applies to portal pages · confidence high

The method is open to guests. Each entry of Support Settings `search_apis` is queried: an external API, or a global search of up to 20 records of its source document type. Only sources with results produce a section titled by the source name.

**Settings**

- Support Settings `search_apis`.

**Evidence** [search_help.py L25–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L25-L46) `get_help_results_sections`

---

<a id="e-misc-465"></a>

### E-MISC-465 · Querying an external help API

`integration` · trigger `called-by:get_help_results_sections` · applies to portal pages · confidence high

An external help source is queried with a GET request to `base_url`, a slash and `query_route`; the search term is sent as form data in the request body under `search_term_param_name`, not in the query string. An HTTP error status raises and no timeout is set.

**Edge cases**

- A failing source is not caught, so the whole search fails.

**Evidence** [search_help.py L49–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L49-L55) `get_response`

---

<a id="e-misc-466"></a>

### E-MISC-466 · Extracting topics from an API reply

`calculation` · trigger `called-by:get_help_results_sections` · applies to portal pages · confidence high

The list of topics of an external reply is found by walking the comma separated keys of `response_result_key_path`, starting from the reply itself. An empty reply, or a missing last value, gives an empty list.

**Edge cases**

- When an intermediate key is missing, the next key is looked up again at the top level of the reply.

**Evidence** [search_help.py L58–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L58-L67) `get_topics_data`

---

<a id="e-misc-467"></a>

### E-MISC-467 · Formatting API help results

`calculation` · trigger `called-by:get_help_results_sections` · applies to portal pages · confidence high

Each topic gives a title, a plain text preview of its description and a route made of base URL, optional post route and the concatenated values of the configured route keys. Only the first 5 are returned.

**Evidence** [search_help.py L70–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L70-L89) `prepare_api_results`; [search_help.py L30–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L30-L35) `get_help_results_sections`

---

<a id="e-misc-468"></a>

### E-MISC-468 · Formatting record search results

`calculation` · trigger `called-by:get_help_results_sections` · applies to portal pages · confidence high

For a source of type document type, a global search returns up to 20 records of `source_doctype`. Each record content is split into field and value pairs, and the configured title, preview and route fields make each result.

**Edge cases**

- A record lacking one of the configured fields, or a part without a separator, raises an error.

**Evidence** [search_help.py L92–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L92-L112) `prepare_doctype_results`; [search_help.py L36–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L36-L44) `get_help_results_sections`

---

<a id="e-misc-469"></a>

### E-MISC-469 · Portal task page

`permission` · trigger `website page: task_info` · applies to Task · confidence high

The page needs permission on the Task and shows the task with its comments of type Comment.

**Refused when**

- Refused when the user may not access the Task.

**Evidence** [task_info.py L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/task_info.py#L4-L16) `get_context`

---

<a id="e-misc-470"></a>

### E-MISC-470 · Portal time log page

`report` · trigger `website page: timelog_info` · applies to Time Log · confidence medium

The portal time log page loads a Time Log by the name in the request and shows it, without its own permission check.

**Open questions**

- No Time Log document type was found in the sources (only Job Card Time Log), so the page appears to be obsolete.

**Evidence** [timelog_info.py L4–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/timelog_info.py#L4-L9) `get_context`

---

<a id="e-misc-471"></a>

### E-MISC-471 · Website contact form: gate and standard send

`integration` · trigger `api:frappe.www.contact.send_message (override)` · applies to Lead, Opportunity, Communication · confidence high

The guest POST method is limited to 10 calls in 3 * 60 seconds. It does nothing when Contact Us is disabled. Otherwise the framework contact message is sent, the sender address is validated, the message is HTML escaped and the subject stripped of HTML. The default subject is Website Query.

**Settings**

- Contact Us Settings `is_disabled`.

**Refused when**

- Refused when the sender address is invalid.

**Evidence** [utils.py L11–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/utils.py#L11-L23) `send_message`; [hooks.py L95–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L95-L97) `<module>`

---

<a id="e-misc-472"></a>

### E-MISC-472 · Contact form creates opportunities only when enabled

`automation` · trigger `contact form` · applies to Lead, Opportunity, Communication · confidence high

Without `enable_opportunity_creation_from_contact_us` in CRM Settings the method ends silently after sending the message.

**Settings**

- CRM Settings `enable_opportunity_creation_from_contact_us`.

**Evidence** [utils.py L25–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/utils.py#L25-L31) `send_message`

---

<a id="e-misc-473"></a>

### E-MISC-473 · Matching the sender of a contact form

`calculation` · trigger `contact form` · applies to Lead, Opportunity, Communication · confidence high

A Customer is matched, through a Contact with the sender email, only when the signed-in user has the sender address, compared without regard to case. When no Customer is matched, a Lead with that email is looked up. A disabled Lead gets no opportunity: the message is only linked to its timeline. Without any Lead a new one is created, named from the part before the at sign in title case, ignoring permissions.

**Evidence** [utils.py L33–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/utils.py#L33-L55) `send_message`

**Tests cited** `TestTemplateUtils.test_contact_us_guest_is_not_filed_against_a_customer`, `TestTemplateUtils.test_contact_us_signed_in_sender_is_filed_against_own_customer`, `TestTemplateUtils.test_contact_us_lead_from_a_named_guest_sender`, `TestTemplateUtils.test_contact_us_from_disabled_lead_skips_the_opportunity`

---

<a id="e-misc-474"></a>

### E-MISC-474 · Opportunity from a contact form

`state` · trigger `contact form` · applies to Lead, Opportunity, Communication · confidence high

An Open Opportunity is created from the Customer or the Lead with the subject as title and the sender as contact email, ignoring permissions, and the message is recorded as a received Communication on it.

**Evidence** [utils.py L57–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/utils.py#L57-L76) `send_message`; [utils.py L79–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/utils.py#L79-L87) `add_communication`

**Tests cited** `TestTemplateUtils.test_contact_us_subject_is_stored_as_plain_text`

---

<a id="e-misc-475"></a>

### E-MISC-475 · Deleting logs with everything that refers to them

`state` · trigger `called-by:BOMUpdateLog.clear_old_logs and RepostItemValuation.clear_old_logs` · applies to BOM Update Log, Repost Item Valuation · confidence high

The log record names that match the filters are read and processed in batches of 1000. For each batch, the files attached to those records are deleted permanently and without permission checks through the normal document deletion. The comments, versions, assignments (ToDo), shares, view logs, follows and notification logs that refer to those records are then deleted directly from their tables, and finally the records themselves are deleted directly, so no document events run for any of these direct deletions.

**Conditions**

- BOM Update Log clearing selects rows with `update_type` Update Cost created before now minus `days` (90 when not given).
- Repost Item Valuation clearing selects rows with `status` Completed or Skipped created before now minus `days` (90 when not given).

**Evidence** [__init__.py L22–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L22-L36) `clear_logs_with_references`; [__init__.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L11-L19) `<module>`; [bom_update_log.py L47–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom_update_log/bom_update_log.py#L47-L56) `BOMUpdateLog.clear_old_logs`; [repost_item_valuation.py L91–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L91-L100) `RepostItemValuation.clear_old_logs`

---

<a id="e-misc-476"></a>

### E-MISC-476 · Upgrading child description fields to rich text

`automation` · trigger `called-by:update_doctypes` · applies to DocType · confidence medium

Every stored field definition whose field name contains the word description and belongs to a child table type (`istable`) is examined. The owning document type is loaded, and the first field with that name is changed to Text Editor when its current type is Text or Small Text, after which the document type is saved. Fields of other types are left unchanged. No caller of this function was found in the application.

**Evidence** [__init__.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L39-L52) `update_doctypes`

---

<a id="e-misc-477"></a>

### E-MISC-477 · Site information reported by the application

`integration` · trigger `get_site_info hook` · applies to Company · confidence high

The application adds three values to the site information: the company, its domain and the activation level. The company is the default company of Global Defaults (`default_company`), or else the oldest Company by creation; when there is no company at all, both company and domain are empty. The activation level is computed from the site information passed in (rules [E-MISC-479](/kb/rules/e-misc-4/#e-misc-479) and [E-MISC-480](/kb/rules/e-misc-4/#e-misc-480)).

**Evidence** [__init__.py L55–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L55-L67) `get_site_info`; [hooks.py L627–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L627-L627) `<module>`

---

<a id="e-misc-478"></a>

### E-MISC-478 · Guard for features needing the payments app

`validation` · trigger `called-by:Payment Request gateway lookup (_get_payment_gateway_controller) and PaymentRequest.create_subscription for stripe` · applies to Payment Request · confidence high

Code that imports from the payments app runs inside a guard. The guard refuses at once, before the guarded code runs, when `payments` is not among the installed apps, and it turns an import failure raised inside the guarded code into the same refusal. The message tells the user to install the app from the marketplace or from its source repository.

**Refused when**

- Refused when the payments app is not installed.
- Refused when importing from it fails.

**Evidence** [__init__.py L71–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L71-L84) `payment_app_import_guard`; [payment_request.py L54–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L54-L58) `_get_payment_gateway_controller`; [payment_request.py L632–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L632-L637) `PaymentRequest.create_subscription`

---

<a id="e-misc-479"></a>

### E-MISC-479 · Activation level from record counts

`calculation` · trigger `called-by:get_site_info` · applies to site information · confidence high

The level starts from the activation level already present in the site information (`activation_level`, 0 when absent). For each listed document type, 1 is added when the number of its records is strictly greater than the threshold: Asset 5, BOM 3, Customer 5, Delivery Note 5, Employee 3, Issue 5, Item 5, Journal Entry 3, Lead 3, Material Request 5, Opportunity 5, Payment Entry 2, Project 5, Purchase Order 2, Purchase Invoice 5, Purchase Receipt 5, Quotation 3, Sales Order 2, Sales Invoice 2, Stock Entry 3, Supplier 5, Task 5, User 5 and Work Order 5. The count of every listed type, whether or not it passed, is appended to the sales data (`sales_data`, empty when absent).

**Evidence** [activation.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/activation.py#L12-L47) `get_level`

---

<a id="e-misc-480"></a>

### E-MISC-480 · Activation level from usage

`calculation` · trigger `called-by:get_site_info` · applies to site information · confidence high

Three further points can be added: one when `erpnext` is among the apps whose setup wizard is complete, one when there are more than 10 Communication records with the email medium, and one when at least one user logged in within the last 2 days. The email count is appended to the sales data. The result is the pair of activation level and sales data.

**Evidence** [activation.py L49–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/activation.py#L49-L63) `get_level`

---

<a id="e-misc-481"></a>

### E-MISC-481 · Onboarding help messages

`report` · trigger `get_help_messages hook` · applies to desk · confidence medium

The routine is meant to return onboarding suggestions. It returns nothing when the activation level is above 6. Otherwise it takes the domain of the default company and, for Lead, Quotation, Sales Order, Purchase Order and User (target 3), Timesheet (target 5) and Employee (target 3), keeps a suggestion when the domain fits and the record count is below the target. Lead, Quotation, Sales Order, Purchase Order and User fit the domains Manufacturing, Retail, Services and Distribution, Timesheet fits only Services, and Employee has no domain condition. As written, it calls the level function without its required argument, so it fails before producing anything.

**Porting notes**

- The level function is called without its required argument, so this routine would fail when called.

**Evidence** [activation.py L66–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/activation.py#L66-L149) `get_help_messages`; [hooks.py L117–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L117-L117) `<module>`; [activation.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/activation.py#L12-L13) `get_level`

---

<a id="e-misc-482"></a>

### E-MISC-482 · Starting a bulk conversion: permissions

`permission` · trigger `api:erpnext.utilities.bulk_transaction.transaction_processing` · applies to Bulk Transaction Log, bulk conversion · confidence high

The POST method needs read permission on the source type, create permission on the target type and read permission on each listed source document. A row without a text name is refused. JSON strings are decoded.

**Refused when**

- Refused when the user lacks a doctype permission.
- Refused when a row has no valid name.
- Refused when the user may not read a source document.

**Evidence** [bulk_transaction.py L9–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L9-L29) `transaction_processing`

---

<a id="e-misc-483"></a>

### E-MISC-483 · Held and closed documents are skipped

`validation` · trigger `api:erpnext.utilities.bulk_transaction.transaction_processing` · applies to Bulk Transaction Log, bulk conversion · confidence high

When the source type has a `status` field, the current status of each listed document is read from the database, and documents that are On Hold or Closed are removed from the batch; a status sent by the client is not used. A type without a status field skips nothing. The removed names are listed to the user. When no document remains, only that list is shown and no job is queued; otherwise the user is told that a background job was started for the remaining number, with the skipped list appended, and one job is queued.

**Conditions**

- Before the statuses are read, the permission and name checks of rule [E-MISC-482](/kb/rules/e-misc-4/#e-misc-482) have passed: read on the source type, create on the target type and read on each listed source document.

**Refused when**

- Refused when the user lacks read permission on the source type, create permission on the target type or read permission on a listed document.
- Refused as not permitted when a listed row has no name or its name is not text.

**Evidence** [bulk_transaction.py L31–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L31-L62) `transaction_processing`; [bulk_transaction.py L65–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L65-L72) `get_statuses`; [bulk_transaction.py L10–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L10-L29) `transaction_processing`

**Tests cited** `TestBulkTransactionLogDetail.test_held_and_closed_orders_are_skipped_without_a_client_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-misc-485"></a>

### E-MISC-485 · Bulk conversion job

`automation` · trigger `background job` · applies to Bulk Transaction Log, bulk conversion · confidence high

The job processes the source documents one by one. Each conversion runs inside a database savepoint. When it raises, the changes of that document are rolled back, the name is remembered as failed and a Failed log row with the error text and traceback is written; otherwise a Success log row is written. Optional arguments, when given, are placed in a request-wide flag for the converters to read. A summary is shown after the last document (rule [E-MISC-489](/kb/rules/e-misc-4/#e-misc-489)).

**Evidence** [bulk_transaction.py L141–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L141-L167) `job`

---

<a id="e-misc-486"></a>

### E-MISC-486 · Supported conversions

`automation` · trigger `called-by:job and retry` · applies to Bulk Transaction Log, bulk conversion · confidence high

The converter for the pair of types is taken from a fixed map: Sales Order to invoice, delivery or payment; Sales Invoice to delivery or payment; Delivery Note to invoice or packing slip; Quotation to order or invoice; Supplier Quotation to order; Purchase Order to invoice, receipt or payment; Purchase Invoice to receipt or payment; Purchase Receipt to invoice. Apps may extend the map through the `bulk_transaction_task_mapper` hook.

**Porting notes**

- A hook entry replaces the whole map of its source type.
- An unsupported pair fails with a lookup error that the job logs.

**Evidence** [bulk_transaction.py L170–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L170-L216) `task`

---

<a id="e-misc-487"></a>

### E-MISC-487 · Creating the target document of a bulk conversion

`state` · trigger `called-by:task` · applies to Bulk Transaction Log, bulk conversion · confidence high

A Payment Entry target is built from the source type and name; every other target is built from the source name alone. When the converter returns a document, validation is switched off for it, its title is set and it is inserted as a draft with mandatory fields ignored; permission checks of the insert are not switched off. When the converter returns nothing, nothing is inserted and no error is raised, so the calling job records the source as a success. A request-wide bulk flag is set during the conversion and removed afterwards.

**Edge cases**

- A bulk Delivery Note from a Sales Order whose item conditions leave no lines returns nothing, so the log says Success although no Delivery Note exists.

**Porting notes**

- When conversion raises, the bulk flag stays set until a later conversion finishes without error.

**Evidence** [bulk_transaction.py L218–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L218-L230) `task`; [sales_order.py L1640–1643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1640-L1643) `make_delivery_note`

---

<a id="e-misc-488"></a>

### E-MISC-488 · Log row of a bulk conversion

`state` · trigger `called-by:job` · applies to Bulk Transaction Log, bulk conversion · confidence high

Each attempted conversion adds a Bulk Transaction Log Detail row holding the source name, the current date (`today`), the current clock time of the server as hours, minutes and seconds, the status, the error text, the source and target types and the retried marker (0 unless given). The row is saved without permission checks. A date passed by the caller is ignored. Because the error value is converted to text before it is stored, a successful row holds the text None as its error description.

**Evidence** [bulk_transaction.py L233–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L233-L244) `create_log`

---

<a id="e-misc-489"></a>

### E-MISC-489 · Bulk conversion result message

`report` · trigger `called-by:job` · applies to Bulk Transaction Log, bulk conversion · confidence high

The user is told in real time of success when nothing failed, partial success when some failed, and failure when all failed, with the failed names escaped and listed.

**Evidence** [bulk_transaction.py L247–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L247-L278) `show_job_status`; [bulk_transaction.py L281–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L281-L283) `get_failed_list`

**Tests cited** `TestBulkTransactionLogDetail.test_job_result_is_sent_to_the_user_with_the_failed_sources`

---

<a id="e-misc-490"></a>

### E-MISC-490 · Retrying failed conversions of a day

`automation` · trigger `api:erpnext.utilities.bulk_transaction.retry and scheduler:hourly_maintenance` · applies to Bulk Transaction Log, bulk conversion · confidence high

Only a System Manager may retry. For the given date, or today when none is given, the log detail rows with status Failed that have not been retried are queued together as one background job and the user is told that a job was started and is shown a link to that background job (`RQ Job`); when there are none, a message says so and nothing is queued.

**Refused when**

- Refused when the user is not a System Manager.

**Evidence** [bulk_transaction.py L75–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L75-L98) `retry`; [hooks.py L556–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L556-L566) `<module>`

---

<a id="e-misc-491"></a>

### E-MISC-491 · Processing a retry

`state` · trigger `background job` · applies to Bulk Transaction Log, bulk conversion · confidence high

For each failed row, a source that was converted successfully afterwards (rule [E-MISC-492](/kb/rules/e-misc-4/#e-misc-492)) is not converted again: the row is set to Failed with the retried marker 1. Otherwise the conversion runs inside a savepoint. On error the changes are rolled back and the row stays Failed with the new error text and retried 1; on success the row becomes Success with retried 1. No new log row is added, no result message is shown, and the optional arguments of the original run are not restored.

**Edge cases**

- An empty list of failed rows does nothing.
- A successful retry leaves the earlier error description on the row.

**Evidence** [bulk_transaction.py L101–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L101-L115) `retry_failed_transactions`; [bulk_transaction.py L134–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L134-L138) `update_log`

**Tests cited** `TestBulkTransactionLogDetail.test_retry_skips_sources_converted_by_a_later_run`

---

<a id="e-misc-492"></a>

### E-MISC-492 · Detecting a later successful conversion

`calculation` · trigger `called-by:retry_failed_transactions` · applies to Bulk Transaction Log, bulk conversion · confidence high

A source counts as already converted when a Success log with the same source name and type pair was modified after the failed row was created.

**Evidence** [bulk_transaction.py L118–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L118-L131) `succeeded_since`

---

<a id="e-misc-493"></a>

### E-MISC-493 · Document types offered by the Rename Tool

`permission` · trigger `api:erpnext.utilities.doctype.rename_tool.rename_tool.get_doctypes` · applies to Rename Tool · confidence high

A deprecated method that requires permission on the Rename Tool and returns renameable document types outside the Core module, ordered by name.

**Refused when**

- Refused when the user may not access the Rename Tool.

**Evidence** [rename_tool.py L32–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/doctype/rename_tool/rename_tool.py#L32-L41) `get_doctypes`

---
