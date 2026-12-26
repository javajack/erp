---
title: "I-RPT: rules 121 to 180"
description: "Rule catalogue for GST reports, part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [GST reports](/kb/india-gst/i-rpt/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-rpt-121"></a>

### I-RPT-121 · Display registration health

`report` · trigger `client` · applies to GSTIN, Customer, Supplier · India-specific · confidence high

Offer blank or either party type and blank or Active, Cancelled, Inactive, Provisional or Suspended. Enable HTML with cell height 35. Escape status text and show Active green, Cancelled red and other listed states black. Show update time relatively and tag the button with registration, party type and party.

**Conditions**

- Without row data leave the value unchanged. Other ordinary fields use default formatting.

**Porting notes**

- The update button places the registration, party type and party name into HTML attributes without escaping, so a party name containing quote characters can break the button.

**Evidence** [gstin_status.js L4–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.js#L4-L78) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-122"></a>

### I-RPT-122 · Force a registration lookup

`integration` · trigger `client` · applies to GSTIN, Customer, Supplier · India-specific · confidence high

On load bind a document click handler. Clicking an Update button disables every matching GSTIN button, shows a working label and awaits fresh status using the clicked party type and name and `force_update` true. The service parses string document context and bypasses freshness checks. On a truthy response repaint and mark updated, keeping buttons disabled.

**Conditions**

- No GSTIN yields no response.
- An omitted disabled argument in the button helper toggles current state.
- The server method makes no permission check on the registration or the named party.

**Refused when**

- A failed request or empty response triggers a red retry alert and restores the enabled update controls.

**Porting notes**

- The browser awaits the request. Repeated loads can register multiple handlers.

**Evidence** [gstin_status.js L80–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.js#L80-L134) `<module>`; [gstin.py L157–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L157-L181) `get_gstin_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-123"></a>

### I-RPT-123 · Check registration before forced lookup

`calculation` · trigger `client` · applies to GSTIN, Customer, Supplier · India-specific · confidence high

Outside import, uppercase and trim a supplied GSTIN and require 15 characters. Use digits followed by uppercase letters as the alphabet. Process all except the last character from left to right using alternating multipliers one and two starting with one. Validate the final character before the forced public lookup.

**Conditions**

- The click uses ordinary GSTIN validation, without the transporter exception.

**Refused when**

- Wrong length prompts correction to 15 characters.
- A mismatched final character triggers a check-digit error and a request to recheck the registration.

**Edge cases**

- Unknown characters before the check digit have index minus one. There is no separate alphabet rejection in this calculation.

**Formula**

For each weighted alphabet index add its floor quotient and remainder by alphabet length. Expected final index = negative accumulated sum modulo alphabet length.

**Evidence** [gstin_status.js L92–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.js#L92-L103) `<module>`; [gstin.py L76–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L76-L96) `create_or_update_gstin_status`; [gstin_info.py L217–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L217-L237) `fetch_gstin_status`; [__init__.py L379–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L379-L406) `validate_gstin`; [__init__.py L558–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L558-L577) `validate_gstin_check_digit`

---

<a id="i-rpt-124"></a>

### I-RPT-124 · Save forced registration results

`state` · trigger `client` · applies to GSTIN, Customer, Supplier · India-specific · confidence high

A forced lookup uses the public service even with electronic invoicing credentials and propagates errors. Load an existing GSTIN by returned registration or create one, apply returned registration, status, legal and trade names with blank name defaults, registration and cancellation dates and save ignoring permissions. Return the saved record.

**Conditions**

- During import or without a response skip saving.

**Steps**

1. Parse dates day first, leaving missing or unparsable values empty. Convert India local time to system time and remove timezone information.
2. Map ACT, CNL, INA, PRO and SUS to Active, Cancelled, Inactive, Provisional and Suspended respectively. Preserve other statuses. Map B to 1 and U or unknown to 0 for blocking.
3. Stamp current update time and substitute registration date for absent cancellation date when Cancelled.

**Edge cases**

- When the public service answers with error code FO8000, the lookup is treated as a result with status `Invalid` for the queried GSTIN. That status is not among the report filter choices and has no display colour.

**Porting notes**

- The public response mapping omits blocked status. An existing numeric flag falls through to zero on save.

**Evidence** [gstin_status.js L92–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.js#L92-L107) `<module>`; [gstin.py L14–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L14-L32) `<module>`; [gstin.py L76–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L76-L114) `create_or_update_gstin_status`; [gstin.py L173–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L173-L181) `get_gstin_status`; [gstin_info.py L226–254](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L226-L254) `fetch_gstin_status`; [gstin_info.py L266–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L266-L279) `get_formatted_response_for_status`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `parse_datetime`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [public.py L45–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L45-L59) `PublicAPI.is_ignored_error`

---

<a id="i-rpt-125"></a>

### I-RPT-125 · Repaint matching GSTIN cells

`state` · trigger `client` · applies to GSTIN, Customer, Supplier · India-specific · confidence high

Locate rendered cells titled with the updated GSTIN and use their row indices to replace status, registration date, update time, cancellation date and blocked text and parent titles. Replace cell text and title, refresh status color and relative time and use field formatters for dates.

**Conditions**

- A successful refresh supplies new values.
- Null or undefined blocking displays blank, numeric zero No and all other values Yes.

**Porting notes**

- This edits rendered cells directly. The stored grid rows are not explicitly updated.

**Evidence** [gstin_status.js L136–172](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.js#L136-L172) `<module>`; [gstin_status.js L48–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.js#L48-L54) `<module>`

---

<a id="i-rpt-126"></a>

### I-RPT-126 · Limit API usage date pickers

`defaulting` · trigger `client` · applies to Integration Request · India-specific · confidence high

Require both dates and default to six months before today through today. On load cap both date pickers at today. Offer endpoint, linked document and date grouping, initially endpoint.

**Evidence** [india_compliance_api_usage.js L4–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.js#L4-L38) `<module>`

---

<a id="i-rpt-127"></a>

### I-RPT-127 · Scope API requests

`report` · trigger `report:India Compliance API Usage` · applies to Integration Request · India-specific · confidence high

Take the start as supplied and append 23:59:59.999999 to the end date. Include Integration Request records created within those inclusive bounds only for the India Compliance API service. Select matching columns and data for Endpoint or Date and fall back to linked document for every other grouping.

**Conditions**

- No request outcome or company filter applies.

**Edge cases**

- The report code itself does not require the dates; only the form does ([I-RPT-126](/kb/rules/i-rpt-2/#i-rpt-126)).
- A missing report grouping selects the linked document grouping.

**Evidence** [india_compliance_api_usage.py L11–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L11-L16) `execute`; [india_compliance_api_usage.py L20–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L20-L24) `IndiaComplianceAPIUsageReport.__init__`; [india_compliance_api_usage.py L26–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L26-L33) `IndiaComplianceAPIUsageReport.get_columns`; [india_compliance_api_usage.py L97–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L97-L104) `IndiaComplianceAPIUsageReport.get_data`; [india_compliance_api_usage.py L153–160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L153-L160) `IndiaComplianceAPIUsageReport._get_api_requests_query`

**Tests cited** `TestIndiaComplianceAPIUsage.test_api_usage_counts_only_india_compliance_requests`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-128"></a>

### I-RPT-128 · Count calls by URL

`calculation` · trigger `report:India Compliance API Usage` · applies to Integration Request · India-specific · confidence high

In Endpoint mode group [I-RPT-127](/kb/rules/i-rpt-2/#i-rpt-127) rows by complete URL. Display the endpoint after replacing all occurrences of `https://asp.resilient.tech` with empty text next to the integer count. No ordering is requested.

**Conditions**

- URL replacement occurs only for display.

**Formula**

Request count = number of rows per original URL.

**Evidence** [india_compliance_api_usage.py L27–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L27-L28) `IndiaComplianceAPIUsageReport.get_columns`; [india_compliance_api_usage.py L35–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L35-L51) `IndiaComplianceAPIUsageReport._get_columns_by_endpoint`; [india_compliance_api_usage.py L98–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L98-L99) `IndiaComplianceAPIUsageReport.get_data`; [india_compliance_api_usage.py L106–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L106-L119) `IndiaComplianceAPIUsageReport._get_data_by_endpoint`; [base.py L29–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L29-L29) `<module>`

**Tests cited** `TestIndiaComplianceAPIUsage.test_api_usage_counts_only_india_compliance_requests`

---

<a id="i-rpt-129"></a>

### I-RPT-129 · Count calls by day

`calculation` · trigger `report:India Compliance API Usage` · applies to Integration Request · India-specific · confidence high

In Date mode take the database date part of each matching creation timestamp. Show only represented dates and integer counts with no requested order.

**Conditions**

- Use [I-RPT-127](/kb/rules/i-rpt-2/#i-rpt-127) in Date mode.

**Formula**

Request count = number of rows per creation date.

**Evidence** [india_compliance_api_usage.py L30–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L30-L31) `IndiaComplianceAPIUsageReport.get_columns`; [india_compliance_api_usage.py L53–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L53-L69) `IndiaComplianceAPIUsageReport._get_columns_by_date`; [india_compliance_api_usage.py L101–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L101-L102) `IndiaComplianceAPIUsageReport.get_data`; [india_compliance_api_usage.py L121–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L121-L133) `IndiaComplianceAPIUsageReport._get_data_by_date`

**Tests cited** `TestIndiaComplianceAPIUsage.test_api_usage_counts_only_india_compliance_requests`

---

<a id="i-rpt-130"></a>

### I-RPT-130 · Count calls by reference

`calculation` · trigger `report:India Compliance API Usage` · applies to Integration Request · India-specific · confidence high

For linked document or any fallback mode group [I-RPT-127](/kb/rules/i-rpt-2/#i-rpt-127) rows by reference type and name. Return a type link, a dynamic document link and an integer count, including missing reference groups. No ordering is requested.

**Conditions**

- The grouping is neither Endpoint nor Date.

**Formula**

Request count = number of rows per reference type and name pair.

**Evidence** [india_compliance_api_usage.py L33–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L33-L33) `IndiaComplianceAPIUsageReport.get_columns`; [india_compliance_api_usage.py L71–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L71-L95) `IndiaComplianceAPIUsageReport._get_columns_by_linked_doctype`; [india_compliance_api_usage.py L104–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L104-L104) `IndiaComplianceAPIUsageReport.get_data`; [india_compliance_api_usage.py L135–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L135-L151) `IndiaComplianceAPIUsageReport._get_data_by_linked_doctype`

**Tests cited** `TestIndiaComplianceAPIUsage.test_api_usage_counts_only_india_compliance_requests`

---

<a id="i-rpt-131"></a>

### I-RPT-131 · Set distributor register filters

`defaulting` · trigger `client` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Require a view, Indian company and range, defaulting to Purchase Invoice, user company and previous calendar month. Clear company GSTIN, party GSTIN and purchase reference on company change or refresh if unchanged unless suppressed. Both registration fields permit custom input and use the selected company's suggestions under [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020).

**Conditions**

- Purchase view shows returns and restricts invoice choices to submitted distributor-applicable purchases of the company.
- Only distribution and recipient views show party registration, credit notes and recipient state from the boot state list.

**Edge cases**

- The browser defines no supplier selector. The purchase query separately supports a supplied supplier filter.

**Evidence** [isd_invoice_register.js L31–121](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.js#L31-L121) `<module>`; [utils.js L160–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L160-L169) `<module>`; [utils.js L610–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L620) `<module>`; [isd_invoice_register.py L126–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L126-L127) `get_purchase_invoice_data`

---

<a id="i-rpt-132"></a>

### I-RPT-132 · Require distributor company

`validation` · trigger `report:ISD Invoice Register` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Normalize absent filters to an empty mapping. If a date range is populated unpack it over the individual dates before validation. All views require a company before any query.

**Conditions**

- No company is provided.

**Refused when**

- Missing company blocks all views with a company requirement.

**Evidence** [isd_invoice_register.py L40–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L40-L47) `execute`; [isd_invoice_register.py L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L18-L23) `validate_common_report_filters`

**Tests cited** `TestISDInvoiceRegister.test_company_is_mandatory`

---

<a id="i-rpt-133"></a>

### I-RPT-133 · Validate distributor dates

`validation` · trigger `report:ISD Invoice Register` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Require populated start and end dates, comparing them directly. Equal bounds pass and the date range, when used, supplies both bounds under [I-RPT-132](/kb/rules/i-rpt-2/#i-rpt-132).

**Conditions**

- Either bound is false or start exceeds end.

**Refused when**

- Either missing bound prompts a request for both dates.
- A reversed interval is rejected with a date ordering error.

**Evidence** [isd_invoice_register.py L25–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L25-L29) `validate_common_report_filters`

**Tests cited** `TestISDInvoiceRegister.test_date_range_is_mandatory`

---

<a id="i-rpt-134"></a>

### I-RPT-134 · Resolve recipient state exactly

`validation` · trigger `report:ISD Invoice Register` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Look up the exact state name in `STATE_NUMBERS` and concatenate its two-character code, a hyphen and the name. Compare against party place in distribution view and company place in recipient view. The codes are: Jammu and Kashmir 01, Himachal Pradesh 02, Punjab 03, Chandigarh 04, Uttarakhand 05, Haryana 06, Delhi 07, Rajasthan 08, Uttar Pradesh 09, Bihar 10, Sikkim 11, Arunachal Pradesh 12, Nagaland 13, Manipur 14, Mizoram 15, Tripura 16, Meghalaya 17, Assam 18, West Bengal 19, Jharkhand 20, Odisha 21, Chhattisgarh 22, Madhya Pradesh 23, Gujarat 24, Dadra and Nagar Haveli and Daman and Diu 26, Maharashtra 27, Karnataka 29, Goa 30, Lakshadweep Islands 31, Kerala 32, Tamil Nadu 33, Puducherry 34, Andaman and Nicobar Islands 35, Telangana 36, Andhra Pradesh 37, Ladakh 38, Other Countries 96 and Other Territory 97.

**Conditions**

- Only a populated `recipient_state` in either ISD view triggers lookup.

**Refused when**

- A name without a mapped code is identified as an invalid state and stops the query.

**Evidence** [isd_invoice_register.py L32–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L32-L37) `get_pos_for_state`; [isd_invoice_register.py L188–189](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L188-L189) `get_distribution_invoice_data`; [isd_invoice_register.py L243–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L243-L244) `get_recipient_invoice_data`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`

**Tests cited** `TestISDInvoiceRegister.test_invalid_recipient_state_is_rejected`

---

<a id="i-rpt-135"></a>

### I-RPT-135 · Select matching distributor columns and data

`report` · trigger `report:ISD Invoice Register` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Use distribution or recipient data and columns only for their respective exact document type selections. Default to purchase columns and rows for missing or unrecognized views. Resolve default currency through a per-company cache backed by the company record and use it on currency columns.

**Conditions**

- Run only after common validation.

**Evidence** [isd_invoice_register.py L40–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L40-L47) `execute`; [isd_invoice_register.py L50–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L50-L58) `get_data`; [isd_invoice_register.py L255–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L255-L265) `get_columns`; [isd_invoice_register.py L268–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L268-L275) `_currency_column`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

**Tests cited** `TestISDInvoiceRegister.test_purchase_invoice_view_reports_available_itc`, `TestISDInvoiceRegister.test_distribution_view_reports_available_and_distributed_itc`, `TestISDInvoiceRegister.test_recipient_view_reports_received_itc`

---

<a id="i-rpt-136"></a>

### I-RPT-136 · Calculate available credit by purchase rate

`calculation` · trigger `report:ISD Invoice Register` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Join purchase items by parent on submitted distributor-applicable purchases of the company in the inclusive posting period. Group by invoice and combined rate. Show registrations, supplier, invoice, date, supply place, repeated base grand total, supply type, return flag and ineligibility reason. Keep restricted purchases. Order by posting date descending then name ascending.

**Conditions**

- Purchase view requires `docstatus` and `is_isd_applicable` both equal to 1.
- Match supplied company GSTIN, supplier and purchase reference exactly.
- A truthy return filter requires `is_return` equal to 1. Otherwise include both directions.

**Edge cases**

- Without the return filter, returns appear with their stored signs.
- The query does not filter on the bill of entry or out of scope flags, so any submitted distributor-applicable purchase of the company is listed.
- The invoice total (`base_grand_total`) repeats on every rate row of an invoice; the browser total counts it once ([I-RPT-140](/kb/rules/i-rpt-2/#i-rpt-140)).

**Formula**

Rate = integrated + central + state + both cess rates. Taxable value = sum of `base_net_amount`. Each GST component sums its item amounts. Cess adds both cess sums without rounding.

**Evidence** [isd_invoice_register.py L64–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L64-L74) `get_purchase_invoice_data`; [isd_invoice_register.py L84–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L84-L135) `get_purchase_invoice_data`; [isd_invoice_register.py L278–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L278-L314) `_get_purchase_invoice_columns`

**Tests cited** `TestISDInvoiceRegister.test_purchase_invoice_view_reports_available_itc`, `TestISDInvoiceRegister.test_purchase_invoice_view_shows_pos_restricted_invoices_with_their_reason`

---

<a id="i-rpt-137"></a>

### I-RPT-137 · Classify distributor purchase geography

`report` · trigger `report:ISD Invoice Register` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Overseas and SEZ categories are always interstate. Otherwise equal first two characters of supplier registration and place of supply mean intrastate. All remaining cases, including a null comparison, are interstate.

**Conditions**

- Apply on purchase view rows under [I-RPT-136](/kb/rules/i-rpt-2/#i-rpt-136).

**Evidence** [isd_invoice_register.py L76–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L76-L82) `get_purchase_invoice_data`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`

**Tests cited** `TestISDInvoiceRegister.test_purchase_invoice_view_classifies_supply_type`

---

<a id="i-rpt-138"></a>

### I-RPT-138 · Compare available and distributed credit

`calculation` · trigger `report:ISD Invoice Register` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

For submitted distributions in the company's inclusive posting range left join source items by parent and distribution parent type. Group by distribution name and ineligibility flag. Show distributor company and recipient party registrations, recipient place, distribution, purchase, date, note flag and eligibility. Order newest date first then name ascending.

**Conditions**

- Apply exact supplied company and party GSTINs and state per [I-RPT-134](/kb/rules/i-rpt-2/#i-rpt-134). A truthy credit-note filter requires flag 1.
- Only zero ineligibility displays Eligible.

**Edge cases**

- Headers without children survive and sums can be null.
- Without the credit-note filter retain both directions at stored signs. The purchase reference is returned but does not restrict the distribution query.
- The ineligibility flag is a field of the distribution header, so the grouping yields one row per distribution invoice.
- No supplier or purchase reference filter applies to this view.

**Formula**

For available and distributed amounts separately sum stored integrated, central, state and expense values. Add the two cess sums for each. No recalculation of conversion or turnover occurs.

**Evidence** [isd_invoice_register.py L13–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L13-L15) `<module>`; [isd_invoice_register.py L141–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L141-L194) `get_distribution_invoice_data`; [isd_invoice_register.py L317–357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L317-L357) `_get_distribution_invoice_columns`

**Tests cited** `TestISDInvoiceRegister.test_distribution_view_reports_available_and_distributed_itc`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-139"></a>

### I-RPT-139 · Read credit received by a branch

`calculation` · trigger `report:ISD Invoice Register` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

For submitted recipient invoices in the company's inclusive posting range left join source items by parent and recipient parent type. Group by recipient name and ineligibility flag. Show distributor party and recipient company registrations, company place, recipient invoice, distribution link, external number, date, note flag and eligibility. Order newest date first then name ascending.

**Conditions**

- Apply exact optional company and party GSTINs and state under [I-RPT-134](/kb/rules/i-rpt-2/#i-rpt-134). A truthy note filter requires credit note flag 1.
- Only zero ineligibility displays Eligible.

**Edge cases**

- No internal reference is required. Missing children can yield null sums.
- A false credit-note filter leaves both notes and ordinary invoices in the result at stored signs.
- The supplier and purchase reference filters are not applied to this view.
- The ineligibility flag is a field of the recipient invoice header, so the grouping yields one row per invoice.

**Formula**

Received amounts = sums of distributed integrated, central, state and expense values and the sum of both distributed cess totals.

**Evidence** [isd_invoice_register.py L13–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L13-L15) `<module>`; [isd_invoice_register.py L200–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L200-L249) `get_recipient_invoice_data`; [isd_invoice_register.py L360–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L360-L400) `_get_recipient_invoice_columns`

**Tests cited** `TestISDInvoiceRegister.test_recipient_view_reports_received_itc`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-140"></a>

### I-RPT-140 · Deduplicate distributor register totals

`calculation` · trigger `client` · applies to Purchase Invoice, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

For visible rows only, count purchase invoice value once per invoice name. For each available amount remember the first visible distribution per purchase and include all rows of that distribution only. Sum taxable value, purchase tax components and all distributed and received components over every visible row. Return blank for other columns.

**Conditions**

- Use the filtered row order for both first-match choices.

**Steps**

1. Null and blank count as zero. For nonnumbers containing spaces keep just the last token if the first has no numeric prefix.
2. Remove configured grouping separators, normalize the decimal separator and parse the floating prefix or use zero if invalid.

**Formula**

Sum retained signed floating values starting at zero without rounding. Returns and notes receive no extra sign change.

**Evidence** [isd_invoice_register.js L6–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.js#L6-L29) `<module>`; [isd_invoice_register.js L123–165](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.js#L123-L165) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`

---

<a id="i-rpt-141"></a>

### I-RPT-141 · Default credit analysis to claim months

`defaulting` · trigger `client` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Require an Indian company, date range and either ITC Claim Period or Posting Date. Default to user company, previous calendar month and claim period. Registration is optional and suggestions exclude distributors under [I-RPT-020](/kb/rules/i-rpt-1/#i-rpt-020).

**Conditions**

- On company change clear GSTIN or refresh if unchanged unless suppressed.

**Evidence** [summary_of_itc_availed.js L4–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.js#L4-L47) `<module>`; [utils.js L160–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L160-L169) `<module>`; [utils.js L610–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L610-L620) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-142"></a>

### I-RPT-142 · Scope availed tax

`report` · trigger `report:Summary of ITC Availed` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Unpack the date range without a fallback and concatenate bill, purchase and recipient results in that order. Require submitted headers for the specified company and use the period behavior of [I-RPT-068](/kb/rules/i-rpt-1/#i-rpt-068). Match company GSTIN exactly when supplied.

**Conditions**

- An empty registration allows company-wide results.
- No journal entries are included.

**Edge cases**

- No filter excludes returns, debit notes or credit notes, so their stored signs net against the ordinary documents.

**Evidence** [summary_of_itc_availed.py L24–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L24-L26) `execute`; [summary_of_itc_availed.py L112–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L112-L115) `ITCAvailedData.__init__`; [summary_of_itc_availed.py L117–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L117-L124) `ITCAvailedData.apply_itc_period_filter`; [summary_of_itc_availed.py L126–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L126-L127) `ITCAvailedData._get_data`; [summary_of_itc_availed.py L203–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L203-L216) `ITCAvailedData._add_tax_fields_and_filters`; [summary_of_itc_availed.py L193–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L193-L199) `ITCAvailedData._get_isd_data`

**Tests cited** `TestSummaryOfITCAvailed.test_boe_classified_as_import_of_goods`, `TestSummaryOfITCAvailed.test_isd_recipient_invoice_reported_under_itc_from_isd`, `TestSummaryOfITCAvailed.test_isd_registrations_own_purchase_is_not_reported_as_availed`

---

<a id="i-rpt-143"></a>

### I-RPT-143 · Read availed purchase tax

`calculation` · trigger `report:Summary of ITC Availed` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Join items by parent. Carry category, stored credit classification, reverse charge, line fixed-asset marker and HSN. Read line central, state and integrated amounts and combine both cess amounts. There is no separate line eligibility check.

**Conditions**

- Apply [I-RPT-142](/kb/rules/i-rpt-2/#i-rpt-142).
- Require `is_boe_applicable`, `is_isd_applicable` and `is_out_of_scope_of_gst` equal to 0, treating null distributor applicability as zero.
- Exclude the place-of-supply restriction and allow a null reason as blank.

**Formula**

Purchase cess = `cess_amount` + `cess_non_advol_amount`.

**Evidence** [summary_of_itc_availed.py L129–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L129-L155) `ITCAvailedData._get_purchase_invoice_data`; [summary_of_itc_availed.py L203–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L203-L216) `ITCAvailedData._add_tax_fields_and_filters`

**Tests cited** `TestSummaryOfITCAvailed.test_service_purchase_is_grouped_under_input_services`, `TestSummaryOfITCAvailed.test_itc_restricted_by_place_of_supply_is_left_out`, `TestSummaryOfITCAvailed.test_isd_registrations_own_purchase_is_not_reported_as_availed`

---

<a id="i-rpt-144"></a>

### I-RPT-144 · Read availed import tax

`calculation` · trigger `report:Summary of ITC Availed` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Join bill items by parent and require a matching Item by item code. Use the master's fixed-asset flag and force goods import classification. Read central, state and integrated tax directly from the bill line.

**Conditions**

- Apply [I-RPT-142](/kb/rules/i-rpt-2/#i-rpt-142). An unmatched item drops the row.

**Formula**

Import cess = `cess_amount` + `cess_non_advol_amount`.

**Evidence** [summary_of_itc_availed.py L157–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L157-L176) `ITCAvailedData._get_bill_of_entry_data`; [summary_of_itc_availed.py L203–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L203-L216) `ITCAvailedData._add_tax_fields_and_filters`

**Tests cited** `TestSummaryOfITCAvailed.test_boe_classified_as_import_of_goods`

---

<a id="i-rpt-145"></a>

### I-RPT-145 · Read availed recipient tax

`calculation` · trigger `report:Summary of ITC Availed` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Require a matching ISD Source Item by parent and recipient parent type. Use distributor classification with distributed central, state and integrated amounts and combined distributed cess. No eligibility flag predicate is applied.

**Conditions**

- Apply [I-RPT-142](/kb/rules/i-rpt-2/#i-rpt-142).

**Edge cases**

- Recipient invoices flagged ineligible and credit notes are both included, credit notes with their stored sign.

**Formula**

Recipient cess = `distributed_cess` + `distributed_cess_non_advol`.

**Evidence** [summary_of_itc_availed.py L178–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L178-L201) `ITCAvailedData._get_isd_data`

**Tests cited** `TestSummaryOfITCAvailed.test_isd_recipient_invoice_reported_under_itc_from_isd`, `TestSummaryOfITCAvailed.test_isd_recipient_invoice_excluded_from_inward_domestic`

---

<a id="i-rpt-146"></a>

### I-RPT-146 · Prioritize availed credit classes

`report` · trigger `report:Summary of ITC Availed` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Use goods import classification first and service import second, even on reverse charge. Otherwise split reverse charge between exactly Unregistered and every other category. Then recognize distributor classification and send remaining rows to domestic supplies.

**Conditions**

- Only rows surviving the source queries participate.
- The distributor test applies after both reverse-charge branches.

**Evidence** [summary_of_itc_availed.py L29–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L29-L35) `<module>`; [summary_of_itc_availed.py L70–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L70-L92) `ITCAvailedCategory.get_category`

**Tests cited** `TestSummaryOfITCAvailed.test_boe_classified_as_import_of_goods`, `TestSummaryOfITCAvailed.test_service_purchase_is_grouped_under_input_services`, `TestSummaryOfITCAvailed.test_isd_recipient_invoice_reported_under_itc_from_isd`, `TestSummaryOfITCAvailed.test_isd_recipient_invoice_excluded_from_inward_domestic`

---

<a id="i-rpt-147"></a>

### I-RPT-147 · Choose capital, service or input breakdown

`report` · trigger `report:Summary of ITC Availed` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Service imports and distributor credit repeat their category as their sole child. In other categories a fixed-asset flag of 1 takes priority as capital goods. Remaining imported goods are inputs even with a service code. For remaining domestic or reverse-charge rows an HSN beginning with 99 selects input services, otherwise inputs.

**Conditions**

- A missing or false HSN is treated as empty.

**Evidence** [summary_of_itc_availed.py L38–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L38-L66) `<module>`; [summary_of_itc_availed.py L94–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L94-L108) `ITCAvailedCategory.get_subcategory`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`

**Tests cited** `TestSummaryOfITCAvailed.test_boe_classified_as_import_of_goods`, `TestSummaryOfITCAvailed.test_service_purchase_is_grouped_under_input_services`, `TestSummaryOfITCAvailed.test_isd_recipient_invoice_reported_under_itc_from_isd`

---

<a id="i-rpt-148"></a>

### I-RPT-148 · Roll up availed credit

`calculation` · trigger `report:Summary of ITC Availed` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Seed floating child maps in order for domestic, unregistered reverse charge, registered reverse charge, imported goods, imported services and distributor credit. Use inputs, capital goods and services in that order where applicable under [I-RPT-147](/kb/rules/i-rpt-2/#i-rpt-147). Emit every parent with successive letters starting at A and indent zero, followed by all its indent-one children. Show details and rupee-labelled integrated, central, state and cess columns.

**Conditions**

- Skip a class and child combination absent from the mapping.
- Empty children can omit amount keys while parent sums include zero.

**Edge cases**

- An explicit null is different from an absent amount key and has no numeric fallback in the addition.

**Formula**

For each component add each row value to its child, then add child values to the parent. Absent keys default to zero. There is no explicit rounding or conversion.

**Evidence** [summary_of_itc_availed.py L16–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L16-L21) `<module>`; [summary_of_itc_availed.py L44–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L44-L66) `<module>`; [summary_of_itc_availed.py L220–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L220-L226) `ITCAvailed.get_initial_summary`; [summary_of_itc_availed.py L228–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L228-L260) `ITCAvailed.get_columns`; [summary_of_itc_availed.py L262–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L262-L277) `ITCAvailed.get_data`; [summary_of_itc_availed.py L279–294](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L279-L294) `ITCAvailed._build_transformed_summary`; [summary_of_itc_availed.py L296–303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L296-L303) `ITCAvailed._aggregate_summary`

**Tests cited** `TestSummaryOfITCAvailed.test_boe_classified_as_import_of_goods`, `TestSummaryOfITCAvailed.test_service_purchase_is_grouped_under_input_services`, `TestSummaryOfITCAvailed.test_itc_restricted_by_place_of_supply_is_left_out`, `TestSummaryOfITCAvailed.test_isd_recipient_invoice_reported_under_itc_from_isd`, `TestSummaryOfITCAvailed.test_isd_recipient_invoice_excluded_from_inward_domestic`, `TestSummaryOfITCAvailed.test_isd_registrations_own_purchase_is_not_reported_as_availed`

---

<a id="i-rpt-149"></a>

### I-RPT-149 · Total only availed credit parents

`calculation` · trigger `client` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Bold each top-level cell after default formatting. Leave the details footer blank. Compute other footers from the whole grid data array without asking for filtered row indices.

**Conditions**

- Only rows at numeric indent zero contribute.

**Formula**

Column total = sum of parent values from zero, replacing false values by zero.

**Evidence** [summary_of_itc_availed.js L49–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.js#L49-L80) `<module>`

---

<a id="i-rpt-150"></a>

### I-RPT-150 · Bill of Entry Summary access and totals

`permission` · trigger `report:Bill of Entry Summary` · applies to Bill of Entry · India-specific · confidence high

The standard Bill of Entry Summary report uses Bill of Entry as its permission reference. Its default role list contains Purchase User, Accounts User, Accounts Manager, Auditor. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [bill_of_entry_summary.py L10–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L10-L18) `execute`; [bill_of_entry_summary.json L2–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.json#L2-L37) `<module>`

---

<a id="i-rpt-151"></a>

### I-RPT-151 · e-Invoice Summary access and totals

`permission` · trigger `report:e-Invoice Summary` · applies to Sales Invoice · India-specific · confidence high

The standard e-Invoice Summary report uses Sales Invoice as its permission reference. Its default role list contains Accounts Manager, Accounts User. The enabled report starts in live mode and omits a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [e_invoice_summary.py L14–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L14-L20) `execute`; [e_invoice_summary.json L2–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.json#L2-L31) `<module>`

---

<a id="i-rpt-152"></a>

### I-RPT-152 · GST Account-wise Summary access and totals

`permission` · trigger `report:GST Account-wise Summary` · applies to Purchase Invoice · India-specific · confidence high

The standard GST Account-wise Summary report uses Purchase Invoice as its permission reference. Its default role list contains Accounts User, Auditor, Accounts Manager. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [gst_account_wise_summary.py L14–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L14-L24) `execute`; [gst_account_wise_summary.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.json#L2-L35) `<module>`

---

<a id="i-rpt-153"></a>

### I-RPT-153 · GST Advance Detail access and totals

`permission` · trigger `report:GST Advance Detail` · applies to Payment Entry · India-specific · confidence high

The standard GST Advance Detail report uses Payment Entry as its permission reference. Its default role list contains Accounts User, Accounts Manager. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [gst_advance_detail.py L16–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L16-L18) `execute`; [gst_advance_detail.json L2–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.json#L2-L30) `<module>`

---

<a id="i-rpt-154"></a>

### I-RPT-154 · GST Balance access and totals

`permission` · trigger `report:GST Balance` · applies to GL Entry · India-specific · confidence high

The standard GST Balance report uses GL Entry as its permission reference. Its default role list contains Accounts User, Accounts Manager, Auditor. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [gst_balance.py L30–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L30-L53) `execute`; [gst_balance.json L2–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.json#L2-L31) `<module>`

---

<a id="i-rpt-155"></a>

### I-RPT-155 · GST Job Work Stock Movement access and totals

`permission` · trigger `report:GST Job Work Stock Movement` · applies to Subcontracting Order · India-specific · confidence high

The standard GST Job Work Stock Movement report uses Subcontracting Order as its permission reference. Its default role list contains Item Manager, Stock Manager, Stock User, Accounts Manager, Accounts User, Manufacturing Manager, Manufacturing User. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [gst_job_work_stock_movement.py L10–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L10-L12) `execute`; [gst_job_work_stock_movement.json L2–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.json#L2-L44) `<module>`

---

<a id="i-rpt-156"></a>

### I-RPT-156 · GST Purchase Register access and totals

`permission` · trigger `report:GST Purchase Register` · applies to Purchase Invoice · India-specific · confidence high

The standard GST Purchase Register report uses Purchase Invoice as its permission reference. Its default role list contains Purchase User, Accounts User, Auditor, Accounts Manager. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [gst_purchase_register.py L25–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L25-L31) `execute`; [gst_purchase_register.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.json#L2-L35) `<module>`

---

<a id="i-rpt-157"></a>

### I-RPT-157 · GST Sales Register access and totals

`permission` · trigger `report:GST Sales Register` · applies to Sales Invoice · India-specific · confidence high

The standard GST Sales Register report uses Sales Invoice as its permission reference. Its default role list contains Accounts Manager, Accounts User. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [gst_sales_register.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L12-L17) `execute`; [gst_sales_register.json L2–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.json#L2-L29) `<module>`

---

<a id="i-rpt-158"></a>

### I-RPT-158 · GST Tax Rate-wise Summary access and totals

`permission` · trigger `report:GST Tax Rate-wise Summary` · applies to Sales Invoice · India-specific · confidence high

The standard GST Tax Rate-wise Summary report uses Sales Invoice as its permission reference. Its default role list contains Accounts User, Accounts Manager, Auditor. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [gst_tax_rate_wise_summary.py L41–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L41-L48) `execute`; [gst_tax_rate_wise_summary.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.json#L2-L35) `<module>`

---

<a id="i-rpt-159"></a>

### I-RPT-159 · GSTIN Status access and totals

`permission` · trigger `report:GSTIN Status` · applies to GSTIN · India-specific · confidence high

The standard GSTIN Status report uses GSTIN as its permission reference. Its default role list contains System Manager, Accounts Manager, Accounts User. The enabled report starts in live mode and omits a server total row. Its configured timeout is 1500.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [gstin_status.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L12-L17) `execute`; [gstin_status.json L2–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.json#L2-L34) `<module>`

---

<a id="i-rpt-160"></a>

### I-RPT-160 · GSTR-3B Details access and totals

`permission` · trigger `report:GSTR-3B Details` · applies to Purchase Invoice · India-specific · confidence high

The standard GSTR-3B Details report uses Purchase Invoice as its permission reference. Its default role list contains Accounts User, Accounts Manager, Auditor. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [gstr_3b_details.py L15–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L15-L16) `execute`; [gstr_3b_details.json L2–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.json#L2-L33) `<module>`

---

<a id="i-rpt-161"></a>

### I-RPT-161 · HSN-wise-summary of inward supplies access and totals

`permission` · trigger `report:HSN-wise-summary of inward supplies` · applies to Purchase Invoice · India-specific · confidence high

The standard HSN-wise-summary of inward supplies report uses Purchase Invoice as its permission reference. Its default role list contains Accounts User, Auditor, Accounts Manager. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [hsn_wise_summary_of_inward_supplies.py L12–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L12-L21) `execute`; [hsn_wise_summary_of_inward_supplies.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.json#L2-L35) `<module>`

---

<a id="i-rpt-162"></a>

### I-RPT-162 · HSN-wise-summary of outward supplies access and totals

`permission` · trigger `report:HSN-wise-summary of outward supplies` · applies to Sales Invoice · India-specific · confidence high

The standard HSN-wise-summary of outward supplies report uses Sales Invoice as its permission reference. Its default role list contains Accounts Manager, Accounts User, Auditor. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [hsn_wise_summary_of_outward_supplies.py L19–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L19-L28) `execute`; [hsn_wise_summary_of_outward_supplies.json L2–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.json#L2-L31) `<module>`

---

<a id="i-rpt-163"></a>

### I-RPT-163 · India Compliance API Usage access and totals

`permission` · trigger `report:India Compliance API Usage` · applies to Integration Request · India-specific · confidence high

The standard India Compliance API Usage report uses Integration Request as its permission reference. Its default role list contains System Manager. The enabled report starts in live mode and omits a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [india_compliance_api_usage.py L11–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L11-L16) `execute`; [india_compliance_api_usage.json L2–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.json#L2-L27) `<module>`

---

<a id="i-rpt-164"></a>

### I-RPT-164 · ISD Invoice Register access and totals

`permission` · trigger `report:ISD Invoice Register` · applies to ISD Distribution Invoice · India-specific · confidence high

The standard ISD Invoice Register report uses ISD Distribution Invoice as its permission reference. Its default role list contains Purchase User, Accounts User, Accounts Manager, Auditor. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [isd_invoice_register.py L40–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L40-L47) `execute`; [isd_invoice_register.json L2–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.json#L2-L37) `<module>`

---

<a id="i-rpt-165"></a>

### I-RPT-165 · Summary of ITC Availed access and totals

`permission` · trigger `report:Summary of ITC Availed` · applies to Purchase Invoice · India-specific · confidence high

The standard Summary of ITC Availed report uses Purchase Invoice as its permission reference. Its default role list contains Accounts User, Purchase User, Accounts Manager, Auditor. The enabled report starts in live mode and requests a server total row.

**Conditions**

- The framework applies [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) to standard report requests.

**Evidence** [summary_of_itc_availed.py L24–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L24-L26) `execute`; [summary_of_itc_availed.json L2–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.json#L2-L37) `<module>`

---

<a id="i-rpt-166"></a>

### I-RPT-166 · Check linked report filters

`permission` · trigger `called-by:frappe.desk.query_report._run` · applies to all package reports · India-specific · confidence high

Before opening any listed report, use the requested user or the session user and parse string filters and client definitions as JSON. For each saved or client Link definition whose field is present, require select permission on its target type and supplied document.

**Conditions**

- Skip this step for empty filters. Other field types do not trigger this test.

**Refused when**

- A denied link selection stops report access and identifies the inaccessible document and type.

**Evidence** [query_report.py L310–313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L310-L313) `_run`; [query_report.py L1242–1269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1242-L1269) `validate_filters_permissions`; [bill_of_entry_summary.js L4–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.js#L4-L14) `<module>`; [e_invoice_summary.js L4–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.js#L4-L38) `<module>`; [gst_account_wise_summary.js L4–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.js#L4-L22) `<module>`; [gst_advance_detail.js L4–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.js#L4-L56) `<module>`; [gst_balance.js L5–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.js#L5-L45) `<module>`; [gst_job_work_stock_movement.js L4–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.js#L4-L22) `<module>`; [gst_purchase_register.js L15–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.js#L15-L32) `<module>`; [gst_sales_register.js L26–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.js#L26-L48) `<module>`; [gst_tax_rate_wise_summary.js L4–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.js#L4-L22) `<module>`; [hsn_wise_summary_of_inward_supplies.js L4–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.js#L4-L28) `<module>`; [hsn_wise_summary_of_outward_supplies.js L5–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.js#L5-L22) `<module>`; [isd_invoice_register.js L31–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.js#L31-L99) `<module>`; [summary_of_itc_availed.js L4–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.js#L4-L22) `<module>`

---

<a id="i-rpt-167"></a>

### I-RPT-167 · Enforce report roles and reference permission

`permission` · trigger `called-by:frappe.desk.query_report._run` · applies to all package reports · India-specific · confidence high

Read assigned roles by report name and replace them with the matched Custom Role list if that list is nonempty. An empty effective list allows everyone through the role step. Otherwise require at least one role in common. Check reference document report permission and then disabled state. The runner checks reference permission again.

**Conditions**

- Use the standard report metadata in [I-RPT-150](/kb/rules/i-rpt-2/#i-rpt-150) through [I-RPT-165](/kb/rules/i-rpt-2/#i-rpt-165) unless overridden.

**Refused when**

- Role mismatch denies access to the named report.
- Missing report permission on the reference type denies reporting on that type.
- A disabled report is refused as unavailable.
- A failed repeat permission check stops the runner with a report permission warning.

**Evidence** [query_report.py L49–62](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L49-L62) `get_report_doc`; [query_report.py L313–318](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L313-L318) `_run`; [report.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L151-L166) `Report.is_permitted`; [custom_role.py L34–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_role/custom_role.py#L34-L41) `get_custom_allowed_roles`; [bill_of_entry_summary.json L2–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.json#L2-L37) `<module>`; [e_invoice_summary.json L2–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.json#L2-L31) `<module>`; [gst_account_wise_summary.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.json#L2-L35) `<module>`; [gst_advance_detail.json L2–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.json#L2-L30) `<module>`; [gst_balance.json L2–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.json#L2-L31) `<module>`; [gst_job_work_stock_movement.json L2–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.json#L2-L44) `<module>`; [gst_purchase_register.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.json#L2-L35) `<module>`; [gst_sales_register.json L2–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.json#L2-L29) `<module>`; [gst_tax_rate_wise_summary.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.json#L2-L35) `<module>`; [gstin_status.json L2–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.json#L2-L34) `<module>`; [gstr_3b_details.json L2–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.json#L2-L33) `<module>`; [hsn_wise_summary_of_inward_supplies.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.json#L2-L35) `<module>`; [hsn_wise_summary_of_outward_supplies.json L2–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.json#L2-L31) `<module>`; [india_compliance_api_usage.json L2–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.json#L2-L27) `<module>`; [isd_invoice_register.json L2–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.json#L2-L37) `<module>`; [summary_of_itc_availed.json L2–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.json#L2-L37) `<module>`; [e_invoice_summary.py L54–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L54-L71) `get_data`; [gst_balance.py L30–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L30-L34) `execute`

---

<a id="i-rpt-168"></a>

### I-RPT-168 · Apply framework result permissions

`permission` · trigger `called-by:frappe.desk.query_report.generate_report_result` · applies to all package reports · India-specific · confidence high

Before totals, identify ordinary Link columns subject to user permissions, keeping the last column per target and removing fields without populated values. Resolve user match filters per linked type and mask reference-type protected fields on each row. With no match filters retain all rows. Otherwise admit empty rows and explicitly shared reference records or require a match for every constrained type.

**Conditions**

- Run for nonempty live results.
- The reference type can match through owner-scoped report rights and a matching User link that is the owner field.

**Steps**

1. For each remaining type try alternative match sets until one passes. Ignore the User link for owner in these tests.
2. Fail a set when an existing linked record lies outside its allowed list. A passing set additionally requires session-user unrestricted read on the reference type.
3. That read requires a standard or custom level-zero read grant for a user role without owner restriction.

**Evidence** [query_report.py L178–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L178-L184) `generate_report_result`; [query_report.py L1004–1048](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1004-L1048) `get_filtered_data`; [query_report.py L1051–1124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1051-L1124) `has_match`; [query_report.py L1128–1150](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1128-L1150) `has_unrestricted_read_access`; [query_report.py L1153–1187](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1153-L1187) `get_linked_doctypes`; [query_report.py L1231–1239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1231-L1239) `get_user_match_filters`; [bill_of_entry_summary.py L10–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L10-L18) `execute`; [e_invoice_summary.py L14–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L14-L20) `execute`; [gst_account_wise_summary.py L14–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L14-L24) `execute`; [gst_advance_detail.py L16–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L16-L18) `execute`; [gst_balance.py L30–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L30-L53) `execute`; [gst_job_work_stock_movement.py L10–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L10-L12) `execute`; [gst_purchase_register.py L25–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L25-L31) `execute`; [gst_sales_register.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L12-L17) `execute`; [gst_tax_rate_wise_summary.py L41–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L41-L48) `execute`; [gstin_status.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L12-L17) `execute`; [gstr_3b_details.py L15–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L15-L16) `execute`; [hsn_wise_summary_of_inward_supplies.py L12–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L12-L21) `execute`; [hsn_wise_summary_of_outward_supplies.py L19–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L19-L28) `execute`; [india_compliance_api_usage.py L11–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L11-L16) `execute`; [isd_invoice_register.py L40–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L40-L47) `execute`; [summary_of_itc_availed.py L24–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L24-L26) `execute`

---

<a id="i-rpt-169"></a>

### I-RPT-169 · Append the server total row

`calculation` · trigger `called-by:frappe.desk.query_report.generate_report_result` · applies to all package reports · India-specific · confidence high

For enabled totals on nonempty filtered results append a positional row initialized to blanks. Sum nonzero numeric currency, integer, float, duration and percentage cells without rounding, stripping commas and treating failed conversions as zero, and also add up populated time cells. Infer integer or float for untyped numeric cells. A link column that points to Currency shows the value of the first result row instead of a sum. Each percentage column is divided by the included row count, so a percentage column with only zero or empty cells shows zero, while other numeric columns with nothing to add stay blank. The first cell receives a total label unless its type is currency, integer, float, percentage, date, datetime or time.

**Conditions**

- Skip when `skip_total_row` is set or the report disables totals.
- Only tree mode with a populated parent excludes a row from numeric aggregation and denominator.

**Edge cases**

- Hierarchy indentation alone does not suppress detail rows. Browser totals can differ.

**Formula**

Percentage footer = nonzero percentage sum (zero if none) / included row count, using one for an empty denominator.

**Evidence** [query_report.py L178–187](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L178-L187) `generate_report_result`; [query_report.py L840–919](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L840-L919) `add_total_row`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [bill_of_entry_summary.py L10–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L10-L18) `execute`; [bill_of_entry_summary.json L2–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.json#L2-L37) `<module>`; [gst_account_wise_summary.py L14–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L14-L24) `execute`; [gst_account_wise_summary.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.json#L2-L35) `<module>`; [gst_advance_detail.py L16–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L16-L18) `execute`; [gst_advance_detail.json L2–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.json#L2-L30) `<module>`; [gst_balance.py L30–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L30-L53) `execute`; [gst_balance.json L2–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.json#L2-L31) `<module>`; [gst_job_work_stock_movement.py L10–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L10-L12) `execute`; [gst_job_work_stock_movement.json L2–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.json#L2-L44) `<module>`; [gst_purchase_register.py L25–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L25-L31) `execute`; [gst_purchase_register.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.json#L2-L35) `<module>`; [gst_sales_register.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L12-L17) `execute`; [gst_sales_register.json L2–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.json#L2-L29) `<module>`; [gst_tax_rate_wise_summary.py L41–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L41-L48) `execute`; [gst_tax_rate_wise_summary.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.json#L2-L35) `<module>`; [gstr_3b_details.py L15–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L15-L16) `execute`; [gstr_3b_details.json L2–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.json#L2-L33) `<module>`; [hsn_wise_summary_of_inward_supplies.py L12–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L12-L21) `execute`; [hsn_wise_summary_of_inward_supplies.json L2–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.json#L2-L35) `<module>`; [hsn_wise_summary_of_outward_supplies.py L19–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L19-L28) `execute`; [hsn_wise_summary_of_outward_supplies.json L2–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.json#L2-L31) `<module>`; [isd_invoice_register.py L40–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L40-L47) `execute`; [isd_invoice_register.json L2–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.json#L2-L37) `<module>`; [summary_of_itc_availed.py L24–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L24-L26) `execute`; [summary_of_itc_availed.json L2–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.json#L2-L37) `<module>`

---

<a id="i-rpt-170"></a>

### I-RPT-170 · Switch slow live reports to prepared mode

`automation` · trigger `called-by:frappe.desk.query_report._run` · applies to all package reports · India-specific · confidence high

Live standard execution passes a framework mapping to the module's `execute`. Unless already prepared or automation is disabled, start a 15-second timer. If it fires, a separate site connection sets the report's prepared flag and commits. Cancel the timer on exit including failure and cache elapsed seconds on success.

**Conditions**

- Prepared mode applies on a later request when enabled, not ignored and without custom columns. Otherwise run live.

**Porting notes**

- The timer and normal completion can race. This is framework behavior shared across the reports.

**Evidence** [report.py L199–229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L199-L229) `Report.execute_script_report`; [report.py L239–241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L239-L241) `Report.execute_module`; [report.py L545–550](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L545-L550) `enable_prepared_report`; [query_report.py L325–328](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L325-L328) `_run`; [query_report.py L346–349](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L346-L349) `_run`; [bill_of_entry_summary.py L10–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L10-L18) `execute`; [e_invoice_summary.py L14–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L14-L20) `execute`; [gst_account_wise_summary.py L14–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L14-L24) `execute`; [gst_advance_detail.py L16–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_advance_detail/gst_advance_detail.py#L16-L18) `execute`; [gst_balance.py L30–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L30-L53) `execute`; [gst_job_work_stock_movement.py L10–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L10-L12) `execute`; [gst_purchase_register.py L25–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L25-L31) `execute`; [gst_sales_register.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L12-L17) `execute`; [gst_tax_rate_wise_summary.py L41–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L41-L48) `execute`; [gstin_status.py L12–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L12-L17) `execute`; [gstr_3b_details.py L15–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L15-L16) `execute`; [hsn_wise_summary_of_inward_supplies.py L12–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L12-L21) `execute`; [hsn_wise_summary_of_outward_supplies.py L19–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L19-L28) `execute`; [india_compliance_api_usage.py L11–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/india_compliance_api_usage/india_compliance_api_usage.py#L11-L16) `execute`; [isd_invoice_register.py L40–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/isd_invoice_register/isd_invoice_register.py#L40-L47) `execute`; [summary_of_itc_availed.py L24–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L24-L26) `execute`

---

<a id="i-rpt-171"></a>

### I-RPT-171 · Customs report record restrictions check the customs number

`permission` · trigger `report:Bill of Entry Summary` · applies to Bill of Entry, Supplier · India-specific · confidence high

The customs query is built without permission conditions, so record restrictions on the user are applied only by the framework filtering of [I-RPT-168](/kb/rules/i-rpt-2/#i-rpt-168). Two columns are declared as links to Bill of Entry: the document name (`name`) and, after it, the customs number (`bill_of_entry_no`). The filter keeps only the last column for each linked type, so restrictions on Bill of Entry records are tested against the customs number and not the document name. Because a value that is not an existing record passes the test, a restricted bill is normally still listed.

**Conditions**

- The report returns rows and the user has record restrictions on a linked type.

**Edge cases**

- The supplier restriction is tested on the single highest supplier value of a bill. The purchase invoice and payment journal columns are plain data and are not tested. If no returned bill has a customs number, the Bill of Entry constraint is removed altogether.

**Porting notes**

- A re-implementation should decide deliberately whether to filter on the document name; reproducing the code exposes restricted bills. The customs number column also renders as a link to a document that usually does not exist.

**Evidence** [bill_of_entry_summary.py L40–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L40-L64) `get_data`; [bill_of_entry_summary.py L132–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/bill_of_entry_summary/bill_of_entry_summary.py#L132-L179) `get_columns`; [query_report.py L1153–1187](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1153-L1187) `get_linked_doctypes`; [query_report.py L1100–1112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1100-L1112) `has_match`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-172"></a>

### I-RPT-172 · Account analysis rows are not filtered by record permissions

`permission` · trigger `report:GST Account-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry, Journal Entry · India-specific · confidence high

The account analysis reads vouchers, their lines and charges with queries that carry no permission conditions, and it makes no company access check of its own. Its result columns are one text column and three numeric columns, none of them a link, so the framework has no linked value on which to apply record restrictions. A user who passes the report and filter checks therefore sees totals over every matching voucher of the selected company.

**Conditions**

- [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) are passed.

**Evidence** [gst_account_wise_summary.py L14–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L14-L24) `execute`; [gst_account_wise_summary.py L32–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L32-L58) `AccountWiseSummary.get_columns`; [gst_account_wise_summary.py L320–336](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_account_wise_summary/gst_account_wise_summary.py#L320-L336) `AccountWiseSummary.get_query_with_common_filters`; [query_report.py L1153–1166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1153-L1166) `get_linked_doctypes`

---

<a id="i-rpt-173"></a>

### I-RPT-173 · Dashboard count is guarded only by type report permission

`permission` · trigger `api:india_compliance.gst_india.report.e_invoice_summary.e_invoice_summary.get_e_invoice_count` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The count method of [I-RPT-018](/kb/rules/i-rpt-1/#i-rpt-018) is externally callable and passes whatever filters the caller sends to the list query. Its only explicit guard is report permission on each invoice type. It does not check the role list of the e-Invoice Summary report, the electronic invoicing switch or a company. A type the user cannot report on is skipped silently, so a user with neither permission gets a count of zero and no error.

**Evidence** [e_invoice_summary.py L149–165](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L149-L165) `get_e_invoice_count`; [e_invoice_summary.py L173–178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/e_invoice_summary/e_invoice_summary.py#L173-L178) `get_e_invoice_count`

---

<a id="i-rpt-174"></a>

### I-RPT-174 · Ledger read access is enough to open registration editing

`permission` · trigger `api:india_compliance.gst_india.report.gst_balance.gst_balance.get_pending_voucher_types` · applies to GL Entry, Custom Field · India-specific · confidence high

The lookup of [I-RPT-046](/kb/rules/i-rpt-1/#i-rpt-046) checks only read access to GL Entry for the supplied company, not write access and not the role list of the balance report. When it finds pending voucher types it nevertheless switches on editing after submission for their company registration field. That switch is a change to field metadata shared by all companies on the site, and the lookup itself does not switch it off again.

**Refused when**

- A user without read access to GL Entry for the company is refused.

**Evidence** [gst_balance.py L56–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L56-L68) `get_pending_voucher_types`; [update_company_gstin.py L172–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_gstin.py#L172-L183) `toggle_allow_on_submit`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-175"></a>

### I-RPT-175 · Registration repair relies on journal write access alone

`permission` · trigger `api:india_compliance.gst_india.report.gst_balance.gst_balance.update_company_gstin` · applies to GL Entry, Journal Entry · India-specific · confidence high

Beyond the company selection of [I-RPT-047](/kb/rules/i-rpt-1/#i-rpt-047), the repair method checks only Journal Entry write access per company. It makes no permission check on GL Entry and none on the role list of the balance report before running the repair of [I-RPT-048](/kb/rules/i-rpt-1/#i-rpt-048) to [I-RPT-050](/kb/rules/i-rpt-1/#i-rpt-050) for the allowed companies. The method accepts only POST requests and runs the repair within the request.

**Refused when**

- If no considered company passes the Journal Entry write test, the repair is refused with a permission error.

**Evidence** [gst_balance.py L71–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_balance/gst_balance.py#L71-L86) `update_company_gstin`

---

<a id="i-rpt-176"></a>

### I-RPT-176 · Sales register record restrictions test the customer name

`permission` · trigger `report:GST Sales Register` · applies to Sales Invoice, Customer · India-specific · confidence high

The register reads sales lines with a query that carries no permission conditions, so record restrictions are applied only by the framework filtering of [I-RPT-168](/kb/rules/i-rpt-2/#i-rpt-168). In the detail views the column declared as a link to Customer holds the customer name (`customer_name`), not the customer record name. Where the two differ, the value is normally not an existing Customer and passes the test, so a restricted customer's lines stay visible. The invoice column is a link to Sales Invoice and is tested.

**Conditions**

- A detail view returns rows and the user has record restrictions on a linked type.

**Edge cases**

- Overview has no link columns, so no record restriction applies to its totals.

**Evidence** [gst_sales_register.py L123–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L123-L136) `get_columns`; [gst_sales_register.py L58–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L58-L106) `get_columns`; [gstr_1_data.py L81–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L81-L147) `GSTR1Query.get_base_query`; [query_report.py L1100–1112](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1100-L1112) `has_match`

---

<a id="i-rpt-177"></a>

### I-RPT-177 · Inward reports do not restrict vouchers by user permission

`permission` · trigger `report:GST Purchase Register` · applies to Purchase Invoice, Bill of Entry, Journal Entry, ISD Recipient Invoice · India-specific · confidence high

Both the purchase register and GSTR-3B Details read inward vouchers with queries that carry no permission conditions. Their voucher number column is a dynamic link, which the framework does not treat as a restricted link. A user who passes the report and filter checks therefore sees rows of vouchers that record restrictions would otherwise hide. In item mode of the purchase register only the item and HSN link columns are tested.

**Conditions**

- The report returns rows; [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) are passed.

**Evidence** [gst_purchase_register.py L105–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L105-L140) `get_item_wise_columns`; [gst_purchase_register.py L81–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L81-L102) `initialize_columns`; [gstr_3b_details.py L70–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L70-L97) `BaseGSTR3BDetails.get_columns`; [gstr3b_inward_data.py L428–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L428-L439) `GSTR3BInwardQuery.get_query_with_common_filters`; [query_report.py L1153–1166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1153-L1166) `get_linked_doctypes`

---

<a id="i-rpt-178"></a>

### I-RPT-178 · Rate analysis totals are not filtered by user permission

`permission` · trigger `report:GST Tax Rate-wise Summary` · applies to Sales Invoice, Purchase Invoice, Bill of Entry · India-specific · confidence high

The rate analysis sums invoice and bill lines from queries that carry no permission conditions, and it makes no company access check of its own. Its columns are a description and currency amounts, with no link to a record. Record restrictions on the user therefore do not reduce any total.

**Conditions**

- [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) are passed.

**Evidence** [gst_tax_rate_wise_summary.py L51–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L51-L96) `get_columns`; [gst_tax_rate_wise_summary.py L142–178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_tax_rate_wise_summary/gst_tax_rate_wise_summary.py#L142-L178) `get_doctype_wise_data`; [query_report.py L1153–1166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1153-L1166) `get_linked_doctypes`

---

<a id="i-rpt-179"></a>

### I-RPT-179 · Registration status report ignores party record restrictions

`permission` · trigger `report:GSTIN Status` · applies to GSTIN, Customer, Supplier · India-specific · confidence high

Parties and their registrations are read from addresses and party masters with queries that make no permission check. The party column is a dynamic link, so the framework does not test it against the user's restrictions on Customer or Supplier. Only the party type and GSTIN columns are declared as links.

**Conditions**

- [I-RPT-166](/kb/rules/i-rpt-2/#i-rpt-166) and [I-RPT-167](/kb/rules/i-rpt-2/#i-rpt-167) are passed.

**Evidence** [gstin_status.py L42–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L42-L63) `GSTINDetailedReport.get_columns`; [gstin_status.py L147–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstin_status/gstin_status.py#L147-L188) `GSTINDetailedReport._get_party_query`; [query_report.py L1153–1166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1153-L1166) `get_linked_doctypes`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-rpt-180"></a>

### I-RPT-180 · Inward HSN lines differ from outward HSN lines

`calculation` · trigger `report:HSN-wise-summary of inward supplies` · applies to Purchase Invoice, Bill of Entry · India-specific · confidence high

Unlike the outward HSN report, the inward report does not settle rounding across the lines of an invoice before grouping: stored line values are rounded only when they are summed per HSN group ([I-RPT-108](/kb/rules/i-rpt-1/#i-rpt-108)). It also keeps the line quantity of services: a code beginning with 99 only gets the unit `OTH-OTHERS`, while the outward processing additionally sets its quantity to 0. Purchases that are applicable for distribution are included, because the purchase query filters only on the bill of entry and out of scope flags and the common document filters. The claim period basis is used only when the `filter_by` filter says ITC Claim Period; without it, documents are selected by posting date.

**Conditions**

- Applies to the inward HSN summary; the outward behaviour is stated only for comparison.

**Edge cases**

- The summary of ITC availed excludes distributor-applicable purchases ([I-RPT-143](/kb/rules/i-rpt-2/#i-rpt-143)), so its population differs from this report.

**Evidence** [gstr3b_inward_data.py L289–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L289-L293) `GSTR3BInwardQuery.get_base_purchase_query`; [gstr3b_inward_data.py L428–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L428-L439) `GSTR3BInwardQuery.get_query_with_common_filters`; [gstr3b_inward_data.py L498–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L498-L516) `GSTR3BInwardInvoices.get_processed_invoices`; [gstr3b_inward_data.py L552–556](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L552-L556) `GSTR3BInwardInvoices.process_uom`; [gstr_1_data.py L457–460](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L457-L460) `GSTR1Invoices.process_invoices`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [itc_claim.py L179–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L179-L187) `apply_period_filter`; [hsn_wise_summary_of_inward_supplies.py L24–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L24-L36) `get_data`

---
