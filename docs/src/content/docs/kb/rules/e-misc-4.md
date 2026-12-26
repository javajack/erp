---
title: "E-MISC: rules 361 to 480"
description: "Rule catalogue for Regional, utilities, integrations, portal and root modules, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Regional, utilities, integrations, portal and root modules](/kb/setup-crm/e-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-misc-361"></a>

### E-MISC-361 · Payment method codes required on submit

`validation` · trigger `on_submit` · applies to Sales Invoice · confidence high

On submit of a Sales Invoice that is not an opening entry, for a company whose country is Italy, Italia, Italian Republic or Repubblica Italiana, every payment schedule row needs a mode of payment that carries a payment method code. The e-invoice is then produced and attached.

**Refused when**

- Refused when a schedule row has no mode of payment.
- Refused when the mode of payment has no payment method code.

**Evidence** [utils.py L321–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L321-L345) `sales_invoice_on_submit`; [hooks.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L481) `<module>`; [utils.py L401–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L401-L402) `get_company_country`

---

<a id="e-misc-362"></a>

### E-MISC-362 · Building and attaching the e-invoice XML

`integration` · trigger `on_submit and manual generation` · applies to Sales Invoice · confidence high

The XML is rendered from the e-invoice template with the prepared invoice data, every ampersand is replaced by its XML entity, and the result is saved as a private File named after the progressive name, attached to the invoice.

**Evidence** [utils.py L348–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L348-L375) `prepare_and_attach_invoice`

---

<a id="e-misc-363"></a>

### E-MISC-363 · Progressive name of an e-invoice file

`naming` · trigger `called-by:prepare_and_attach_invoice` · applies to Sales Invoice · confidence high

A new name is the company tax id, prefixed with IT when it does not start with it, an underscore and a five digit counter; the counter is the progressive number. When an existing e-invoice is being replaced, its file is removed and its name and number are reused.

**Evidence** [utils.py L463–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L463-L474) `get_progressive_name_and_number`; [utils.py L349–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L349-L349) `prepare_and_attach_invoice`

---

<a id="e-misc-364"></a>

### E-MISC-364 · Manual regeneration of an e-invoice

`integration` · trigger `api:erpnext.regional.italy.utils.generate_single_invoice` · applies to Sales Invoice · confidence high

The method requires permission on the invoice, regenerates the e-invoice replacing the existing attachment and returns the file address. The Generate E-Invoice button offers it on submitted invoices; the server itself does not check the document status or the company country.

**Refused when**

- Refused when the user may not access the Sales Invoice.

**Evidence** [utils.py L378–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L378-L384) `generate_single_invoice`; [italy.js L3–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/regional/italy.js#L3-L9) `<module>`

---

<a id="e-misc-365"></a>

### E-MISC-365 · Removing the e-invoice on cancel

`state` · trigger `on_cancel` · applies to Sales Invoice · confidence medium

Cancelling a Sales Invoice of an Italian company that is not an opening entry removes its e-invoice attachments.

**Porting notes**

- For an invoice without a company tax id the attachment lookup returns nothing at all rather than an empty list, so iterating it would fail.

**Evidence** [utils.py L388–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L388-L398) `sales_invoice_on_cancel`; [hooks.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L473-L481) `<module>`

---

<a id="e-misc-366"></a>

### E-MISC-366 · Which attachments are e-invoices

`calculation` · trigger `called-by:export, cancel and replace` · applies to Sales Invoice · confidence high

Among the Files attached to the given Sales Invoices, an e-invoice is a file ending in .xml whose name starts with the company tax id of its invoice, prefixed with IT when needed. A single invoice without a company tax id gives no result.

**Evidence** [utils.py L405–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L405-L436) `get_e_invoice_attachments`

**Tests cited** `TestItalyUtils.test_get_e_invoice_attachments_finds_existing_xml`

---

<a id="e-misc-367"></a>

### E-MISC-367 · Deprecated item detail wrappers

`automation` · trigger `called-by:legacy callers` · applies to transaction items · confidence high

Two legacy names, for POS Profile item details and for the item warehouse, forward to the current functions with the order of the first arguments exchanged, after a deprecation warning marked for removal in version 16.

**Evidence** [deprecation_dumpster.py L142–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L142-L163) `get_item_warehouse`; [deprecation_dumpster.py L102–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/deprecation_dumpster.py#L102-L120) `deprecation_warning`

---

<a id="e-misc-368"></a>

### E-MISC-368 · Where Italian checks run in document validation

`automation` · trigger `validate` · applies to accounting and trading documents · confidence high

Document validation in the accounts controller sets the company into the request flags and calls the regional validation hook, which for an Italian company is the e-invoice check. It therefore runs for every document using that controller, and the check itself decides to stop after the SWIFT codes when the document is not a Sales Invoice.

**Evidence** [accounts_controller.py L393–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L393-L394) `AccountsController.validate`; [hooks.py L727–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L729) `<module>`; [utils.py L221–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L221-L226) `sales_invoice_validate`

---

<a id="e-misc-369"></a>

### E-MISC-369 · Address parts required for Italian e-invoicing

`validation` · trigger `called-by:sales_invoice_validate` · applies to Address · confidence high

An address used on an Italian e-invoice must have `pincode`, `city` and `country_code`. The first missing part refuses the invoice and names the part and the address; an address that cannot be read is treated as having none of them.

**Refused when**

- Refused when the address lacks postal code, city or country code.

**Evidence** [utils.py L439–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L439-L448) `validate_address`

---

<a id="e-misc-370"></a>

### E-MISC-370 · Name of an invoice without its amendment suffix

`naming` · trigger `called-by:prepare_invoice` · applies to Sales Invoice · confidence high

For the e-invoice the name of an amended document (`amended_from` set) is its name without the last hyphen separated segment. A document that was not amended, or that has no naming series or amendment field, keeps its full name.

**Evidence** [utils.py L451–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L451-L460) `get_unamended_name`

---

<a id="e-misc-371"></a>

### E-MISC-371 · Progressive number of an e-invoice file

`naming` · trigger `called-by:prepare_and_attach_invoice` · applies to Sales Invoice · confidence high

When the file is being replaced and an e-invoice attachment exists, that file is removed and its name (without .xml) and the number after its underscore are reused. Otherwise a new name is drawn from a counter keyed by the company tax id, prefixed with IT when needed, followed by an underscore and five digits.

**Porting notes**

- Removing and recreating the file is not atomic; only the first matching attachment is replaced.

**Evidence** [utils.py L463–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L463-L474) `get_progressive_name_and_number`

---

<a id="e-misc-372"></a>

### E-MISC-372 · Country and state codes of Italian addresses

`defaulting` · trigger `validate (document event)` · applies to Address · confidence high

On saving any Address the `country_code` is upper cased. When the address has a state, belongs to Italy (under any of four country spellings) and has a `state_code` field, the province code is looked up from the state name ignoring letter case and written to `state_code`. An unknown state name leaves the code unchanged.

**Evidence** [utils.py L477–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L477-L494) `set_state_code`; [hooks.py L494–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L494-L498) `<module>`

---

<a id="e-misc-373"></a>

### E-MISC-373 · Electronic Invoice Register report

`report` · trigger `report:Electronic Invoice Register` · applies to Electronic Invoice Register · confidence high

The report refuses a from date later than the to date and requires a company. It then returns exactly what the sales register produces for the same filters.

**Refused when**

- Refused when the from date is after the to date.
- Refused when no company is selected.

**Evidence** [electronic_invoice_register.py L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/electronic_invoice_register/electronic_invoice_register.py#L11-L17) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-misc-374"></a>

### E-MISC-374 · IRS 1099 defaults and access

`permission` · trigger `report:IRS 1099` · applies to IRS 1099 report · confidence high

When no filters at all are passed, the fiscal year of today and the default company are used. The user needs permission on the company.

**Refused when**

- Refused when the user may not access the company.

**Edge cases**

- The defaults apply only when the whole filter set is empty.

**Evidence** [irs_1099.py L15–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L15-L22) `execute`

---

<a id="e-misc-375"></a>

### E-MISC-375 · IRS 1099 is for United States companies

`validation` · trigger `report:IRS 1099` · applies to IRS 1099 report · confidence high

The report is available only for a company whose `country` is United States.

**Refused when**

- Refused for a company outside the United States.

**Evidence** [irs_1099.py L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L51-L57) `validate_company_region`

---

<a id="e-misc-376"></a>

### E-MISC-376 · IRS 1099 supplier totals

`report` · trigger `report:IRS 1099` · applies to IRS 1099 report · confidence high

The payments are inner joined with Supplier and only suppliers flagged `irs_1099` are shown. Amounts are summed per supplier with supplier group and `tax_id`, optionally limited to one `supplier_group`, and ordered by supplier name descending. Columns are supplier group, supplier, tax id and total payments.

**Evidence** [irs_1099.py L24–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L24-L48) `execute`; [irs_1099.py L103–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L103-L121) `get_columns`

---

<a id="e-misc-377"></a>

### E-MISC-377 · Which payments count for IRS 1099

`calculation` · trigger `called-by:execute` · applies to IRS 1099 report · confidence high

Two sources are added together. Ledger rows of party type Supplier for the company and `fiscal_year` that are not cancelled and come from a payment voucher give debit minus credit. Submitted Purchase Invoices marked `is_paid` with a posting date inside the fiscal year give their `base_paid_amount`. Amounts are in company currency.

**Formula**

payments = sum(debit - credit of payment voucher rows) + sum(base_paid_amount of paid purchase invoices)

**Evidence** [irs_1099.py L60–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L60-L89) `get_payments`

---

<a id="e-misc-378"></a>

### E-MISC-378 · Payment vouchers for IRS 1099

`calculation` · trigger `called-by:get_payments` · applies to IRS 1099 report · confidence high

A ledger row is a payment voucher when it comes from a Payment Entry, or from a Journal Entry that has at least one account line of type Bank or Cash. Invoices and debit notes are therefore left out.

**Evidence** [irs_1099.py L92–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L92-L100) `is_payment_voucher`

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

The routine searches address links for the party name, preferring Postal then Billing, and returns a street block of one or two lines and a line with city, state and postal code, each omitted when empty. Without a match both are empty. No caller was found in the application.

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

---

<a id="e-misc-382"></a>

### E-MISC-382 · UAE VAT 201 layout

`report` · trigger `report:UAE VAT 201` · applies to UAE VAT 201 · confidence high

The report has columns number, legend, amount and VAT amount, both stated in the company currency. It lists an output section (boxes 1 to 5) followed by an input section (boxes 9 and 10).

**Evidence** [uae_vat_201.py L18–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L18-L23) `execute`; [uae_vat_201.py L41–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L41-L60) `get_columns`; [uae_vat_201.py L63–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L63-L68) `get_data`; [uae_vat_201.py L169–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L169-L171) `append_data`; [uae_vat_201.py L150–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L150-L166) `append_vat_on_expenses`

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

Standard rated amounts whose `vat_emirate` is not one of the seven emirates, including blank, are summed into an extra line numbered 1 so that they are not left out. No line is added when there are none.

**Evidence** [uae_vat_201.py L136–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L136-L147) `append_supplies_without_emirate`; [uae_vat_201.py L184–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L184-L198) `get_emiratewise_standard_rated_amount`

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

VAT per emirate is the sum of item-wise tax amounts, already in company currency, on submitted Sales Invoices, for items not exempt and not zero rated, and only for tax rows whose account is listed in the company UAE VAT Account settings.

**Evidence** [uae_vat_201.py L201–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L201-L236) `get_emiratewise_vat_amount`; [uae_vat_201.py L512–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L512-L521) `get_sales_conditions`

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

The amount is the sum of `base_total` of submitted Purchase Invoices with `reverse_charge` equal to Y, or 0. The VAT is the reverse charge VAT of those invoices, computed from their tax rows.

**Evidence** [uae_vat_201.py L256–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L256-L273) `get_reverse_charge_total`; [uae_vat_201.py L276–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L276-L278) `get_reverse_charge_tax`

---

<a id="e-misc-390"></a>

### E-MISC-390 · Recoverable reverse charge, box 10

`calculation` · trigger `called-by:append_vat_on_expenses` · applies to UAE VAT 201 · confidence high

The amount is the sum of `base_total` of submitted reverse charge Purchase Invoices with `recoverable_reverse_charge` above 0, or 0. The VAT is the recoverable share of their reverse charge VAT.

**Evidence** [uae_vat_201.py L281–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L281-L299) `get_reverse_charge_recoverable_total`; [uae_vat_201.py L302–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L302-L304) `get_reverse_charge_recoverable_tax`

---

<a id="e-misc-391"></a>

### E-MISC-391 · Reverse charge VAT from tax rows

`calculation` · trigger `called-by:boxes 3 and 10` · applies to UAE VAT 201 · confidence high

The VAT is the sum of `base_tax_amount_after_discount_amount` of tax rows of submitted reverse charge Purchase Invoices whose category is Total or Valuation and Total and whose account is a configured UAE VAT account. For the recoverable figure each row is multiplied by `recoverable_reverse_charge` / 100 and only invoices with a percentage above 0 count. Debit notes carry negative amounts and so reduce the total.

**Formula**

VAT = sum(base tax amount x recoverable percent / 100)

**Evidence** [uae_vat_201.py L307–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L307-L336) `get_reverse_charge_vat`

---

<a id="e-misc-392"></a>

### E-MISC-392 · Standard rated expenses, box 9 amount

`calculation` · trigger `called-by:append_vat_on_expenses` · applies to UAE VAT 201 · confidence high

The amount is the sum of `base_net_amount` of Purchase Invoice item lines that carry a non-zero UAE VAT amount, on submitted invoices whose `recoverable_standard_rated_expenses` is not 0.

**Evidence** [uae_vat_201.py L351–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L351-L368) `get_standard_rated_expenses_total`; [uae_vat_201.py L371–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L371-L390) `get_purchase_items_with_vat`

---

<a id="e-misc-393"></a>

### E-MISC-393 · Recoverable VAT on expenses, box 9 tax

`calculation` · trigger `called-by:append_vat_on_expenses` · applies to UAE VAT 201 · confidence high

The VAT is the sum of the header field `recoverable_standard_rated_expenses` of submitted Purchase Invoices where it is not 0, or 0 when there is none.

**Evidence** [uae_vat_201.py L393–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L393-L410) `get_standard_rated_expenses_tax`

---

<a id="e-misc-394"></a>

### E-MISC-394 · Tourist tax refunds, box 2

`calculation` · trigger `called-by:append_vat_on_sales` · applies to UAE VAT 201 · confidence high

Over submitted Sales Invoices with a non-zero `tourist_tax_return`, the amount is the sum of `base_total` and the VAT is the sum of `tourist_tax_return`; each is 0 when none.

**Evidence** [uae_vat_201.py L413–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L413-L426) `get_tourist_tax_return_total`; [uae_vat_201.py L429–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/uae_vat_201/uae_vat_201.py#L429-L446) `get_tourist_tax_return_tax`

---

<a id="e-misc-395"></a>

### E-MISC-395 · Zero rated and exempt supplies

`calculation` · trigger `called-by:append_vat_on_sales` · applies to UAE VAT 201 · confidence high

Zero rated supplies are the sum of `base_net_amount` of items flagged `is_zero_rated` on submitted Sales Invoices, and exempt supplies the same for `is_exempt`, within the filters; 0 when none. An item with both flags counts in both.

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

---

<a id="e-misc-398"></a>

### E-MISC-398 · VAT accounts of the audit report

`validation` · trigger `report:VAT Audit Report` · applies to VAT Audit Report · confidence high

The accounts considered are those listed for the company in South Africa VAT Account. An empty list refuses the report and points to the settings, except during tests or migration.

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

Item-wise tax details of the invoices are taken only for the VAT accounts. For Actual tax rows the rate is replaced by the rate derived for the whole row. A detail with rate 0 is left out unless its item is flagged zero rated.

**Evidence** [vat_audit_report.py L105–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L105-L135) `VATAuditReport.get_items_based_on_tax_rate`; [item_wise_sales_register.py L705–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/item_wise_sales_register/item_wise_sales_register.py#L705-L726) `get_tax_details_query`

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

---

<a id="e-misc-403"></a>

### E-MISC-403 · Net amount of deducted tax lines

`calculation` · trigger `called-by:add_item_tax` · applies to VAT Audit Report · confidence high

For a deducted tax the net amount is the absolute taxable amount with the sign of the item line `base_net_amount`, because stored deductions may be negated or not.

**Evidence** [vat_audit_report.py L153–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L153-L157) `VATAuditReport.get_deducted_net_amount`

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

For each invoice type the rows are grouped into sections headed Purchases or Sales with the rate, truncated to a whole number for the label. Each section ends with a total of gross, tax and net amounts and a blank line.

**Evidence** [vat_audit_report.py L159–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/vat_audit_report/vat_audit_report.py#L159-L183) `VATAuditReport.get_data`

---

<a id="e-misc-406"></a>

### E-MISC-406 · South African setup fields

`data-model` · trigger `country fixtures installation` · applies to Item, Sales Invoice Item, Purchase Invoice Item · confidence high

Company setup for South Africa adds `is_zero_rated` to Item, and to sales and purchase invoice items where it is fetched from the item.

**Evidence** [setup.py L15–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/south_africa/setup.py#L15-L38) `make_custom_fields`; [setup.py L10–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/south_africa/setup.py#L10-L12) `setup`

---

<a id="e-misc-407"></a>

### E-MISC-407 · South African setup permissions

`permission` · trigger `country fixtures installation` · applies to South Africa VAT Settings, South Africa VAT Account, VAT Audit Report · confidence high

Accounts Manager, Accounts User and System Manager may read, write and create the South African VAT settings and accounts. When the VAT Audit Report has no custom role yet it is given to Accounts User, Accounts Manager and Auditor.

**Evidence** [setup.py L41–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/south_africa/setup.py#L41-L55) `add_permissions`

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

Item gets a tax code, `is_zero_rated` and `is_exempt`; Customer and Supplier get an Arabic name; Address gets `emirate` with the seven emirates. Item rows of sales and purchase documents get a read-only tax code fetched from the item and hidden `tax_rate`, `tax_amount` and `total_amount`. Sales Invoice and POS Invoice items also get a delivery date and the zero rated flag (fetched only when empty) and exempt flag fetched from the item.

**Evidence** [setup.py L17–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L17-L34) `make_custom_fields`; [setup.py L134–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L134-L183) `make_custom_fields`; [setup.py L185–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L185-L246) `make_custom_fields`

---

<a id="e-misc-411"></a>

### E-MISC-411 · UAE purchase document fields

`data-model` · trigger `called-by:setup` · applies to Purchase Invoice, Purchase Order, Purchase Receipt · confidence high

Purchase documents get a VAT section with permit number, the company tax registration number, the Arabic supplier name, `recoverable_standard_rated_expenses` (default 0), `reverse_charge` Y or N (default N) and, when Y, `recoverable_reverse_charge` as a percentage defaulting to 100.

**Evidence** [setup.py L36–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L36-L97) `make_custom_fields`

---

<a id="e-misc-412"></a>

### E-MISC-412 · UAE sales document fields

`data-model` · trigger `called-by:setup` · applies to Sales Invoice, POS Invoice, Sales Order, Delivery Note · confidence high

Sales documents get the VAT section, the company tax registration number, the Arabic customer name, `vat_emirate` fetched from the company address emirate and `tourist_tax_return` (default 0).

**Evidence** [setup.py L99–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L99-L132) `make_custom_fields`; [setup.py L231–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/setup.py#L231-L234) `make_custom_fields`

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

For each item row, looked up by item code or item name, every applicable tax rate is rounded to the rate precision, its amount is net amount times rate / 100 rounded to the tax amount precision, and both are summed over the taxes. `total_amount` is net amount plus tax amount.

**Formula**

tax_amount = sum(round(net_amount x rate / 100)); total_amount = net_amount + tax_amount

**Evidence** [utils.py L42–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L42-L57) `update_itemised_tax_data`; [taxes_and_totals.py L1522–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1522-L1554) `get_itemised_tax`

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

For a company in the United Arab Emirates, when a Purchase Invoice with `reverse_charge` Y has taxes, the VAT of rows with category Total or Valuation and Total on a configured VAT account and a non-zero company currency amount is summed in both currencies. That sum is deducted from taxes added and total taxes, in transaction and company currency, so the supplier is not owed the VAT.

**Edge cases**

- Nothing changes outside the United Arab Emirates, without taxes or when reverse charge is not Y.

**Formula**

total_taxes = total_taxes - VAT on configured accounts

**Evidence** [utils.py L91–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/united_arab_emirates/utils.py#L91-L120) `update_grand_total_for_rcm`; [hooks.py L482–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L482-L487) `<module>`

---

<a id="e-misc-422"></a>

### E-MISC-422 · Totals after removing reverse charge VAT

`calculation` · trigger `called-by:update_grand_total_for_rcm` · applies to Purchase Invoice · confidence high

The VAT is deducted from the grand total and base grand total. When the document has a rounded total field and rounding is disabled, the outstanding amount becomes the grand total; otherwise the rounded total is recomputed by the smallest currency fraction, the rounding adjustment is the difference, and the outstanding amount is the rounded total or else the grand total. Amounts in words and the payment schedule are rebuilt.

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

Only a row with a non-zero company currency amount on a configured VAT account is posted. It is a credit when the tax is added and a debit otherwise, against the supplier, with the tax row cost center and the posting date. The account currency amount is the company currency amount when the account is in company currency, else the transaction currency amount.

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

---

<a id="e-misc-428"></a>

### E-MISC-428 · Settings sent to a signed-in session

`defaulting` · trigger `boot_session hook` · applies to desk session · confidence high

For every user except Guest the desk receives defaults taken from settings: territory and customer group, legacy reactivity, allow stale rates, billing for rejected quantity, valuation of rejected materials, over billing allowance, dimension inclusion, serial and batch selector and picking basis, operations and job cards, expired quotation ordering, the demo company, the ageing range and the doctypes allowed for reposting. Check values are coerced to integers.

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

When the selling or buying price list default, taken from system or else user defaults, names a price list that is not enabled, the default is removed from both.

**Evidence** [boot.py L110–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L110-L119) `remove_disabled_price_list_defaults`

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

The desk counts open documents by type: for example issues, warranty claims, projects, leads, contacts and opportunities with status Open; tasks Open or Overdue; sales and purchase invoices with outstanding above 0 and not cancelled; orders, delivery notes and receipts not Completed or Closed; material requests not Stopped and ordered below 100 percent; work orders Draft, Not Started or In Process.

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

Topics are requested from the forum URL joined with `get_latest_query` with a timeout of 10 seconds. A request or HTTP error gives an empty list. The topics are found by walking the comma separated keys of `response_key_list`, and each gets a link made of forum URL, post route and the configured key.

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

Each row gets whether the item is customer provided; the Work Orders not Completed, Cancelled or Stopped that require the item with `consumed_qty` 0, ordered by name; and the delivered quantity as the sum of `transfer_qty` of submitted Stock Entry lines for this request and item.

**Evidence** [material_request_info.py L47–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/material_request_info.py#L47-L74) `get_more_items_info`

---

<a id="e-misc-443"></a>

### E-MISC-443 · Portal order pages: allowed types and access

`permission` · trigger `website page: order` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice · confidence high

The portal order page serves only Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order and Purchase Invoice. The user needs read permission or website permission on the record. Refusals carry no detail.

**Refused when**

- Refused for any other document type.
- Refused when the user may not see the record.

**Evidence** [order.py L74–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L74-L83) `get_permitted_doc`; [order.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L13-L21) `<module>`

---

<a id="e-misc-444"></a>

### E-MISC-444 · Portal order page display data

`report` · trigger `website page: order` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice · confidence high

The page shows the indicator, parents, title and the default print format or Standard, and looks up a Payment Request by the reference name. A user without website permission gets field level read restrictions applied. A security token is issued only when a pay or purchase invoice button is shown.

**Porting notes**

- The payment request lookup does not filter by document type.

**Evidence** [order.py L24–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L24-L48) `get_context`; [order.py L70–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L70-L71) `get_context`

---

<a id="e-misc-445"></a>

### E-MISC-445 · Loyalty points and buttons on portal orders

`calculation` · trigger `website page: order` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice · confidence high

For a record with a customer who has a loyalty programme the current points are shown as a whole number, else 0. For a record with a supplier the purchase invoice button shows when the user may create Purchase Invoices.

**Evidence** [order.py L50–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L50-L68) `get_context`

---

<a id="e-misc-446"></a>

### E-MISC-446 · When the portal pay button appears

`permission` · trigger `called-by:order page` · applies to Sales Order, Sales Invoice · confidence high

The button needs the payments app, a submitted Sales Order or Sales Invoice, and either website permission or both the right to create Payment Requests and read the document. The amount must be above 0.

**Evidence** [order.py L94–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/order.py#L94-L107) `get_payment_details`; [payment_request.py L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L36-L36) `<module>`; [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`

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

`report` · trigger `called-by:portal templates` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice · confidence high

The helper lists only non private files attached to the given document.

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

---

<a id="e-misc-451"></a>

### E-MISC-451 · Project portal page content

`report` · trigger `website page: projects` · applies to Project · confidence high

The page shows the open tasks view with an optional search. Timesheets are included only for a project user without `hide_timesheets`, and attachments only for a project user with `view_attachments`; a user not in the project users table sees neither.

**Evidence** [projects.py L12–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L12-L29) `get_context`

---

<a id="e-misc-452"></a>

### E-MISC-452 · Project task list

`report` · trigger `called-by:project page` · applies to Project · confidence high

Tasks of the project, filtered by subject when searching, are read 100 at a time from the start offset without permission filtering. Group tasks get as children the tasks of the same page naming them as parent, and only tasks without a parent are returned. The function accepts an `item_status` argument but never applies it to the query, so open and completed requests return the same tasks.

**Edge cases**

- The open or completed choice is accepted but not applied, so both views show the same tasks.
- A child whose parent is outside the page is not shown.

**Evidence** [projects.py L32–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L32-L59) `get_tasks`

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

Up to 10 Timesheet Detail rows of the project from the start offset are read, optionally filtered by activity type, and each is extended with the name, status and modification data of its Timesheet. The header lookup on `Timesheet` also applies the same `start` offset to its single matching record, so for any `start` above 0 it finds nothing and the rows carry no header name, status or modification data.

**Edge cases**

- The header lookup also skips the start offset, so on later pages the header data is missing.

**Evidence** [projects.py L78–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/projects.py#L78-L100) `get_timesheets`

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

The portal page opens only a submitted document (`docstatus` 1).

**Refused when**

- Refused when the request is not submitted.

**Evidence** [rfq.py L12–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L12-L17) `get_context`

---

<a id="e-misc-458"></a>

### E-MISC-458 · Supplier of the portal user

`defaulting` · trigger `called-by:rfq page` · applies to Request for Quotation, Supplier Quotation · confidence high

The suppliers linked to the user are determined; the first one invited on this request is chosen, else the first supplier, else none.

**Evidence** [rfq.py L35–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L35-L44) `get_supplier`; [website_list_for_contact.py L286–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L286-L305) `get_customers_suppliers`; [website_list_for_contact.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L308-L316) `get_parents_for_user`

---

<a id="e-misc-459"></a>

### E-MISC-459 · Only invited suppliers may see an RFQ

`permission` · trigger `called-by:rfq page` · applies to Request for Quotation, Supplier Quotation · confidence high

A supplier has access when the request lists it in Request for Quotation Supplier; otherwise the page is refused.

**Refused when**

- Refused when the chosen supplier is not invited.

**Evidence** [rfq.py L47–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L47-L55) `check_supplier_has_docname_access`; [rfq.py L58–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L58-L61) `unauthorized_user`; [rfq.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/rfq.py#L22-L22) `get_context`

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

A GET request goes to the base URL plus query route with the search term sent under the configured parameter name. An HTTP error raises; no timeout is set.

**Evidence** [search_help.py L49–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L49-L55) `get_response`

---

<a id="e-misc-466"></a>

### E-MISC-466 · Extracting topics from an API reply

`calculation` · trigger `called-by:get_help_results_sections` · applies to portal pages · confidence high

The list of topics is found by walking the comma separated keys of `response_result_key_path`; an empty reply or missing value gives an empty list.

**Evidence** [search_help.py L58–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L58-L67) `get_topics_data`

---

<a id="e-misc-467"></a>

### E-MISC-467 · Formatting API help results

`calculation` · trigger `called-by:get_help_results_sections` · applies to portal pages · confidence high

Each topic gives a title, a plain text preview of its description and a route made of base URL, optional post route and the concatenated values of the configured route keys. Only the first 5 are returned.

**Evidence** [search_help.py L70–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L70-L89) `prepare_api_results`

---

<a id="e-misc-468"></a>

### E-MISC-468 · Formatting record search results

`calculation` · trigger `called-by:get_help_results_sections` · applies to portal pages · confidence high

The search content is split into field and value pairs, and the configured title, preview and route fields make each result.

**Edge cases**

- A record lacking one of the configured fields, or a part without a separator, raises an error.

**Evidence** [search_help.py L92–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/pages/search_help.py#L92-L112) `prepare_doctype_results`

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

The page loads a Time Log by name and shows it, without its own permission check.

**Open questions**

- No Time Log document type was found in the application, so the page appears to be obsolete.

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

A Customer is matched through a Contact email only when the signed-in user has the sender address. Otherwise a Lead with that email is used. A disabled Lead gets no opportunity: the message is only linked to its timeline. Without any Lead a new one is created, named from the part before the at sign in title case, ignoring permissions.

**Evidence** [utils.py L33–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/utils.py#L33-L55) `send_message`

---

<a id="e-misc-474"></a>

### E-MISC-474 · Opportunity from a contact form

`state` · trigger `contact form` · applies to Lead, Opportunity, Communication · confidence high

An Open Opportunity is created from the Customer or the Lead with the subject as title and the sender as contact email, ignoring permissions, and the message is recorded as a received Communication on it.

**Evidence** [utils.py L57–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/utils.py#L57-L76) `send_message`; [utils.py L79–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/utils.py#L79-L87) `add_communication`

---

<a id="e-misc-475"></a>

### E-MISC-475 · Deleting logs with everything that refers to them

`state` · trigger `called-by:log clearing` · applies to BOM Update Log, Repost Item Valuation · confidence high

Records matching the filters are removed in batches of 1000. Attached Files are deleted permanently; comments, versions, assignments, shares, view logs, follows and notifications referring to them are deleted directly; then the records themselves are deleted directly, without document events.

**Evidence** [__init__.py L22–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L22-L36) `clear_logs_with_references`; [__init__.py L11–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L11-L19) `<module>`

---

<a id="e-misc-476"></a>

### E-MISC-476 · Upgrading child description fields to rich text

`automation` · trigger `called-by:update_doctypes` · applies to DocType · confidence medium

For child document types, a field whose name contains description and is of type Text or Small Text is changed to Text Editor and the type saved. No caller was found in the application.

**Evidence** [__init__.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L39-L52) `update_doctypes`

---

<a id="e-misc-477"></a>

### E-MISC-477 · Site information reported by the application

`integration` · trigger `get_site_info hook` · applies to Company · confidence high

The information holds the default company, or else the oldest Company, its domain, and the activation level.

**Evidence** [__init__.py L55–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L55-L67) `get_site_info`; [hooks.py L627–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L627-L627) `<module>`

---

<a id="e-misc-478"></a>

### E-MISC-478 · Guard for features needing the payments app

`validation` · trigger `called-by:payment_app_import_guard` · applies to Payment Request · confidence high

Code that uses the payments app is refused with installation instructions when the app is not installed, or when importing it fails.

**Refused when**

- Refused when the payments app is not installed.
- Refused when importing from it fails.

**Evidence** [__init__.py L71–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/__init__.py#L71-L84) `payment_app_import_guard`

---

<a id="e-misc-479"></a>

### E-MISC-479 · Activation level from record counts

`calculation` · trigger `called-by:get_site_info` · applies to site information · confidence high

Starting from the previously reported level, each of a fixed list of document types adds 1 when its record count exceeds its threshold (between 2 and 5, for example Sales Invoice 2 and Customer 5); the counts are appended to the sales data.

**Evidence** [activation.py L12–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/activation.py#L12-L47) `get_level`

---

<a id="e-misc-480"></a>

### E-MISC-480 · Activation level from usage

`calculation` · trigger `called-by:get_site_info` · applies to site information · confidence high

One point each is added when the setup wizard of this application is complete, when more than 10 email Communications exist and when some user logged in within the last 2 days.

**Evidence** [activation.py L49–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/activation.py#L49-L63) `get_level`

---
