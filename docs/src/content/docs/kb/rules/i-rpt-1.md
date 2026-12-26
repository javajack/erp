---
title: "I-RPT: rules 001 to 120"
description: "Rule catalogue for GST reports, part 1 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 2 for [GST reports](/kb/india-gst/i-rpt/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-rpt-001"></a>

### I-RPT-001 · Customs reporting period

`defaulting` · trigger `client` · applies to Bill of Entry · India-specific · confidence high

The browser requires a company and both dates. It proposes the user's default company and the interval from one month before today through today. Unlike most report filters in this package, the company choices are not restricted to Indian companies.

**Evidence** [bill_of_entry_summary.js L4–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.js#L4-L29) `<module>`

---

<a id="i-rpt-002"></a>

### I-RPT-002 · Require a customs company

`validation` · trigger `report:Bill of Entry Summary` · applies to Bill of Entry · India-specific · confidence high

Before fetching bills the report treats missing filters as an empty mapping and checks the company first. It continues to dates only for a populated company.

**Conditions**

- The company is absent or false.

**Refused when**

- A missing company stops the report and the user is asked to select one.

**Evidence** [bill_of_entry_summary.py L10–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L10-L18) `execute`; [bill_of_entry_summary.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L21-L30) `validate_filters`

---

<a id="i-rpt-003"></a>

### I-RPT-003 · Check customs dates

`validation` · trigger `report:Bill of Entry Summary` · applies to Bill of Entry · India-specific · confidence high

The report requires both date bounds and compares the supplied values directly. Equal bounds are allowed.

**Conditions**

- A company was supplied.
- Either date is absent or the start exceeds the end.

**Refused when**

- Either missing date prompts a request for both bounds.
- A later start produces a date order error.

**Evidence** [bill_of_entry_summary.py L31–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L31-L37) `validate_filters`; [bill_of_entry_summary.py L26–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L26-L26) `validate_filters`

---

<a id="i-rpt-004"></a>

### I-RPT-004 · Assessable value of submitted bills

`calculation` · trigger `report:Bill of Entry Summary` · applies to Bill of Entry · India-specific · confidence high

For the selected company, include submitted bills whose bill date falls within the inclusive bounds. Take the document name, customs number and date, lading number, customs duty, total taxes and total payable directly from the header. Subtract customs duty from taxable value without rounding or currency conversion. Amount columns use the cached company default currency.

**Conditions**

- The bill matches company and dates and has `docstatus` equal to 1.
- Only bills surviving the item join in [I-RPT-005](/kb/rules/i-rpt-1/#i-rpt-005) appear.

**Formula**

`total_assessable_value` = `total_taxable_value` − `total_customs_duty`.

**Evidence** [bill_of_entry_summary.py L10–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L10-L18) `execute`; [bill_of_entry_summary.py L40–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L40-L64) `get_data`; [bill_of_entry_summary.py L129–218](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L129-L218) `get_columns`

**Tests cited** `TestBillOfEntrySummary.test_single_invoice`

---

<a id="i-rpt-005"></a>

### I-RPT-005 · Keep one row per customs bill

`report` · trigger `report:Bill of Entry Summary` · applies to Bill of Entry · India-specific · confidence high

Require at least one Bill of Entry Item linked by parent and left join Purchase Invoice by the item's invoice reference. Group by bill name, concatenate distinct matching invoice names and take the maximum supplier across them. Unmatched invoices leave these fields null when none match.

**Conditions**

- The bill has item rows.

**Steps**

1. Concatenate invoice identifiers with a comma separator.

**Porting notes**

- The query requests neither an explicit sort nor a row limit. Concatenation order depends on the database.

**Evidence** [bill_of_entry_summary.py L40–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L40-L46) `get_data`; [bill_of_entry_summary.py L62–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L62-L64) `get_data`; [bill_of_entry_summary.py L82–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L82-L97) `update_purchase_invoice_query`

**Tests cited** `TestBillOfEntrySummary.test_single_invoice`, `TestBillOfEntrySummary.test_multiple_invoices_stay_one_row`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-006"></a>

### I-RPT-006 · List submitted payment journals

`report` · trigger `report:Bill of Entry Summary` · applies to Bill of Entry · India-specific · confidence high

Left join Journal Entry Account by bill name, Bill of Entry reference type and submitted child status. Within each bill concatenate distinct journal parent names with commas, retaining bills with no match and a null payment reference.

**Conditions**

- Only submitted reference rows contribute.

**Edge cases**

- Cancelling a journal removes its contribution. Embedded commas are not escaped by the report.

**Evidence** [bill_of_entry_summary.py L62–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L62-L64) `get_data`; [bill_of_entry_summary.py L67–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L67-L79) `update_journal_entry_for_payment`; [bill_of_entry_summary.py L82–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L82-L97) `update_purchase_invoice_query`

**Tests cited** `TestBillOfEntrySummary.test_single_invoice`, `TestBillOfEntrySummary.test_multiple_invoices_stay_one_row`, `TestBillOfEntrySummary.test_payment_journal_entry_is_reported`

---

<a id="i-rpt-007"></a>

### I-RPT-007 · Aggregate customs charges by exact account

`calculation` · trigger `report:Bill of Entry Summary` · applies to Bill of Entry · India-specific · confidence high

For returned bill names only, sum charges from India Compliance Taxes and Charges whose parent type is Bill of Entry. Group by parent, account head and GST tax type. Skip zero or missing totals and accumulate the rest into each bill using the unmodified account name as key.

**Conditions**

- With no data, return no account columns.
- Only truthy grouped amounts contribute.

**Steps**

1. Strip commas from a string prior value and treat missing or nonnumeric values as zero.
2. Add signed sums across types without rounding.

**Formula**

New account cell = floating prior cell + grouped `tax_amount`.

**Evidence** [bill_of_entry_summary.py L10–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L10-L18) `execute`; [bill_of_entry_summary.py L100–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L100-L126) `set_tax_amounts`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestBillOfEntrySummary.test_single_invoice`, `TestBillOfEntrySummary.test_multiple_invoices_stay_one_row`, `TestBillOfEntrySummary.test_similar_account_names_keep_their_own_amounts`

---

<a id="i-rpt-008"></a>

### I-RPT-008 · Order customs charge columns

`report` · trigger `report:Bill of Entry Summary` · applies to Bill of Entry · India-specific · confidence high

Classify an account as GST if any contributing group has a populated GST type. Insert these accounts first after customs duty, then the remaining non-GST accounts, before total taxes. Sort each set independently by lowercased name.

**Conditions**

- A charge group must have a nonzero total to introduce its account.

**Evidence** [bill_of_entry_summary.py L114–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L114-L126) `set_tax_amounts`; [bill_of_entry_summary.py L187–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L187-L216) `get_columns`

**Tests cited** `TestBillOfEntrySummary.test_single_invoice`, `TestBillOfEntrySummary.test_similar_account_names_keep_their_own_amounts`

---

<a id="i-rpt-009"></a>

### I-RPT-009 · Offer invoice filters by party

`defaulting` · trigger `client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The browser limits company choices to India and permits a blank voucher type, Sales Invoice or Purchase Invoice. It exposes the customer only for sales and the supplier only for purchases. Both dates are required and default to one month ago and today. A blank status exposes the option to include inapplicable invoices. The company filter is optional and has no default. The status choices are blank, Pending, Generated, Cancelled, Failed, Not Applicable and Pending Cancellation, and the checkbox for inapplicable invoices has no default, so it starts unchecked.

**Conditions**

- Party visibility follows the voucher type.
- A selected status hides `show_not_applicable`.

**Evidence** [e_invoice_summary.js L4–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.js#L4-L65) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-010"></a>

### I-RPT-010 · Highlight invoice outcomes

`report` · trigger `client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

After ordinary formatting the browser bolds Pending in orange and Generated or Submitted in green. Cancelled, Failed and Pending Cancellation appear bold red and Not Applicable appears bold grey. Other values retain their formatting.

**Conditions**

- Matching uses the formatted value regardless of column.

**Evidence** [e_invoice_summary.js L53–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.js#L53-L84) `<module>`

---

<a id="i-rpt-011"></a>

### I-RPT-011 · Gate electronic invoice reporting

`validation` · trigger `report:e-Invoice Summary` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Treat absent filters as empty and check cached GST Settings before preparing columns or rows. Only an enabled electronic invoicing switch lets the report proceed.

**Conditions**

- The switch is false.

**Settings**

- GST Settings `enable_e_invoice` defaults off and enables the report when selected.

**Refused when**

- When disabled, the report refuses to run and points to electronic invoicing in GST Settings.

**Evidence** [e_invoice_summary.py L14–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L14-L20) `execute`; [e_invoice_summary.py L23–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L23-L35) `validate_filters`; [gst_settings.json L260–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L260-L265) `<module>`

---

<a id="i-rpt-012"></a>

### I-RPT-012 · Validate invoice date bounds

`validation` · trigger `report:e-Invoice Summary` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

After the feature check, require both dates. Compare the bounds as provided and permit the same day at both ends.

**Conditions**

- One bound is missing or the start exceeds the end.

**Refused when**

- A missing bound prompts the user for both dates.
- A start later than the end triggers a date order error.

**Evidence** [e_invoice_summary.py L37–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L37-L43) `validate_filters`

---

<a id="i-rpt-013"></a>

### I-RPT-013 · Limit explicit invoice types

`validation` · trigger `report:e-Invoice Summary` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

A blank voucher choice leaves both types available. A populated choice must be Sales Invoice or Purchase Invoice.

**Conditions**

- The supplied voucher type is truthy and outside the allowed pair.

**Refused when**

- An unsupported voucher type stops the request and the user sees the allowed types.

**Evidence** [e_invoice_summary.py L45–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L45-L51) `validate_filters`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`

**Tests cited** `TestEInvoiceSummary.test_self_invoice_in_report_and_cards`

---

<a id="i-rpt-014"></a>

### I-RPT-014 · Respect report access and party scope

`permission` · trigger `report:e-Invoice Summary` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Visit Sales Invoice for Customer then Purchase Invoice for Supplier. Accept a type only if the type filter is absent, empty or matches, and either no party filters are populated or that type's party filter is populated. Check report permission on each survivor before fetching it. Combine permitted rows and sort by ascending posting date.

**Conditions**

- A selected voucher and the truthy party filters must permit the type.
- The user needs report permission for each included type.

**Refused when**

- Denied access to a specifically requested surviving type raises a permission error.

**Edge cases**

- With no requested type, silently skip denied types. Both populated parties allow both types subject to the other guards.

**Evidence** [e_invoice_summary.py L11–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L11-L11) `<module>`; [e_invoice_summary.py L54–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L54-L73) `get_data`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`

**Tests cited** `TestEInvoiceSummary.test_self_invoice_in_report_and_cards`

---

<a id="i-rpt-015"></a>

### I-RPT-015 · Select electronic invoice rows

`report` · trigger `report:e-Invoice Summary` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Use a permission-aware query for each allowed type. Require posting date within the inclusive bounds, a nonempty non-null electronic status, non-draft status and a zero out-of-scope flag. Apply exact company and corresponding party matches when supplied. A chosen status overrides the default exclusion of Not Applicable.

**Conditions**

- The type survives [I-RPT-014](/kb/rules/i-rpt-1/#i-rpt-014).
- `docstatus` differs from 0 and `is_out_of_scope_of_gst` equals 0.
- Without status, include Not Applicable only if `show_not_applicable` is truthy.

**Edge cases**

- A return flag of 1 displays Y and anything else N. Status 1 displays Submitted and other surviving statuses display Cancelled.

**Evidence** [e_invoice_summary.py L76–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L76-L117) `get_invoices`

**Tests cited** `TestEInvoiceSummary.test_generated_invoice_is_reported_with_its_log`, `TestEInvoiceSummary.test_status_filter`, `TestEInvoiceSummary.test_self_invoice_in_report_and_cards`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-016"></a>

### I-RPT-016 · Enrich invoice rows from acknowledgements

`report` · trigger `report:e-Invoice Summary` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

For each voucher type fetch e-Invoice Log names, acknowledgement numbers and times separately for all truthy invoice references (`irn`). Index logs by name and copy the two acknowledgement fields to each invoice, leaving them null on a miss. Move the name to the generic invoice field and also store it under the normalized voucher type key. Populate generic party and type fields using the already permission-filtered party value.

**Conditions**

- Skip the log query if no reference is present.

**Steps**

1. Normalize type keys by lowercasing and replacing spaces and hyphens with underscores.

**Porting notes**

- The log lookup uses `get_all`. Preserve party masking and avoid introducing duplicate column names into permission predicates.

**Evidence** [e_invoice_summary.py L76–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L76-L97) `get_invoices`; [e_invoice_summary.py L119–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L119-L146) `get_invoices`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`

**Tests cited** `TestEInvoiceSummary.test_generated_invoice_is_reported_with_its_log`, `TestEInvoiceSummary.test_self_invoice_in_report_and_cards`

---

<a id="i-rpt-017"></a>

### I-RPT-017 · Choose invoice links and currency

`report` · trigger `report:e-Invoice Summary` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

For one selected type use its own invoice link and the matching Customer or Supplier link. Otherwise show voucher type and dynamic invoice and party links. Surround them with posting date, electronic status, return indication, acknowledgement number and time labelled IST, IRN, base grand total and document status. Use the selected company's cached default currency or add a company column and resolve currency per row when no company is selected.

**Conditions**

- Column selection follows the company and voucher type filters.

**Evidence** [e_invoice_summary.py L11–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L11-L11) `<module>`; [e_invoice_summary.py L181–290](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L181-L290) `get_columns`

**Tests cited** `TestEInvoiceSummary.test_self_invoice_in_report_and_cards`

---

<a id="i-rpt-018"></a>

### I-RPT-018 · Count invoices and set dashboard drill-down

`calculation` · trigger `api:india_compliance.gst_india.report.e_invoice_summary.e_invoice_summary.get_e_invoice_count` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Parse JSON or accept a filter mapping, falling back to empty. For each report-permitted sales or purchase type use the permission-aware list query with exactly those filters, no requested ordering and one aggregate result containing count and extreme posting dates. Return an integer total with a route to e-Invoice Summary and status taken from `einvoice_status`. Add the earliest and latest dates across nonempty groups only.

**Conditions**

- Skip types without report permission.
- Only nonzero counts contribute date bounds.

**Steps**

1. The pending card selects Pending, submitted and in-scope invoices.
2. The cancellation card selects Pending Cancellation, cancelled and in-scope invoices with a populated IRN.

**Edge cases**

- No matching invoices yields zero and no date bounds. The method adds no report-specific date or feature checks.

**Formula**

Card value = sum of permitted type counts. Route bounds = minimum and maximum counted posting dates.

**Evidence** [e_invoice_summary.py L149–178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L149-L178) `get_e_invoice_count`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`; [pending_e_invoices.json L7–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/number_card/pending_e_invoices/pending_e_invoices.json#L7-L16) `<module>`; [invoice_cancelled_but_not_e_invoice.json L7–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/number_card/invoice_cancelled_but_not_e_invoice/invoice_cancelled_but_not_e_invoice.json#L7-L15) `<module>`

**Tests cited** `TestEInvoiceSummary.test_self_invoice_in_report_and_cards`

---

<a id="i-rpt-019"></a>

### I-RPT-019 · Default account analysis to sales

`defaulting` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

Require a non-group Indian company, a date range and Sales or Purchase. Default to the user's company, the previous calendar month and Sales. Request company GSTIN suggestions under [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020). On company change clear the GSTIN if different, otherwise refresh unless automatic refresh is suppressed.

**Conditions**

- A company change invokes the dependent filter handler.

**Evidence** [gst_account_wise_summary.js L4–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.js#L4-L49) `<module>`; [utils.js L135–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L135-L148) `<module>`; [utils.js L160–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L160-L169) `<module>`; [utils.js L610–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L620) `<module>`

---

<a id="i-rpt-020"></a>

### I-RPT-020 · Resolve registration choices

`permission` · trigger `client` · applies to Company, Address · India-specific · confidence high

With no company, the query builder warns to select one and returns no query. Otherwise check permission on the company and fetch distinct populated GSTINs from its linked addresses. Prepend the company registration if populated and absent. The default includes distributors.

**Conditions**

- The party link type defaults to Company.
- If `exclude_isd` is true, exclude distributor addresses and do not prepend a distributor default.

**Refused when**

- Missing access to the selected party stops the registration lookup with a permission error.

**Evidence** [gst_account_wise_summary.js L23–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.js#L23-L31) `<module>`; [utils.js L135–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L135-L157) `<module>`; [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `get_gstin_list`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`

---

<a id="i-rpt-021"></a>

### I-RPT-021 · Choose account analysis vouchers

`report` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

Unpack the date range directly into start and end. Sales uses Sales Invoice and selects the billing address GSTIN field. Every other choice processes Purchase Invoice then Bill of Entry and selects the supplier GSTIN field. These field choices do not add a party restriction. Apply the common criteria to each query including the journal adjustment.

**Conditions**

- Require submitted status, exact company, inclusive posting dates and exact company GSTIN if supplied.
- Except for bills, require `is_opening` equal to No.
- Except for journals and bills, require `is_out_of_scope_of_gst` equal to 0.

**Edge cases**

- There is no fallback date pair when unpacking fails.

**Evidence** [gst_account_wise_summary.py L14–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L14-L24) `execute`; [gst_account_wise_summary.py L197–213](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L197-L213) `AccountWiseSummary.get_invoices`; [gst_account_wise_summary.py L320–336](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L320-L336) `AccountWiseSummary.get_query_with_common_filters`

**Tests cited** `TestGSTAccountWiseSummary.test_import_of_goods_itc_from_boe`, `TestGSTAccountWiseSummary.test_out_of_scope_invoices_left_out`, `TestGSTAccountWiseSummary.test_itc_reversal_reduces_purchase_itc`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-022"></a>

### I-RPT-022 · Assemble account analysis documents

`report` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

For each type gather charges first and items second, appending each to its parent's list and creating both lists on first sight. Invoice charges come from the corresponding sales or purchase tax table joined by name and parent type, ordered by increasing child index. Read account, tax amount, discounted base charge, GST type, charge type and withholding marker, plus the add or deduct choice only on purchases.

**Conditions**

- Use [I-RPT-021](/kb/rules/i-rpt-1/#i-rpt-021) for header eligibility.
- Bills contribute no charge rows.

**Edge cases**

- A charge alone can create a group. Identical names across types share a group and keep the first type.
- The purchase bill-applicability exclusion affects the item path alone. Charges from such a purchase can still form a document without items.

**Evidence** [gst_account_wise_summary.py L197–213](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L197-L213) `AccountWiseSummary.get_invoices`; [gst_account_wise_summary.py L215–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L215-L249) `AccountWiseSummary.get_taxes_for_docs`; [gst_account_wise_summary.py L339–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L339-L353) `compile_docs`; [gst_account_wise_summary.py L277–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L277-L286) `AccountWiseSummary.get_items_for_docs`

---

<a id="i-rpt-023"></a>

### I-RPT-023 · Compute account analysis item inputs

`calculation` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

Join matching item children by parent and parent type. Read identity, item code, name, quantity, expense account, taxable value and base net amount. For bills require a matching Purchase Invoice Item through `pi_detail`, take its expense account and use bill item taxable value as base net. For purchase invoices mark the item ineligible when its flag equals 1 or the header records the place-of-supply restriction, otherwise eligible.

**Conditions**

- Apply [I-RPT-021](/kb/rules/i-rpt-1/#i-rpt-021).
- Only purchase invoice items require `is_boe_applicable` equal to 0.
- Sales and bill queries project no ineligibility flag.

**Formula**

Tax rate and tax amount each sum their CGST, SGST and IGST components. Cess adds ordinary and non-ad-valorem amounts.

**Evidence** [gst_account_wise_summary.py L251–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L251-L288) `AccountWiseSummary.get_items_for_docs`; [gst_account_wise_summary.py L290–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L290-L317) `AccountWiseSummary.get_items_for_boe_docs`

**Tests cited** `TestGSTAccountWiseSummary.test_import_of_goods_itc_from_boe`, `TestGSTAccountWiseSummary.test_out_of_scope_invoices_left_out`

---

<a id="i-rpt-024"></a>

### I-RPT-024 · Accumulate expense account credit

`calculation` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

Start floating account accumulators at zero and preserve first encounter order. Add each item's base net amount and calculated tax to the expense account's amount and total credit. Only when the ineligibility marker is false or absent add that tax to availed credit and the base net to the document's eligible amount. The result has an account name and three plain floating-point columns for total amount, total credit and availed credit. The same columns are filled for sales, where the two credit columns therefore show tax on outward supplies. After the account rows, a purchase run can append one separate reversal adjustment row, as [I-RPT-029](/kb/rules/i-rpt-1/#i-rpt-029) describes.

**Conditions**

- Process items assembled under [I-RPT-022](/kb/rules/i-rpt-1/#i-rpt-022) and [I-RPT-023](/kb/rules/i-rpt-1/#i-rpt-023).
- All items contribute to document net amount regardless of eligibility.

**Edge cases**

- No condition looks at reverse charge, so tax on reverse charge items is counted like any other item tax. Items without an expense account are pooled in one row with no account name.

**Formula**

Item credit = `base_net_amount` × (`tax_rate` / 100) + `cess_amount`. No rounding is applied.

**Evidence** [gst_account_wise_summary.py L32–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L32-L58) `AccountWiseSummary.get_columns`; [gst_account_wise_summary.py L60–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L60-L86) `AccountWiseSummary.get_data`; [gst_account_wise_summary.py L100–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L100-L105) `AccountWiseSummary.get_data`

**Tests cited** `TestGSTAccountWiseSummary.test_import_of_goods_itc_from_boe`, `TestGSTAccountWiseSummary.test_out_of_scope_invoices_left_out`

---

<a id="i-rpt-025"></a>

### I-RPT-025 · Derive charge allocation ratios

`calculation` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

Reset all four document accumulators before processing its items. For invoices accumulate taxable value less net and reported tax less calculated item credit. Bills skip both differences. Compute allocation ratios once per document, including signed values.

**Conditions**

- Use the eligible base from [I-RPT-024](/kb/rules/i-rpt-1/#i-rpt-024).
- A zero denominator yields zero for that ratio.

**Edge cases**

- The reported tax component excludes cess while the calculated net tax includes it. This difference feeds the extra tax numerator.

**Formula**

Tax ratio = sum of (`tax_amount` − item credit) / sum of (`taxable_value` − net). Eligibility ratio = eligible net / all net.

**Evidence** [gst_account_wise_summary.py L64–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L64-L98) `AccountWiseSummary.get_data`; [gst_account_wise_summary.py L271–274](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L271-L274) `AccountWiseSummary.get_items_for_docs`

---

<a id="i-rpt-026"></a>

### I-RPT-026 · Split charges at the first GST line

`report` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

Scan charges by child index. Any central, state, integrated, cess or non-ad-valorem cess marker, including its reverse charge and refund variants, permanently switches subsequent charges to the after-tax list and is itself skipped. Keep remaining qualifying rows before or after that boundary.

**Conditions**

- Exclude withholding rows and false discounted base amounts after checking for the GST boundary.

**Edge cases**

- If no GST marker occurs, every retained charge is before tax.

**Evidence** [gst_account_wise_summary.py L107–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L107-L123) `AccountWiseSummary.allocate_additional_charges`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`; [gst_account_wise_summary.py L215–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L215-L249) `AccountWiseSummary.get_taxes_for_docs`

---

<a id="i-rpt-027"></a>

### I-RPT-027 · Sign additional charges

`calculation` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

For either list add each discounted base charge to the summary amount for its own account head. Reverse the sign only for Deduct. An absent direction defaults to Add.

**Conditions**

- The charge survives [I-RPT-026](/kb/rules/i-rpt-1/#i-rpt-026).

**Formula**

Account increment = `base_tax_amount_after_discount_amount` × (−1 for Deduct, otherwise unity).

**Evidence** [gst_account_wise_summary.py L125–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L125-L136) `AccountWiseSummary.allocate_additional_charges._append_charges`; [gst_account_wise_summary.py L139–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L139-L155) `AccountWiseSummary.allocate_additional_charges`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-028"></a>

### I-RPT-028 · Assign charge credit and residual

`calculation` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

Allocate the document's extra tax across charges before GST in sequence. Subtract each ordinary allocation from the running remainder and give the last charge the entire remaining balance. Add each allocation to total credit and its eligible share to availed credit. Later charges affect amount alone.

**Conditions**

- Only the before-tax list receives credit.
- An empty list leaves any residual unassigned.

**Edge cases**

- The last charge before the first GST line receives whatever extra tax is left even when the tax ratio is zero because the value difference is zero, so it also absorbs any floating-point residue.

**Formula**

Nonfinal allocation = signed charge × tax ratio. Final allocation = remaining extra tax. Availed increment = allocation × eligibility ratio from [I-RPT-025](/kb/rules/i-rpt-1/#i-rpt-025), without rounding.

**Evidence** [gst_account_wise_summary.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L95-L98) `AccountWiseSummary.get_data`; [gst_account_wise_summary.py L138–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L138-L155) `AccountWiseSummary.allocate_additional_charges`

---

<a id="i-rpt-029"></a>

### I-RPT-029 · Offset credit reversed by journal

`calculation` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

For Purchase only join qualifying Reversal Of ITC journals to account children by parent under [I-RPT-021](/kb/rules/i-rpt-1/#i-rpt-021). Sum account-currency credit less debit for ordinary central, state, integrated and both cess tax types, counting other rows as zero. Append a separate adjustment with zero amount and total credit and negate the aggregate for availed credit.

**Conditions**

- Only a truthy aggregate produces a row.
- Sales and unspecified voucher types skip the query.

**Formula**

Availed adjustment = −Σ(credit in account currency − debit in account currency).

**Evidence** [gst_account_wise_summary.py L100–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L100-L105) `AccountWiseSummary.get_data`; [gst_account_wise_summary.py L157–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L157-L193) `AccountWiseSummary.get_ineligible_itc_from_je`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `TestGSTAccountWiseSummary.test_itc_reversal_reduces_purchase_itc`

---

<a id="i-rpt-030"></a>

### I-RPT-030 · Set advance detail filters

`defaulting` · trigger `client` · applies to Payment Entry, GL Entry · India-specific · confidence high

Require an Indian company and end date, initially the user's company and today. Allow an optional customer and restrict account choices to non-group receivables of that company. Period and summary switches both start off.

**Conditions**

- Only period mode exposes the optional start date, initially one month before today.

**Evidence** [gst_advance_detail.js L4–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.js#L4-L70) `<module>`

---

<a id="i-rpt-031"></a>

### I-RPT-031 · Resolve output tax accounts

`validation` · trigger `report:GST Advance Detail` · applies to Payment Entry, GL Entry · India-specific · confidence high

Bind Payment Entry, Payment Entry Reference and GL Entry. Take the first cached GST Settings account row matching company and Output and retain populated central, state, integrated, cess and non-ad-valorem cess accounts. An empty returned mapping or all blank values yields an empty list.

**Conditions**

- The lookup uses its default throwing mode and requests Output.

**Settings**

- GST Settings `gst_accounts` supplies the output ledger scope.

**Refused when**

- Without company the lookup asks for one and stops.
- A missing Output configuration raises a missing-record error identifying company and account type.

**Evidence** [gst_advance_detail.py L16–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L16-L18) `execute`; [gst_advance_detail.py L22–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L22-L28) `GSTAdvanceDetail.__init__`; [gst_advance_detail.py L233–239](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L233-L239) `get_gst_accounts`; [__init__.py L785–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L815) `get_gst_accounts_by_type`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`

---

<a id="i-rpt-032"></a>

### I-RPT-032 · Scope advance ledger activity

`report` · trigger `report:GST Advance Detail` · applies to Payment Entry, GL Entry · India-specific · confidence high

Join GL Entry to Payment Entry by voucher number. Keep uncancelled Payment Entry postings for the selected company on accounts from [I-RPT-031](/kb/rules/i-rpt-1/#i-rpt-031). Apply exact optional customer to party and account to the payment's source account. A populated end date always caps the ledger posting date inclusively.

**Conditions**

- Both `show_for_period` and `from_date` must be truthy to apply an inclusive lower date bound.
- Otherwise require `unallocated_amount` strictly positive with null treated as zero.

**Steps**

1. Parse each applicable date before testing it. Compare the optional account against `paid_from`.

**Edge cases**

- Period mode with a start date also admits fully allocated payments. No payment status or party type predicate is added.
- Outside period mode the unallocated test uses the payment's present unallocated amount, not its value on the end date, so a payment fully allocated later disappears from a report run for an earlier date.

**Porting notes**

- The query is built directly, without row permission conditions; only the framework filtering of [I-RPT-168](/kb/rules/i-rpt-2/#i-rpt-168) applies.

**Evidence** [gst_advance_detail.py L186–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L186-L206) `GSTAdvanceDetail.get_query`; [gst_advance_detail.py L208–230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L208-L230) `GSTAdvanceDetail.get_conditions`

---

<a id="i-rpt-033"></a>

### I-RPT-033 · Measure paid advances

`calculation` · trigger `report:GST Advance Detail` · applies to Payment Entry, GL Entry · India-specific · confidence high

From [I-RPT-032](/kb/rules/i-rpt-1/#i-rpt-032) keep positive account-currency credits and group by voucher number. Show payment, posting date, party as customer, party name and place of supply. Take the payment's base paid amount once, set allocated amount to zero and leave both against fields blank.

**Conditions**

- Credit in account currency must exceed zero.

**Edge cases**

- The tax sums are taken in account currency and no exchange rate is applied to them, although their columns are labelled with the company currency. The posting date of a group is not aggregated, so one of its ledger rows supplies it.

**Formula**

GST paid = sum of account-currency credits. GST allocated = sum of account-currency debits in the same group.

**Evidence** [gst_advance_detail.py L151–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L151-L162) `GSTAdvanceDetail.get_paid_entries`; [gst_advance_detail.py L186–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L186-L206) `GSTAdvanceDetail.get_query`

---

<a id="i-rpt-034"></a>

### I-RPT-034 · Convert allocated advances

`calculation` · trigger `report:GST Advance Detail` · applies to Payment Entry, GL Entry · India-specific · confidence medium

From [I-RPT-032](/kb/rules/i-rpt-1/#i-rpt-032) keep positive account-currency debits having a Payment Entry Reference whose row `name` equals `voucher_detail_no`. Use that reference's target type and name. Sum account-currency credits as GST paid and debits as GST allocated, reporting base paid only for a positive credit and zero otherwise.

**Conditions**

- Group by voucher detail in ordinary mode or voucher number when `show_summary` is true.
- Receive uses the source exchange rate and every other direction uses the target rate.

**Edge cases**

- In summary mode one query row per payment carries the reference amount of only one of its allocations, while the tax sum covers all of them, so the allocated amount can be understated for a payment with several references.

**Porting notes**

- The converted reference amount is selected without aggregation even when grouped by payment.

**Open questions**

- Which reference amount survives a multi-reference payment on the target database, and will strict grouping reject the query?

**Formula**

Company-currency allocation = reference `allocated_amount` × party-side exchange rate without explicit rounding.

**Evidence** [gst_advance_detail.py L164–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L164-L184) `GSTAdvanceDetail.get_allocated_entries`; [gst_advance_detail.py L186–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L186-L206) `GSTAdvanceDetail.get_query`; [payment_entry.py L489–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L489-L494) `get_payment_exchange_rate`; [gst_advance_detail.py L22–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L22-L28) `GSTAdvanceDetail.__init__`

---

<a id="i-rpt-035"></a>

### I-RPT-035 · Present detail or one advance per payment

`calculation` · trigger `report:GST Advance Detail` · applies to Payment Entry, GL Entry · India-specific · confidence high

Append allocation groups after paid groups and sort stably by descending payment name. Display all four amounts in the company's cached default currency. Detail keeps every row. Summary removes the columns for posting date and target voucher, retains the hidden target type and keeps the first row's other metadata for each payment.

**Conditions**

- Only `show_summary` triggers the second aggregation.

**Steps**

1. Seed each amount with zero on the first row for a payment.
2. Strip commas, use floating values and substitute zero on nulls or conversion failure, without rounding.

**Formula**

For each payment, each of `paid_amount`, `gst_paid`, `allocated_amount` and `gst_allocated` equals the sum of that field over its returned groups.

**Evidence** [gst_advance_detail.py L30–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L30-L118) `GSTAdvanceDetail.get_columns`; [gst_advance_detail.py L120–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L120-L132) `GSTAdvanceDetail.get_data`; [gst_advance_detail.py L134–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L134-L149) `GSTAdvanceDetail.get_summary_data`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="i-rpt-036"></a>

### I-RPT-036 · Initialize balance filters

`defaulting` · trigger `client` · applies to GL Entry · India-specific · confidence high

Require a company, propose the user's default and propose the previous calendar month. Offer a finance book and company-filtered cost center and project multiselects. Hide registration and start date in summary mode on load and on toggles, refreshing on toggle. Load registration options per [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020) on load and company change. The filter definitions do not make either date mandatory, and summary mode leaves the end date visible. The company choices are not restricted by country.

**Conditions**

- Discard a response if the company changed during the request.
- Keep a valid selection, otherwise select a sole option or clear the value.

**Edge cases**

- An unchanged selection refreshes on company change but skips the extra refresh on load.

**Evidence** [gst_balance.js L5–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.js#L5-L91) `<module>`; [utils.js L171–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L171-L193) `<module>`; [utils.js L610–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L620) `<module>`

---

<a id="i-rpt-037"></a>

### I-RPT-037 · Insert extra accounting dimensions

`report` · trigger `client` · applies to GL Entry · India-specific · confidence high

Fetch enabled accounting dimensions for the user and insert a document-specific multiselect at index 4 for each field absent from the filter list. Repeated insertion at that index reverses the newly added order. The report uses the dimension list and ignores the returned company defaults.

**Conditions**

- Existing fields are skipped.

**Refused when**

- The company list lookup can deny dimension loading when the user lacks company access.

**Evidence** [gst_balance.js L85–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.js#L85-L85) `<module>`; [utils.js L332–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L332-L356) `<module>`; [accounting_dimension.py L349–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L353) `get_dimensions`; [accounting_dimension.py L386–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L386-L396) `get_dimensions_for_user`

---

<a id="i-rpt-038"></a>

### I-RPT-038 · Check company access and find balance accounts

`permission` · trigger `report:GST Balance` · applies to GL Entry · India-specific · confidence high

Before construction test GL Entry read permission using a new local document scoped to the supplied company. After filter validation collect every populated central, state, integrated and both cess accounts from all cached settings rows for that company in encounter order. Build columns even when the account list is empty, then return those columns and no data in that case.

**Conditions**

- The permission helper bypasses an absent company, which validation rejects.
- An empty account list bypasses both balance modes.

**Settings**

- GST Settings `gst_accounts` determines the included accounts, retaining repeated names.

**Refused when**

- A denied read stops the report with a company access error.
- A missing company is refused before account retrieval and requires company selection.

**Edge cases**

- With accounts the response includes a third message slot even when empty. Without accounts the response has only columns and an empty list.

**Evidence** [gst_balance.py L30–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L30-L37) `execute`; [gst_balance.py L90–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L90-L96) `GSTBalanceReport.__init__`; [__init__.py L299–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L312) `validate_company_access`; [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `get_all_gst_accounts`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`; [gst_balance.py L45–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L45-L53) `execute`

**Tests cited** `TestGSTBalance.test_company_without_gst_accounts_returns_no_rows`

---

<a id="i-rpt-039"></a>

### I-RPT-039 · Require balance inputs

`validation` · trigger `report:GST Balance` · applies to GL Entry · India-specific · confidence high

Require company first, then the start date in trial mode, then the end date in either mode. Summary accepts an absent start.

**Conditions**

- The company or end date is missing, or `show_summary` is false and the start is missing.

**Refused when**

- Missing company prompts company selection.
- Trial mode without a start prompts start date selection.
- An absent end prompts end date selection.

**Evidence** [gst_balance.py L90–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L90-L92) `GSTBalanceReport.__init__`; [gst_balance.py L112–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L112-L120) `GSTBalanceReport.validate_filters`

---

<a id="i-rpt-040"></a>

### I-RPT-040 · Compare trial dates only

`validation` · trigger `report:GST Balance` · applies to GL Entry · India-specific · confidence high

In trial mode reject a start later than the end and allow equality. Summary ignores this comparison even if a hidden start is supplied.

**Conditions**

- Summary is off and the start exceeds the end.

**Refused when**

- An inverted trial period stops the report with a date order error.

**Evidence** [gst_balance.py L122–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L122-L123) `GSTBalanceReport.validate_filters`

**Tests cited** `TestGSTBalance.test_from_date_checked_only_where_it_is_shown`

---

<a id="i-rpt-041"></a>

### I-RPT-041 · Expand tree dimension selections

`report` · trigger `report:GST Balance` · applies to GL Entry · India-specific · confidence high

Copy enabled dimensions from the database value cache and append Cost Center and Project. For each populated filter whose cached document type is a tree, treat a string as one selection and replace each selection by itself and descendants. Use inclusive left and right nested-set boundaries ordered by left boundary and concatenate without deduplication. Keep non-tree selections unchanged.

**Conditions**

- Each populated dimension adds a membership test.
- The finance book must be null, empty or equal to the selected book as text.

**Edge cases**

- With no finance book selected only empty and null books qualify.
- A selected value of a tree dimension that has no record makes reading its bounds fail.

**Porting notes**

- The tree query reads bounds separately for every selection.

**Evidence** [gst_balance.py L96–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L96-L110) `GSTBalanceReport.__init__`; [gst_balance.py L125–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L125-L133) `GSTBalanceReport.update_child_filters`; [gst_balance.py L323–336](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L323-L336) `GSTBalanceReport.prepare_conditions`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [accounting_dimension.py L335–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L335-L346) `get_dimension_with_children`

---

<a id="i-rpt-042"></a>

### I-RPT-042 · Group permitted ledger rows and warn

`report` · trigger `report:GST Balance` · applies to GL Entry · India-specific · confidence high

Apply row permissions, zero cancellation flag, selected company, configured account membership, [I-RPT-041](/kb/rules/i-rpt-1/#i-rpt-041) and the mode's date predicates. Sum debit and credit separately by account and company registration. If any group lacks a registration, latch a warning for this report before further filtering. Return a red accuracy warning directing the user to repair registrations, or no message when all groups have registrations.

**Conditions**

- At least one configured account exists.
- Either opening or activity can trigger the warning in trial mode.

**Edge cases**

- Unregistered groups do not prevent results, even for a selected registration.

**Formula**

Each account and GSTIN group totals `debit` and `credit` independently.

**Evidence** [gst_balance.py L30–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L30-L53) `execute`; [gst_balance.py L93–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L93-L95) `GSTBalanceReport.__init__`; [gst_balance.py L293–298](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L293-L298) `GSTBalanceReport.get_gl_rows`; [gst_balance.py L300–321](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L300-L321) `GSTBalanceReport.get_gl_query`

**Tests cited** `TestGSTBalance.test_missing_company_gstin_warns_without_blocking`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-043"></a>

### I-RPT-043 · Split opening balances and period activity

`calculation` · trigger `report:GST Balance` · applies to GL Entry · India-specific · confidence high

In trial mode take all postings before the start plus in-period postings marked opening Yes for the opening calculation. Take only in-period postings marked No for activity. Include both period endpoints. Within each set skip mismatched registrations only if a company GSTIN is selected and accumulate both sides by account from zero.

**Conditions**

- Use the grouped ledger data from [I-RPT-042](/kb/rules/i-rpt-1/#i-rpt-042).
- A missing account balance supplies zero on each side.

**Formula**

Opening net = opening debit sum − opening credit sum. Display max(net, 0) as opening debit and max(−net, 0) as opening credit.

**Evidence** [gst_balance.py L39–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L39-L43) `execute`; [gst_balance.py L216–219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L216-L219) `GSTBalanceReport.get_trial_balance_data`; [gst_balance.py L220–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L220-L227) `GSTBalanceReport.get_trial_balance_data._process_opening_balance`; [gst_balance.py L272–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L272-L279) `GSTBalanceReport.get_transactions`; [gst_balance.py L281–291](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L281-L291) `GSTBalanceReport.get_opening_balance`; [gst_balance.py L338–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L338-L348) `GSTBalanceReport.get_account_wise_dict`

**Tests cited** `TestGSTBalance.test_trial_balance_reports_the_invoice_tax`, `TestGSTBalance.test_balances_are_split_by_company_gstin`, `TestGSTBalance.test_missing_company_gstin_warns_without_blocking`

---

<a id="i-rpt-044"></a>

### I-RPT-044 · Close the trial balance by account

`calculation` · trigger `report:GST Balance` · applies to GL Entry · India-specific · confidence high

In trial mode emit one row per distinct configured account in first occurrence order, including unused accounts. Show opening sides and period debit and credit with absent amounts zero. Put a positive closing balance on debit and otherwise its magnitude on credit, leaving the opposite column zero.

**Conditions**

- Summary is off and configured accounts exist.

**Formula**

Closing balance = opening debit + period debit − opening credit − period credit, in cached company default currency without further rounding.

**Evidence** [gst_balance.py L135–189](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L135-L189) `GSTBalanceReport.get_columns`; [gst_balance.py L229–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L229-L253) `GSTBalanceReport.get_trial_balance_data`

**Tests cited** `TestGSTBalance.test_trial_balance_reports_the_invoice_tax`, `TestGSTBalance.test_balances_are_split_by_company_gstin`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-045"></a>

### I-RPT-045 · Pivot cumulative balances by registration

`calculation` · trigger `report:GST Balance` · applies to GL Entry · India-specific · confidence high

In summary mode create one company-currency column per registration returned by [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020) after the account link. Query through the end date inclusive without a lower bound, opening exclusion or selected GSTIN restriction. For each configured account occurrence populate each listed registration from its group and use zero for a missing pair.

**Conditions**

- Summary is enabled.
- Without registrations return no data after fetching ledger groups.

**Steps**

1. Name each currency field with the `gstin_` prefix followed by the registration value.

**Edge cases**

- Unlisted and missing registrations have no column. Repeated configured accounts can repeat rows.

**Formula**

Registration cell = grouped debit − grouped credit, retaining negative values.

**Evidence** [gst_balance.py L39–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L39-L43) `execute`; [gst_balance.py L135–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L135-L139) `GSTBalanceReport.get_columns`; [gst_balance.py L191–214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L191-L214) `GSTBalanceReport.get_columns`; [gst_balance.py L255–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L255-L270) `GSTBalanceReport.get_summary_data`

**Tests cited** `TestGSTBalance.test_summary_mode`, `TestGSTBalance.test_from_date_checked_only_where_it_is_shown`, `TestGSTBalance.test_balances_are_split_by_company_gstin`, `TestGSTBalance.test_missing_company_gstin_warns_without_blocking`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-046"></a>

### I-RPT-046 · Detect missing GSTINs and unlock repairs

`state` · trigger `api:india_compliance.gst_india.report.gst_balance.gst_balance.get_pending_voucher_types` · applies to GL Entry · India-specific · confidence high

On POST check company GL Entry read access as in [I-RPT-038](/kb/rules/i-rpt-1/#i-rpt-038). Return two empty lists without configured accounts. Otherwise collect distinct voucher types from uncancelled ledger rows with unset company GSTIN on those accounts, without a separate company, date or user-row predicate. Return types and accounts in that order.

**Conditions**

- Only a nonempty pending type list triggers a metadata write.
- Only matching Custom Field records for `company_gstin` with `allow_on_submit` off change.

**Steps**

1. Enable editing after submission for the pending types without changing modification timestamps.
2. Clear each affected document type cache. Do nothing if no fields match.

**Refused when**

- Denied ledger access raises a company permission error.
- Without a company the account lookup stops and asks for company selection.

**Porting notes**

- A lookup can change site-wide metadata before the user confirms repair.

**Evidence** [gst_balance.py L56–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L56-L68) `get_pending_voucher_types`; [__init__.py L299–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L312) `validate_company_access`; [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `get_all_gst_accounts`; [update_company_gstin.py L159–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L159-L169) `get_pending_voucher_types`; [update_company_gstin.py L172–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L172-L183) `toggle_allow_on_submit`

---

<a id="i-rpt-047"></a>

### I-RPT-047 · Authorize registration repair

`permission` · trigger `api:india_compliance.gst_india.report.gst_balance.gst_balance.update_company_gstin` · applies to GL Entry · India-specific · confidence high

On POST consider just the named company if truthy, otherwise all companies with country India. Test Journal Entry write access on a new local document per company without throwing on individual denials. Pass only authorized companies to the repair and return the names skipped for lack of write access, omitting denied companies the user cannot read. The repair itself is described in [I-RPT-048](/kb/rules/i-rpt-1/#i-rpt-048), [I-RPT-049](/kb/rules/i-rpt-1/#i-rpt-049) and [I-RPT-050](/kb/rules/i-rpt-1/#i-rpt-050).

**Conditions**

- A denied company must be readable to appear in the skipped list.
- At least one allowed company is required.

**Refused when**

- When none qualify, refuse the repair with a permission error about updating company registration.

**Edge cases**

- An explicitly supplied company does not pass through the India country filter.

**Evidence** [gst_balance.py L71–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L71-L86) `update_company_gstin`; [update_company_gstin.py L34–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L34-L35) `get_indian_companies`; [__init__.py L299–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L305) `validate_company_access`

---

<a id="i-rpt-048"></a>

### I-RPT-048 · Fill missing journal registrations

`state` · trigger `called-by:update_company_gstin` · applies to Journal Entry · India-specific · confidence high

Pool configured GST accounts across authorized companies. Per company select submitted Journal Entries using any pooled account and lacking a company registration. If matches exist, take the first registration from [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020) and set it directly on all matching names. Multiple registrations produce a console warning but the first is still used. The registration list starts with the company record's own registration only when no linked address carries it; otherwise the order is that of the address query. Addresses of input service distributors are not excluded here.

**Conditions**

- The caller has passed the authorization in [I-RPT-047](/kb/rules/i-rpt-1/#i-rpt-047).
- Skip companies with no matching journals or no available registration.

**Porting notes**

- Bulk updates bypass document save events. Registration ordering matters for multi-registration companies.

**Evidence** [gst_balance.py L85–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L85-L86) `update_company_gstin`; [update_company_gstin.py L21–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L21-L31) `execute`; [update_company_gstin.py L38–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L38-L47) `get_gst_accounts`; [update_company_gstin.py L63–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L63-L89) `update_gstin_for_je`; [update_company_gstin.py L92–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L92-L94) `_update_gstins_for_je`; [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `get_gstin_list`

---

<a id="i-rpt-049"></a>

### I-RPT-049 · Propagate voucher registrations in committed batches

`state` · trigger `called-by:update_company_gstin` · applies to GL Entry · India-specific · confidence high

After journal repair find pending types as in [I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046) across pooled accounts. For each type repeatedly join ledger rows to vouchers by type and number, taking up to 100000 rows without specified order. Require a pooled account, null or empty ledger registration and nonempty voucher registration. Group ledger names by voucher registration, directly assign that value and commit each batch.

**Conditions**

- The caller has passed the authorization in [I-RPT-047](/kb/rules/i-rpt-1/#i-rpt-047).
- Stop each type on empty results or a fetch exception. Skip propagation if no types are pending.

**Edge cases**

- Batch retrieval does not repeat the cancellation check. Fetch errors are collected by type for a console warning.

**Porting notes**

- Commits allow partial progress. Updates by name do not recheck for concurrent corrections.

**Evidence** [gst_balance.py L85–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L85-L86) `update_company_gstin`; [update_company_gstin.py L21–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L21-L31) `execute`; [update_company_gstin.py L97–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L97-L120) `update_gl_entries`; [update_company_gstin.py L123–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L123-L140) `fetch_gl_entries`; [update_company_gstin.py L143–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L143-L148) `get_gstin_wise_vouchers`; [update_company_gstin.py L151–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L151-L156) `_update_gl_entries`; [update_company_gstin.py L159–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L159-L169) `get_pending_voucher_types`

---

<a id="i-rpt-050"></a>

### I-RPT-050 · Relock registration fields after global verification

`state` · trigger `called-by:update_company_gstin` · applies to Custom Field · India-specific · confidence high

After propagation recompute pending types across all Indian companies, including companies outside the requested repair. If any remain, enable submitted edits for those types as in [I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046). Otherwise disable submitted edits for every enabled custom company registration field. The report API returns skipped companies regardless of the verification result.

**Conditions**

- Only fields currently in the opposite state change.
- No matched field means no cache clearing.

**Steps**

1. Leave modification timestamps untouched.
2. Clear affected type caches after writing.

**Evidence** [gst_balance.py L85–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L85-L86) `update_company_gstin`; [update_company_gstin.py L21–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L21-L35) `execute`; [update_company_gstin.py L38–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L38-L47) `get_gst_accounts`; [update_company_gstin.py L50–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L50-L60) `verify_gstin_update`; [update_company_gstin.py L172–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L172-L183) `toggle_allow_on_submit`

---

<a id="i-rpt-051"></a>

### I-RPT-051 · Guide manual registration fixes

`report` · trigger `client` · applies to GL Entry · India-specific · confidence high

The update action freezes the screen during [I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046) for the selected company. If no types return, display a green completion indication and stop. Otherwise retain the accounts and show links for manual corrections before offering the repair dialog.

**Conditions**

- Each link targets submitted documents of its type with missing company GSTIN and an account in the saved list.

**Edge cases**

- Journal Entry links filter `account`, others `account_head`. The route adds no company filter.

**Evidence** [gst_balance.js L78–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.js#L78-L83) `<module>`; [gst_balance.js L93–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.js#L93-L129) `<module>`; [gst_balance.js L178–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.js#L178-L210) `<module>`

---

<a id="i-rpt-052"></a>

### I-RPT-052 · Submit the repair scope

`integration` · trigger `client` · applies to GL Entry · India-specific · confidence high

The primary action closes the warning and opens a scope dialog. Unless all companies is checked, show and require a company initialized from the report. Send that name or an empty argument mapping for all companies to [I-RPT-047](/kb/rules/i-rpt-1/#i-rpt-047) with the screen frozen.

**Conditions**

- On successful response close the dialog and refresh the report.

**Steps**

1. If names were skipped, HTML-escape them and show the permission warning.
2. Otherwise show a green success indication.

**Evidence** [gst_balance.js L117–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.js#L117-L176) `<module>`

---

<a id="i-rpt-053"></a>

### I-RPT-053 · Default job work to the previous half year

`defaulting` · trigger `client` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Offer the user's default company with Indian company choices and optional registration suggestions under [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020). Clear registration on company change or refresh if already clear and refresh is allowed. Require sent or received category and both dates. The company filter itself is not mandatory and the registration filter is optional.

**Conditions**

- January through March select the preceding year's April through September.
- April through September select the preceding October through current March.
- October through December select current April through September.

**Edge cases**

- Each range covers complete months.

**Evidence** [gst_job_work_stock_movement.js L4–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.js#L4-L52) `<module>`; [utils.js L622–634](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L622-L634) `<module>`; [utils.js L160–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L160-L169) `<module>`

---

<a id="i-rpt-054"></a>

### I-RPT-054 · Require movement category

`validation` · trigger `report:GST Job Work Stock Movement` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Construct the movement report before obtaining columns and data. Replace missing filters with an empty mapping and require a populated category before inspecting dates.

**Conditions**

- No category is supplied.

**Refused when**

- A blank category stops the report and prompts for the movement category.

**Evidence** [gst_job_work_stock_movement.py L10–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L10-L12) `execute`; [gst_job_work_stock_movement.py L16–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L16-L18) `JobWorkMovement.__init__`; [gst_job_work_stock_movement.py L20–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L20-L25) `JobWorkMovement.validate_filters`

---

<a id="i-rpt-055"></a>

### I-RPT-055 · Require ordered movement dates

`validation` · trigger `report:GST Job Work Stock Movement` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

The job work report validates in a fixed order: the category (the rule [I-RPT-054](/kb/rules/i-rpt-1/#i-rpt-054)), then the start date, then the end date, then the order of the two dates. The dates are compared directly and a single-day period is permitted. The first failing check stops the report.

**Conditions**

- A category, start date or end date is missing, or the start date is later than the end date.

**Refused when**

- A blank category stops the report and prompts for the category.
- An absent start prompts for the start date.
- An absent end prompts for the end date.
- A later start triggers an invalid date order error.

**Evidence** [gst_job_work_stock_movement.py L20–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L20-L34) `JobWorkMovement.validate_filters`

---

<a id="i-rpt-056"></a>

### I-RPT-056 · Dispatch movement by table

`report` · trigger `report:GST Job Work Stock Movement` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

For sent goods use Table 4 and for goods received back use Table 5A. Append receipt results after stock entries without merging or resorting. Both show date, challan, worker and GSTIN, supply place, return flag, item, HSN, quantity and unit. Hide company GSTIN when filtered and show item type only for sent goods. Table 5A additionally shows the original challan as a link whose target type comes from the row, and it has no value or tax columns. The sent-goods view adds the value, tax and treatment columns of [I-RPT-058](/kb/rules/i-rpt-1/#i-rpt-058).

**Conditions**

- Apply exact company when provided and both inclusive dates to the date part of posting.
- An unrecognized nonempty category gives empty columns and rows.

**Evidence** [gst_job_work_stock_movement.py L36–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L36-L48) `JobWorkMovement.data`; [gst_job_work_stock_movement.py L50–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L50-L57) `JobWorkMovement.columns`; [gst_job_work_stock_movement.py L148–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L148-L157) `JobWorkMovement.gstin_column`; [gst_job_work_stock_movement.py L159–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L159-L167) `JobWorkMovement.posting_date_column`; [gst_job_work_stock_movement.py L169–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L169-L229) `JobWorkMovement.common_columns`; [itc_04_data.py L13–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L13-L23) `ITC04Query.__init__`; [itc_04_data.py L211–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L211-L222) `ITC04Query.get_query_with_common_filters`; [gst_job_work_stock_movement.py L127–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L127-L146) `JobWorkMovement.get_columns_table_5A`

---

<a id="i-rpt-057"></a>

### I-RPT-057 · Select dispatched goods and receipt returns

`report` · trigger `report:GST Job Work Stock Movement` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

For Table 4 join submitted documents to items by parent and left join Item by code. Select Send to Subcontractor stock entries with billing origin as company and destination as worker, or return receipts with their company and supplier GSTINs. Use line unit for stock and stock unit for receipts. Each row also records its source document type, Stock Entry or Subcontracting Receipt, in `invoice_type`, which is the link target of the challan number column (`invoice_no`). Order each source by descending document name, which supplies the challan.

**Conditions**

- Apply [I-RPT-056](/kb/rules/i-rpt-1/#i-rpt-056) and match the company-side GSTIN when supplied.
- Worker GSTIN with null treated as empty must differ from company GSTIN.

**Edge cases**

- Use item name for null code, blanks for null place or description and Not Defined for null treatment. Fixed asset flag 1 means Capital Goods, otherwise Inputs.

**Evidence** [gst_job_work_stock_movement.py L40–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L40-L42) `JobWorkMovement.data`; [gst_job_work_stock_movement.py L59–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L59-L125) `JobWorkMovement.get_columns_table_4`; [itc_04_data.py L25–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L25-L80) `ITC04Query.get_base_query_table_4`; [itc_04_data.py L82–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L82-L104) `ITC04Query.get_query_table_4_se`; [itc_04_data.py L106–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L106-L127) `ITC04Query.get_query_table_4_sr`

---

<a id="i-rpt-058"></a>

### I-RPT-058 · Value job work dispatches

`calculation` · trigger `report:GST Job Work Stock Movement` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Use stored taxable value, quantity and component amounts for each dispatch row, preserving signs. Carry the document's base grand total separately. The report shows tax treatment and the calculated line totals without explicit rounding.

**Conditions**

- Only Table 4 uses these columns.

**Formula**

GST rate = CGST + SGST + IGST rates. Total cess = cess + non-ad-valorem cess. Total tax = CGST + SGST + IGST amounts + total cess. Line total = taxable value + total tax.

**Evidence** [gst_job_work_stock_movement.py L59–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L59-L125) `JobWorkMovement.get_columns_table_4`; [itc_04_data.py L35–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L35-L74) `ITC04Query.get_base_query_table_4`

---

<a id="i-rpt-059"></a>

### I-RPT-059 · Trace returned goods to original challans

`report` · trigger `report:GST Job Work Stock Movement` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

For Table 5A join submitted documents to children by parent and left join Dynamic Link by parent alone. Use linked type and name for the original challan and look up its posting date by matching Stock Entry or Subcontracting Receipt name and type. Material Transfer stock returns use billing origin as worker, destination as company, stock entry name and item unit. Non-return receipts use supplier and company GSTINs, supplier delivery note as challan, receipt name as original invoice and stock unit. Each row also records its source document type, Stock Entry or Subcontracting Receipt, in `invoice_type`, the link target of the job worker challan column.

**Conditions**

- Apply [I-RPT-056](/kb/rules/i-rpt-1/#i-rpt-056) and any company registration selection to the company side.
- Require differing registrations, replacing nulls with blank on both stock sides but only the supplier side of receipts.

**Edge cases**

- Sort each source by document name descending. Null code falls back to item name. Missing supplier, place, description, challan or delivery note becomes blank. Multiple links can repeat an item.
- Retain the base grand total and substitute Not Defined for a null treatment. The report keeps incomplete challans even though the export can omit them.

**Evidence** [gst_job_work_stock_movement.py L44–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L44-L48) `JobWorkMovement.data`; [gst_job_work_stock_movement.py L127–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L127-L146) `JobWorkMovement.get_columns_table_5A`; [itc_04_data.py L129–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L129-L158) `ITC04Query.get_base_query_table_5A`; [itc_04_data.py L160–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L160-L184) `ITC04Query.get_query_table_5A_se`; [itc_04_data.py L186–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L186-L209) `ITC04Query.get_query_table_5A_sr`; [itc_04_data.py L224–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L224-L232) `ITC04Query.get_challan_date_query`; [itc_04_export.py L150–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L150-L154) `process_table_5a_data`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="i-rpt-060"></a>

### I-RPT-060 · Offer job work export with omission warning

`integration` · trigger `client` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence medium

When the displayed invoice number and underlying original invoice are present, link the invoice cell to the original record while showing the challan number. The export button sends current filters to `download_itc_04_json`, which checks export permission, parses filters and queries both tables regardless of category. Download the returned data as JSON with two-space indentation and the supplied filename.

**Conditions**

- If any received row lacks the original challan, require confirmation before downloading the reduced file.
- Otherwise download directly.

**Refused when**

- A caller lacking export permission on GST Job Work Stock Movement receives a permission error.

**Edge cases**

- The permission check names the report where a document type is expected. The cited framework code passes the Administrator at once, but for any other user it goes on to load document type metadata under that name, so those users are expected to get a not-found failure instead of a permission decision.

**Open questions**

- No document type called GST Job Work Stock Movement was found in the application sources, and the behaviour for a non-Administrator user was not executed or covered by a test that was read.

**Evidence** [gst_job_work_stock_movement.js L53–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.js#L53-L92) `<module>`; [itc_04_export.py L20–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L20-L43) `download_itc_04_json`; [itc_04_export.py L80–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L80-L99) `get_data`; [permissions.py L105–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L105-L132) `has_permission`; [meta.py L78–89](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L78-L89) `get_meta`

---

<a id="i-rpt-061"></a>

### I-RPT-061 · Determine job work filing period

`validation` · trigger `called-by:download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Read year and month from each date, ignoring days. If the end year is later, add 12 months per year difference to the end month. Choose the first interval containing the bounds in the order specified and concatenate its code and start year for `fp`. Include `gstin` and name the JSON file with ITC-04-Gov, registration and period separated by hyphens.

**Conditions**

- The start month must meet or exceed the interval start and the adjusted end month must not exceed its end.

**Steps**

1. Try codes 13, 14, 15 and 16 for April–June, July–September, October–December and January–March respectively.
2. Then try 17 for months 4 through 9, 18 for 10 through 15 and 19 for 4 through 15.

**Refused when**

- If none fits, reject the export as outside the supported quarter, half-year and annual intervals.

**Edge cases**

- The test is containment, not equality, so a partial range such as a single month or two months takes the first listed interval that contains it.
- The start and end months are not checked for order: a range that runs backwards within one year can still receive a code.
- The year appended to the code is the calendar year of the start date, not a financial year.
- The registration is not required here. Without one the export still proceeds, with an empty `gstin` value and a filename built from the missing value.

**Evidence** [gst_job_work_stock_movement.js L68–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.js#L68-L78) `<module>`; [itc_04_export.py L24–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L24-L43) `download_itc_04_json`; [itc_04_export.py L46–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L46-L77) `get_return_period`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-062"></a>

### I-RPT-062 · Assemble government job work sections

`integration` · trigger `called-by:download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Group dispatches by invoice number in `m2jw` with state, flag N, challan number and posting date. Append `itms` containing absolute taxable value, quantity and total cess, individual tax rates, description, unit and goods type 8b for Inputs or 7b otherwise. Group receipts in `table5A` by original and worker challans joined with a spaced hyphen, retaining worker GSTIN, state and flag N. Dispatch groups carry no job worker GSTIN, because the dispatch builder never sets one. Each receipt item carries both numbers and dates, Job Work as nature, unit, signed quantity and description.

**Conditions**

- Skip receipts lacking an original challan.
- First row supplies group fields. Use day-month-year dates and emit only nonempty sections.

**Steps**

1. Normalize group maps to lists in encounter order.
2. Apply [I-RPT-063](/kb/rules/i-rpt-1/#i-rpt-063) and [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064).
3. Use `jw_stcd` for state, `flag` for N, `chnum` and `chdt` for the sent challan and date. Sent items use `txval`, `tx_i`, `tx_c`, `tx_s`, `tx_cs` and `goods_ty` for base, integrated, central and state rates, cess and type.
4. Receipt group headers use `ctin` for the worker, `jw_stcd`, `flag` and `items`, and carry no challan number or date themselves. Each receipt line carries the original and worker numbers in `o_chnum` and `jw2_chnum`, the dates in `o_chdt` and `jw2_chdt` and the nature in `nat_jw`. Lines of both sections use `uqc`, `qty` and `desc` for unit, quantity and description.

**Edge cases**

- Empty values such as a blank description or blank place of supply are left out of the file, while numeric zero is kept.

**Evidence** [gst_job_work_stock_movement.js L68–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.js#L68-L78) `<module>`; [itc_04_export.py L80–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L80-L99) `get_data`; [itc_04_export.py L102–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L102-L134) `process_table_4_data`; [itc_04_export.py L137–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L137-L174) `process_table_5a_data`; [generate_gstr_1.py L789–812](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L789-L812) `GenerateGSTR1.normalize_data`; [itc_04_json_map.py L119–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L119-L148) `<module>`; [itc_04_json_map.py L151–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L151-L191) `<module>`; [itc_04_json_map.py L239–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L239-L253) `convert_to_gov_data_format`; [itc04.py L6–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L6-L76) `<module>`; [itc_04_json_map.py L64–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L64-L99) `<module>`

---

<a id="i-rpt-063"></a>

### I-RPT-063 · Translate job work units and states

`report` · trigger `called-by:download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Take the first exact configured unit match, trimming the part before the opening parenthesis. Otherwise uppercase the unit, accept a recognized code or find the first matching full name, falling back to OTH. Build a hyphenated code and name, then export the uppercase prefix. A numeric place receives its hyphenated state name while a composite place yields its prefix.

**Conditions**

- The job work unit formatter supplies no service code.

**Settings**

- GST Settings `gst_uom_map` takes precedence over built-in units.

**Evidence** [gst_job_work_stock_movement.js L68–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.js#L68-L78) `<module>`; [itc_04_export.py L118–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L118-L122) `process_table_4_data`; [itc_04_export.py L150–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L150-L158) `process_table_5a_data`; [__init__.py L1020–1022](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1020-L1022) `get_full_gst_uom`; [__init__.py L1025–1037](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1025-L1037) `get_gst_uom`; [__init__.py L1045–1050](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1045-L1050) `uom_to_gov`; [__init__.py L1053–1062](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1053-L1062) `_uom`; [itc_04_json_map.py L46–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L46-L51) `<module>`; [gstr_mapper_utils.py L110–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L110-L114) `GovDataMapper.map_place_of_supply`; [__init__.py L153–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L153-L199) `<module>`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`

---

<a id="i-rpt-064"></a>

### I-RPT-064 · Round exported numeric values

`calculation` · trigger `called-by:download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Omit empty mapped values except numeric zero. Convert job work taxable value, component rates, cess and quantity to floats after stripping commas and round to two places. Conversion failures yield zero except invalid methods. The same precision-aware floating conversion applies wherever referenced.

**Conditions**

- Use system rounding when no explicit method is passed.
- Zero remains zero.

**Steps**

1. Legacy scales the signed input and rounds to 8 decimals, then rounds to nearest integer, exact halves toward positive infinity except at zero precision where ties go to even.
2. Modern banker scales the magnitude and rounds to 12 decimals. Return zero if this becomes zero. For nonzero results use epsilon = 2 raised to (binary logarithm of scaled magnitude − 52.0). If epsilon is below 0.5 and the fraction differs from half by less than epsilon, choose the even neighbor. Otherwise round nearest with even ties. Restore sign.
3. Commercial adds one floating spacing in the direction away from zero and rounds to precision with even ties. For finite input whose spacing reaches a quarter rounding step, instead quantize the exact decimal representation half away from zero and return a float.

**Settings**

- System Settings `rounding_method` falls back when unset to legacy banker rounding.

**Refused when**

- An unknown rounding method stops conversion and identifies the invalid method.

**Formula**

Scale = 10 raised to the precision. Banker modes return the selected integer divided by scale.

**Evidence** [gst_job_work_stock_movement.js L68–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.js#L68-L78) `<module>`; [itc_04_json_map.py L34–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L34-L41) `<module>`; [gstr_mapper_utils.py L27–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L27-L91) `GovDataMapper.format_data`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="i-rpt-065"></a>

### I-RPT-065 · Initialize purchase register selections

`defaulting` · trigger `client` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Require an Indian company initially set to the user default, previous calendar month range, claim-period or posting-date basis and section 4 or 5. Default to ITC Claim Period, Summary by Item and section 4. Offer invoice and overview alternatives and optional company registration lookup per [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020).

**Conditions**

- Company changes clear the GSTIN and section changes empty the subcategory selection. Unchanged target values refresh unless suppressed.
- Hide the subcategory multiselect in Overview, otherwise flatten the selected section's groups from [I-RPT-067](/kb/rules/i-rpt-1/#i-rpt-067).

**Evidence** [gst_purchase_register.js L15–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.js#L15-L88) `<module>`; [gst_purchase_register.js L110–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.js#L110-L113) `<module>`; [utils.js L160–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L160-L169) `<module>`; [utils.js L610–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L620) `<module>`; [utils.js L760–762](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L760-L762) `<module>`; [utils.js L13–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L13-L29) `<module>`

---

<a id="i-rpt-066"></a>

### I-RPT-066 · Route purchase register detail

`report` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Unpack `date_range` directly into the filter dates. Populate a false subcategory selection with the section's complete list. Query the inward sources in [I-RPT-067](/kb/rules/i-rpt-1/#i-rpt-067), grouping by invoice except for Summary by Item. Filter the resulting subcategories by membership in the requested list. Send Overview to aggregation and otherwise sort ascending by invoice subcategory then posting date before returning columns and data.

**Conditions**

- A nonempty supplied selection replaces the default list.
- A false final list leaves rows unfiltered.

**Edge cases**

- No date validation precedes unpacking. Unknown sections have no sources and lack an overview mapping.
- Source dispatch converts the section key to text, while overview directly indexes the maps with the original key. A numeric key can therefore fail in Overview.

**Evidence** [gst_purchase_register.py L25–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L25-L31) `execute`; [gst_purchase_register.py L256–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L276) `get_data`; [gst_purchase_register.py L279–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L279-L280) `get_invoice_sub_categories`; [gstr3b_inward_data.py L458–476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L458-L476) `GSTR3BInwardInvoices.get_section_data`; [gstr3b_inward_data.py L594–598](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L594-L598) `GSTR3BInwardInvoices.get_filtered_invoices`; [gst_purchase_register.py L283–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L283-L286) `get_summary_view`; [gst_purchase_register.py L11–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L11-L22) `<module>`

**Tests cited** `TestGSTPurchaseRegister.test_itc_claim_period_filter_uses_periods_within_date_range`, `TestGSTR3BDetails.test_invoice_sub_category_filter_narrows_rows`, `TestGSTR3BDetails.test_details_totals_match_purchase_register`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-067"></a>

### I-RPT-067 · Define inward scopes and display order

`report` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Section 4 visits Purchase Invoice, Bill of Entry, Journal Entry and ISD Recipient Invoice in that order. Available credit lists goods imports, service imports, reverse charge, distributor and other credit. Reversals list rules 42 and 43 with section 17(5), then Others. Ineligible credit lists reclaim then restriction by place of supply. Section 5 visits purchases only and lists the combined composition, exempt and nil-rated group then non-GST, each with one matching subcategory.

**Conditions**

- These are the default subcategories for both inward reports.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr_3b_details.py L57–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L57-L62) `BaseGSTR3BDetails.get_filtered_inward_data`; [gstr3b_inward_data.py L14–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L14-L14) `<module>`; [gstr3b_inward_data.py L40–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L40-L69) `<module>`; [gstr3b_inward_data.py L458–476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L458-L476) `GSTR3BInwardInvoices.get_section_data`

**Tests cited** `TestGSTPurchaseRegister.test_boe_in_section_4_as_import_of_goods`, `TestGSTPurchaseRegister.test_sez_service_pi_in_section_5`, `TestGSTPurchaseRegister.test_overseas_import_service_pi_in_section_4`, `TestGSTPurchaseRegister.test_overseas_import_service_pi_excluded_from_section_5`, `TestGSTPurchaseRegister.test_isd_recipient_invoice_is_in_purchase_register`, `TestGSTR3BDetails.test_inward_nil_non_gst_report_includes_sez_services`

---

<a id="i-rpt-068"></a>

### I-RPT-068 · Match claim months or posting dates

`report` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Require submitted documents of the company and exact company registration when supplied. For ITC Claim Period on Purchase Invoice, Bill of Entry and ISD Recipient Invoice, parse the dates, swap reversed bounds and enumerate every touched month inclusively as two-digit month followed by four-digit year. Match the stored claim period, treating null as empty, with no posting constraint.

**Conditions**

- No explicit return period is passed.
- Journal entries and all other filter modes use inclusive posting dates as given.

**Edge cases**

- Partial endpoint months count in full. A missing claim period cannot match a generated month.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr_3b_details.py L46–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L46-L62) `BaseGSTR3BDetails.get_inward_filters`; [gstr3b_inward_data.py L236–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L236-L243) `GSTR3BInwardQuery.apply_itc_period_filter`; [gstr3b_inward_data.py L428–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L428-L439) `GSTR3BInwardQuery.get_query_with_common_filters`; [itc_claim.py L32–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L33) `<module>`; [itc_claim.py L159–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L159-L187) `apply_period_filter`; [__init__.py L1467–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1467-L1479) `get_periods_between_dates`

**Tests cited** `TestGSTPurchaseRegister.test_itc_claim_period_filter_uses_periods_within_date_range`

---

<a id="i-rpt-069"></a>

### I-RPT-069 · Derive inward item amounts

`calculation` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Join purchase or bill items by parent and use stored taxable value, individual GST amounts, quantity, HSN, unit, item code and item ineligibility marker. Bills carry import of goods classification. Purchases use stored classification and reverse-charge flag and replace null reason, supply place, category, supplier GSTIN and treatment with blanks.

**Conditions**

- Apply [I-RPT-068](/kb/rules/i-rpt-1/#i-rpt-068).
- Purchases require both `is_boe_applicable` and `is_out_of_scope_of_gst` equal to 0.

**Formula**

GST rate = central + state + integrated rates. Cess = ordinary + non-ad-valorem cess. Total tax = central + state + integrated amounts + combined cess. Total amount = taxable value + tax, with no rounding or sign change.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr3b_inward_data.py L245–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L245-L293) `GSTR3BInwardQuery.get_base_purchase_query`; [gstr3b_inward_data.py L295–335](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L295-L335) `GSTR3BInwardQuery.get_base_boe_query`

**Tests cited** `TestGSTPurchaseRegister.test_boe_in_section_4_as_import_of_goods`, `TestGSTPurchaseRegister.test_sez_service_pi_in_section_5`, `TestGSTPurchaseRegister.test_overseas_import_service_pi_in_section_4`

---

<a id="i-rpt-070"></a>

### I-RPT-070 · Measure credit journals

`calculation` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

For inward journals join accounts by parent and group by journal name. Retain voucher kind as ineligibility type and replace null reason with blank. Compute each ordinary GST component separately, pooling both cess types and counting nonmatching account types as zero. Total tax and total amount both use all ordinary components.

**Conditions**

- Apply [I-RPT-068](/kb/rules/i-rpt-1/#i-rpt-068), require `is_opening` equal to No and restrict to Reversal Of ITC or Reclaim of ITC Reversal.

**Formula**

Reversal = sum of account-currency credit less debit. Reclaim = sum of account-currency debit less credit.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr3b_inward_data.py L337–383](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L337-L383) `GSTR3BInwardQuery.get_base_je_query`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `TestGSTPurchaseRegister.test_reversal_of_itc_je_is_in_purchase_register`, `TestGSTPurchaseRegister.test_reclaim_of_itc_reversal_je_is_in_purchase_register`, `TestGSTPurchaseRegister.test_reversal_of_itc_others_je_is_in_purchase_register`, `TestGSTR3BDetails.test_itc_details_report_includes_itc_reclaim_entries`

---

<a id="i-rpt-071"></a>

### I-RPT-071 · Read distributed tax in inward details

`calculation` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Join ISD Source Item by parent and ISD Recipient Invoice parent type. Use the recipient header's registration and ineligibility flag, distributor classification, item code and HSN. Read distributed expense as taxable value and distributed central, state and integrated amounts directly.

**Conditions**

- Apply [I-RPT-068](/kb/rules/i-rpt-1/#i-rpt-068) to the recipient invoice.

**Formula**

Cess = both distributed cess components. Total tax = distributed central + state + integrated + combined cess. Total amount = distributed expense + total tax.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr3b_inward_data.py L225–234](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L225-L234) `GSTR3BInwardQuery.__init__`; [gstr3b_inward_data.py L385–426](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L385-L426) `GSTR3BInwardQuery.get_base_isd_query`

**Tests cited** `TestGSTPurchaseRegister.test_isd_recipient_invoice_is_in_purchase_register`, `TestGSTR3BDetails.test_itc_details_report_includes_isd_recipient_invoices`

---

<a id="i-rpt-072"></a>

### I-RPT-072 · Classify purchase lines by first match

`report` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

For an unclassified purchase row assign the combined composition group first if treatment is nil-rated or exempted or the party is Registered Composition. Next match non-GST treatment. Otherwise choose available credit with the stored credit classification unless the header reason is the place-of-supply restriction. For that reason use ineligible credit and the corresponding restriction subcategory.

**Conditions**

- Only rows lacking an invoice subcategory run the ordered classifier.
- The item ineligibility flag alone does not displace available credit.

**Edge cases**

- A line that falls in the composition, exempt or non-GST groups is left out of section 4, because those subcategories are not in its list. A purchase taking its subcategory from an empty credit classification matches no listed subcategory and is left out of both inward reports.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr3b_inward_data.py L71–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L71-L93) `<module>`; [gstr3b_inward_data.py L153–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L153-L170) `<module>`; [gstr3b_inward_data.py L192–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L192-L209) `<module>`; [gstr3b_inward_data.py L498–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L498-L516) `GSTR3BInwardInvoices.get_processed_invoices`; [gstr3b_inward_data.py L565–574](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L565-L574) `<module>`

**Tests cited** `TestGSTPurchaseRegister.test_sez_service_pi_in_section_5`, `TestGSTPurchaseRegister.test_overseas_import_service_pi_in_section_4`, `TestGSTPurchaseRegister.test_overseas_import_service_pi_excluded_from_section_5`, `TestGSTR3BDetails.test_inward_nil_non_gst_report_includes_sez_services`, `TestGSTR3BDetails.test_inward_nil_non_gst_report_excludes_overseas_import_services`, `TestGSTR3BDetails.test_itc_details_report_includes_pos_restricted_itc`

---

<a id="i-rpt-073"></a>

### I-RPT-073 · Generate reversal and reclaim copies

`report` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Bills start available as goods imports and recipient invoices as distributor credit. Reversal journals start reversed. Reclaim journals start available under other credit and get a second reclaimed row. Keep the original amounts on all copies. For any reversed row use Others only for that exact reason and otherwise the rules 42 and 43 and section 17(5) bucket.

**Conditions**

- Only available rows can generate copies.
- Copy a purchase as reversed for a truthy item ineligibility flag without place restriction. Copy bills with item ineligibility and recipients with header ineligibility as reversed.
- Only reclaim journals get a reclaimed copy.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr3b_inward_data.py L95–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L95-L130) `<module>`; [gstr3b_inward_data.py L163–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L163-L188) `<module>`; [gstr3b_inward_data.py L201–221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L201-L221) `<module>`; [gstr3b_inward_data.py L498–527](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L498-L527) `GSTR3BInwardInvoices.get_processed_invoices`

**Tests cited** `TestGSTPurchaseRegister.test_reversal_of_itc_je_is_in_purchase_register`, `TestGSTPurchaseRegister.test_reclaim_of_itc_reversal_je_is_in_purchase_register`, `TestGSTPurchaseRegister.test_reversal_of_itc_others_je_is_in_purchase_register`, `TestGSTPurchaseRegister.test_overview_shows_reversal_and_reclaim_amounts`, `TestGSTPurchaseRegister.test_boe_in_section_4_as_import_of_goods`, `TestGSTPurchaseRegister.test_isd_recipient_invoice_is_in_purchase_register`

---

<a id="i-rpt-074"></a>

### I-RPT-074 · Separate interstate exempt values

`calculation` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Initialize interstate and intrastate amounts to zero and supply type to blank. For composition, nil-rated, exempt or non-GST rows, SEZ is interstate even without a place. Otherwise a missing place is intrastate. Compare the first two place characters with the source code when present.

**Conditions**

- Only these supply groups populate a side.
- Overseas uses 96. For these projected rows with no supplier address, use the supplier GSTIN prefix or company prefix if supplier GSTIN is absent.

**Formula**

Different codes or SEZ put taxable value in `inter`, otherwise in `intra`. Label the selected side and keep the other zero.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr3b_inward_data.py L245–268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L245-L268) `GSTR3BInwardQuery.get_base_purchase_query`; [gstr3b_inward_data.py L529–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L529-L550) `GSTR3BInwardInvoices.update_tax_values`; [transaction.py L628–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L643) `is_inter_state_supply`; [transaction.py L646–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L646-L676) `get_source_state_code`

**Tests cited** `TestGSTPurchaseRegister.test_sez_service_pi_in_section_5`, `TestGSTR3BDetails.test_inward_nil_non_gst_report_includes_sez_services`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-075"></a>

### I-RPT-075 · Normalize inward units

`report` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Mark processed rows with the HSN subcategory. An HSN beginning with 99 forces OTH-OTHERS. For remaining rows default an absent unit key to blank, resolve the full hyphenated unit as in [I-RPT-063](/kb/rules/i-rpt-1/#i-rpt-063) and reuse it by original unit within this document type's processing pass.

**Conditions**

- Services bypass unit lookup.
- Only the first occurrence of a unit needs mapping.

**Settings**

- Cached GST Settings `gst_uom_map` overrides built-in units.

**Edge cases**

- Unlike the sales path, the service unit substitution leaves quantity intact.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr3b_inward_data.py L443–445](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L443-L445) `GSTR3BInwardInvoices.__init__`; [gstr3b_inward_data.py L498–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L498-L513) `GSTR3BInwardInvoices.get_processed_invoices`; [gstr3b_inward_data.py L552–563](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L552-L563) `GSTR3BInwardInvoices.process_uom`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [__init__.py L1020–1037](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1020-L1037) `<module>`; [gstr_1_data.py L457–460](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L457-L460) `GSTR1Invoices.process_invoices`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-076"></a>

### I-RPT-076 · Group inward rows before filtering

`calculation` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Key each group by voucher type, number, category and subcategory. Keep the first row and its metadata, including any quantity. Add later monetary values to it and retain encounter order. Only after grouping apply the selected or default subcategories.

**Conditions**

- Use for invoice and overview purchases and all GSTR details. Skip grouping for item purchases.

**Edge cases**

- A supplied list replaces the section defaults. It can select a different section's classification from the same source type.

**Formula**

Sum taxable value, integrated, central, state, cess, total tax, total amount, interstate and intrastate independently without rounding.

**Evidence** [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [gstr_3b_details.py L57–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L57-L62) `BaseGSTR3BDetails.get_filtered_inward_data`; [gstr3b_inward_data.py L139–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L139-L149) `<module>`; [gstr3b_inward_data.py L458–470](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L458-L470) `GSTR3BInwardInvoices.get_section_data`; [gstr3b_inward_data.py L576–598](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L576-L598) `GSTR3BInwardInvoices.get_invoice_wise_data`

**Tests cited** `TestGSTR3BDetails.test_itc_details_report_includes_itc_reclaim_entries`, `TestGSTR3BDetails.test_invoice_sub_category_filter_narrows_rows`, `TestGSTR3BDetails.test_details_totals_match_purchase_register`

---

<a id="i-rpt-077"></a>

### I-RPT-077 · Shape purchase register columns

`report` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Overview starts with description and count, then cached company-currency integrated, central, state and cess for section 4 or interstate and intrastate amounts otherwise. Detail starts with voucher type, dynamic number and date. Item mode adds code, quantity, HSN, unit and rate while invoice mode adds GST category. Both add taxable value, central, state, integrated, cess, total tax and total amount.

**Conditions**

- Show invoice type only for non-overview section 5.
- Show subcategory for every non-overview view.

**Evidence** [gst_purchase_register.py L34–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L34-L63) `get_columns`; [gst_purchase_register.py L66–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L66-L102) `initialize_columns`; [gst_purchase_register.py L105–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L105-L140) `get_item_wise_columns`; [gst_purchase_register.py L143–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L143-L194) `get_summary_columns`; [gst_purchase_register.py L197–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L197-L206) `get_invoice_wise_columns`; [gst_purchase_register.py L209–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L209-L253) `get_tax_columns`

---

<a id="i-rpt-078"></a>

### I-RPT-078 · Count and subtotal purchase overview

`calculation` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Initialize every mapped subcategory with indent one, zero count, empty number set and zero section amounts even if filtered out. Ignore unmapped rows. Add each row's amounts and collect its voucher number in the subcategory set. In mapping order emit a zero-indent parent before its children and sum their amounts and counts. In section 4 only, a zero-indent Net ITC Available row (available credit less reversed credit) is inserted just before the Ineligible ITC parent, as [I-RPT-079](/kb/rules/i-rpt-1/#i-rpt-079) describes.

**Conditions**

- Overview alone uses this hierarchy.
- Section 4 sums integrated, central, state and cess. Section 5 sums intra and inter.

**Steps**

1. Keep the voucher-number set on each child as `unique_records` even after converting its size to a count.

**Formula**

Child count = distinct voucher numbers irrespective of type. Parent count = sum of child counts without deduplication across children.

**Evidence** [gst_purchase_register.py L11–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L11-L22) `<module>`; [gst_purchase_register.py L283–311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L283-L311) `get_summary_view`; [gst_purchase_register.py L336–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L336-L351) `get_sub_category_summary`; [gst_purchase_register.py L352–361](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L352-L361) `get_sub_category_summary._update_summary_row`; [gst_purchase_register.py L363–369](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L363-L369) `get_sub_category_summary`

**Tests cited** `TestGSTPurchaseRegister.test_overview_shows_reversal_and_reclaim_amounts`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-rpt-079"></a>

### I-RPT-079 · Insert net purchase credit

`calculation` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Immediately before the ineligible parent in section 4 Overview, insert a zero-indent net row. Start at zero and scan prior rows, adding the available parent and subtracting the reversed parent only. Section 5 has no net row.

**Conditions**

- Only section 4 reaching Ineligible ITC triggers insertion.

**Formula**

Each net tax component and the record count = available − reversed, with no lower bound.

**Evidence** [gst_purchase_register.py L290–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L290-L293) `get_summary_view`; [gst_purchase_register.py L314–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L314-L333) `add_net_itc_row`

**Tests cited** `TestGSTPurchaseRegister.test_overview_shows_reversal_and_reclaim_amounts`, `TestGSTR3BDetails.test_details_totals_match_purchase_register`

---

<a id="i-rpt-080"></a>

### I-RPT-080 · Total only visible inward amounts

`calculation` · trigger `client` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

In the purchase register, every row at indent zero is bolded whatever the summary mode, and in Overview the total hook returns zero for every column. For purchase detail total taxable value, total amount, total tax and the four tax components. GSTR details total the four components and both supply sides. Leave other columns to the grid.

**Conditions**

- Use only filtered visible rows.
- Skip a reclaimed row when an available Journal Entry with the same voucher number is visible.

**Formula**

Starting at zero subtract reversed values and add all other retained values. False values contribute zero.

**Evidence** [gst_purchase_register.js L5–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.js#L5-L13) `<module>`; [gst_purchase_register.js L90–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.js#L90-L123) `<module>`; [gstr_3b_details.js L5–5](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.js#L5-L5) `<module>`; [gstr_3b_details.js L98–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.js#L98-L118) `<module>`; [utils.js L764–782](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L764-L782) `<module>`

---

<a id="i-rpt-081"></a>

### I-RPT-081 · Initialize inward return drill-down

`defaulting` · trigger `client` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Require company, GSTIN, year, month or quarter, basis and section. Default to user company, previous calendar month and its year, ITC Claim Period and section 4. Offer years descending from current through 2017, calendar quarters or months, Posting Date and section 5. Use the section subcategories from [I-RPT-067](/kb/rules/i-rpt-1/#i-rpt-067) and reset selection on section change, refreshing if unchanged unless suppressed. The company choices are not restricted by country.

**Conditions**

- Autocomplete explicitly excludes distributor GSTINs.
- Initial and company-change option loading instead follow [I-RPT-036](/kb/rules/i-rpt-1/#i-rpt-036) with distributors included.

**Evidence** [gstr_3b_details.js L5–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.js#L5-L96) `<module>`; [gstr_3b_details.js L108–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.js#L108-L111) `<module>`; [utils.js L604–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L604-L620) `<module>`; [utils.js L636–642](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L636-L642) `<module>`; [utils.js L160–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L160-L193) `<module>`; [utils.js L760–762](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L760-L762) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-082"></a>

### I-RPT-082 · Build inward return filters

`report` · trigger `report:GSTR-3B Details` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Look up cached company currency and map the chosen English month to the same start and end month or a quarter to its calendar endpoints. Use the integer year with the first day of the first month and last day of the last month. Pass company, registration, these dates and basis to inward processing. A false basis becomes ITC Claim Period.

**Conditions**

- Period construction precedes section validation.

**Steps**

1. Coerce the year directly to an integer, retry via floating conversion and truncate toward zero if necessary. Fall back to zero if neither succeeds.

**Edge cases**

- An unknown period has no mapped pair and can fail when indexed.

**Evidence** [gstr_3b_details.py L15–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L15-L16) `execute`; [gstr_3b_details.py L20–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L20-L29) `BaseGSTR3BDetails.__init__`; [gstr_3b_details.py L31–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L31-L37) `BaseGSTR3BDetails.run`; [gstr_3b_details.py L46–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L46-L55) `BaseGSTR3BDetails.get_inward_filters`; [__init__.py L1431–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1431-L1464) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="i-rpt-083"></a>

### I-RPT-083 · Validate inward return section

`validation` · trigger `report:GSTR-3B Details` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Convert the subsection to text. Require a nonempty key of the inward grouping map, permitting only 4 and 5.

**Conditions**

- Validation precedes the data query.

**Refused when**

- An empty section prompts a request for one.
- A nonempty unmapped section is rejected as invalid.

**Evidence** [gstr_3b_details.py L29–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L29-L29) `BaseGSTR3BDetails.__init__`; [gstr_3b_details.py L39–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L39-L44) `BaseGSTR3BDetails.validate_filters`; [gstr3b_inward_data.py L40–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L40-L64) `<module>`

---

<a id="i-rpt-084"></a>

### I-RPT-084 · Display inward return invoices

`report` · trigger `report:GSTR-3B Details` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Run [I-RPT-067](/kb/rules/i-rpt-1/#i-rpt-067) through [I-RPT-076](/kb/rules/i-rpt-1/#i-rpt-076) with grouping enabled and the supplied subcategory selection. Sort by subcategory then posting date ascending. Show voucher type, dynamic voucher link and posting date. Section 4 adds integrated, central, state and cess with credit subcategory. Section 5 adds intrastate then interstate amounts with supply subcategory.

**Conditions**

- Use company currency on both sections.
- An empty selection defaults to all section subcategories.

**Evidence** [gstr_3b_details.py L31–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L31-L37) `BaseGSTR3BDetails.run`; [gstr_3b_details.py L57–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L57-L62) `BaseGSTR3BDetails.get_filtered_inward_data`; [gstr_3b_details.py L64–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L64-L68) `BaseGSTR3BDetails.get_data`; [gstr_3b_details.py L70–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L70-L97) `BaseGSTR3BDetails.get_columns`; [gstr_3b_details.py L99–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L99-L135) `BaseGSTR3BDetails.get_section_4_columns`; [gstr_3b_details.py L137–159](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L137-L159) `BaseGSTR3BDetails.get_section_5_columns`

**Tests cited** `TestGSTR3BDetails.test_inward_nil_non_gst_report_includes_sez_services`, `TestGSTR3BDetails.test_inward_nil_non_gst_report_excludes_overseas_import_services`, `TestGSTR3BDetails.test_itc_details_report_includes_itc_reclaim_entries`, `TestGSTR3BDetails.test_itc_details_report_includes_pos_restricted_itc`, `TestGSTR3BDetails.test_invoice_sub_category_filter_narrows_rows`, `TestGSTR3BDetails.test_details_totals_match_purchase_register`

---

<a id="i-rpt-085"></a>

### I-RPT-085 · Set sales register controls

`defaulting` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

Require an Indian company and date range initially set to user company and previous calendar month. Clear registration on company change and exclude distributors from suggestions under [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020). Default to item detail with HSN and Overview alternatives. Show category and subcategory only in detail and populate dependent choices on load and category change.

**Conditions**

- On category change select a sole subcategory automatically, otherwise clear it. Refresh unchanged target values unless suppressed.

**Steps**

1. Offer registered regular, reverse charge, both SEZ tax choices and deemed exports together. Exports offer with or without tax. Large consumer, other consumer, nil group and registered or unregistered notes each have a single corresponding choice.
2. When enabled, operator sales offer section 9(5) first and section 52 collection second.

**Settings**

- GST Settings `enable_sales_through_ecommerce_operators` defaults off and adds the operator choice.

**Porting notes**

- The operator category is added once, when the report script loads, from the settings copy sent at sign-in.

**Evidence** [gst_sales_register.js L3–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.js#L3-L90) `<module>`; [gst_sales_register.js L113–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.js#L113-L118) `<module>`; [utils.js L160–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L160-L169) `<module>`; [utils.js L610–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L620) `<module>`; [gst_settings.json L548–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L548-L553) `<module>`

---

<a id="i-rpt-086"></a>

### I-RPT-086 · Check sales interval

`validation` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

Read the first and second date range positions as start and end. When both are populated compare parsed dates and accept equality. Return normalized filters for data then column construction.

**Conditions**

- Both dates exist and start exceeds end.

**Refused when**

- A reversed period stops the register and reports a date order problem.

**Edge cases**

- A missing or short range can fail on indexing before the comparison.

**Evidence** [gst_sales_register.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L12-L17) `execute`; [gst_sales_register.py L20–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L20-L28) `validate_filters`

---

<a id="i-rpt-087"></a>

### I-RPT-087 · Route sales output

`report` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

Item mode uses settled sales lines and HSN mode uses within-invoice groups. Overview takes its own path immediately, ignoring category selections. Other mode strings start with no rows. In detail, apply a category and optional subcategory when a category exists, otherwise process all rows.

**Conditions**

- A subcategory alone does not restrict data.

**Evidence** [gst_sales_register.py L31–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L31-L51) `get_data`; [gstr_1_data.py L524–534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L524-L534) `GSTR1Invoices.get_invoices_for_item_wise_summary`

**Tests cited** `TestSalesRegister.test_summary_by_hsn`, `TestSalesRegister.test_overview`, `TestSalesRegisterEcommerce.test_9_5_supply_categorisation`

---

<a id="i-rpt-088"></a>

### I-RPT-088 · Read submitted outward lines

`calculation` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

Join Sales Invoice Item by parent, left join the original invoice by return reference and refund totals by current parent. Keep submitted in-scope invoices. Sort descending by posting date, invoice name and item code. Use item name for null code, blank for null place or operator registration and Not Defined for null treatment. Carry invoice identifiers, buyer, registrations, tax and note flags, shipping port, shipping bill number and date, quantity, HSN and unit.

**Conditions**

- Require `docstatus` equal to 1 and `is_out_of_scope_of_gst` equal to 0.
- Apply company and registration when set and each populated posting date bound inclusively.

**Formula**

GST rate = central + state + integrated rates. Combined cess = both cess amounts. Initial tax = central + state + integrated + combined cess. Initial amount = taxable value + tax.

**Evidence** [gst_sales_register.py L31–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L31-L39) `get_data`; [hsn_wise_summary_of_outward_supplies.py L131–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L131-L137) `get_hsn_data`; [gstr_1_data.py L73–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L73-L81) `GSTR1Query.__init__`; [gstr_1_data.py L81–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L81-L162) `GSTR1Query.get_base_query`; [gstr_1_data.py L164–177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L164-L177) `GSTR1Query.get_query_with_common_filters`

**Tests cited** `TestSalesRegister.test_summary_by_hsn`, `TestHSNWiseSummaryReport.test_hsn_summary_for_invoice_with_duplicate_items`

---

<a id="i-rpt-089"></a>

### I-RPT-089 · Compute sales and linked invoice totals

`calculation` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

Aggregate discounted base charges for GST refund markers by tax parent. For each current and linked invoice prefer a nonzero rounded base total over the base grand total. Subtract the current invoice's refund aggregate in both calculations.

**Conditions**

- Null selected totals and null refunds become zero.

**Edge cases**

- A missing linked invoice can still yield a negative current refund as the linked total.

**Formula**

Each invoice total = chosen base total − sum of `base_tax_amount_after_discount_amount` on current refund rows.

**Evidence** [gst_sales_register.py L31–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L31-L39) `get_data`; [gstr_1_data.py L81–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L81-L92) `GSTR1Query.get_base_query`; [gstr_1_data.py L149–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L149-L150) `GSTR1Query.get_base_query`; [gstr_1_data.py L179–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L179-L188) `GSTR1Query.get_taxes_query`; [gstr_1_data.py L190–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L190-L205) `GSTR1Query.select_totals`; [__init__.py L15–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L27) `<module>`

---

<a id="i-rpt-090"></a>

### I-RPT-090 · Settle sales amounts before filtering

`calculation` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

Group rows by invoice number and floating GST rate. Independently total taxable value, integrated, central, state and combined cess using zero for false values. Round each group total to two places under [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064) and accumulate raw minus rounded by field. Allocate signed values in query order, overwriting each amount. Recompute row tax and amount after allocation.

**Conditions**

- Settlement occurs before HSN or category selection.
- Use the last nonzero weight as final recipient or the final row if all weights are zero.

**Steps**

1. Start cumulative raw and previous rounded totals at zero. Add the raw weight and round the cumulative sum to two places until the final recipient.
2. Use the rounded group total at that recipient. Assign zero to all later rows.
3. Keep the per-field differences on the invoice reader as `rounding_difference`.

**Formula**

Share = rounded difference between current and previous rounded cumulative totals. Row tax = rounded sum of four tax amounts. Row amount = rounded sum of taxable value and row tax. Each rounding uses two places.

**Evidence** [gst_sales_register.py L35–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L35-L39) `get_data`; [hsn_wise_summary_of_outward_supplies.py L131–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L131-L137) `get_hsn_data`; [gstr_1_data.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L437-L443) `<module>`; [gstr_1_data.py L470–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L470-L502) `GSTR1Invoices.settle_amounts`; [gstr_1_data.py L524–529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L524-L529) `GSTR1Invoices.get_invoices_for_item_wise_summary`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`; [_shared.py L145–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L145-L164) `split`

**Tests cited** `TestSalesRegister.test_summary_by_hsn`, `TestHSNWiseSummaryReport.test_hsn_filter_shows_only_that_hsn`

---

<a id="i-rpt-091"></a>

### I-RPT-091 · Combine matching sales lines within invoices

`calculation` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

After [I-RPT-090](/kb/rules/i-rpt-1/#i-rpt-090) group by invoice number, HSN, rate, treatment and original unit. Retain the first row in encounter order. For each subsequent row add quantity and each of taxable value, central, state, integrated, combined cess, total tax and total amount independently.

**Conditions**

- Only Summary by HSN uses this grouping.
- False operands count as zero.

**Edge cases**

- Grouping compares the original unit before it is converted to a GST unit, so two units that map to the same GST unit stay on separate rows.

**Formula**

After each addition round quantity to 9 places and each money column to two using [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064).

**Evidence** [gst_sales_register.py L38–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L38-L39) `get_data`; [gstr_1_data.py L531–557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L531-L557) `GSTR1Invoices.get_invoices_for_hsn_wise_summary`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestSalesRegister.test_summary_by_hsn`, `TestSalesRegisterEcommerce.test_9_5_supply_categorisation`

---

<a id="i-rpt-092"></a>

### I-RPT-092 · Test large consumer sales

`calculation` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

A note is a return or debit note. Interstate requires a populated place of supply whose first two characters differ from the company GSTIN prefix. Apply the posting-date threshold strictly to absolute invoice value for an ordinary large sale. For the note test use the larger magnitude of current and linked totals when a return reference exists.

**Conditions**

- Both large tests require interstate supply.
- An unlinked note uses current magnitude alone.

**Formula**

Large if magnitude &gt; 250000 through July 31, 2024 or &gt; 100000 thereafter, including beyond the last configured date.

**Evidence** [gst_sales_register.py L31–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L31-L51) `get_data`; [gstr_1_data.py L239–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L239-L277) `<module>`; [__init__.py L27–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L27-L41) `get_b2c_limit`

---

<a id="i-rpt-093"></a>

### I-RPT-093 · Choose primary outward category

`report` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

For rows without a subcategory take the first matching category. An operator registration plus reverse charge takes precedence and receives no ordinary subcategory. Export requires Overseas and place 96-Other Countries. Registered means a billing GSTIN and no export. Treat nil-rated, exempt or non-GST as special for the early exclusions only when not exported.

**Conditions**

- Use the note and size tests in [I-RPT-092](/kb/rules/i-rpt-1/#i-rpt-092).
- Skip the primary classifier if a subcategory already exists.

**Steps**

1. Among non-special non-notes take registered sales first, then large unregistered domestic sales, then exports.
2. Next take non-special unregistered domestic rows failing both size tests as other consumer sales, even for notes.
3. Then take any nil-rated, exempt or non-GST treatment. Finally take remaining registered notes and unregistered notes that are exports or meet the large note test.
4. The last configured fallback tests for an operator GSTIN. In ordinary processing an operator tag is also assigned separately under [I-RPT-095](/kb/rules/i-rpt-1/#i-rpt-095).

**Evidence** [gst_sales_register.py L31–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L31-L51) `get_data`; [gstr_1_data.py L32–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L32-L69) `<module>`; [gstr_1_data.py L220–338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L220-L338) `<module>`; [gstr_1_data.py L504–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L504-L522) `GSTR1Invoices.assign_categories`; [gstr1.py L6–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L6-L20) `<module>`; [gstr_1_data.py L339–340](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L339-L340) `GSTR1CategoryConditions.is_ecommerce_sales_invoice`

**Tests cited** `TestSalesRegisterEcommerce.test_9_5_supply_categorisation`

---

<a id="i-rpt-094"></a>

### I-RPT-094 · Label sales classifications

`report` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

For registered sales and registered notes prioritize deemed export, then SEZ with or without tax, then reverse charge, then regular. Reverse and ordinary sales both receive regular business invoice type but distinct subcategories. Registered notes overwrite the subcategory with registered notes while retaining the type. Consumer sales take their size subcategory without assigning a type.

**Conditions**

- The primary class comes from [I-RPT-093](/kb/rules/i-rpt-1/#i-rpt-093).

**Steps**

1. Exports use the tax flag to choose paid or unpaid subcategory and `WPAY` or `WOPAY` respectively.
2. Every unregistered note takes the subcategory Credit/Debit Notes (Unregistered). Its invoice type is `EXPWP` or `EXPWOP` for an export, depending on the tax flag, and `B2CL` otherwise.
3. Every row of the nil group takes the subcategory Nil-Rated, Exempted, Non-GST. Its invoice type says whether the supply is interstate or intrastate and whether the recipient is registered or unregistered, using [I-RPT-092](/kb/rules/i-rpt-1/#i-rpt-092) and [I-RPT-093](/kb/rules/i-rpt-1/#i-rpt-093).

**Evidence** [gst_sales_register.py L31–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L31-L51) `get_data`; [gstr_1_data.py L343–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L343-L391) `<module>`; [gstr_1_data.py L399–419](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L399-L419) `GSTR1Subcategory._set_invoice_type_for_b2b_and_cdnr`; [gstr1.py L23–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L23-L36) `<module>`; [gstr1.py L262–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L262-L266) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-rpt-095"></a>

### I-RPT-095 · Apply sales category selections and operator tags

`report` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

When filtering, reset predicate results per row and test the requested category directly. For matches set that category and derive its type and subcategory. Keep matches when no subcategory is requested or when it equals either ordinary subcategory or operator supply type. Then process the full original list so retained references also receive ordinary classification where still unset.

**Conditions**

- Any operator GSTIN qualifies for the operator filter.
- During general processing fill a missing operator tag only for an operator GSTIN.

**Edge cases**

- Reverse charge selects section 9(5), otherwise collection under section 52. An unknown category has no predicate mapping.
- The category filter can match overlapping conditions directly. In particular the nil group tests treatment and absence of operator reverse charge even for export rows.
- The operator filter sets only the operator supply type on a match, so the general pass that follows assigns the ordinary category and subcategory to those same rows, replacing the operator category the filter had written.

**Evidence** [gst_sales_register.py L44–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L44-L51) `get_data`; [gstr_1_data.py L339–340](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L339-L340) `<module>`; [gstr_1_data.py L392–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L392-L397) `<module>`; [gstr_1_data.py L504–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L504-L522) `<module>`; [gstr_1_data.py L559–583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L559-L583) `GSTR1Invoices.get_filtered_invoices`; [gstr1.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L43-L44) `<module>`; [gstr_1_data.py L281–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L281-L284) `GSTR1CategoryConditions.is_nil_rated_exempted_non_gst_invoice`

**Tests cited** `TestSalesRegisterEcommerce.test_9_5_supply_categorisation`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-096"></a>

### I-RPT-096 · Assign sales HSN dimension and service units

`report` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

Reset cached predicates per row and classify before assigning the HSN group. Operator reverse charge receives no HSN group. Without splitting use one common group, otherwise put registered nonexports in B2B and all others in B2C. HSN beginning with 99 forces OTH-OTHERS and zero quantity. Treat a missing unit key as empty, resolve other full units as in [I-RPT-063](/kb/rules/i-rpt-1/#i-rpt-063) and cache by input unit within the pass.

**Conditions**

- When no explicit split argument is passed, enable it from May 1, 2025 inclusive using the period's first day if supplied, otherwise the start date.
- An explicit boolean overrides date inference.

**Evidence** [gst_sales_register.py L44–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L44-L51) `get_data`; [hsn_wise_summary_of_outward_supplies.py L131–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L131-L142) `get_hsn_data`; [gstr_1_data.py L421–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L421-L433) `<module>`; [gstr_1_data.py L445–468](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L445-L468) `<module>`; [gstr_1_data.py L700–707](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L700-L707) `<module>`; [__init__.py L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L23-L23) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`

**Tests cited** `TestSalesRegister.test_summary_by_hsn`, `TestSalesRegisterEcommerce.test_9_5_supply_categorisation`, `TestHSNWiseSummaryReport.test_json_matches_report_for_bifurcate_box`

---

<a id="i-rpt-097"></a>

### I-RPT-097 · Summarize sales by subcategory

`calculation` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

Use processed settled items. Seed each subcategory at indent one with zero amounts and a distinct invoice set. Add each row to its ordinary subcategory if present and independently to its operator tag if it has an operator GSTIN. Emit indent-zero parents before children including empty groups. After all groups, the overview appends the count adjustment row of [I-RPT-098](/kb/rules/i-rpt-1/#i-rpt-098) when its condition is met. Order registered, large consumer, export, other consumer, nil group, registered then unregistered notes and optionally operator sales.

**Conditions**

- Overview skips advance receipts, advance adjustments, issued documents and HSN.
- Operator children show collection before reverse charge.

**Settings**

- GST Settings `enable_sales_through_ecommerce_operators` defaults off and controls the operator parent and children.

**Edge cases**

- With the operator setting off, an invoice line that has both an operator GSTIN and reverse charge has no ordinary subcategory and the operator group is not shown, so its amounts are missing from the overview.

**Formula**

Each child sums taxable value, integrated, central, state and total cess and counts distinct invoice numbers. Parent figures sum children including counts.

**Evidence** [gst_sales_register.py L41–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L41-L42) `get_data`; [gstr_1_data.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L437-L443) `<module>`; [gstr_1_data.py L585–625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L585-L625) `GSTR1Invoices.get_overview`; [gstr_1_data.py L627–661](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L627-L661) `GSTR1Invoices.get_sub_category_summary`; [gstr1.py L298–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L317) `<module>`; [gst_settings.json L548–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L548-L553) `<module>`

**Tests cited** `TestSalesRegister.test_overview`, `TestSalesRegisterEcommerce.test_9_5_supply_categorisation`

---

<a id="i-rpt-098"></a>

### I-RPT-098 · Correct overlapping sales counts

`calculation` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

Create three invoice number sets for nil-group lines, the union of both operator types and the union of all remaining subcategories. Append a description and negative record count only if any pair intersects. The adjustment contains no monetary fields. The sets are built from all subcategory rows whether or not their groups are displayed.

**Conditions**

- Only Overview applies the adjustment, after ordinary groups.

**Edge cases**

- With the operator setting off, invoices that carry an operator GSTIN still lower the record count through this row although no operator group is shown.

**Formula**

Adjustment = negative sum of the three pairwise intersection sizes. A number present in all sets contributes three times.

**Evidence** [gst_sales_register.py L41–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L41-L42) `get_data`; [gstr_1_data.py L623–625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L623-L625) `<module>`; [gstr_1_data.py L663–698](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L663-L698) `GSTR1Invoices.update_overlaping_invoice_summary`

**Tests cited** `TestSalesRegister.test_overview`

---

<a id="i-rpt-099"></a>

### I-RPT-099 · Choose sales register columns

`report` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

Overview shows description, count, taxable value, integrated, central, state and combined cess in cached company currency. Detail shows company registration only when the registration filter is blank, posting date, invoice link, customer name as a Customer link, GST category, billing GSTIN, supply place, optional tax flags, return and debit markers. Item mode adds code. Both detail modes show quantity, HSN, unit, treatment, taxable value, rate, component and total taxes, total amount, linked invoice total and invoice type.

**Conditions**

- Include category and subcategory independently when their filters are blank and always show both for the operator category.

**Settings**

- GST Settings `enable_reverse_charge_in_sales` adds reverse charge and `enable_overseas_transactions` adds the export tax flag. Both default off.
- GST Settings `enable_sales_through_ecommerce_operators` defaults off and adds operator GSTIN and supply type in item mode only.

**Evidence** [gst_sales_register.py L54–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L54-L106) `get_columns`; [gst_sales_register.py L108–196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L108-L196) `get_columns`; [gst_sales_register.py L197–315](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L197-L315) `get_columns`; [gst_sales_register.py L317–347](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L317-L347) `get_columns`; [gst_settings.json L266–285](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L266-L285) `<module>`; [gst_settings.json L548–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L548-L553) `<module>`; [gstr1.py L19–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L19-L19) `<module>`

---

<a id="i-rpt-100"></a>

### I-RPT-100 · Total visible sales overview rows

`calculation` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

Bold indent-zero rows. For Overview the description column has no total. Each other column sums the visible rows from zero: a row at indent one is ignored, except that the section 9(5) row contributes its taxable value only, and the operator parent row is excluded. All other rows are added, including the overlapping-invoice adjustment of [I-RPT-098](/kb/rules/i-rpt-1/#i-rpt-098), whose negative record count lowers the count total. Outside Overview the ordinary grid returns blank for disabled totals, null for empty or nonnumeric columns, averages percentages or requested means and sums integers or other numeric values with their respective conversions.

**Conditions**

- The custom reduction uses only visible rows in Overview.

**Formula**

Overview total = sum of retained column values from zero with false values counted as zero.

**Evidence** [gst_sales_register.js L93–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.js#L93-L144) `<module>`; [utils.js L1009–1025](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/utils.js#L1009-L1025) `<module>`

---

<a id="i-rpt-101"></a>

### I-RPT-101 · Set inward HSN defaults

`defaulting` · trigger `client` · applies to Purchase Invoice, Bill of Entry · India-specific · confidence high

Require an Indian company initialized to user default, GSTIN and both dates initialized to the previous calendar month. Offer an optional HSN link and require either ITC Claim Period by default or Posting Date.

**Conditions**

- GSTIN autocomplete excludes distributors but load and company change use unexcluded options and selection handling from [I-RPT-036](/kb/rules/i-rpt-1/#i-rpt-036).

**Evidence** [hsn_wise_summary_of_inward_supplies.js L4–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.js#L4-L67) `<module>`; [utils.js L610–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L620) `<module>`; [utils.js L171–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L171-L193) `<module>`

---

<a id="i-rpt-102"></a>

### I-RPT-102 · Build the inward HSN summary

`report` · trigger `report:HSN-wise-summary of inward supplies` · applies to Purchase Invoice, Bill of Entry · India-specific · confidence high

The inward HSN summary replaces false filters with an empty mapping, runs the same date-order and company registration checks as the outward report ([I-RPT-104](/kb/rules/i-rpt-1/#i-rpt-104), [I-RPT-105](/kb/rules/i-rpt-1/#i-rpt-105)) and uses the same columns. It reads Purchase Invoice lines and then Bill of Entry lines through the shared inward processing ([I-RPT-068](/kb/rules/i-rpt-1/#i-rpt-068) to [I-RPT-075](/kb/rules/i-rpt-1/#i-rpt-075)). It drops only the lines whose category is `ITC Reversed`, so an ineligible line that was copied for reversal is counted once under its original category. When `gst_hsn_code` is filled, only lines with exactly that code are kept. The surviving lines go to the HSN grouping of [I-RPT-107](/kb/rules/i-rpt-1/#i-rpt-107).

**Conditions**

- Only Purchase Invoice and Bill of Entry contribute; Journal Entry and ISD Recipient Invoice are not read.
- Lines of every other category are kept, including composition, exempt, nil-rated, non-GST and ineligible credit lines.
- The HSN filter applies only when a code is supplied.

**Edge cases**

- The report hides the invoice type column because it has no split filter.

**Evidence** [hsn_wise_summary_of_inward_supplies.py L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L1-L9) `<module>`; [hsn_wise_summary_of_inward_supplies.py L12–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L12-L21) `execute`; [hsn_wise_summary_of_inward_supplies.py L24–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L24-L36) `get_data`; [hsn_wise_summary_of_outward_supplies.py L119–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L119-L125) `get_columns`

**Tests cited** `TestHSNWiseSummaryOfInwardSupplies.test_ineligible_itc_invoice_counted_once`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-103"></a>

### I-RPT-103 · Choose outward HSN split and defaults

`defaulting` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

Require company and GSTIN, initialize company from the user and exclude distributor registrations on autocomplete, initial load and company change with selection handling under [I-RPT-036](/kb/rules/i-rpt-1/#i-rpt-036). Allow an HSN filter and propose the previous calendar month. Set the split checkbox initially and on start-date change by comparing the parsed start against May 1, 2025 inclusive. The company choices are not restricted by country, the start date is optional and the user can still tick or untick the split checkbox by hand until the start date changes again.

**Conditions**

- The end date becomes mandatory only with a start.
- A start on or after the cutoff enables splitting, otherwise disable it. Refresh if unchanged unless suppressed.

**Evidence** [hsn_wise_summary_of_outward_supplies.js L5–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.js#L5-L64) `<module>`; [hsn_wise_summary_of_outward_supplies.js L88–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.js#L88-L90) `<module>`; [utils.js L53–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L53-L53) `<module>`; [utils.js L610–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L620) `<module>`; [utils.js L160–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L160-L193) `<module>`

---

<a id="i-rpt-104"></a>

### I-RPT-104 · Check HSN date ordering

`validation` · trigger `report:HSN-wise-summary of outward supplies` · applies to Sales Invoice, Purchase Invoice, Bill of Entry · India-specific · confidence high

Both supply reports substitute an empty mapping for false filters. Only when both bounds exist parse them and compare. Equal dates and absent bounds pass this check.

**Conditions**

- The parsed end precedes the start.

**Refused when**

- An earlier end date stops HSN reporting with an invalid interval error.

**Edge cases**

- A missing start or end date is accepted by this check.

**Evidence** [hsn_wise_summary_of_outward_supplies.py L19–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L19-L28) `execute`; [hsn_wise_summary_of_outward_supplies.py L31–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L31-L35) `validate_filters`; [hsn_wise_summary_of_inward_supplies.py L12–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L12-L21) `execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-105"></a>

### I-RPT-105 · Require a company-owned HSN registration

`validation` · trigger `report:HSN-wise-summary of outward supplies` · applies to Sales Invoice, Purchase Invoice, Bill of Entry · India-specific · confidence high

Both HSN reports take the company and the `company_gstin` filter, with no address. A supplied GSTIN must be in the list of the company registrations, which is built under [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020) without excluding distributor registrations; building that list also requires permission on the Company. The accepted GSTIN is written back into the report filters. The HSN download repeats the same check.

**Conditions**

- A company key must exist and GSTIN must be populated and belong to that company.

**Refused when**

- An unrelated GSTIN is refused; the user is told it does not belong to the company.
- A missing GSTIN is refused and the user is asked to select one, even when the company has only one.
- A user without permission on the Company is refused while the registration list is read.

**Evidence** [hsn_wise_summary_of_outward_supplies.py L37–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L37-L39) `validate_filters`; [hsn_wise_summary_of_outward_supplies.py L183–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L183-L183) `get_json`; [hsn_wise_summary_of_inward_supplies.py L16–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L16-L16) `execute`; [__init__.py L1623–1631](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1623-L1631) `get_company_gstin_number`; [__init__.py L237–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L257) `get_gstin_list`

**Tests cited** `TestHSNWiseSummaryReport.test_gstin_not_belonging_to_company_throws`, `TestHSNWiseSummaryReport.test_report_without_company_gstin_throws`

---

<a id="i-rpt-106"></a>

### I-RPT-106 · Filter settled outward items

`report` · trigger `report:HSN-wise-summary of outward supplies` · applies to Sales Invoice · India-specific · confidence high

Fetch all item rows under [I-RPT-088](/kb/rules/i-rpt-1/#i-rpt-088) through [I-RPT-090](/kb/rules/i-rpt-1/#i-rpt-090) before testing the optional HSN for exact equality. Process surviving rows under [I-RPT-093](/kb/rules/i-rpt-1/#i-rpt-093) through [I-RPT-096](/kb/rules/i-rpt-1/#i-rpt-096) and then aggregate. The HSN filter therefore runs after the invoice-level rounding settlement of [I-RPT-090](/kb/rules/i-rpt-1/#i-rpt-090), so each kept row still carries the share it has in the unfiltered report. The rounding difference that the settlement returns is not shown by this report.

**Conditions**

- Explicitly pass the truth value of `bifurcate_hsn`. An omitted checkbox disables splitting even after the cutoff.

**Evidence** [hsn_wise_summary_of_outward_supplies.py L19–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L19-L28) `execute`; [hsn_wise_summary_of_outward_supplies.py L131–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L131-L142) `get_hsn_data`; [gstr_1_data.py L524–529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L524-L529) `GSTR1Invoices.get_invoices_for_item_wise_summary`

**Tests cited** `TestHSNWiseSummaryReport.test_hsn_summary_for_invoice_with_duplicate_items`, `TestHSNWiseSummaryReport.test_hsn_filter_shows_only_that_hsn`, `TestHSNWiseSummaryReport.test_json_matches_report_for_bifurcate_box`

---

<a id="i-rpt-107"></a>

### I-RPT-107 · Group HSN across vouchers

`report` · trigger `report:HSN-wise-summary of outward supplies` · applies to Sales Invoice, Purchase Invoice, Bill of Entry · India-specific · confidence high

Group only rows with an HSN subcategory, first by that subcategory then by the text of code, full unit and floating GST rate joined with spaced hyphens. Include zero-value rows. Per subcategory fetch GST HSN Code names and descriptions for the grouped codes. Keep the first item's HSN, unit and rate, use a null description on a miss and flatten both grouping levels in encounter order.

**Conditions**

- Both HSN reports use this grouping.
- A missing code can still group when a subcategory exists.

**Evidence** [hsn_wise_summary_of_outward_supplies.py L145–165](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L145-L165) `process_hsn_data`; [hsn_wise_summary_of_inward_supplies.py L24–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L24-L36) `get_data`; [gstr_1_books_map.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L437-L443) `GSTR1BooksData.prepare_hsn_data`; [gstr_1_books_map.py L445–471](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L445-L471) `GSTR1BooksData.get_structured_data`; [gstr_1_books_map.py L223–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L223-L266) `BooksDataMapper.process_data_for_hsn_summary`

**Tests cited** `TestHSNWiseSummaryOfInwardSupplies.test_ineligible_itc_invoice_counted_once`, `TestHSNWiseSummaryReport.test_hsn_summary_for_invoice_with_duplicate_items`, `TestHSNWiseSummaryReport.test_json_matches_report_for_bifurcate_box`, `TestHSNWiseSummaryReport.test_json_upload_for_missing_hsn_code`

---

<a id="i-rpt-108"></a>

### I-RPT-108 · Sum HSN quantities and tax

`calculation` · trigger `report:HSN-wise-summary of outward supplies` · applies to Sales Invoice, Purchase Invoice, Bill of Entry · India-specific · confidence high

For each group sum quantity, taxable value, integrated, central, state and combined cess separately. False or absent fields contribute zero. Round each sum to two places, then sum the rounded monetary components for document value and round again. The inward queries name their combined cess `cess_amount` while grouping reads `total_cess_amount`, so absent the latter the contribution is zero.

**Conditions**

- Apply to both directions after [I-RPT-107](/kb/rules/i-rpt-1/#i-rpt-107).

**Open questions**

- Is ignoring inward cess intended, or should the inward query supply the combined cess key expected by the mapper?

**Formula**

Document value = rounded sum of taxable value and four tax totals. Final quantity, document value, rate, taxable value and all four taxes use two-place floating conversion under [I-RPT-064](/kb/rules/i-rpt-1/#i-rpt-064).

**Evidence** [hsn_wise_summary_of_outward_supplies.py L145–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L145-L174) `process_hsn_data`; [hsn_wise_summary_of_inward_supplies.py L24–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L24-L36) `get_data`; [gstr_1_books_map.py L68–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L68-L74) `<module>`; [gstr_1_books_map.py L255–274](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L255-L274) `BooksDataMapper.process_data_for_hsn_summary`; [_shared.py L135–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L135-L142) `<module>`; [gstr1.py L54–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L54-L67) `<module>`; [gstr3b_inward_data.py L267–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L267-L279) `<module>`; [gstr3b_inward_data.py L311–323](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L311-L323) `<module>`; [_shared.py L140–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L140-L142) `sum_column`

**Tests cited** `TestHSNWiseSummaryOfInwardSupplies.test_ineligible_itc_invoice_counted_once`, `TestHSNWiseSummaryReport.test_hsn_summary_for_invoice_with_duplicate_items`, `TestHSNWiseSummaryReport.test_hsn_filter_shows_only_that_hsn`

---

<a id="i-rpt-109"></a>

### I-RPT-109 · Format HSN rows

`report` · trigger `report:HSN-wise-summary of outward supplies` · applies to Sales Invoice, Purchase Invoice, Bill of Entry · India-specific · confidence high

HSN result rows are shown in this column order: HSN code, description, unit (`uom`), total quantity, total value, rate, taxable value, integrated, central, state and cess amounts, and invoice type. Money columns use the cached default currency of the company. The unit is converted to its government code: a unit containing a hyphen on a code beginning with 99 becomes NA; otherwise the unit is uppercased and a hyphenated unit keeps only the part before the first hyphen, a recognised bare code becomes code, hyphen and name, and anything else becomes the OTH code with its name. The invoice type is the trimmed text after the last hyphen of the row `document_type`, so unsplit rows carry HSN Summary and split rows carry B2B or B2C. The column is hidden unless `bifurcate_hsn` is set.

**Edge cases**

- The `document_type` value stays in the row even when the invoice type column is hidden.
- The rate column is declared as a text column, so the appended total row ([I-RPT-169](/kb/rules/i-rpt-2/#i-rpt-169)) does not add rates.

**Evidence** [hsn_wise_summary_of_outward_supplies.py L42–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L42-L128) `get_columns`; [hsn_wise_summary_of_outward_supplies.py L166–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L166-L174) `process_hsn_data`; [__init__.py L1045–1062](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1045-L1062) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [gstr1.py L56–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L56-L56) `<module>`; [gstr_1_books_map.py L255–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L255-L265) `BooksDataMapper.process_data_for_hsn_summary`; [__init__.py L1053–1062](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1053-L1062) `_uom`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [gstr1.py L39–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L39-L41) `<module>`

**Tests cited** `TestHSNWiseSummaryReport.test_json_matches_report_for_bifurcate_box`

---

<a id="i-rpt-110"></a>

### I-RPT-110 · Download the displayed outward summary

`integration` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

The browser sends current filters, report name and report data to `get_json`. If the response has a message, download its data under its filename as JSON formatted with two spaces. Otherwise do nothing.

**Conditions**

- The download button is installed on report load.

**Edge cases**

- The data sent is the whole report result held by the page, so filtering typed into grid columns does not narrow the file.

**Evidence** [hsn_wise_summary_of_outward_supplies.js L62–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.js#L62-L85) `<module>`

---

<a id="i-rpt-111"></a>

### I-RPT-111 · Build HSN filing envelope

`integration` · trigger `api:india_compliance.gst_india.report.hsn_wise_summary_of_outward_supplies.hsn_wise_summary_of_outward_supplies.get_json` · applies to Sales Invoice · India-specific · confidence high

Require Sales Invoice access, parse the supplied filter and data JSON strings and check the company registration under [I-RPT-105](/kb/rules/i-rpt-1/#i-rpt-105). Require both dates and use the end month padded to two digits followed by year as `fp`. Return the supplied rows transformed under `hsn` with `gstin`, version `GST3.1.2` and literal hash placeholder `hash`. Lowercase the report name, replace spaces and hyphens by underscores and append the JSON extension.

**Conditions**

- Export uses caller data without requerying or comparing the date order.

**Refused when**

- Lack of Sales Invoice permission prevents export.
- A missing date stops generation and asks for both bounds.

**Evidence** [hsn_wise_summary_of_outward_supplies.py L177–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L177-L198) `get_json`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`

**Tests cited** `TestHSNWiseSummaryReport.test_hsn_filter_shows_only_that_hsn`, `TestHSNWiseSummaryReport.test_json_matches_report_for_bifurcate_box`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-112"></a>

### I-RPT-112 · Validate and map HSN filing lines

`validation` · trigger `called-by:get_json` · applies to Sales Invoice · India-specific · confidence high

The HSN download first requires both `from_date` and `to_date` (the envelope is described in [I-RPT-111](/kb/rules/i-rpt-1/#i-rpt-111)). It then numbers the supplied report rows from one and then skips each row whose `hsn_code` is exactly the literal Total. Every other row must carry an HSN code. Each kept row is mapped to `num` (its sequence number), `hsn_sc` (code), `uqc` (unit), `qty` (quantity), `rt` (rate) and `txval` (taxable value). `iamt`, `camt`, `samt` and `csamt` start at zero and have the integrated, central, state and cess totals added to them without further rounding. A non-empty description adds `desc`, which is trimmed, cut to the first 30 characters and trimmed again at the end.

**Refused when**

- An empty code on any non-total row aborts the export and tells the user to complete mandatory HSN data for filing.
- A download without a start date or without an end date is refused and the user is asked for both.

**Edge cases**

- Skipped total rows still consume sequence numbers.
- A missing tax amount has no fallback, so the addition fails.
- The browser sends the report data including the appended total row, and the server labels that row with a translated word. If the translation differs from the literal Total, this test does not skip the row, which is then treated as an HSN line.

**Porting notes**

- Identify the total row structurally instead of by its label.

**Evidence** [hsn_wise_summary_of_outward_supplies.py L193–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L193-L193) `get_json`; [hsn_wise_summary_of_outward_supplies.py L201–236](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L201-L236) `get_hsn_wise_json_data`; [__init__.py L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L25-L25) `<module>`; [__init__.py L44–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L44-L45) `truncate_hsn_description`; [query_report.py L915–917](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L915-L917) `add_total_row`; [query_report.js L1183–1183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/views/reports/query_report.js#L1183-L1183) `<module>`; [hsn_wise_summary_of_outward_supplies.js L68–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.js#L68-L74) `<module>`; [hsn_wise_summary_of_outward_supplies.py L185–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L185-L186) `get_json`

**Tests cited** `TestHSNWiseSummaryReport.test_hsn_filter_shows_only_that_hsn`, `TestHSNWiseSummaryReport.test_json_upload_for_missing_hsn_code`

---

<a id="i-rpt-113"></a>

### I-RPT-113 · Partition filing lines by buyer

`report` · trigger `called-by:get_json` · applies to Sales Invoice · India-specific · confidence high

Without a split put every retained line in one `data` array. With a split always return both `hsn_b2b` and `hsn_b2c`, retaining input order and original sequence numbers.

**Conditions**

- When `bifurcate_hsn` is true only the exact B2B HSN document type enters the business array. All other types enter the consumer array.

**Edge cases**

- A missing `document_type` key fails direct lookup when splitting.

**Evidence** [hsn_wise_summary_of_outward_supplies.py L238–254](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L238-L254) `get_hsn_wise_json_data`; [gstr1.py L39–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L39-L41) `<module>`

**Tests cited** `TestHSNWiseSummaryReport.test_json_matches_report_for_bifurcate_box`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-114"></a>

### I-RPT-114 · Initialize rate analysis

`defaulting` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Bill of Entry · India-specific · confidence high

Require an Indian company, range and voucher choice. Default to the user's company, previous calendar month and Sales Invoice. Offer optional registration per [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020) and both ordinary and reverse-charge sales or purchases.

**Conditions**

- Clear registration on company change or refresh if unchanged and refresh is allowed.

**Evidence** [gst_tax_rate_wise_summary.js L4–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.js#L4-L48) `<module>`; [utils.js L610–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L620) `<module>`; [utils.js L160–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L160-L169) `<module>`

---

<a id="i-rpt-115"></a>

### I-RPT-115 · Choose rate analysis lines

`report` · trigger `report:GST Tax Rate-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry · India-specific · confidence high

Unpack the range and join submitted headers to items by parent for the company and inclusive posting dates. Match any selected company GSTIN. Sales selects Sales Invoice and purchases select Purchase Invoice. Ordinary purchases append Bill of Entry. The mapped billing or supplier registration field adds no party predicate.

**Conditions**

- Invoices require in-scope status and a reverse-charge flag of 1 for reverse choices or 0 otherwise. Bills bypass both checks.
- Purchase invoices require `is_boe_applicable` equal to 0.

**Edge cases**

- An unmapped voucher type or malformed range has no fallback.

**Evidence** [gst_tax_rate_wise_summary.py L17–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L17-L38) `<module>`; [gst_tax_rate_wise_summary.py L41–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L41-L48) `execute`; [gst_tax_rate_wise_summary.py L99–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L99-L106) `get_data`; [gst_tax_rate_wise_summary.py L142–178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L142-L178) `get_doctype_wise_data`

**Tests cited** `TestGSTTaxRateWiseSummary.test_import_counted_once_from_boe`

---

<a id="i-rpt-116"></a>

### I-RPT-116 · Aggregate and order rate buckets

`calculation` · trigger `report:GST Tax Rate-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry · India-specific · confidence high

For Taxable items key by the combined numeric rate and display it followed by a space and percent sign. For others use treatment itself as key and description. Keep the first row per key and add subsequent taxable value, central, state, integrated and cess amounts without rounding. Display these amounts in cached company currency.

**Conditions**

- Use [I-RPT-115](/kb/rules/i-rpt-1/#i-rpt-115) and emit encountered keys only.

**Steps**

1. Use iteration order of the rate set containing 0.000, 0.100, 0.250, 1.000, 1.500, 3.000, 5.000, 6.000, 7.500, 12.000, 18.000, 28.000 and 40.000.
2. Then place Zero-Rated, Nil-Rated, Exempted, Non-GST and Out of Scope in that order.

**Edge cases**

- An unlisted key fails the ordering lookup.

**Porting notes**

- Set iteration does not guarantee ascending numeric order.

**Formula**

Rate = integrated + central + state rates. Cess = ordinary + non-ad-valorem cess.

**Evidence** [gst_tax_rate_wise_summary.py L9–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L9-L15) `<module>`; [gst_tax_rate_wise_summary.py L51–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L51-L96) `get_columns`; [gst_tax_rate_wise_summary.py L109–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L109-L139) `process_data`; [gst_tax_rate_wise_summary.py L150–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L150-L158) `get_doctype_wise_data`; [__init__.py L1431–1445](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1431-L1445) `<module>`

**Tests cited** `TestGSTTaxRateWiseSummary.test_import_counted_once_from_boe`

---

<a id="i-rpt-117"></a>

### I-RPT-117 · Validate party scope

`validation` · trigger `report:GSTIN Status` · applies to GSTIN, Customer, Supplier · India-specific · confidence high

Use an empty filter mapping by default and query Customer then Supplier. A truthy party type selects just that type if allowed. Validate before building the columns or reading registrations.

**Conditions**

- Reject a populated party type outside Customer and Supplier.

**Refused when**

- An invalid selection is reported with the supplied value and the two permitted choices.

**Evidence** [gstin_status.py L9–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L9-L9) `<module>`; [gstin_status.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L12-L17) `execute`; [gstin_status.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L21-L30) `GSTINDetailedReport.__init__`

**Tests cited** `TestGSTINStatus.test_lists_both_party_types`, `TestGSTINStatus.test_party_type_filter`, `TestGSTINStatus.test_invalid_party_type_filter`

---

<a id="i-rpt-118"></a>

### I-RPT-118 · Expose party names under naming series

`report` · trigger `report:GSTIN Status` · applies to GSTIN, Customer, Supplier · India-specific · confidence high

Show party type, dynamic party link, GSTIN, status, registration date, update timestamp, cancellation date, blocked state and refresh button. Insert party name after the party link and project it when either master uses Naming Series. Otherwise omit it.

**Conditions**

- The combined naming decision applies even when filtering to one party type.

**Settings**

- Buying Settings `supp_master_name` defaults to Supplier Name. Selling Settings `cust_master_name` defaults to Customer Name. Either Naming Series selection enables names.

**Evidence** [gstin_status.py L32–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L32-L35) `GSTINDetailedReport.__init__`; [gstin_status.py L37–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L37-L113) `GSTINDetailedReport.get_columns`; [gstin_status.py L131–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L131-L132) `GSTINDetailedReport.get_data`; [buying_settings.json L58–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L58-L64) `<module>`; [selling_settings.json L72–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L72-L79) `<module>`

---

<a id="i-rpt-119"></a>

### I-RPT-119 · Union master and address registrations

`report` · trigger `report:GSTIN Status` · applies to GSTIN, Customer, Supplier · India-specific · confidence medium

Join Address to Dynamic Link by parent and take distinct populated registrations, permitted party types from [I-RPT-117](/kb/rules/i-rpt-1/#i-rpt-117) and link names. Union these with nonempty GSTINs on each selected master using its type and document name. In naming-series mode include the corresponding display name from both sources.

**Conditions**

- Exclude null and empty GSTINs.
- With [I-RPT-118](/kb/rules/i-rpt-1/#i-rpt-118) enabled the address path inner joins both Customer and Supplier on the same link name before choosing a display name by type.

**Edge cases**

- A link name missing from either master then loses its address row. The direct master path remains available.

**Open questions**

- Should address registrations really require a name in both party masters when either uses naming series?

**Evidence** [gstin_status.py L147–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L147-L188) `GSTINDetailedReport._get_party_query`; [gstin_status.py L190–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L190-L204) `GSTINDetailedReport._get_party_doctype_query`

**Tests cited** `TestGSTINStatus.test_lists_both_party_types`, `TestGSTINStatus.test_party_type_filter`

---

<a id="i-rpt-120"></a>

### I-RPT-120 · Attach registration status

`report` · trigger `report:GSTIN Status` · applies to GSTIN, Customer, Supplier · India-specific · confidence high

Left join GSTIN by registration value to the combined parties and project status and registration, cancellation and last-update dates. Order by descending GSTIN modification timestamp. Only an exact zero blocked flag displays No, so null including a missing registration record displays Yes.

**Conditions**

- When a status is supplied require exact match. Otherwise retain unmatched parties.

**Evidence** [gstin_status.py L115–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L115-L145) `GSTINDetailedReport.get_data`

**Tests cited** `TestGSTINStatus.test_status_filter`

---
