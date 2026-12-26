---
title: "I-GSTR3B-ISD: rules 241 to 361"
description: "Rule catalogue for GSTR-3B, input service distribution, ITC-04, bill of entry and return export, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [GSTR-3B, input service distribution, ITC-04, bill of entry and return export](/kb/india-gst/i-gstr3b-isd/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr3b-isd-241"></a>

### I-GSTR3B-ISD-241 · Select advance ledger movements

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Read positive credits in account currency for advances and positive debits for adjustments. Separate the configured cess account from the other output accounts. Attach payment number, party, posting date and GSTIN to both, and reference name to adjustments.

**Conditions**

- Noncancelled Payment Entry ledger rows match company, populated output accounts, posting interval and optional GSTIN.

**Refused when**

- Generation fails when GST Settings has no Output GST account row for the company.

**Edge cases**

- The period test uses the ledger entry's posting date, while the row reports the Payment Entry's posting date.

**Formula**

Tax = sum of the selected side outside the cess account. Cess = sum on that account.

**Evidence** [gstr3b_outward_data.py L160–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L160-L192) `GSTR3BOutwardInvoices.get_advance_adjustment_invoices`; [gstr_1_data.py L1048–1096](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L1048-L1096) `<module>`; [gstr3b_outward_data.py L161–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L161-L162) `GSTR3BOutwardInvoices.get_advance_adjustment_invoices`; [__init__.py L799–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L799-L815) `get_gst_accounts_by_type`

**Tests cited** `TestGSTR3BReport.test_payment_entry_advance`, `TestGSTR3BReport.test_payment_entry_adjustment`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-242"></a>

### I-GSTR3B-ISD-242 · Derive payment bases

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Group advances by payment and subtract included base taxes on selected GST accounts from base paid amount, treating missing included taxes as zero. For adjustments join the reference by voucher detail, group by detail and convert allocated amount at source rate for Receive or target rate otherwise. Use positive sign for advances and negative for adjustments.

**Conditions**

- The advance or adjustment query has qualifying ledger movements.

**Formula**

Advance base = base paid − included taxes. Signed adjustment base = −allocated amount × party exchange rate.

**Evidence** [gstr3b_outward_data.py L160–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L160-L192) `GSTR3BOutwardInvoices.get_advance_adjustment_invoices`; [gstr_1_data.py L1015–1046](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L1015-L1046) `<module>`; [payment_entry.py L465–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L465-L494) `<module>`

**Tests cited** `TestGSTR3BReport.test_payment_entry_advance`, `TestGSTR3BReport.test_payment_entry_adjustment`

---

<a id="i-gstr3b-isd-243"></a>

### I-GSTR3B-ISD-243 · Allocate advance tax geographically

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Equal two-character prefixes of place and company GSTIN mean local, defaulting both missing strings to empty. Split signed tax into two independently rounded two-decimal halves locally, or use all as IGST otherwise. Multiply base and cess by the same sign. Classify as taxable Payment Entry with blank category, no interstate disclosure flag and optional adjustment reference.

**Conditions**

- A payment row and multiplier were supplied.

**Edge cases**

- The integrated amount, base and cess are not rounded in this step. Both local halves are rounded alike, so their sum can differ slightly from the signed tax.

**Formula**

GST rate = round(100 × original tax ÷ original taxable value, 2) or zero on a zero base. Local halves = round(signed tax ÷ 2, 2).

**Evidence** [gstr3b_outward_data.py L194–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L194-L229) `GSTR3BOutwardInvoices.get_advance_adjustment_rows`

**Tests cited** `TestGSTR3BReport.test_payment_entry_advance`, `TestGSTR3BReport.test_payment_entry_adjustment`, `TestGSTR3BReport.test_inter_state_advance_payment_entry`

---

<a id="i-gstr3b-isd-244"></a>

### I-GSTR3B-ISD-244 · Aggregate outward invoice groups

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Group by voucher type, invoice number, category and subcategory. Retain first-row metadata including the interstate flag. Add only taxable value, integrated, central, state and combined cess amounts from later rows.

**Conditions**

- Invoice grouping is requested.

**Edge cases**

- Sales rows carry no voucher type while purchase and payment rows do. An advance row and the adjustment rows of the same Payment Entry share one key, so within one period they are netted into a single row with the first row's details.
- The interstate flag of the first line decides the whole group: if it is clear, later qualifying lines of that invoice are not disclosed separately, and if it is set, non-qualifying lines in the same group are included in that disclosure.

**Formula**

Each outward amount = sum of the matching field across the group.

**Evidence** [gstr3b_outward_data.py L54–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L54-L60) `<module>`; [gstr3b_outward_data.py L276–278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L276-L278) `GSTR3BOutwardInvoices.update_invoice_amounts`; [gstr3b_outward_data.py L280–297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L280-L297) `GSTR3BOutwardInvoices.get_invoice_wise_data`; [gstr3b_outward_data.py L205–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L205-L209) `GSTR3BOutwardInvoices.get_advance_adjustment_rows`; [gstr_3b_report.py L189–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L189-L207) `GSTR3BReport._accumulate_inter_state_supply`

**Tests cited** `TestGSTR3BReport.test_gstr_3b_report`

---

<a id="i-gstr3b-isd-245"></a>

### I-GSTR3B-ISD-245 · Initialize the reporting period

`defaulting` · trigger `client` · applies to GSTR 3B Report · India-specific · confidence high

Install the regeneration dependency and reload on a generation event. Refresh year choices for all records and set the previous month and year only on new reports. For a new report with company use the first available GSTIN. A company change likewise selects the first option, while clearing company clears GSTIN.

**Conditions**

- A form loads or its company changes.

**Evidence** [gstr_3b_report.js L6–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L6-L21) `<module>`; [gstr_3b_report.js L83–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L83-L91) `<module>`; [gstr_3b_report.js L131–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L131-L140) `<module>`

---

<a id="i-gstr3b-isd-246"></a>

### I-GSTR3B-ISD-246 · Render and regenerate a saved report

`state` · trigger `client` · applies to GSTR 3B Report · India-specific · confidence high

Hide raw output and bind the primary save action to generation or regeneration, restoring it after edits. On saved reports show filing status, mark unsaved for repeat generation and render parsed output or progress and failure guidance. Offer JSON, Excel and PDF only with read access and output, encoding the document name. The list instead filters by generation status using orange for In Process, green for Generated and red for Failed.

**Conditions**

- The browser refreshes the form or list.

**Refused when**

- Blocked download windows prompt the user to allow popups.

**Evidence** [gstr_3b_report.js L23–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L23-L59) `<module>`; [gstr_3b_report.js L94–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L94-L129) `<module>`; [gstr_3b_report_list.js L1–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report_list.js#L1-L16) `<module>`

---

<a id="i-gstr3b-isd-247"></a>

### I-GSTR3B-ISD-247 · Regenerate GSTR-2B from the saved report

`integration` · trigger `client` · applies to GSTR 3B Report · India-specific · confidence high

Every saved GSTR 3B Report shows a Regenerate 2B button. It sends the company GSTIN, the return period and the document type to the portal regeneration service. The period is the month number and year as `MMYYYY`, and for a quarter label the last month of the quarter is used. If the service asks for an OTP the flow stops there, and if it returns an error type the error message is raised. Otherwise the browser polls the regeneration status with the returned reference until the status is no longer `IP`. Status `P` shows a success alert, status `ER` raises the returned error, and any other final status does nothing further.

**Conditions**

- The report has been saved and the user presses the regenerate button.

**Steps**

1. Call the server regeneration method with GSTIN, period and document type.
2. Stop on a failed call or an OTP request, and raise on a returned error type.
3. Wait 2000, 3000, 15000, 30000, 60000, 120000, 300000, 600000 and then 720000 milliseconds before successive status checks, continuing while the status is `IP`.
4. Report success for `P` or raise the error for `ER`.

**Refused when**

- A service reply carrying an error type raises the portal's error message.
- After all nine waits have been used with the status still in progress, the browser reports that regeneration of GSTR-2B failed.
- A final status of `ER` raises the error text returned by the status check.

**Edge cases**

- A status check whose server call fails ends the polling silently, with no success or failure message.

**Evidence** [gstr_3b_report.js L27–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L27-L27) `<module>`; [gstr_3b_report.js L61–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L61-L80) `<module>`; [gstr_2b.js L5–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gstr_2b.js#L5-L36) `<module>`; [gstr_2b.js L44–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gstr_2b.js#L44-L75) `<module>`; [utils.js L93–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L93-L113) `<module>`

---

<a id="i-gstr3b-isd-248"></a>

### I-GSTR3B-ISD-248 · Apply movement filters

`report` · trigger `report:GST Job Work Stock Movement, and api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Prepare stock, receipt, child and dynamic link sources. Restrict company only when supplied. Independently apply each supplied start and end to the date portion of posting date with inclusive comparisons.

**Conditions**

- The caller provides any subset of company and posting bounds.
- The report runs the dispatch queries for the Table 4 category and the receipt queries for the Table 5A category, stock entries first.

**Refused when**

- The report is refused when the category is missing.
- The report is refused when the from date is missing.
- The report is refused when the to date is missing.
- The report is refused when the from date is later than the to date.

**Edge cases**

- The report refuses to run without a category, a from date and a to date, or with a from date after the to date. These checks are made by the report class, not by the query class, so the export path does not apply them.

**Evidence** [itc_04_data.py L13–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L13-L23) `ITC04Query.__init__`; [itc_04_data.py L211–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L211-L222) `ITC04Query.get_query_with_common_filters`; [gst_job_work_stock_movement.py L20–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L20-L34) `JobWorkMovement.validate_filters`; [gst_job_work_stock_movement.py L40–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.py#L40-L46) `JobWorkMovement.data`

**Tests cited** `TestITC04Export.test_itc_04_export`, `TestITC04Export.test_table_5a_lists_raw_material_returned_by_job_worker`

---

<a id="i-gstr3b-isd-249"></a>

### I-GSTR3B-ISD-249 · Value dispatched items

`calculation` · trigger `report:GST Job Work Stock Movement, and api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Join items by parent and left join Item by code. Classify fixed assets as Capital Goods and everything else as Inputs. Preserve supplier, invoice, posting, return, place, base grand total, quantity, HSN, description, treatment and component rates and amounts. Missing code takes name, missing description and location take empty strings and absent treatment becomes Not Defined. Sort document names descending.

**Conditions**

- Submitted movements have detail rows and satisfy the shared filters.

**Formula**

Rate = CGST + SGST + IGST rates. Combined cess = both cess amounts. Total tax = three GST amounts + combined cess. Total amount = taxable value + total tax.

**Evidence** [itc_04_data.py L25–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L25-L80) `ITC04Query.get_base_query_table_4`

**Tests cited** `TestITC04Export.test_itc_04_export`

---

<a id="i-gstr3b-isd-250"></a>

### I-GSTR3B-ISD-250 · Select job-work dispatches

`report` · trigger `report:GST Job Work Stock Movement, and api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

The dispatch query for stock entries keeps only Stock Entry rows with purpose Send to Subcontractor. It requires the bill-to GSTIN, with an empty database value read as an empty string, to differ from the bill-from GSTIN. A dispatch whose bill-to GSTIN is empty therefore qualifies when the bill-from GSTIN is present. A row whose bill-from GSTIN is null is excluded by the comparison. The bill-to GSTIN is reported as the job worker GSTIN and the bill-from GSTIN as the company GSTIN, filtered by the company GSTIN when one is supplied. The unit is the detail row unit and the invoice type is Stock Entry.

**Conditions**

- A submitted Stock Entry passes the dispatch base.

**Edge cases**

- The exclusion of a null bill-from GSTIN follows from SQL comparison with null.

**Evidence** [itc_04_data.py L82–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L82-L104) `ITC04Query.get_query_table_4_se`

**Tests cited** `TestITC04Export.test_itc_04_export`

---

<a id="i-gstr3b-isd-251"></a>

### I-GSTR3B-ISD-251 · Select returned subcontract receipts as dispatches

`report` · trigger `report:GST Job Work Stock Movement, and api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Include returns only, with supplier GSTIN coalesced to empty different from company GSTIN. Filter company GSTIN when supplied and take stock unit and receipt document type.

**Conditions**

- A submitted Subcontracting Receipt passes the dispatch base.

**Edge cases**

- A receipt return with an empty supplier GSTIN qualifies when the company GSTIN is present. A null company GSTIN is excluded by the comparison.
- The query keeps the stored sign of quantity and amounts.

**Evidence** [itc_04_data.py L106–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L106-L127) `ITC04Query.get_query_table_4_sr`

---

<a id="i-gstr3b-isd-252"></a>

### I-GSTR3B-ISD-252 · Resolve incoming challans

`report` · trigger `report:GST Job Work Stock Movement, and api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Join detail by parent and left join Dynamic Link by parent name alone. Project linked type, linked name or blank and linked posting date from the union of type-matched Stock Entry and Subcontracting Receipt lookups. Include code or name, quantity, HSN, supplier, description, posting date, return flag, location, base total and treatment. Sort descending by movement name.

**Conditions**

- A submitted movement has item rows and passes shared filters.

**Edge cases**

- Multiple links can multiply details. The join does not first restrict the dynamic link parent type.
- A movement with no reference row yields an empty original challan number. A reference to another document type, or to a missing document, keeps the linked name but yields no original challan date.

**Evidence** [itc_04_data.py L129–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L129-L158) `ITC04Query.get_base_query_table_5A`; [itc_04_data.py L224–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L224-L232) `ITC04Query.get_challan_date_query`

**Tests cited** `TestITC04Export.test_table_5a_lists_raw_material_returned_by_job_worker`

---

<a id="i-gstr3b-isd-253"></a>

### I-GSTR3B-ISD-253 · Select returned stock from the worker

`report` · trigger `report:GST Job Work Stock Movement, and api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Only Material Transfer returns with unequal bill-from and bill-to registrations after replacing nulls by empty strings qualify. The worker bills from and the company bills to. Apply optional company GSTIN to bill-to, use stock document name or empty for worker challan and use detail unit.

**Conditions**

- A submitted stock movement meets incoming filters.

**Edge cases**

- A missing worker GSTIN still qualifies when the company side is populated.
- An empty company GSTIN likewise qualifies when the worker GSTIN is present. Rows where both are empty are excluded.

**Evidence** [itc_04_data.py L160–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L160-L184) `ITC04Query.get_query_table_5A_se`

**Tests cited** `TestITC04Export.test_table_5a_lists_raw_material_returned_by_job_worker`

---

<a id="i-gstr3b-isd-254"></a>

### I-GSTR3B-ISD-254 · Select normal subcontract receipts

`report` · trigger `report:GST Job Work Stock Movement, and api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Require a nonreturn and supplier GSTIN or empty different from company GSTIN, applying optional company registration directly. The supplier delivery note or empty becomes worker challan, while the receipt name remains the original invoice number. Use stock unit.

**Conditions**

- A submitted receipt meets incoming filters.

**Evidence** [itc_04_data.py L186–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L186-L209) `ITC04Query.get_query_table_5A_sr`

**Tests cited** `TestITC04Export.test_itc_04_export`

---

<a id="i-gstr3b-isd-255"></a>

### I-GSTR3B-ISD-255 · Return a job-work JSON package

`integration` · trigger `api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Parse filters and derive the period before gathering data. Remove the invalid-data marker, normalize grouped dictionaries to ordered value lists and convert sections to portal format. Return data containing `gstin` and `fp`, a separate invalid-data flag and a JSON filename joining ITC-04-Gov, GSTIN and period with hyphens.

**Conditions**

- The caller has export rights on GST Job Work Stock Movement.

**Refused when**

- Missing export access prevents generation.

**Edge cases**

- Only the type-level export right is checked. This endpoint does not check access to the company or GSTIN named in the filters.

**Evidence** [itc_04_export.py L20–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L20-L43) `download_itc_04_json`; [generate_gstr_1.py L789–812](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L789-L812) `<module>`

**Tests cited** `TestITC04Export.test_itc_04_export`, `TestITC04Export.test_table_5a_lists_raw_material_returned_by_job_worker`

---

<a id="i-gstr3b-isd-256"></a>

### I-GSTR3B-ISD-256 · Encode the smallest containing return period

`calculation` · trigger `called-by:get_return_period` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Read only the first two numeric segments. If the end year is later, extend its month by 12 per elapsed year. In order, test codes 13 for months 4–6, 14 for 7–9, 15 for 10–12, 16 for 1–3, 17 for 4–9, 18 for 10–15 and 19 for 4–15. Select the first with start month at least the lower bound and adjusted end at most the upper bound.

**Conditions**

- Both dates are supplied as hyphen-separated year and month with optional day.

**Steps**

1. Read the year and month of each boundary and extend the ending month for later years.
2. Test the quarter ranges first, then the half years and finally the year.
3. Return the first qualifying period code with the starting year, or refuse the range if none fits.

**Refused when**

- If no interval contains the dates, the user is told they do not fit the available quarterly, half-year or annual periods.

**Edge cases**

- Partial intervals qualify. There is no independent chronology check.
- The year suffix is the calendar year of the start date, so a January to March range is labelled with that calendar year and not with the year in which the financial year began.
- No guard handles a missing from or to date, and the parsing fails for it.

**Formula**

Period = selected code concatenated with start year.

**Evidence** [itc_04_export.py L46–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L46-L47) `get_return_period`; [itc_04_export.py L48–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L48-L50) `get_return_period.extract_year_month`; [itc_04_export.py L52–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L52-L77) `get_return_period`

**Tests cited** `TestITC04Export.test_itc_04_export`

---

<a id="i-gstr3b-isd-257"></a>

### I-GSTR3B-ISD-257 · Combine job-work tables

`report` · trigger `called-by:get_data` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

For each table concatenate stock entries before subcontract receipts. Convert incoming rows into FG Received and dispatches into RM Sent. Set `has_invalid_data` if any incoming row lacks an original challan, even when those rows are omitted from converted results.

**Conditions**

- The movement queries have run.

**Edge cases**

- The export builds both tables whatever category the report screen is showing.

**Evidence** [itc_04_export.py L80–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L80-L99) `get_data`; [itc04.py L6–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L6-L15) `<module>`; [itc_04_export.py L80–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L80-L93) `get_data`

**Tests cited** `TestITC04Export.test_itc_04_export`, `TestITC04Export.test_table_5a_lists_raw_material_returned_by_job_worker`

---

<a id="i-gstr3b-isd-258"></a>

### I-GSTR3B-ISD-258 · Group dispatch items by challan

`report` · trigger `called-by:process_table_4_data` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Use invoice number alone as group key and retain first place, flag N, original number and posting day formatted day-month-year with two-digit day and month. Append descriptions, full GST units, absolute quantity, taxable value and combined cess, preserving the three tax rates. Inputs use 8b and other goods 7b. No worker GSTIN is populated in this construction.

**Conditions**

- The dispatch table supplies movement rows.

**Edge cases**

- Identical numbers from different movement types coalesce.

**Evidence** [itc_04_export.py L102–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L102-L102) `process_table_4_data`; [itc_04_export.py L103–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L103-L114) `process_table_4_data.create_item`; [itc_04_export.py L116–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L116-L134) `process_table_4_data`; [__init__.py L1020–1037](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1020-L1037) `<module>`

**Tests cited** `TestITC04Export.test_itc_04_export`

---

<a id="i-gstr3b-isd-259"></a>

### I-GSTR3B-ISD-259 · Group receipts by both challans

`report` · trigger `called-by:process_table_5a_data` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence medium

Join original and worker numbers with a space-padded hyphen for the key. Retain both numbers, worker GSTIN, location and flag N on the first occurrence. Append original date and worker posting date as day-month-year, description, full GST unit, signed quantity and fixed nature Job Work. Skip missing originals.

**Conditions**

- An incoming row has an original challan number.

**Edge cases**

- Receipts with no supplier delivery note have an empty job work challan number, so several of them against one original challan merge into one group.
- A movement with several reference rows is listed once per reference, each under its own original challan.

**Open questions**

- Is the constant nature of work intended for every job?

**Evidence** [itc_04_export.py L137–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L137-L137) `process_table_5a_data`; [itc_04_export.py L138–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L138-L146) `process_table_5a_data.create_item`; [itc_04_export.py L148–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L148-L174) `process_table_5a_data`; [itc_04_data.py L195–196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L195-L196) `ITC04Query.get_query_table_5A_sr`; [itc_04_data.py L134–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L134-L135) `ITC04Query.get_base_query_table_5A`

**Tests cited** `TestITC04Export.test_itc_04_export`, `TestITC04Export.test_table_5a_lists_raw_material_returned_by_job_worker`

---

<a id="i-gstr3b-isd-260"></a>

### I-GSTR3B-ISD-260 · Translate units and state codes

`integration` · trigger `api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json (export direction), and the portal JSON to internal conversion` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

Both unit directions uppercase input. A hyphenated value yields its leading code, a recognized code expands to code and description and an unknown code uses OTH with its description. No HSN is passed. A numeric place expands with the matching state name, otherwise use text before the first hyphen.

**Conditions**

- The mapper encounters a mapped unit or location.

**Evidence** [__init__.py L1–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/__init__.py#L1-L14) `<module>`; [itc_04_json_map.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L43-L44) `ITC04DataMapper.__init__`; [itc_04_json_map.py L46–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L46-L47) `ITC04DataMapper.map_uom_from_gov`; [itc_04_json_map.py L49–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L49-L50) `ITC04DataMapper.map_uom_to_gov`; [itc04.py L18–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L18-L45) `<module>`; [__init__.py L1040–1062](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1040-L1062) `<module>`; [gstr_mapper_utils.py L110–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L110-L114) `<module>`

**Tests cited** `TestFGReceived.test_convert_to_internal_data_format`, `TestFGReceived.test_convert_to_gov_data_format`, `TestRMSent.test_convert_to_internal_data_format`, `TestRMSent.test_convert_to_gov_data_format`

---

<a id="i-gstr3b-isd-261"></a>

### I-GSTR3B-ISD-261 · Format each mapped record

`integration` · trigger `api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json, and the portal JSON to internal conversion, which only the tests reach` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

For each record the mapper walks its declared key mapping in the direction of conversion, reversing the mapping for portal output. A source key that is absent is read as empty text. Zero is kept, while a null value, empty text or an empty list is left out. A field with a formatter for that direction is passed through it. A result whose destination key is `txval`, `tx_i`, `tx_c`, `tx_s`, `tx_cs` or `qty` is then rounded to 2 decimals. The incoming `flag` field is dropped, the outgoing one is kept, and fields outside the mapping do not pass through.

**Conditions**

- The mapper converts a list of invoices or items.

**Steps**

1. Copy any supplied default values that are zero or not empty into the output.
2. Walk the mapping, reversed for portal output, skipping empty values and the incoming flag.
3. Apply the direction's formatter and round the designated destination fields.

**Edge cases**

- Rounding is chosen by destination key. Toward the portal it covers value, the three rates, cess and quantity. Toward the internal form only `qty` matches, so the taxable value, rates and cess keep their full precision.
- Lost quantity is never rounded in either direction.
- The RM Sent export uses the shared list and item conversions, while FG Received replaces both.

**Evidence** [itc_04_json_map.py L26–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L26-L44) `ITC04DataMapper.__init__`; [itc_04_json_map.py L52–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L52-L58) `ITC04DataMapper.convert_to_gov_data_format`; [itc_04_json_map.py L60–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L60-L61) `ITC04DataMapper.format_item_for_gov`; [itc04.py L18–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L18-L38) `<module>`; [gstr_mapper_utils.py L8–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L8-L91) `<module>`; [gstr_mapper_utils.py L45–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L45-L91) `GovDataMapper.format_data`

**Tests cited** `TestFGReceived.test_convert_to_gov_data_format`, `TestRMSent.test_convert_to_gov_data_format`

---

<a id="i-gstr3b-isd-262"></a>

### I-GSTR3B-ISD-262 · Read received-goods JSON

`integration` · trigger `called-by:convert_to_internal_data_format in the ITC-04 mapper module (only the tests reach it in this application)` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

For each `table5A` entry the mapper takes `o_chnum` and `jw2_chnum` from the first item only and writes them as the header's original and job worker challan numbers. It indexes the FG Received entry by those two numbers joined with a space-padded hyphen, so a later entry with the same pair replaces the earlier one. The header maps `ctin` and `jw_stcd` to worker GSTIN and state. Each item maps `o_chdt`, `jw2_chdt`, `nat_jw`, `uqc`, `qty`, `desc`, `lwqty` and `lwuqc` to the two dates, nature of job, unit, quantity, description, lost quantity and lost unit, with both unit fields expanded.

**Conditions**

- Each `table5A` invoice has a nonempty `items` list.

**Edge cases**

- No guard protects the first-item access, so an entry with a missing or empty `items` list fails.
- The challan numbers of second and later items are discarded, because items do not keep them.
- A missing number is left out of the header but still appears in the index key as the text form of an empty value, so entries lacking numbers can overwrite one another.
- No header totals and no zero defaults for amounts are produced for received goods.
- A numeric state code that matches no state expands with an empty-value marker in place of the name.

**Evidence** [itc_04_json_map.py L82–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L82-L97) `FGReceived.__init__`; [itc_04_json_map.py L99–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L99-L117) `FGReceived.convert_to_internal_data_format`; [itc_04_json_map.py L129–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L129-L135) `FGReceived.format_item_for_internal`; [itc04.py L6–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L6-L38) `<module>`; [itc04.py L48–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L48-L76) `<module>`; [gstr_mapper_utils.py L45–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L45-L50) `GovDataMapper.format_data`; [gstr_mapper_utils.py L110–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L110-L114) `GovDataMapper.map_place_of_supply`

**Tests cited** `TestFGReceived.test_convert_to_internal_data_format`

---

<a id="i-gstr3b-isd-263"></a>

### I-GSTR3B-ISD-263 · Repeat both identifiers on exported receipts

`integration` · trigger `api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

For each FG Received group the exporter remembers the group's original and job worker challan numbers. It adds them to every outgoing item as `o_chnum` and `jw2_chnum`, and the header itself carries neither number. It maps the remaining header and item fields back to portal keys, converting the unit, lost unit and state fields, and keeps the order of groups and items.

**Conditions**

- The normalized receipt group contains invoices.

**Edge cases**

- A group or item number that is null or empty text is left off the items.

**Evidence** [itc_04_json_map.py L67–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L67-L97) `FGReceived.__init__`; [itc_04_json_map.py L119–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L119-L127) `FGReceived.convert_to_gov_data_format`; [itc_04_json_map.py L137–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L137-L148) `FGReceived.format_item_for_gov`; [itc04.py L18–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L18-L38) `<module>`; [gstr_mapper_utils.py L45–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L45-L50) `GovDataMapper.format_data`

**Tests cited** `TestFGReceived.test_convert_to_gov_data_format`

---

<a id="i-gstr3b-isd-264"></a>

### I-GSTR3B-ISD-264 · Read dispatch JSON and sum tax rates

`calculation` · trigger `called-by:convert_to_internal_data_format in the ITC-04 mapper module (only the tests reach it in this application)` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

For each `m2jw` entry the mapper maps `chnum`, `chdt` and `itms` to original challan number, original challan date and items, and `ctin` and `jw_stcd` to worker GSTIN and state. Each item starts with taxable value, the three tax rates and cess set to zero, and then takes `uqc`, `qty`, `desc`, `txval`, `goods_ty`, `tx_i`, `tx_c`, `tx_s` and `tx_cs` as unit, quantity, description, value, goods type, rates and cess. It then adds the five amounts of all items into header totals and stores the entry under the text form of its challan number, the latest duplicate winning.

**Conditions**

- The `m2jw` category contains invoices.

**Edge cases**

- An entry with no items gets no header totals at all.
- Quantity and goods type receive no zero default, and quantity is not totalled.
- An entry with no challan number is stored under the text form of an empty value.
- Only quantity is rounded to 2 decimals in this direction.

**Formula**

`total_taxable_value`, `total_igst_rate`, `total_cgst_rate`, `total_sgst_rate` and `total_cess_amount` are each the unrounded sum of the matching item field. Rates are added without weighting.

**Evidence** [itc_04_json_map.py L172–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L172-L185) `RMSent.__init__`; [itc_04_json_map.py L187–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L187-L201) `RMSent.convert_to_internal_data_format`; [itc_04_json_map.py L203–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L203-L210) `RMSent.format_item_for_internal`; [itc_04_json_map.py L26–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L26-L32) `<module>`; [itc04.py L6–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L6-L76) `<module>`; [gstr_mapper_utils.py L95–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L95-L104) `<module>`; [gstr_mapper_utils.py L95–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L95-L101) `GovDataMapper.update_totals`; [gstr_mapper_utils.py L103–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L103-L104) `GovDataMapper.set_total_defaults`; [gstr_mapper_utils.py L88–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L88-L89) `GovDataMapper.format_data`; [itc_04_json_map.py L34–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L34-L41) `ITC04DataMapper`

**Tests cited** `TestRMSent.test_convert_to_internal_data_format`, `TestRMSent.test_convert_to_gov_data_format`

---

<a id="i-gstr3b-isd-265"></a>

### I-GSTR3B-ISD-265 · Route job-work sections

`integration` · trigger `api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json (portal direction). The internal direction is reached only by the tests` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

The module converters handle `table5A` as FG Received first and then `m2jw` as RM Sent, with a new mapper for each section. Toward the portal the input is keyed by the internal section names and the output by the portal keys. Toward the internal form it is the reverse. A section that is absent or empty is left out of the result, and unknown sections are ignored. The company GSTIN is handed to the exporting mapper, which ignores it.

**Conditions**

- The caller converts between internal groups and portal sections.

**Evidence** [itc_04_json_map.py L224–236](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L224-L236) `convert_to_internal_data_format`; [itc_04_json_map.py L239–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L239-L253) `convert_to_gov_data_format`; [itc04.py L6–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/itc04.py#L6-L15) `<module>`; [itc_04_json_map.py L52–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L52-L58) `ITC04DataMapper.convert_to_gov_data_format`; [itc_04_json_map.py L119–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L119-L127) `FGReceived.convert_to_gov_data_format`

**Tests cited** `TestFGReceived.test_convert_to_internal_data_format`, `TestFGReceived.test_convert_to_gov_data_format`, `TestRMSent.test_convert_to_internal_data_format`, `TestRMSent.test_convert_to_gov_data_format`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-266"></a>

### I-GSTR3B-ISD-266 · Enforce registration access before export operations

`permission` · trigger `called-by:export_file` · applies to GST Return Export · India-specific · confidence high

For a nonempty specific registration check Company read rights and resolve Company by direct GSTIN then the first dynamic address link. Check read access on a local GST Return Export document for that company. All uses an explicit or instance company instead. A blank registration bypasses the company lookup. The operations also require export permission.

**Conditions**

- Sync, summary, status, build and download carry a GSTIN permission wrapper.

**Refused when**

- All without company context raises a company requirement.
- An unknown registration reports that no company owns it.
- Company read denial prevents resolution.
- The company-specific permission check denies access to the selected company’s data.
- Missing export permission prevents the operation.

**Evidence** [gst_return_export.py L58–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L58-L71) `GSTReturnExport.sync_return_data`; [gst_return_export.py L106–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L106-L110) `GSTReturnExport.get_summary`; [gst_return_export.py L116–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L116-L120) `GSTReturnExport.get_sync_status`; [gst_return_export.py L179–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L179-L190) `export_file`; [gst_return_export.py L384–395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L384-L395) `download_export_file`; [__init__.py L348–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L348-L366) `<module>`; [__init__.py L273–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L273-L327) `<module>`

---

<a id="i-gstr3b-isd-267"></a>

### I-GSTR3B-ISD-267 · Resolve the return implementation

`integration` · trigger `called-by:get_exporter` · applies to GST Return Export · India-specific · confidence high

Convert GSTR-2A and GSTR-2B to `GSTR2a` and `GSTR2b` and leave other values unchanged. Select the corresponding registered exporter and construct its adapter with the requested GSTIN when needed.

**Conditions**

- The caller supplies a return label or internal value.

**Refused when**

- An unregistered type reports that export is unavailable for that return.

**Evidence** [gst_return_export.py L150–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L150-L154) `get_exporter`; [gst_return_export.py L157–159](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L157-L159) `get_adapter`; [return_adapters.py L53–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L53-L58) `normalize_return_type`; [gstr_2_export.py L631–634](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L631-L634) `<module>`; [gstr_utils.py L29–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L29-L31) `<module>`

**Tests cited** `TestGSTReturnExportController.test_get_summary_maps_return_type_and_delegates`

---

<a id="i-gstr3b-isd-268"></a>

### I-GSTR3B-ISD-268 · Expose portal month bounds

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.GSTReturnExport.get_period_bounds` · applies to GST Return Export · India-specific · confidence high

Return the earliest supported month and the first day of the latest available month. GSTR-2A starts July 2017 and extends to the current month. GSTR-2B starts July 2020 and extends to the preceding month from day 14 onward or two months back before that day.

**Conditions**

- The caller has export permission.

**Refused when**

- Without export permission the bounds lookup is denied.

**Evidence** [gst_return_export.py L126–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L126-L134) `GSTReturnExport.get_period_bounds`; [return_adapters.py L226–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L226-L229) `<module>`; [return_adapters.py L240–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L240-L243) `<module>`; [__init__.py L1600–1608](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1600-L1608) `<module>`

**Tests cited** `TestExportPermissions.test_period_bounds_require_permission`, `TestGSTReturnExportController.test_sync_status_stops_at_the_portal_cut_off`, `TestGSTReturnExportController.test_range_starts_where_the_return_does`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-269"></a>

### I-GSTR3B-ISD-269 · Clip the requested interval

`validation` · trigger `called-by:_periods` · applies to GST Return Export · India-specific · confidence high

Use the later of requested start and first supported day, and the earlier of requested end and actual portal cutoff date. Return each month inclusively as two-digit month and four-digit year. For GSTR-2B the cutoff shifts today by one month back on or after day 14 and two months back otherwise.

**Conditions**

- The requested return has a registered exporter.

**Refused when**

- An adjusted start after the end reports that no months qualify for that return.

**Evidence** [gst_return_export.py L137–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L137-L143) `_periods`; [__init__.py L1467–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1467-L1479) `<module>`; [__init__.py L1600–1608](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1600-L1608) `<module>`

**Tests cited** `TestGSTReturnExportController.test_sync_only_accepts_months_the_portal_can_serve`, `TestGSTReturnExportController.test_sync_status_stops_at_the_portal_cut_off`, `TestGSTReturnExportController.test_range_starts_where_the_return_does`, `TestGSTReturnExportController.test_export_before_the_return_existed_is_refused`

---

<a id="i-gstr3b-isd-270"></a>

### I-GSTR3B-ISD-270 · Filter selected months for resync

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.GSTReturnExport.sync_return_data` · applies to GST Return Export · India-specific · confidence high

Normalize the type and parse string periods as JSON. Retain only selected months in the allowed date range in input order. Request `download_all` so previous imports alone do not exclude a month. For GSTR-2B remove any month flagged `dont_redownload` in matching registration and return import logs. If no months remain, the endpoint returns an orange notice and skips authentication and queueing.

**Conditions**

- The caller passes registration and export checks.

**Steps**

1. Normalize the type and decode a string selection.
2. Intersect the selection with supported months and apply the return's redownload exclusions.
3. When the result is empty return the notice immediately.

**Refused when**

- Missing export rights deny sync.

**Evidence** [gst_return_export.py L58–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L58-L89) `GSTReturnExport.sync_return_data`; [purchase_reconciliation_tool.py L528–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L528-L581) `<module>`

**Tests cited** `TestGSTReturnExportController.test_sync_only_accepts_months_the_portal_can_serve`, `TestGSTReturnExportController.test_sync_reports_nothing_to_sync`

---

<a id="i-gstr3b-isd-271"></a>

### I-GSTR3B-ISD-271 · Authenticate before starting sync

`automation` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.GSTReturnExport.sync_return_data` · applies to GST Return Export · India-specific · confidence high

Validate the token in the request. A cached authenticated registration skips the probe. Otherwise fetch filing preference for the fiscal year and cache success for 60 × 15 seconds. Return requested or invalid OTP responses to the caller. Queue the registration, type and periods after commit on the long queue with timeout 1800 seconds, immediately in tests.

**Conditions**

- Eligible selected months remain.

**Steps**

1. Validate the token before scheduling the download and return handled authentication challenges to the caller.
2. After authentication enqueue the selected periods with the long-running worker, using immediate execution in tests.

**Refused when**

- An authentication exception other than the handled OTP cases propagates and prevents queueing.

**Evidence** [gst_return_export.py L58–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L58-L60) `<module>`; [gst_return_export.py L91–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L91-L103) `GSTReturnExport.sync_return_data`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `<module>`; [taxpayer_base.py L503–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L503-L522) `<module>`

---

<a id="i-gstr3b-isd-272"></a>

### I-GSTR3B-ISD-272 · Request a range summary

`report` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.GSTReturnExport.get_summary` · applies to GST Return Export · India-specific · confidence high

Normalize the return label, clip the requested month interval and return the registration adapter’s section and credit summary across that interval.

**Conditions**

- The caller passes GSTIN and export checks.

**Refused when**

- Without export access the summary request is denied.

**Evidence** [gst_return_export.py L106–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L106-L114) `GSTReturnExport.get_summary`

**Tests cited** `TestGSTReturnExportController.test_get_summary_maps_return_type_and_delegates`

---

<a id="i-gstr3b-isd-273"></a>

### I-GSTR3B-ISD-273 · Request sync state

`report` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.GSTReturnExport.get_sync_status` · applies to GST Return Export · India-specific · confidence high

The endpoint normalizes the return type, clips the requested dates to supported months and returns the adapter’s month-by-month storage status.

**Conditions**

- The caller passes GSTIN and export checks.

**Refused when**

- Without export access the status request is denied.

**Evidence** [gst_return_export.py L116–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L116-L124) `GSTReturnExport.get_sync_status`

**Tests cited** `TestGSTReturnExportController.test_sync_status_stops_at_the_portal_cut_off`

---

<a id="i-gstr3b-isd-274"></a>

### I-GSTR3B-ISD-274 · Refresh raw data and invalidate exports

`automation` · trigger `called-by:_sync_return_data` · applies to GST Return Export · India-specific · confidence high

Invoke the appropriate return downloader. Delete exports attached to the requested return logs and rebuild each period summary in order. Log names join internal type, period and GSTIN with hyphens. The downloader itself stores what it receives before the exports are invalidated, including the raw statement and the inward supply records ([I-GSTR3B-ISD-275](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-275), [I-GSTR3B-ISD-277](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-277), [I-GSTR3B-ISD-386](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-386), [I-GSTR2-RECO-049](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-049), [I-GSTR2-RECO-056](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-056)). A GSTR-2B download can also change return logs through its filing lookup ([I-GSTR3B-ISD-276](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-276)).

**Conditions**

- The queued sync has a resolved adapter.

**Steps**

1. Download the selected periods.
2. Invalidate attached exports, then rebuild cached summaries.

**Refused when**

- On exception publish `gstr_2a_2b_download_message` in red to the session user with exception detail and propagate the failure.

**Evidence** [gst_return_export.py L146–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L146-L147) `_log_names`; [gst_return_export.py L162–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L162-L176) `_sync_return_data`; [return_adapters.py L231–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L231-L232) `GSTR2AAdapter.download`; [return_adapters.py L245–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L245-L246) `GSTR2BAdapter.download`

**Tests cited** `TestExportFileLifecycle.test_sync_drops_the_months_exports`, `TestRawReturnDataRoundTrip.test_tool_sync_stores_the_summary`

---

<a id="i-gstr3b-isd-275"></a>

### I-GSTR3B-ISD-275 · Fetch supplier statement sections

`integration` · trigger `called-by:_sync_return_data` · applies to GST Return Export · India-specific · confidence high

For each period and configured action publish request progress. Log missing records, record queued tokens with integer retry minutes and skip inapplicable actions. Store successful data under lowercase action keys, create logs and save the month while skipping queued categories. Notify about queued responses and end progress explicitly when the last month had no data. Import log entries of a period are written only after all its actions were requested, then the period's data is saved. A category answered as not found is left out of the saved payload, while a queued category keeps its previously stored block ([I-GSTR3B-ISD-386](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-386)).

**Conditions**

- The adapter downloads GSTR-2A months.

**Refused when**

- Other portal errors identify the type, category, GSTIN and month and request retry.
- A response missing a populated action block is rejected as invalid with retry guidance.

**Evidence** [return_adapters.py L231–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L231-L232) `GSTR2AAdapter.download`; [__init__.py L82–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L82-L161) `<module>`; [__init__.py L375–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L375-L400) `save_gstr_2a`

---

<a id="i-gstr3b-isd-276"></a>

### I-GSTR3B-ISD-276 · Handle unavailable credit statements

`integration` · trigger `called-by:_sync_return_data` · applies to GST Return Export · India-specific · confidence high

Publish progress once per requested month. For ungenerated data with a filed return record no data and block redownload. Otherwise remember the first ungenerated month. Mark inapplicable months as missing and nonrepeatable and simple empty results as missing. Log queue identifiers with retry minutes. A premature request sends an orange notification and skips that month. The portal filing lookup also writes data. When the query returns a response, `update_gstr_returns_info` queues `process_gstr_returns_info` after commit, so a GSTR-2B download can create or change GST Return Logs. For each GSTR1 entry the job creates a missing log with filing status, acknowledgement number and filing date, and updates an existing log only when its acknowledgement number differs. It then advances the GSTR-1 filed-through date of the registration to the latest Filed period (`update_gstr_1_filed_upto`, [I-GSTR1-111](/kb/rules/i-gstr1-1/#i-gstr1-111)). For each Filed GSTR3B entry it creates or overwrites that period's log with the same three filing details ([I-GSTR1-112](/kb/rules/i-gstr1-1/#i-gstr1-112)). A failed query is only logged, because this path passes `throw` as False, and the period then counts as unfiled.

**Conditions**

- The adapter downloads GSTR-2B periods.

**Steps**

1. Decide that GSTR-3B is filed if the local GSTR3B return log of the period is Filed and has an `acknowledgement_number`; otherwise, when GSTIN information can be fetched, ask the portal for the fiscal year's filing list and look for a Filed GSTR3B of that period; otherwise treat it as not filed.

**Refused when**

- A failure of the portal filing query is raised only for callers that leave `throw` on. This download turns it off, so the failure is logged and the download continues.

**Edge cases**

- An unknown filing status counts as not filed, so the period can be offered for regeneration.
- Only the first ungenerated unfiled month of the request is offered for regeneration.

**Evidence** [return_adapters.py L245–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L245-L246) `GSTR2BAdapter.download`; [__init__.py L164–242](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L164-L242) `<module>`; [__init__.py L295–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L295-L314) `is_gstr_3b_filed_on_portal`; [gstin_info.py L354–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L354-L391) `update_gstr_returns_info`; [gst_return_log.py L218–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L218-L220) `process_gstr_returns_info`; [gst_return_log.py L223–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L223-L270) `process_gstr_1_returns_info`; [gst_return_log.py L273–295](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L273-L295) `process_gstr_3b_returns_info`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-gstr3b-isd-277"></a>

### I-GSTR3B-ISD-277 · Combine multipart credit statements

`integration` · trigger `called-by:_sync_return_data` · applies to GST Return Export · India-specific · confidence high

Remaining portal errors send a red notification and continue to the next period. For a positive file count fetch each numbered file starting at 1 and merge the data before saving. Otherwise save the response directly. Report queued work, end progress for an empty last month and publish the remembered regeneration month when present.

**Conditions**

- A GSTR-2B period reaches the response handling stage.

**Refused when**

- A numbered file without data stops sync and reports the failed part, count, registration and period.

**Evidence** [return_adapters.py L245–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L245-L246) `GSTR2BAdapter.download`; [__init__.py L244–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L244-L292) `<module>`

---

<a id="i-gstr3b-isd-278"></a>

### I-GSTR3B-ISD-278 · Reuse a fresh build on POST

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.export_file` · applies to GST Return Export · India-specific · confidence high

Normalize type, derive supported periods and effective grouping and retain the original dates in the request description. Default grouping is monthly. A matching reusable file returns its name, creation time and request immediately, skipping the queue.

**Conditions**

- An authorized caller posts registration, type, date range and optional grouping.

**Refused when**

- A caller without export permission cannot initiate the build.

**Evidence** [gst_return_export.py L179–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L179-L205) `export_file`; [template_exporter.py L25–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L25-L27) `<module>`

**Tests cited** `TestExportReuse.test_fresh_file_reused_then_resync_rebuilds`, `TestExportPermissions.test_export_endpoint_requires_permission`

---

<a id="i-gstr3b-isd-279"></a>

### I-GSTR3B-ISD-279 · Deduplicate export jobs

`automation` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.export_file` · applies to GST Return Export · India-specific · confidence high

Enqueue generation on the long queue with timeout 1500 seconds and deduplication by request filename. Pass the original dates, registration, normalized type, grouping, user and request time. A duplicate receives an orange busy response. A queued caller receives a pending download notice.

**Conditions**

- There is no reusable result.

**Edge cases**

- The job key is the export file name, which does not include the user, so a second user asking for the same export gets the busy response and the completion notice is addressed only to the first requester.

**Porting notes**

- The job identifier is independent of the requesting user.

**Evidence** [gst_return_export.py L207–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L207-L226) `export_file`; [gst_return_export.py L251–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L251-L253) `generate_file`

**Tests cited** `TestGSTReturnExportController.test_export_jobs_are_keyed_on_the_months_and_the_return`, `TestGSTReturnExportController.test_second_requester_is_told_a_build_is_running`

---

<a id="i-gstr3b-isd-280"></a>

### I-GSTR3B-ISD-280 · Recheck freshness inside the worker

`automation` · trigger `called-by:generate_file` · applies to GST Return Export · India-specific · confidence high

Recompute periods and look up a reusable file again. If none has appeared while waiting, build and save the export. Retain request parameters for delivery.

**Conditions**

- A queued export starts.

**Steps**

1. Recreate the supported period list from the original request.
2. Check whether a fresh file has become available during the wait.
3. Build and store a file only on a cache miss.

**Refused when**

- On failure publish the exception via `gst_return_export_ready` to the requesting user and rethrow it.

**Evidence** [gst_return_export.py L229–248](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L229-L248) `generate_file`; [gst_return_export.py L51–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L51-L51) `<module>`

**Tests cited** `TestExportReuse.test_fresh_file_reused_then_resync_rebuilds`

---

<a id="i-gstr3b-isd-281"></a>

### I-GSTR3B-ISD-281 · Notify the requesting user

`automation` · trigger `called-by:generate_file` · applies to GST Return Export · India-specific · confidence high

After commit publish `gst_return_export_ready` with filename and request to that user. If elapsed time from request exceeds 60 seconds, also create a notification with a URL-encoded request link to download. Equality or a missing request time normally yields realtime only.

**Conditions**

- The worker obtained a stored or reused filename.

**Evidence** [gst_return_export.py L250–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L250-L259) `generate_file`; [gst_return_export.py L51–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L51-L54) `<module>`

**Tests cited** `TestExportFileLifecycle.test_slow_build_also_rings_the_bell`, `TestExportFileLifecycle.test_quick_build_relies_on_realtime`

---

<a id="i-gstr3b-isd-282"></a>

### I-GSTR3B-ISD-282 · Store an export privately

`integration` · trigger `called-by:save_file` · applies to GST Return Export · India-specific · confidence high

The worker appends three hyphen-separated parts to the file stem before restoring the extension. They are the calendar date in year, month and day order without separators, the hour and minute together, and a six-character hash. It attaches the result privately to one requested return log containing raw data and uses the request tag as attachment field. The insert bypasses size and permission checks and returns the generated name.

**Conditions**

- The grouped export produced a name and bytes.

**Steps**

1. Build the requested content and timestamp its name.
2. Select a qualifying return log and insert the private attachment.

**Porting notes**

- The log selection is limited to one without explicit ordering and assumes at least one qualifying log remains.

**Evidence** [gst_return_export.py L262–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L262-L293) `save_file`; [gst_return_export.py L146–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L146-L147) `_log_names`; [gst_return_log.py L33–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L33-L35) `<module>`

**Tests cited** `TestExportFileLifecycle.test_built_export_hangs_off_the_log`, `TestExportFileLifecycle.test_rebuild_after_resync_is_downloadable`

---

<a id="i-gstr3b-isd-283"></a>

### I-GSTR3B-ISD-283 · Choose a workbook or compressed archive

`integration` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

For exactly one group return the exporter’s filename and bytes. For several groups write each nonempty workbook to a deflated in-memory ZIP, skipping empty groups. Keep an archive even if only one group produced content.

**Conditions**

- The selected periods have been grouped.

**Refused when**

- A single empty result or no written archive members tells the user to synchronize before exporting.

**Evidence** [gst_return_export.py L296–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L296-L320) `build_export`; [gst_return_export.py L323–324](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L323-L324) `_throw_no_data`

**Tests cited** `TestGroupedExport.test_single_group_stays_a_bare_workbook`, `TestGroupedExport.test_multiple_groups_are_zipped_one_workbook_each`, `TestGroupedExport.test_empty_groups_are_skipped_not_fatal`, `TestGroupedExport.test_all_groups_empty_still_throws`

---

<a id="i-gstr3b-isd-284"></a>

### I-GSTR3B-ISD-284 · Canonicalize grouping

`defaulting` · trigger `called-by:export_file` · applies to GST Return Export · India-specific · confidence high

Accept monthly, quarterly, `half_yearly`, yearly or all. Unknown values become monthly. If grouping yields at most one workbook, canonicalize the request to all.

**Conditions**

- The request has a supported period list.

**Evidence** [gst_return_export.py L327–330](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L327-L330) `effective_group_by`; [template_exporter.py L25–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L25-L27) `<module>`

**Tests cited** `TestGroupedExport.test_single_group_stays_a_bare_workbook`, `TestExportReuse.test_grouping_variants_do_not_share_a_zip`

---

<a id="i-gstr3b-isd-285"></a>

### I-GSTR3B-ISD-285 · Key the job and stored attachment

`naming` · trigger `called-by:export_file` · applies to GST Return Export · India-specific · confidence high

For one group use its workbook name. For multiple groups join display return, GSTIN, first and last periods separated by underscore, and grouping with hyphens and use a zip extension. The attachment field joins `gst_return_export`, grouping, first and last period with double underscores.

**Conditions**

- The request has chronologically ordered periods.

**Edge cases**

- The attachment tag omits GSTIN and type because the log names provide those dimensions.

**Evidence** [gst_return_export.py L333–341](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L333-L341) `export_file_name`; [gst_return_export.py L344–346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L344-L346) `export_key`; [gst_return_export.py L53–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L53-L53) `<module>`; [template_exporter.py L161–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L161-L162) `return_label`; [template_exporter.py L165–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L165-L168) `workbook_name`

**Tests cited** `TestExportReuse.test_endpoint_name_matches_built_name`, `TestExportReuse.test_grouping_variants_do_not_share_a_zip`

---

<a id="i-gstr3b-isd-286"></a>

### I-GSTR3B-ISD-286 · Select the newest usable private export

`report` · trigger `called-by:get_reusable_export` · applies to GST Return Export · India-specific · confidence high

Find the latest modification among such logs. Require a private File on a requested log with exactly the grouping/range tag and creation strictly after both latest sync and the instant 24 hours ago. Inspect only the newest match and require its URL to begin with the private files path followed by the expected basename stem. Otherwise return no match.

**Conditions**

- At least one requested log still contains raw data.

**Steps**

1. Find the latest modification among requested logs with raw data.
2. Restrict the private attachments by request tag, requested logs and both freshness thresholds.
3. Check the newest candidate's private path and expected name prefix. A mismatch ends the search.

**Edge cases**

- There is no creator filter. The check tests a prefix and does not fall back to older candidates.

**Evidence** [gst_return_export.py L349–381](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L349-L381) `get_reusable_export`; [gst_return_export.py L146–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L146-L147) `_log_names`

**Tests cited** `TestExportFileLifecycle.test_download_is_shared_between_users`, `TestExportFileLifecycle.test_download_never_serves_a_file_outside_the_private_store`, `TestExportFileLifecycle.test_download_never_serves_a_file_not_named_for_the_request`, `TestExportFileLifecycle.test_download_ignores_a_same_named_file_of_another_request`, `TestExportReuse.test_fresh_file_reused_then_resync_rebuilds`, `TestExportReuse.test_grouping_variants_do_not_share_a_zip`

---

<a id="i-gstr3b-isd-287"></a>

### I-GSTR3B-ISD-287 · Stream a request-scoped export

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.download_export_file` · applies to GST Return Export · India-specific · confidence high

Normalize type, periods and grouping then resolve a fresh private file solely from the request. Log access under the return log type with filename and extension. Send the private path stripped of its private prefix and set attachment disposition using the percent-encoded UTF-8 name.

**Conditions**

- The caller passes registration and export access checks.

**Steps**

1. Resolve the requested periods and effective grouping again and find a fresh authorized file.
2. Record the file access before sending the private content.
3. Set the download disposition using the encoded file name.

**Refused when**

- A caller without export permission is refused.
- An absent or stale file raises a missing-resource error advising a new export.

**Evidence** [gst_return_export.py L384–413](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L384-L413) `download_export_file`

**Tests cited** `TestExportFileLifecycle.test_download_streams_the_file`, `TestExportFileLifecycle.test_download_is_shared_between_users`, `TestExportFileLifecycle.test_download_refuses_when_nothing_was_built`, `TestExportFileLifecycle.test_download_never_serves_a_file_outside_the_private_store`, `TestExportFileLifecycle.test_download_never_serves_a_file_not_named_for_the_request`, `TestExportFileLifecycle.test_download_ignores_a_same_named_file_of_another_request`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-288"></a>

### I-GSTR3B-ISD-288 · Sweep tagged export attachments

`automation` · trigger `scheduler:daily` · applies to GST Return Export · India-specific · confidence high

Select File records on GST Return Log with attachment field matching the `gst_return_export` SQL prefix pattern. With a nonempty log list limit to those names regardless of age. Otherwise delete only records strictly older than one day. Delete permanently with permissions bypassed.

**Conditions**

- The daily scheduler runs at hour 3 and minute 0, or synchronization supplies log names.

**Edge cases**

- An empty log list selects the age sweep. No private-file predicate is added here.

**Evidence** [gst_return_export.py L416–432](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L416-L432) `delete_export_files`; [gst_return_export.py L53–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L53-L53) `<module>`; [hooks.py L520–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L520-L522) `<module>`; [gst_return_log.py L33–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L33-L35) `<module>`

**Tests cited** `TestExportFileLifecycle.test_sweep_drops_only_abandoned_files`, `TestExportFileLifecycle.test_sweep_spares_the_logs_own_attachments`, `TestExportFileLifecycle.test_sync_drops_the_months_exports`

---

<a id="i-gstr3b-isd-289"></a>

### I-GSTR3B-ISD-289 · Rank sections and count documents

`report` · trigger `report:GST Return Export` · applies to GST Return Export · India-specific · confidence high

Use B2B, B2BA, CDNR, CDNRA, ISD, ISDA, ECOM, ECOMA, IMPG, IMPGSEZ, TDS and TCS order, then unknown sections at equal last rank. Count mapped rows and sum taxable value and each of IGST, CGST, SGST and cess with numeric conversion and no explicit precision.

**Conditions**

- The adapter has mapped transaction rows.

**Formula**

Documents = row count. Each amount = sum of corresponding numeric values.

**Evidence** [return_adapters.py L25–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L25-L41) `<module>`; [return_adapters.py L61–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L61-L62) `section_rank`; [return_adapters.py L65–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L65-L71) `section_totals`

**Tests cited** `TestSummaryHelpers.test_section_rank_orders_known_sections`, `TestSummaryHelpers.test_section_rank_unknown_goes_last`, `TestComputeSummary2B.test_sections_come_in_portal_order`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-290"></a>

### I-GSTR3B-ISD-290 · Aggregate sections while retaining months

`calculation` · trigger `called-by:get_range_summary` · applies to GST Return Export · India-specific · confidence high

Index stored summaries by month. For each requested period present, accumulate counts, taxable value and the four tax amounts into one row per section and append the numeric monthly breakdown in request order. Return sections sorted by rank. Missing summaries add no row.

**Conditions**

- The caller supplies ordered periods.

**Formula**

Each section field = sum of monthly contributions for that section.

**Evidence** [return_adapters.py L81–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L81-L82) `ReturnAdapter.__init__`; [return_adapters.py L86–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L86-L103) `ReturnAdapter.get_range_summary`; [return_adapters.py L40–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L40-L41) `<module>`; [return_adapters.py L112–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L112-L115) `ReturnAdapter.get_range_summary`

**Tests cited** `TestRangeSummary.test_sections_summed_across_months_with_breakdown`

---

<a id="i-gstr3b-isd-291"></a>

### I-GSTR3B-ISD-291 · Combine credit cards across months

`calculation` · trigger `called-by:get_range_summary` · applies to GST Return Export · India-specific · confidence high

Sum the available, unavailable and reversal values independently across stored summaries with no further rounding. If no credit summary exists return null for that part of the response.

**Conditions**

- At least one indexed period supplies a credit summary.

**Formula**

Range card = sum of corresponding numeric monthly cards.

**Evidence** [return_adapters.py L105–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L105-L115) `ReturnAdapter.get_range_summary`; [return_adapters.py L43–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L43-L51) `<module>`

**Tests cited** `TestRangeSummary.test_itc_summed`, `TestRangeSummary.test_no_itc_when_no_month_has_it`

---

<a id="i-gstr3b-isd-292"></a>

### I-GSTR3B-ISD-292 · Use cached summaries only with raw data

`report` · trigger `called-by:get_range_summary` · applies to GST Return Export · India-specific · confidence high

Parse a populated cached summary or build and store a missing one on demand. Omit false results and restore requested month order. A saved summary on a log without raw data cannot be served.

**Conditions**

- Only logs matching type, month and GSTIN with `raw_gov_data` set qualify.

**Evidence** [return_adapters.py L117–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L117-L139) `ReturnAdapter.get_summaries`; [return_adapters.py L218–219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L218-L219) `ReturnAdapter._log_name`

**Tests cited** `TestComputeSummary2B.test_build_and_store_then_get_summaries_round_trip`, `TestRawReturnDataRoundTrip.test_summary_without_raw_is_not_served`

---

<a id="i-gstr3b-isd-293"></a>

### I-GSTR3B-ISD-293 · Invalidate and rebuild the month cache

`state` · trigger `called-by:build_and_store_summary` · applies to GST Return Export · India-specific · confidence high

Raw writes under a per-log file lock clear `section_summary`. Raw reads return null for a missing log and otherwise use the same lock. Store a computed summary as JSON only if its sections are nonempty, suppressing modification-time changes. Empty sections return null even with credit cards.

**Conditions**

- A raw payload is replaced or a summary is requested.

**Porting notes**

- The read and subsequent summary update do not share one continuous lock.

**Evidence** [return_adapters.py L141–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L141-L155) `ReturnAdapter.build_and_store_summary`; [gst_return_log.py L347–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L347-L366) `<module>`

**Tests cited** `TestComputeSummary2B.test_build_and_store_then_get_summaries_round_trip`, `TestRawReturnDataRoundTrip.test_store_get_and_overwrite`, `TestRawReturnDataRoundTrip.test_missing_period_returns_none`, `TestRawReturnDataRoundTrip.test_new_raw_clears_cached_summary`

---

<a id="i-gstr3b-isd-294"></a>

### I-GSTR3B-ISD-294 · Count normalized documents in populated sections

`report` · trigger `called-by:compute_summary` · applies to GST Return Export · India-specific · confidence high

Read stored data, taking the top level by default. For each registered category with populated lowercase groups instantiate its reader with no company, the registration, period and category. Count one transaction per flat record or nested document, merging supplier data under document data. Append extra sections, rank and attach credit cards. Base adapters add no extras or cards.

**Conditions**

- A monthly summary is being computed.

**Edge cases**

- The counting only reads the stored payload; it writes no inward supply records.
- Amounts are summed as stored: credit notes are not netted against invoices, and amended and original import entries of one category are counted together.
- Rejected documents under `docRejdata` are not part of the summary.

**Evidence** [return_adapters.py L157–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L157-L174) `ReturnAdapter.compute_summary`; [return_adapters.py L177–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L177-L179) `ReturnAdapter.raw_sections`; [return_adapters.py L181–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L181-L183) `ReturnAdapter.get_handler`; [return_adapters.py L185–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L185-L186) `ReturnAdapter.extra_sections`; [return_adapters.py L188–189](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L188-L189) `ReturnAdapter._itc_summary`; [__init__.py L12–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/__init__.py#L12-L39) `<module>`; [gstr.py L89–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L89-L118) `<module>`; [return_adapters.py L249–250](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L249-L250) `GSTR2BAdapter.raw_sections`; [return_adapters.py L65–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L65-L71) `section_totals`; [impg.py L56–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/impg.py#L56-L66) `get_entry_details_2b`; [gstr2.py L169–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L169-L169) `RawField2b`

**Tests cited** `TestComputeSummary2B.test_sections_come_in_portal_order`, `TestComputeSummary2A.test_summary_has_no_itc`, `TestComputeSummary2A.test_summary_reads_gov_keyed_notes`

---

<a id="i-gstr3b-isd-295"></a>

### I-GSTR3B-ISD-295 · Replace document amounts with rate totals

`calculation` · trigger `called-by:compute_summary` · applies to GST Return Export · India-specific · confidence high

The supplier statement reads `itm_det` under each `itms` entry, defaulting missing details to empty. The credit statement reads each `items` line directly. Replace taxable value, integrated, central, state and cess amounts with their respective line sums. Without lines the existing document mapping remains.

**Conditions**

- A category supports items and the transaction has nonempty rate lines.

**Edge cases**

- A supplier-statement (GSTR-2A) invoice or note with no rate lines has no document-level taxable or tax keys in its mapping, so it is counted with zero amounts.

**Formula**

Each replacement = sum of truthy mapped amounts for that field, starting at zero.

**Evidence** [return_adapters.py L157–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L157-L174) `ReturnAdapter.compute_summary`; [gstr.py L89–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L89-L118) `<module>`; [gstr.py L19–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L19-L19) `<module>`; [gstr_2a.py L22–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L22-L29) `<module>`; [gstr_2a.py L51–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L51-L59) `<module>`; [gstr_2b.py L23–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L23-L47) `<module>`; [steps.py L83–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L83-L88) `<module>`; [gstr2.py L152–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L152-L161) `<module>`; [gstr2.py L241–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L241-L249) `<module>`; [b2b.py L21–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/b2b.py#L21-L34) `<module>`

**Tests cited** `TestComputeSummary2B.test_reversal_amounts_add_up_from_rate_lines`, `TestComputeSummary2A.test_summary_reads_gov_keyed_notes`

---

<a id="i-gstr3b-isd-296"></a>

### I-GSTR3B-ISD-296 · Interpret documents without rate lines

`report` · trigger `called-by:compute_summary` · applies to GST Return Export · India-specific · confidence high

Distributor records supply three tax components and cess with no taxable amount. Imports supply taxable value, integrated tax and cess. TDS supplies deducted value as taxable value and three GST amounts. TCS uses its net taxable amount, three GST amounts and cess. These values feed section totals directly.

**Conditions**

- The section represents distributor, import, deduction or collection data.

**Evidence** [return_adapters.py L157–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L157-L174) `ReturnAdapter.compute_summary`; [__init__.py L12–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/__init__.py#L12-L39) `<module>`; [isd.py L16–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/isd.py#L16-L87) `<module>`; [impg.py L10–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/impg.py#L10-L66) `<module>`; [tds_tcs.py L7–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/tds_tcs.py#L7-L39) `<module>`

---

<a id="i-gstr3b-isd-297"></a>

### I-GSTR3B-ISD-297 · Determine month synchronization

`state` · trigger `called-by:get_sync_status` · applies to GST Return Export · India-specific · confidence high

Match log names formed from type, period and GSTIN. Only a populated raw payload marks a month synchronized. Return each requested month in input order with its flag and string modification time or null. Set `has_missing_sync` when any period lacks such a log.

**Conditions**

- The caller requests period statuses for a GSTIN.

**Evidence** [return_adapters.py L193–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L193-L216) `ReturnAdapter.get_sync_status`; [return_adapters.py L218–219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L218-L219) `ReturnAdapter._log_name`

**Tests cited** `TestComputeSummary2B.test_sync_status_tracks_stored_payload`

---

<a id="i-gstr3b-isd-298"></a>

### I-GSTR3B-ISD-298 · Alias government note keys

`report` · trigger `called-by:compute_summary` · applies to GST Return Export · India-specific · confidence high

Keep top-level sections and overlay `cdnr` from populated `cdn` and `cdnra` from populated `cdna`. Empty government values leave existing aliases intact. This adapter inherits no extra sections or ITC summary.

**Conditions**

- The GSTR-2A adapter receives a raw object.

**Evidence** [return_adapters.py L231–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L231-L232) `GSTR2AAdapter.download`; [return_adapters.py L235–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L235-L237) `GSTR2AAdapter.raw_sections`; [return_adapters.py L185–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L185-L186) `ReturnAdapter.extra_sections`; [return_adapters.py L188–189](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L188-L189) `ReturnAdapter._itc_summary`; [return_adapters.py L222–223](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L222-L223) `<module>`

**Tests cited** `TestComputeSummary2A.test_summary_has_no_itc`, `TestComputeSummary2A.test_summary_reads_gov_keyed_notes`

---

<a id="i-gstr3b-isd-299"></a>

### I-GSTR3B-ISD-299 · Aggregate credit reversals separately

`report` · trigger `called-by:compute_summary` · applies to GST Return Export · India-specific · confidence high

Fold `itcrev` inside the document block to a dictionary. Uppercase each category, ignore unsupported categories and read transactions for supported groups. Combine them in one ITC Reversal section only if any rows exist. A reversal-only month can therefore have a summary.

**Conditions**

- The GSTR-2B adapter reads `docdata` or an empty mapping.

**Evidence** [return_adapters.py L249–250](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L249-L250) `GSTR2BAdapter.raw_sections`; [return_adapters.py L252–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L252-L260) `GSTR2BAdapter.extra_sections`; [return_adapters.py L39–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L39-L39) `<module>`; [gstr2.py L164–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L164-L179) `<module>`

**Tests cited** `TestComputeSummary2B.test_reversal_documents_get_their_own_section`, `TestComputeSummary2B.test_a_reversal_only_month_still_has_a_summary`, `TestComputeSummary2B.test_reversal_amounts_add_up_from_rate_lines`

---

<a id="i-gstr3b-isd-300"></a>

### I-GSTR3B-ISD-300 · Compute portal credit cards

`calculation` · trigger `called-by:compute_summary` · applies to GST Return Export · India-specific · confidence high

For each requested part add IGST, CGST, SGST and cess, with absent taxes contributing zero. Available adds `nonrevsup`, `isdsup`, `revsup` and `imports` in `itcavl` and subtracts `othersup` in both `itcavl` and `itcunavl`. Unavailable includes only the first three supply parts of `itcunavl`. Reversal includes only `nonrevsup` in `itcrev`.

**Conditions**

- The GSTR-2B adapter reads `itcsumm`, defaulting missing blocks to empty.

**Edge cases**

- The cards are produced even when `itcsumm` is missing, all zeros, so a range that contains any stored credit-statement summary shows cards rather than null.

**Formula**

Round each signed sum of part taxes to two decimal places.

**Evidence** [return_adapters.py L40–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L40-L51) `<module>`; [return_adapters.py L262–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L262-L264) `GSTR2BAdapter._itc_summary`; [return_adapters.py L265–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L265-L266) `GSTR2BAdapter._itc_summary.tax`; [return_adapters.py L268–271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L268-L271) `GSTR2BAdapter._itc_summary`; [gstr2.py L168–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L168-L179) `<module>`

**Tests cited** `TestComputeSummary2B.test_itc_cards_show_the_portals_itc_summary`

---

<a id="i-gstr3b-isd-301"></a>

### I-GSTR3B-ISD-301 · Infer columns from multirow headers

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Starting at row 5 scan through the last used row until an entirely null or empty row, which becomes the data start. Resolve merged reads and merged writes to the top left. Normalize each level by stripping rupee symbols, parenthesized rupee and percent units, collapsing whitespace, trimming and lowercasing. Per column omit empty and adjacent repeated parts and join remaining levels with a space-padded vertical bar.

**Conditions**

- A target sheet exists.

**Evidence** [template_exporter.py L21–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L21-L21) `<module>`; [template_exporter.py L37–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L37-L42) `normalize_label`; [template_exporter.py L45–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L45-L50) `merged_top_left`; [template_exporter.py L53–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L53-L54) `merged_value`; [template_exporter.py L57–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L57-L64) `header_extent`; [template_exporter.py L67–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L67-L77) `column_labels`; [template_exporter.py L323–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L323-L326) `GovReturnExporter.set_merged`

**Tests cited** `TestTemplateCoverage.test_every_sheet_is_listed`, `TestTemplateCoverage.test_every_column_is_filled_by_something`

---

<a id="i-gstr3b-isd-302"></a>

### I-GSTR3B-ISD-302 · Resolve original and revised blocks

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Prefer a sheet-specific full label override. Otherwise strip a leading original or revised details level and use the original mapping only for the former. Unprefixed and revised labels use ordinary mappings. An unknown column has no source.

**Conditions**

- The renderer encounters a normalized column label.

**Porting notes**

- The split result cache holds up to 512 labels.

**Evidence** [template_exporter.py L29–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L29-L31) `<module>`; [template_exporter.py L80–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L80-L87) `split_label`; [template_exporter.py L296–303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L296-L303) `GovReturnExporter.spec_for`

**Tests cited** `TestGSTR2AExport.test_b2ba_amendment_columns`, `TestGSTR2AExport.test_amendment_total_row_marks_the_revised_document`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-303"></a>

### I-GSTR3B-ISD-303 · Merge stored portal payloads

`integration` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Open the configured template and retain each dictionary payload by period while merging a separate cumulative object. Merge nested objects recursively, concatenate lists and add numeric pairs. A later null preserves an existing value. Other replacements and new keys use deep copies. Section lists fold only dictionary members. Nonlist sections pass through or default to empty.

**Conditions**

- The exporter receives a registration and ordered periods.

**Steps**

1. Open the template and retain individual monthly dictionaries.
2. Merge a separate accumulated copy recursively, preserving existing values against incoming nulls.

**Edge cases**

- A period with no stored payload, or a payload that is not a dictionary, is skipped silently.
- Because numbers add and other scalar values are replaced, numeric fields are summed across months while the latest month's text values, such as a generation date, win.

**Evidence** [template_exporter.py L93–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L93-L101) `as_section_dict`; [template_exporter.py L214–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L214-L226) `GovReturnExporter.__init__`; [__init__.py L1192–1212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1192-L1212) `<module>`

**Tests cited** `TestGSTR2BExport.test_multi_period_merges_and_names_file`, `TestMergeMonths.test_lists_concatenate`, `TestMergeMonths.test_numbers_add`, `TestMergeMonths.test_dicts_recurse`, `TestMergeMonths.test_itcsumm_numbers_sum_deeply`, `TestMergeMonths.test_new_key_added_and_scalar_newer_wins`

---

<a id="i-gstr3b-isd-304"></a>

### I-GSTR3B-ISD-304 · Format portal dates, locations and codes

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

The portal workbook formatters behave as follows. A day-month-year date is rewritten with slashes, and a month-year period becomes the abbreviated month, an apostrophe and the two-digit year. An empty value gives blank, and a value that fails date conversion is written as received. A state code is padded to two characters and replaced by the state name; an unknown code is kept as received. A percentage is the value times 100 in general numeric format followed by a percent sign, with a missing or unreadable value counting as zero. The amendment code A is written as the word Amendment, G and D are both written as the word Addition, and any other value is kept, or left blank when empty.

**Conditions**

- A mapped cell requests a built-in formatter.

**Evidence** [template_exporter.py L107–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L107-L112) `reformat_date`; [template_exporter.py L115–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L115-L116) `raw_date_text`; [template_exporter.py L119–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L119-L120) `period_text`; [template_exporter.py L126–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L126-L127) `state_from_code`; [template_exporter.py L130–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L130-L131) `percent_text`; [template_exporter.py L134–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L134-L135) `amend_text`; [template_exporter.py L123–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L123-L123) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-gstr3b-isd-305"></a>

### I-GSTR3B-ISD-305 · Partition periods by April fiscal year

`calculation` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Sort periods by year then month. All groups everything together even across fiscal years. Otherwise identify the fiscal year by full start year and two-digit following year, subtracting one from calendar year before April. Within each fiscal year partition April-based months into monthly, quarterly, half-yearly or yearly buckets and return sorted buckets.

**Conditions**

- The caller supplies a recognized grouping.

**Formula**

Bucket = floor(((month − 4) modulo 12) ÷ width), with widths 1, 3, 6 or 12.

**Evidence** [template_exporter.py L25–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L25-L27) `<module>`; [template_exporter.py L138–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L138-L141) `financial_year`; [template_exporter.py L147–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L147-L158) `group_periods`

**Tests cited** `TestPeriodGrouping.test_monthly_gives_one_group_per_period`, `TestPeriodGrouping.test_quarterly_splits_on_fiscal_quarters`, `TestPeriodGrouping.test_half_yearly_and_yearly_keep_the_range_together`, `TestPeriodGrouping.test_groups_never_straddle_a_financial_year`, `TestPeriodGrouping.test_yearly_splits_across_financial_years`, `TestPeriodGrouping.test_groups_come_back_in_chronological_order`

---

<a id="i-gstr3b-isd-306"></a>

### I-GSTR3B-ISD-306 · Name a workbook

`naming` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Uppercase the internal type and add a hyphen after GSTR. Join this display label, GSTIN and period span with hyphens and append the xlsx extension. The span is one month or the first and last months joined by underscore.

**Conditions**

- A workbook group has at least one period.

**Evidence** [template_exporter.py L161–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L161-L162) `return_label`; [template_exporter.py L165–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L165-L168) `workbook_name`

**Tests cited** `TestGSTR2BExport.test_multi_period_merges_and_names_file`, `TestExportReuse.test_endpoint_name_matches_built_name`

---

<a id="i-gstr3b-isd-307"></a>

### I-GSTR3B-ISD-307 · Construct worksheet records

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Flatten supplier then document then optional item, letting deeper values override. Replace missing or null declared numeric fields with zero. Resolve specifications once per label. Computed specifications receive source and exporter. Direct fields optionally format nonempty values, preserving zero. A null source reserves a blank row. Which mapping entry serves a header label, after removing an original or revised prefix, follows [I-GSTR3B-ISD-302](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-302).

**Conditions**

- A sheet has source records and mapped labels.

**Evidence** [template_exporter.py L174–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L174-L184) `spec_value`; [template_exporter.py L288–294](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L288-L294) `GovReturnExporter.rows_for`; [template_exporter.py L305–311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L305-L311) `GovReturnExporter._source`; [template_exporter.py L81–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L81-L87) `split_label`; [template_exporter.py L297–303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L297-L303) `GovReturnExporter.spec_for`

**Tests cited** `TestGSTR2BExport.test_b2b_row_values`, `TestGSTR2AExport.test_item_rows_total_and_separator`

---

<a id="i-gstr3b-isd-308"></a>

### I-GSTR3B-ISD-308 · Render populated cells safely

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Missing sheets or empty row lists return false. Starting below the headers, skip nulls and empty strings but write zero. If a text value is interpreted as a formula force its type back to string. Apply the configured numeric format only to numbers when defined. Successful rendering returns true.

**Conditions**

- The target sheet exists and its row builder returns data.

**Edge cases**

- Values are looked up by header label, so two columns whose full labels are identical receive the same value.

**Evidence** [template_exporter.py L187–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L187-L192) `write_cell`; [template_exporter.py L250–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L250-L277) `GovReturnExporter.render`

**Tests cited** `TestGSTR2BExport.test_formula_looking_text_stays_text`, `TestSheetRowSpill.test_overflow_continues_on_a_part_sheet`, `TestSheetRowSpill.test_no_part_sheet_when_everything_fits`

---

<a id="i-gstr3b-isd-309"></a>

### I-GSTR3B-ISD-309 · Continue oversized exports on copied tabs

`calculation` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

The workbook uses a maximum row number of `1_048_576`. Divide rows into successive chunks before any writes. Keep the original sheet for the first and copy its unfilled layout for each additional chunk. Suffix copies with Part and a number starting at 2 and trim the complete name to 31 characters.

**Conditions**

- The rendered rows exceed the available sheet capacity.

**Steps**

1. Calculate the number of rows that fit below the headers.
2. Create each required copy from the unpopulated layout before writing any data.
3. Write consecutive chunks to the original and then the numbered copies.

**Formula**

Capacity = `EXCEL_MAX_ROW` − data start row + 1.

**Evidence** [template_exporter.py L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L23-L23) `<module>`; [template_exporter.py L265–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L265-L269) `GovReturnExporter.render`; [template_exporter.py L279–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L279-L286) `GovReturnExporter._sheets_for`

**Tests cited** `TestSheetRowSpill.test_overflow_continues_on_a_part_sheet`, `TestSheetRowSpill.test_no_part_sheet_when_everything_fits`

---

<a id="i-gstr3b-isd-310"></a>

### I-GSTR3B-ISD-310 · Finalize a populated template

`integration` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

A false fill result returns no workbook. Otherwise update the readme, keep empty tabs and if Read me exists select it exclusively as the opening tab. Return the generated name and saved workbook bytes. The registration names used in the readme come only from the stored GSTIN record ([I-GSTR3B-ISD-311](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-311)).

**Conditions**

- The exporter provides its own fill operation.

**Refused when**

- An exporter lacking a concrete fill implementation raises an unimplemented-operation failure.

**Evidence** [template_exporter.py L228–242](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L228-L242) `GovReturnExporter.build`; [template_exporter.py L244–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L244-L245) `GovReturnExporter.fill`; [template_exporter.py L247–248](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L247-L248) `GovReturnExporter.fill_readme`; [template_exporter.py L316–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L316-L320) `GovReturnExporter.get_gstin_names`

**Tests cited** `TestGSTR2BExport.test_all_template_sheets_retained`, `TestGroupedExport.test_empty_groups_are_skipped_not_fatal`

---

<a id="i-gstr3b-isd-311"></a>

### I-GSTR3B-ISD-311 · Look up registered names locally

`report` · trigger `called-by:fill_readme` · applies to GST Return Export · India-specific · confidence high

Read legal and trade names from the GSTIN record without a remote request. A missing identifier or record returns an empty mapping.

**Conditions**

- A readme needs the registration’s names.

**Evidence** [template_exporter.py L315–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L315-L320) `GovReturnExporter.get_gstin_names`

**Tests cited** `TestGSTINNameLookup.test_reads_the_cached_row_or_nothing`

---

<a id="i-gstr3b-isd-312"></a>

### I-GSTR3B-ISD-312 · Produce one credit-statement row per document

`calculation` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Use `inv` for invoice and operator categories, `nt` for notes, `doclist` for ISD and `boe` for SEZ imports. Ordinary imports use the group itself. Merge supplier and document. If `items` is populated replace taxable value and the four tax fields with line sums.

**Conditions**

- A GSTR-2B section has supplier groups.

**Edge cases**

- Among taxable value and the four taxes, any that is still absent after merging is set to 0 before line totals are applied. A document whose `items` list is empty or missing keeps its own values.

**Formula**

Each replacement is the sum of truthy line values of the corresponding key.

**Evidence** [gstr_2_export.py L49–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L49-L55) `documents`; [gstr_2_export.py L170–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L170-L171) `<module>`; [gstr_2_export.py L282–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L282-L289) `GSTR2BExporter._sources`; [__init__.py L28–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/__init__.py#L28-L39) `<module>`; [gstr2.py L187–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L187-L191) `<module>`; [gstr2.py L241–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L241-L249) `<module>`; [steps.py L83–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L83-L88) `<module>`; [template_exporter.py L305–311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L305-L311) `GovReturnExporter._source`

**Tests cited** `TestGSTR2BExport.test_b2b_row_values`, `TestGSTR2BExport.test_itc_reversal_sums_items`

---

<a id="i-gstr3b-isd-313"></a>

### I-GSTR3B-ISD-313 · Route credit documents to workbook tabs

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Use `docdata` for ordinary B2B, amended B2BA, note CDNR and CDNRA, operator ECOM and ECOMA, ISD and ISDA and both import categories. Split IMPG and IMPGSEZ to their A-suffixed tabs only for `isamd` equal to Y. Nested `itcrev` feeds the two invoice reversal and DNR and DNRA note tabs. Top-level `docRejdata` feeds rejected variants for all nonimport categories. Render only populated sources with two-decimal numeric display. The tab names are B2B, B2BA, B2B-CDNR, B2B-CDNRA, ECO, ECOA, ISD, ISDA, IMPG, IMPGA, IMPGSEZ and IMPGSEZA. The reversal tabs are B2B (ITC Reversal), B2BA (ITC Reversal), B2B-DNR and B2B-DNRA, and each rejected tab is the ordinary tab name followed by (Rejected).

**Conditions**

- The credit template receives raw data.

**Evidence** [gstr_2_export.py L80–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L80-L82) `<module>`; [gstr_2_export.py L174–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L174-L200) `<module>`; [gstr_2_export.py L256–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L256-L273) `GSTR2BExporter.fill`; [gstr2.py L167–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L167-L171) `<module>`; [gstr2.py L225–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L225-L231) `<module>`

**Tests cited** `TestTemplateCoverage.test_every_sheet_is_listed`, `TestGSTR2BExport.test_all_template_sheets_retained`, `TestGSTR2BExport.test_matches_golden_workbook`, `TestGSTR2BExport.test_import_amendment_split`, `TestGSTR2BExport.test_impgsez_amendment_split`, `TestGSTR2BExport.test_itc_reversal_sums_items`

---

<a id="i-gstr3b-isd-314"></a>

### I-GSTR3B-ISD-314 · Decode credit-statement columns

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Use `ctin` and `trdnm` for identity, `supprd` and `supfildt` for supplier period and filing date across header variants. Use `inum` or `ntnum`, `dt` and `val`. The invoice type `typ` and note supply type `suptyp` are written as words: R as Regular, SEZWP as SEZ With Payment of Tax, SEZWOP as SEZ Without Payment of Tax, DE as Deemed Export and CBW as Intra-State Supplies Attracting IGST. For notes, `typ` C is written as Credit Note and D as Debit Note. Render `pos` as state, `rev` as Yes or No and `srctyp`, `irn` and `irngendate` as registration details.

**Conditions**

- The workbook maps a supplier, invoice, operator document or note.

**Edge cases**

- A coded invoice type, note type, supply type or reverse charge value that is not in its table leaves the cell blank, while an unknown state code is shown as received.

**Evidence** [gstr_2_export.py L58–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L58-L74) `applicable_percent`; [gstr_2_export.py L85–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L85-L123) `<module>`; [gstr2.py L181–212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L181-L212) `<module>`; [gstr2.py L253–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L253-L265) `<module>`; [__init__.py L69–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L69-L75) `<module>`; [b2b.py L88–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/b2b.py#L88-L92) `<module>`; [template_exporter.py L115–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L115-L116) `raw_date_text`; [template_exporter.py L119–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L119-L120) `period_text`; [template_exporter.py L126–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L126-L127) `state_from_code`; [template_exporter.py L130–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L130-L131) `percent_text`

**Tests cited** `TestGSTR2BExport.test_b2b_row_values`, `TestGSTR2BExport.test_dnra_shifted_tax_columns`

---

<a id="i-gstr3b-isd-315"></a>

### I-GSTR3B-ISD-315 · Display credit availability and reductions

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Read `txval` and integrated, central, state and cess fields. Y and N are written as Yes and No, and availability also writes T as Temporary. Reason code P is written as POS and supplier state are same but recipient state is different, and code C as Return filed post annual cut-off. Missing or unit `diffprcnt` displays full rate, 0.65 displays the corresponding percentage and other values are blank. Decode `itcRedReq` and copy `declIgst`, `declCgst`, `declSgst`, `declCess` and remarks separately.

**Conditions**

- The column concerns tax, eligibility or taxpayer reductions.

**Evidence** [gstr_2_export.py L71–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L71-L74) `applicable_percent`; [gstr_2_export.py L112–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L112-L120) `<module>`; [gstr_2_export.py L141–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L141-L146) `<module>`; [gstr2.py L195–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L195-L200) `<module>`; [gstr2.py L233–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L233-L249) `<module>`; [gstr2.py L253–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L253-L265) `<module>`; [b2b.py L88–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/b2b.py#L88-L92) `<module>`; [template_exporter.py L130–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/template_exporter.py#L130-L131) `percent_text`

**Tests cited** `TestGSTR2BExport.test_b2b_row_values`, `TestGSTR2BExport.test_itc_reduction_and_remarks_columns`

---

<a id="i-gstr3b-isd-316"></a>

### I-GSTR3B-ISD-316 · Distinguish original credit documents

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

ISD uses `doctyp` with ISDC for credits and ISDI for invoices, `docnum` and `docdt` plus underlying `oinvnum` and `oinvdt`. Original ISD type is `odoctyp` and both ISDA sheets override original document number and date with `odocnum` and `odocdt`. Other originals use `oinum` and `oidt` or `onttyp`, `ontnum` and `ontdt` for notes. Imports take `portcode`, `boenum`, `boedt`, value, IGST, cess, `refdt` and `amendType`. The ISD type codes ISDC and ISDI are written as ISD Credit Note and ISD Invoice. The amendment type `amendType` is written as a word as described in [I-GSTR3B-ISD-304](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-304).

**Conditions**

- The template requests ISD, import or original details.

**Evidence** [gstr_2_export.py L124–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L124-L140) `<module>`; [gstr_2_export.py L150–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L150-L168) `<module>`; [gstr2.py L204–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L204-L231) `<module>`; [gstr2.py L253–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L253-L257) `<module>`

**Tests cited** `TestGSTR2BExport.test_import_amendment_split`, `TestGSTR2BExport.test_impgsez_amendment_split`, `TestGSTR2BExport.test_dnra_shifted_tax_columns`

---

<a id="i-gstr3b-isd-317"></a>

### I-GSTR3B-ISD-317 · Populate the four portal ITC worksheets

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Available, unavailable, reversal and rejected tabs use `itcavl`, `itcunavl`, `itcrev` and `itcRejected`. Walk normalized column B headings. Registered nonreverse, IMS variant and rule 37A reversal select `nonrevsup`. Distributor, reverse, import and other headings select `isdsup`, `revsup`, `imports` and `othersup`. Each recognized total switches the current bucket and writes IGST, CGST, SGST and cess to D through G with zero fallback. A processed summary sheet counts as filled even without documents. The four tabs are named ITC Available, ITC not available, ITC Reversal and ITC Rejected.

**Conditions**

- A nonempty `itcsumm` exists and the workbook contains the target tab.

**Evidence** [gstr_2_export.py L202–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L202-L224) `<module>`; [gstr_2_export.py L274–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L274-L280) `GSTR2BExporter.fill`; [gstr_2_export.py L291–302](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L291-L302) `GSTR2BExporter._fill_itc_sheet`; [gstr_2_export.py L304–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L304-L307) `GSTR2BExporter._write_itc_row`; [gstr2.py L167–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L167-L179) `<module>`

**Tests cited** `TestGSTR2BExport.test_itc_available_summary`, `TestGSTR2BExport.test_matches_golden_workbook`

---

<a id="i-gstr3b-isd-318"></a>

### I-GSTR3B-ISD-318 · Resolve detail rows under ITC buckets

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Use `b2b` and `b2ba` for invoices and amendments including IMS. Debit and credit notes share `cdnr` or `cdnra`, except reverse-charge credit notes use `cdnrrev` or `cdnrarev`. Distributor invoices and credits share `isd` or `isda` and operator documents use `ecom` or `ecoma`. Overseas import uses `impg` or `impga` and SEZ uses `impgsez` or `impgasez`. Read the indicated subblock of the current bucket and write zero for absent amounts.

**Conditions**

- A bucket has already been chosen and the detail heading is recognized.

**Evidence** [gstr_2_export.py L226–254](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L226-L254) `<module>`; [gstr_2_export.py L291–302](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L291-L302) `GSTR2BExporter._fill_itc_sheet`; [gstr_2_export.py L304–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L304-L307) `GSTR2BExporter._write_itc_row`

**Tests cited** `TestGSTR2BExport.test_itc_available_summary`

---

<a id="i-gstr3b-isd-319"></a>

### I-GSTR3B-ISD-319 · Identify the credit workbook

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Use the last period for fiscal year and full month name. Starting at C4 write those values, GSTIN, legal name, trade name and slash-formatted `gendt` in consecutive merged destinations. Missing names or generation date yield blanks.

**Conditions**

- The Read me sheet exists.

**Evidence** [gstr_2_export.py L309–322](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L309-L322) `GSTR2BExporter.fill_readme`; [gstr2.py L164–165](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L164-L165) `<module>`

**Tests cited** `TestGSTR2BExport.test_readme_header`

---

<a id="i-gstr3b-isd-320"></a>

### I-GSTR3B-ISD-320 · Route supplier-statement sections

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

B2B, B2BA, ECO and ECOA read invoice lists and CDNR and CDNRA read notes, all with item rows. ISD reads `doclist` without item breakdown. Leave ISDA and TDSA untouched. TDS, TCS, IMPG and IMPG SEZ are flat. Return success only when at least one populated section renders.

**Conditions**

- The GSTR-2A template is being filled.

**Evidence** [gstr_2_export.py L351–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L351-L365) `<module>`; [gstr_2_export.py L481–515](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L481-L515) `GSTR2AExporter.fill`; [gstr2.py L99–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L99-L103) `<module>`; [gstr2.py L152–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L152-L161) `<module>`

**Tests cited** `TestGSTR2AExport.test_item_rows_total_and_separator`, `TestGSTR2AExport.test_cdnr_reads_the_gov_cdn_key`, `TestGSTR2AExport.test_matches_golden_workbook`

---

<a id="i-gstr3b-isd-321"></a>

### I-GSTR3B-ISD-321 · Resolve supplier names in batches

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

For each registration use nonempty raw supplier name first. Otherwise prefer cached legal then trade name over inward supply history. For history restrict company GSTIN, ignore blank names, group by supplier and name and order by latest modification ascending so the newest overwrites earlier choices. No month restriction applies. Operator names come from the lookup map.

**Conditions**

- Collect nonempty supplier, SEZ and operator registrations from enabled section groups.

**Porting notes**

- Both lookups skip an empty set. Tied modification times have no secondary ordering.

**Evidence** [gstr_2_export.py L327–329](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L327-L329) `supplier_name`; [gstr_2_export.py L332–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L332-L333) `ecom_name`; [gstr_2_export.py L500–504](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L500-L504) `GSTR2AExporter.fill`; [gstr_2_export.py L517–531](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L517-L531) `GSTR2AExporter._raw_gstins`; [gstr_2_export.py L533–552](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L533-L552) `GSTR2AExporter._supplier_names`; [gstr_2_export.py L554–568](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L554-L568) `GSTR2AExporter._gstin_record_names`; [__init__.py L77–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L77-L79) `<module>`

**Tests cited** `TestSupplierNamesAreBatched.test_registry_is_read_once_not_per_supplier`, `TestSupplierNamesAreBatched.test_handles_a_large_supplier_set_in_one_query`, `TestSupplierNameSource.test_newest_row_names_the_supplier`

---

<a id="i-gstr3b-isd-322"></a>

### I-GSTR3B-ISD-322 · Keep the original month on supplier records

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

For each month in input order take the adapter’s lowercase section groups. Prepend the source month under `_period` before overlaying group fields. For IMPGSEZ override supplier registration and trade name with `sgstin` and `tdname` after that overlay.

**Conditions**

- A category has groups in one or more stored months.

**Evidence** [gstr_2_export.py L46–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L46-L46) `<module>`; [gstr_2_export.py L477–479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L477-L479) `<module>`; [gstr_2_export.py L570–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L570-L577) `GSTR2AExporter._section_groups`; [gstr2.py L89–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L89-L92) `<module>`; [gstr2.py L134–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L134-L141) `<module>`

**Tests cited** `TestGSTR2AExport.test_impgsez_supplier_from_sgstin`, `TestGSTR2AExport.test_tcs_period_follows_the_month_the_record_came_from`, `TestGSTR2AExport.test_multi_period_merges_invoice_blocks`

---

<a id="i-gstr3b-isd-323"></a>

### I-GSTR3B-ISD-323 · Write supplier item blocks and totals

`calculation` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

For each document unwrap `itm_det` or use the entry itself. Write one flattened row per item, a total row and a blank separator, even for empty item lists. On the total set rate to a dash and append -Total to each populated nonoriginal invoice, note or document number. Flat records produce one row only.

**Conditions**

- The sheet specifies an item list.

**Steps**

1. Flatten the rate details into a row per item.
2. Add the document total using summed fields and label the revised identifiers.
3. Reserve a blank row before the next document.

**Edge cases**

- A document with an empty item list still gets a total row, and because the line sums over no lines are 0 they replace any document-level amounts on that row.

**Formula**

Total row numeric fields = sums of truthy item values by field, with rate replaced for display.

**Evidence** [gstr_2_export.py L357–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L357-L365) `<module>`; [gstr_2_export.py L579–598](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L579-L598) `GSTR2AExporter._build_rows`; [gstr_2_export.py L600–611](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L600-L611) `GSTR2AExporter._total_row`; [gstr2.py L152–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L152-L161) `<module>`; [steps.py L83–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L83-L88) `<module>`

**Tests cited** `TestGSTR2AExport.test_item_rows_total_and_separator`, `TestGSTR2AExport.test_amendment_total_row_marks_the_revised_document`, `TestGSTR2AExport.test_multi_period_merges_invoice_blocks`

---

<a id="i-gstr3b-isd-324"></a>

### I-GSTR3B-ISD-324 · Map supplier invoice and note columns

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

The supplier GSTIN comes from `ctin`. Filing status, filing date, filing period, return-filing flag and cancellation date come from `cfs`, `fldtr1`, `flprdr1`, `cfs3b` and `dtcancel`. Invoices use `inum`, `inv_typ`, `idt` and `val`. Notes use `ntty`, `nt_num`, `nt_dt` and `val`, with `inv_typ` as the note supply type. The place of supply `pos` is converted from a state code to a state, reverse charge is `rchrg`, the related period is `aspd`, the amendment marker is `atyp`, and e-invoice source, reference number and date are `srctyp`, `irn` and `irngendate`. Original documents use `oinum` and `oidt`, also on the ECOA sheet, and original notes use `ont_num` and `ont_dt` with the current note type `ntty`. Rate, taxable value and the four taxes use `rt`, `txval`, `iamt`, `camt`, `samt` and `csamt`. Apart from the state name written for `pos`, the GSTR-2A columns hold codes, dates and periods exactly as the payload has them, without the word labels and date rewriting used for GSTR-2B.

**Conditions**

- An ordinary or amended supplier sheet is filled.

**Evidence** [gstr_2_export.py L367–410](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L367-L410) `<module>`; [gstr_2_export.py L431–447](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L431-L447) `<module>`; [gstr_2_export.py L450–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L450-L454) `<module>`; [gstr2.py L89–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L89-L124) `<module>`; [gstr2.py L152–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L152-L161) `<module>`

**Tests cited** `TestGSTR2AExport.test_item_rows_total_and_separator`, `TestGSTR2AExport.test_b2ba_amendment_columns`, `TestGSTR2AExport.test_cdnr_reads_the_gov_cdn_key`

---

<a id="i-gstr3b-isd-325"></a>

### I-GSTR3B-ISD-325 · Choose supplier ISD and customs columns

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Only `isd_docty` equal to ISDCN fills credit-note number and date. Other types use invoice columns for `docnum` and `docdt`. Keep `itc_elg` and underlying `oinvnum` and `oinvdt` and use the dedicated `cess` key. Imports use `refdt`, `portcd`, `benum`, `bedt` and `amd` with taxable value, integrated tax and ordinary cess.

**Conditions**

- A distributor or import document is rendered.

**Evidence** [gstr_2_export.py L340–342](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L340-L342) `isd_column`; [gstr_2_export.py L343–345](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L343-L345) `isd_column.computed`; [gstr_2_export.py L347–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L347-L348) `isd_column`; [gstr_2_export.py L410–430](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L410-L430) `<module>`; [gstr2.py L125–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L125-L141) `<module>`

**Tests cited** `TestGSTR2AExport.test_isd_document_routing`, `TestGSTR2AExport.test_impgsez_supplier_from_sgstin`

---

<a id="i-gstr3b-isd-326"></a>

### I-GSTR3B-ISD-326 · Project deduction and collection fields

`calculation` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

TDS uses `gstin_deductor`, `deductor_name`, raw `month` and `amt_ded`. TCS uses operator `etin`, resolved name, source month, gross `sup_val` and net `tx_val`. Both take integrated, central and state amounts from `iamt`, `camt` and `samt`. On the operator sections the value of supplies returned is not read from the payload: the computed column takes gross `sup_val` less net `tx_val`, treats a missing or unreadable value as zero and rounds the difference to 2 decimals.

**Conditions**

- A TDS or TCS record is exported.

**Formula**

Returned supplies = round(numeric gross − numeric net, 2).

**Evidence** [gstr_2_export.py L336–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L336-L337) `supplies_returned`; [gstr_2_export.py L455–474](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L455-L474) `<module>`; [gstr_2_export.py L46–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L46-L46) `<module>`; [gstr2.py L143–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L143-L161) `<module>`; [gstr_2_export.py L336–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L336-L337) `supplies_returned`

**Tests cited** `TestGSTR2AExport.test_tcs_computed_and_group_fields`, `TestGSTR2AExport.test_tcs_period_follows_the_month_the_record_came_from`

---

<a id="i-gstr3b-isd-327"></a>

### I-GSTR3B-ISD-327 · Identify the supplier workbook

`report` · trigger `called-by:build_export` · applies to GST Return Export · India-specific · confidence high

Write GSTIN, legal and trade names to C2 through C4, and last period, financial year and that period’s log modification day to E2 through E4. Format the sync day as day-month-year with hyphens. Missing names and timestamp become blank.

**Conditions**

- The workbook contains Read me.

**Evidence** [gstr_2_export.py L613–628](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gstr_2_export.py#L613-L628) `GSTR2AExporter.fill_readme`

**Tests cited** `TestGSTR2AExport.test_readme_generation_date_is_the_sync_time`, `TestGSTR2AExport.test_matches_golden_workbook`

---

<a id="i-gstr3b-isd-328"></a>

### I-GSTR3B-ISD-328 · Initialize the export workspace

`defaulting` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Request the assets, install realtime handlers and use the user’s company if none is set. Load month bounds and run the company handler, which clears GSTIN then takes the first option when a company exists. Disable saving, clear status and provide sync and export actions. Cache one view until return type changes, using dedicated views for GSTR-2A and GSTR-2B.

**Conditions**

- The singleton opens or refreshes.

**Evidence** [gst_return_export.js L22–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L22-L55) `<module>`; [gst_return_export.js L135–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L135-L153) `<module>`; [gst_return_export.js L514–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L514-L526) `<module>`

---

<a id="i-gstr3b-isd-329"></a>

### I-GSTR3B-ISD-329 · Constrain month choices

`defaulting` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Fetch new bounds for a selected type and discard replies for an obsolete type. Default start to fiscal year start of the latest month and end to that latest month. Clamp each ISO date by string comparison to the bounds, updating start first and returning after each change. Once stable configure both pickers and refresh.

**Conditions**

- Return type or date changes.

**Edge cases**

- The two dates are each clamped to the portal bounds, but these handlers do not compare the start with the end, so an inverted range is passed on to the server.

**Evidence** [gst_return_export.js L48–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L48-L92) `<module>`

---

<a id="i-gstr3b-isd-330"></a>

### I-GSTR3B-ISD-330 · Keep the displayed summary current

`state` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Require registration, return type and both dates. Missing inputs clear sync status, remove the warning and show guidance. Otherwise fetch status and summary concurrently and await assets. Ignore obsolete render sequence numbers. Warn for missing months with a sync shortcut only if API access is enabled.

**Conditions**

- A filter changes or refresh runs.

**Settings**

- Browser API availability determines whether the warning offers synchronization.

**Evidence** [gst_return_export.js L149–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L149-L188) `<module>`; [gst_return_export.js L200–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L200-L224) `<module>`

---

<a id="i-gstr3b-isd-331"></a>

### I-GSTR3B-ISD-331 · Gate the sync dialog

`validation` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Pressing sync, or the sync link in the missing-month warning, first checks that the GST API is available, then that GSTIN, return type and both dates are filled. It then fetches the current month status and opens the month picker for the return type, passing an empty list if the reply has no periods. A return type without its own view reports that syncing is not available.

**Conditions**

- The user requests synchronization.

**Settings**

- GST Settings `enable_api` must be on, together with either an `api_secret` in settings or the boot flag `ic_api_enabled_from_conf`.

**Refused when**

- An unavailable API prompts the user to enable it in GST Settings.
- Missing filters prompt completion of company, GSTIN, return and period.
- A view without its own picker reports that sync is not yet available.

**Evidence** [gst_return_export.js L155–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L155-L162) `<module>`; [gst_return_export.js L226–236](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L226-L236) `<module>`; [gst_return_export.js L318–324](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L318-L324) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-gstr3b-isd-332"></a>

### I-GSTR3B-ISD-332 · Select portal months

`state` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Preserve month order, offer select-all and precheck only unsynced periods. Show escaped month and sync information including a localized timestamp when available. On selection hide the dialog, clear incomplete status, show initial progress and call the taxpayer endpoint with filters and selected periods. A returned notice hides progress and displays the notice.

**Conditions**

- The GSTR view receives the status list.

**Refused when**

- An empty list reports no available portal months.
- Submitting no selection prompts for at least one month.

**Evidence** [gst_return_export.js L327–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L327-L391) `<module>`

---

<a id="i-gstr3b-isd-333"></a>

### I-GSTR3B-ISD-333 · Track fetch and save phases

`calculation` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Remember the period marked last. Complete only on a save event at 100 for that period. Orange or red download messages mark sync incomplete and hide progress. A regeneration event hides progress and warns about unavailable data. After completion wait 1000 milliseconds, hide progress, show success only if complete, refresh and clear the headline after another 2000 milliseconds.

**Conditions**

- Realtime progress events arrive for the view.

**Formula**

Fetch percentage = reported progress ÷ 2. Save percentage = 50 + reported progress ÷ 2.

**Evidence** [gst_return_export.js L4–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L4-L8) `<module>`; [gst_return_export.js L97–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L97-L117) `<module>`; [gst_return_export.js L393–419](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L393-L419) `<module>`

---

<a id="i-gstr3b-isd-334"></a>

### I-GSTR3B-ISD-334 · Allow partial exports

`validation` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Refresh status and list missing months in an orange warning. If months are missing and none synchronized stop. For multiple requested periods ask for monthly, quarterly, half-yearly, yearly or all grouping with all selected initially. Closing without choosing stops. Otherwise submit the full range using all for a single period. Immediately handle a reused request or display the server notice.

**Conditions**

- The user requests a workbook with complete filters.

**Steps**

1. Validate filters, refresh month status and warn about gaps.
2. Stop if every requested month is missing. For multiple months wait for a grouping choice.
3. Submit the full interval and either handle the reusable file immediately or display the server notice.

**Refused when**

- Incomplete inputs prompt the user to supply registration, type and period.
- A wholly unsynced nonempty selection prompts sync before export.

**Edge cases**

- If the status reply lists no month at all for the range, the missing-month check passes and the export is still requested, with all as the grouping.

**Evidence** [gst_return_export.js L11–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L11-L18) `<module>`; [gst_return_export.js L149–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L149-L153) `<module>`; [gst_return_export.js L238–316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L238-L316) `<module>`

---

<a id="i-gstr3b-isd-335"></a>

### I-GSTR3B-ISD-335 · Download when a build becomes available

`integration` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Show the file name and, when supplied, relative build time. POST the returned request parameters to `download_export_file`. An error suppresses the request.

**Conditions**

- The browser receives an export event or a reusable result.

**Refused when**

- A failure event shows a red alert containing the server error.

**Evidence** [gst_return_export.js L8–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L8-L9) `<module>`; [gst_return_export.js L116–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L116-L131) `<module>`

---

<a id="i-gstr3b-isd-336"></a>

### I-GSTR3B-ISD-336 · Present month details and tax cards

`report` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Render a collapsed section tree with expandable month rows, counts, taxable value, integrated, central, state and cess columns. Separate month and year with a hyphen for six-character periods. Without sections show sync guidance. Only the credit statement view displays available, unavailable and reversal cards when present.

**Conditions**

- The browser receives section results.

**Evidence** [gst_return_export.js L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L10-L10) `<module>`; [gst_return_export.js L91–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L91-L93) `<module>`; [gst_return_export.js L421–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L421-L512) `<module>`

---

<a id="i-gstr3b-isd-337"></a>

### I-GSTR3B-ISD-337 · Manage workbook output

`integration` · trigger `called-by:generate_excel` · applies to GST Return Export, GSTR 3B Report · India-specific · confidence high

Load a supplied file for editing without retaining external links or create a new workbook. Membership checks use sheet names and removal ignores missing sheets. Enable full calculation on open before saving. A named save writes to disk and returns the workbook, otherwise save to an in-memory stream and use its bytes for xlsx delivery. The `is_loaded` property is true only for a workbook opened from a file. The bytes are handed to the framework as a file download under the given name.

**Conditions**

- The shared spreadsheet exporter is initialized.

**Evidence** [exporter.py L41–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L41-L48) `ExcelExporter.__init__`; [exporter.py L76–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L76-L86) `ExcelExporter.save_workbook`; [exporter.py L88–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L88-L91) `ExcelExporter.remove_sheet`; [exporter.py L93–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L93-L100) `ExcelExporter.export`; [exporter.py L102–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L102-L104) `ExcelExporter.has_sheet`; [exporter.py L107–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L107-L109) `ExcelExporter.is_loaded`

---

<a id="i-gstr3b-isd-338"></a>

### I-GSTR3B-ISD-338 · Append a formatted report sheet

`report` · trigger `called-by:generate_excel` · applies to GST Return Export, GSTR 3B Report · India-specific · confidence high

Start row and column counters at one. Apply any default style overrides and create the sheet, then emit filters, merged headings, headers and data in that order. Skip empty blocks. Remember the first data row and advance after each parsed row. Nonempty data enables totals by default and comparison formatting whether or not totals are requested.

**Conditions**

- A caller supplies headers, rows and optional presentation choices.

**Porting notes**

- The style defaults are mutable class attributes and can persist across sheets.

**Evidence** [exporter.py L50–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L50-L63) `ExcelExporter.create_sheet`; [exporter.py L148–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L148-L150) `Worksheet.__init__`; [exporter.py L152–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L152-L183) `Worksheet.create`; [exporter.py L206–219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L206-L219) `Worksheet.add_data`

---

<a id="i-gstr3b-isd-339"></a>

### I-GSTR3B-ISD-339 · Insert values into an existing sheet

`report` · trigger `called-by:insert_data` · applies to GST Return Export, GSTR 3B Report · India-specific · confidence high

Walk rows and columns from supplied offsets, defaulting each to one. Read the header field from each row and optionally transform using value and full row. Only null becomes blank. Preserve zero and other false values.

**Conditions**

- The caller names a worksheet and supplies headers and data.

**Evidence** [exporter.py L65–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L65-L74) `ExcelExporter.insert_data`; [exporter.py L185–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L185-L204) `Worksheet.insert_data`

**Tests cited** `TestExcelExporter.test_insert_data_keeps_zero`

---

<a id="i-gstr3b-isd-340"></a>

### I-GSTR3B-ISD-340 · Position merged headers

`report` · trigger `called-by:generate_excel` · applies to GST Return Export, GSTR 3B Report · India-specific · confidence high

Find the first one-based column for each endpoint field, convert numeric coordinates to letters and construct the inclusive range on the current row. Put the title in its first cell, merge and style that cell. Advance once after all headings. The range helper makes both coordinates absolute only when freezing is requested.

**Conditions**

- At least one merged heading is requested.

**Edge cases**

- All merged headings share one row. An endpoint that names no header field has no column index and the sheet build fails.

**Evidence** [exporter.py L221–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L221-L246) `Worksheet.add_merged_header`; [exporter.py L371–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L371-L394) `Worksheet.get_range`; [exporter.py L396–401](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L396-L401) `Worksheet.get_column_index`; [exporter.py L225–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L225-L246) `Worksheet.add_merged_header`

---

<a id="i-gstr3b-isd-341"></a>

### I-GSTR3B-ISD-341 · Generate worksheet totals

`calculation` · trigger `called-by:generate_excel` · applies to GST Return Export, GSTR 3B Report · India-specific · confidence high

Place a totals label in the first column regardless of type. Subsequent Float and Int fields receive a spreadsheet sum from first data row through current last row. Other columns remain empty.

**Conditions**

- The sheet builder requests a totals row.

**Edge cases**

- Columns of other types, including currency columns, get no total.

**Formula**

Each numeric total = sum of its column over the data interval.

**Evidence** [exporter.py L248–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L248-L261) `Worksheet.get_totals`

---

<a id="i-gstr3b-isd-342"></a>

### I-GSTR3B-ISD-342 · Highlight unequal values

`report` · trigger `called-by:generate_excel` · applies to GST Return Export, GSTR 3B Report · India-specific · confidence high

Compare that column with the named column on each data row, excluding any totals row. A blank source cell never triggers. A nonblank unequal value gets bold red text and stops further conditional evaluation.

**Conditions**

- A header specifies `compare_with`.

**Edge cases**

- A `compare_with` value that names no header field makes the sheet build fail.

**Evidence** [exporter.py L310–342](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L310-L342) `Worksheet.apply_conditional_formatting`

---

<a id="i-gstr3b-isd-343"></a>

### I-GSTR3B-ISD-343 · Shape filter and data rows

`report` · trigger `called-by:generate_excel` · applies to GST Return Export, GSTR 3B Report · India-specific · confidence high

Emit a key and value pair per mapping entry. Treat a list starting with a string as one row. For record lists use a truthy label when present or project values in header order otherwise. A labelled final record wraps the collected values as one header row.

**Conditions**

- The caller supplies a nonempty mapping or list.

**Evidence** [exporter.py L344–369](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L344-L369) `Worksheet.parse_data`

---

<a id="i-gstr3b-isd-344"></a>

### I-GSTR3B-ISD-344 · Rank customs tax templates

`defaulting` · trigger `called-by:validate_item_tax_template` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The resolver keeps enabled same-company templates effective on or before the bill date. A missing start is the earliest possible date. A zero or missing maximum bypasses both rate limits. Otherwise the current taxable value must be between the minimum and maximum inclusive. Sort by effective date descending, preferring a positive maximum on ties.

**Conditions**

- The coded bill item already has a tax template and its item or groups have tax rows.

**Steps**

1. Within each parent type, parent and string tax category retain all rows tied at that group's best priority.
2. Keep only the bill's string tax category and preserve the original order within ties. The bill takes the first candidate only if the current selection is absent and the list is populated.

**Evidence** [bill_of_entry.py L281–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L281-L318) `BillofEntry.validate_item_tax_template`; [get_item_details.py L1029–1037](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1029-L1037) `<module>`; [get_item_details.py L1050–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1101) `<module>`

---

<a id="i-gstr3b-isd-345"></a>

### I-GSTR3B-ISD-345 · Select charges for whole-unit rounding

`calculation` · trigger `called-by:calculate_totals` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The regional override adds every populated tax account of the company from GST Settings only for India with rounding enabled. A nonzero conversion rate different from 1 bypasses this addition. Other accounts retain the computed amount and Actual charges retain their entered amounts even for listed accounts.

**Conditions**

- The bill calculates charges with an initially empty round-off list.

**Settings**

- GST Settings `round_off_gst_values` enables whole-unit rounding.

**Refused when**

- If company is omitted from the account-list lookup it requires a company selection.

**Formula**

The listed calculated amount is the nearest whole unit with even ties.

**Evidence** [bill_of_entry.py L138–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L138-L141) `BillofEntry.calculate_totals`; [taxes_controller.py L4–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L4-L6) `<module>`; [taxes_controller.py L187–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L187-L204) `<module>`; [taxes_and_totals.py L1487–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1487-L1497) `<module>`; [hooks.py L380–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L380-L382) `<module>`; [transaction.py L785–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L785-L809) `<module>`; [__init__.py L903–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L903-L917) `<module>`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_non_gst_charge_in_boe`

---

<a id="i-gstr3b-isd-346"></a>

### I-GSTR3B-ISD-346 · Resolve configured input and output accounts

`defaulting` · trigger `called-by:get_gst_accounts_by_type` · applies to Bill of Entry, GSTR 3B Report, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

The service searches cached GST Settings in stored order by company and account type. It returns the first matching row's central, state, integrated, cess and quantity cess account values, including empty fields. These lookups require a matching row.

**Conditions**

- The bill or distributor controllers require Input accounts or the outward advance calculation requests Output accounts.

**Settings**

- GST Settings `gst_accounts` supplies the ordered account rows.

**Refused when**

- A missing company causes a request to select one.
- The ISD account lookup denies callers without company permission.
- A missing matching configuration identifies the company and required account type.

**Evidence** [bill_of_entry.py L208–208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L208-L208) `BillofEntry.validate_taxes`; [isd_controller.py L337–338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L337-L338) `ISDController.validate_gst_tax_rows`; [isd.py L252–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L252-L255) `get_input_gst_accounts`; [gstr3b_outward_data.py L160–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L160-L162) `GSTR3BOutwardInvoices.get_advance_adjustment_invoices`; [__init__.py L785–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L815) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

---

<a id="i-gstr3b-isd-347"></a>

### I-GSTR3B-ISD-347 · Classify ledger accounts across registrations

`defaulting` · trigger `validate` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

The classifier visits configured account fields across all companies, skips blanks and lets the last occurrence of an account win. It removes the account suffix from the field name and appends `_rcm` for types ending in Reverse Charge or `_refund` for those ending in Refund. A lookup miss clears `gst_tax_type`.

**Conditions**

- The voucher has tax rows.

**Settings**

- GST Settings `gst_accounts` supplies all account mappings.

**Edge cases**

- The customs bill uses an empty map for opening entries marked Yes or when the company GSTIN is absent and the company is outside India or Unregistered. The ISD classifier reads the complete map.

**Evidence** [bill_of_entry.py L74–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L74-L74) `BillofEntry.validate`; [transaction.py L292–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L292-L300) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [__init__.py L868–894](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L868-L894) `<module>`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`; [isd_controller.py L327–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L327-L333) `ISDController.set_gst_tax_type`

---

<a id="i-gstr3b-isd-348"></a>

### I-GSTR3B-ISD-348 · Assign customs item treatment

`defaulting` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

An out-of-scope flag puts every item outside GST. The bill is outside the purchase types that automatically mark imports taxable. Without any ordinary, reverse-charge or refund GST type, take template treatment then existing treatment, retaining only Exempted or Non-GST and otherwise assigning Nil-Rated. With GST, prefer the template treatment and default to Taxable unless the first ordinary GST row excluding Actual and On Item Quantity has zero rate, in which case default to Nil-Rated.

**Conditions**

- Validation has reached the item treatment update.

**Evidence** [bill_of_entry.py L78–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L78-L78) `BillofEntry.validate`; [taxes_controller.py L85–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L85-L88) `<module>`; [transaction.py L1539–1569](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1539-L1569) `<module>`; [transaction.py L1579–1626](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1579-L1626) `<module>`; [__init__.py L1778–1779](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1778-L1779) `<module>`; [__init__.py L628–629](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L628-L629) `<module>`; [get_item_details.py L42–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L42-L48) `<module>`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`

**Tests cited** `TestBillofEntry.test_gst_details_in_boe`

---

<a id="i-gstr3b-isd-349"></a>

### I-GSTR3B-ISD-349 · Distribute item rounding and settle residuals

`calculation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The engine zeros each ordinary component's item amount and rate before testing the bypass. It accumulates unrounded tax separately by component in detail order. It stores each rounded increment on the item, adding to the existing amount and replacing the rate. It adjusts every remaining component difference on the last item with any nonzero increment, rounding the revised amounts. If all increments vanish it makes no residual adjustment.

**Conditions**

- At least one bill item exists. The allocation follows the reset unless the bill is marked opening or lacks a company GSTIN and belongs to an unregistered or non-Indian company.

**Steps**

1. Sum ordinary charge amounts per type. Match item rates by item name in charge order, ignoring missing items and unsupported types.
2. Use each item amount field's company currency precision, falling back to `float_precision` and then 3 for a false precision.
3. Subtract each allocated increment from the charge sum for its type to find the residual.

**Formula**

Raw increment = rate × quantity for `cess_non_advol` or rate × taxable value ÷ 100 otherwise. Allocation = rounded difference between rounded cumulative raw tax and previously allocated cumulative tax.

**Evidence** [bill_of_entry.py L78–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L78-L78) `BillofEntry.validate`; [taxes_controller.py L17–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L17-L59) `<module>`; [taxes_controller.py L85–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L85-L88) `<module>`; [transaction.py L1227–1321](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1227-L1321) `<module>`; [transaction.py L1453–1477](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1453-L1477) `<module>`; [transaction.py L1487–1506](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1487-L1506) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`

**Tests cited** `TestBillofEntry.test_gst_details_in_boe`, `TestBillofEntry.test_charge_type_actual_preserves_item_wise_tax_rates`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-350"></a>

### I-GSTR3B-ISD-350 · Recheck final item tax per component

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The engine recomputes each ordinary GST amount from the stored item rate after allocating differences. It accepts an absolute difference of exactly 1. It collects larger differences across all items before reporting the failure.

**Conditions**

- The item tax allocation ran through completion.

**Refused when**

- Any absolute difference above 1 blocks validation and identifies each affected row and tax type.

**Formula**

Expected tax = stored rate × quantity for `cess_non_advol` or stored rate × taxable value ÷ 100 otherwise.

**Evidence** [bill_of_entry.py L78–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L78-L78) `BillofEntry.validate`; [taxes_controller.py L85–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L85-L88) `<module>`; [transaction.py L1242–1243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1242-L1243) `<module>`; [transaction.py L1422–1451](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1422-L1451) `<module>`; [transaction.py L1487–1490](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1487-L1490) `<module>`; [transaction.py L74–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L74-L74) `<module>`

**Tests cited** `TestBillofEntry.test_gst_details_in_boe`, `TestBillofEntry.test_charge_type_actual_preserves_item_wise_tax_rates`

---

<a id="i-gstr3b-isd-351"></a>

### I-GSTR3B-ISD-351 · Decide between cached and asynchronous GSTIN validation

`automation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

The controller takes transaction date before posting date. Refresh requires a date, enabled API with a configured secret and sandbox mode off. The refresh predicate uses its default draft status of 0 in this call. If eligible, a missing record, a status outside Active and Cancelled, or age in days at least the refresh interval queues a short job after commit with a validation callback and an identifier by GSTIN, calendar day and hour. All other enabled cases check the stored record immediately.

**Conditions**

- The registration is populated and status validation is enabled.

**Settings**

- GST Settings `validate_gstin_status` gates both paths. The remote path uses `enable_api`, `api_secret` or site `ic_api_secret`, `sandbox_mode` and `gstin_status_refresh_interval`.

**Porting notes**

- A queued check cannot block the same save.

**Evidence** [isd_controller.py L162–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L162-L169) `ISDController.validate_gstins`; [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `<module>`; [gstin.py L120–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L120-L153) `<module>`; [gstin.py L226–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L226-L245) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

---

<a id="i-gstr3b-isd-352"></a>

### I-GSTR3B-ISD-352 · Evaluate stored registration against invoice date

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

A missing record or transaction date bypasses date checks. Otherwise a registration is acceptable from its registration date, inclusive. Cancelled registrations are usable only before cancellation. The synchronous path raises the first failure and the nonthrowing validator logs it.

**Conditions**

- GST Settings `validate_gstin_status` is on and a populated registration is checked without a refresh.

**Settings**

- GST Settings `validate_gstin_status` enables status checks.

**Refused when**

- A record without registration date prompts verification of the registration.
- An earlier transaction is rejected with the earliest valid date.
- A cancelled registration used on or after cancellation requires a date before cancellation.
- Any remaining status other than Active or Cancelled is rejected with the observed status.

**Edge cases**

- A Cancelled record with no cancellation date is compared with the current date, so only transactions dated today or later are refused.

**Evidence** [isd_controller.py L162–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L162-L169) `ISDController.validate_gstins`; [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `<module>`; [gstin.py L128–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L128-L139) `<module>`; [gstin.py L184–223](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L184-L223) `<module>`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`

---

<a id="i-gstr3b-isd-353"></a>

### I-GSTR3B-ISD-353 · Follow draft posting dates in the claim field

`defaulting` · trigger `client` · applies to Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

The form formats the month as `MMYYYY` and changes the claim period only if different. It announces the new month for 7 seconds. Setup bypasses ordinary option validation and displays the raw value without its search badge. Missing dates and submitted documents leave the field alone.

**Conditions**

- A draft posting date changes to a populated date and the claim is not Deferred.

**Evidence** [bill_of_entry.js L4–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L4-L17) `<module>`; [isd_recipient_invoice.js L5–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L5-L7) `<module>`; [isd_recipient_invoice.js L34–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L34-L36) `<module>`; [utils.js L477–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L477-L510) `<module>`

---

<a id="i-gstr3b-isd-354"></a>

### I-GSTR3B-ISD-354 · List selectable credit months

`defaulting` · trigger `client` · applies to Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Without either input the query returns no choices. Otherwise it offers Deferred first, then months descending inclusively from the earlier of current month end and November of the fiscal ending year. The lower bound is the earlier of the April fiscal start and the first day of the month 3 months before posting. Filed GSTR3B periods for that GSTIN receive a badge and remain selectable.

**Conditions**

- The claim period search receives the form company GSTIN and posting date.
- The user must be allowed to read GST Return Log data for the company that owns the GSTIN.

**Refused when**

- The request is refused when the user lacks read access on GST Return Log data for the company of the supplied GSTIN, or when the GSTIN belongs to no company.

**Evidence** [bill_of_entry.js L4–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L4-L7) `<module>`; [isd_recipient_invoice.js L5–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L5-L7) `<module>`; [utils.js L477–489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L477-L489) `<module>`; [itc_claim.py L122–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L122-L147) `<module>`; [itc_claim.py L213–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L224) `<module>`; [itc_claim.py L241–248](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L241-L248) `<module>`; [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L120–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L120-L124) `get_itc_period_options`; [__init__.py L315–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L315-L327) `<module>`; [__init__.py L350–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L350-L366) `<module>`

**Tests cited** `TestITCClaim.test_get_section_16_4_deadline`, `TestITCClaim.test_get_itc_period_options`, `TestITCClaim.test_get_itc_period_options_empty_inputs`

---

<a id="i-gstr3b-isd-355"></a>

### I-GSTR3B-ISD-355 · Show a reconciliation badge on refresh

`state` · trigger `client` · applies to Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

The form annotates the bill number, linked distribution or fallback external invoice number. Reconciled is green, Unreconciled red, Ignored and Not Applicable grey and Match Found yellow. Missing status skips the update.

**Conditions**

- The customs bill or receipt has a reconciliation status.

**Edge cases**

- The attempted submission check strictly compares a negated boolean with numeric 1 and therefore never suppresses a badge.

**Evidence** [bill_of_entry.js L19–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L19-L22) `<module>`; [isd_recipient_invoice.js L16–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L16-L22) `<module>`; [utils.js L518–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L518-L535) `<module>`

---

<a id="i-gstr3b-isd-356"></a>

### I-GSTR3B-ISD-356 · Build company registration choices

`defaulting` · trigger `client` · applies to Bill of Entry, GST Return Export, GSTR 3B Report · India-specific · confidence high

The form requests distinct populated registrations from linked addresses. Customs and the saved report exclude distributor addresses while the export form includes them. Prepend a populated company default only when absent and allowed by the same distributor filter. A default already present retains its position. The form selects the first option and clears the selection when company is removed.

**Conditions**

- The user selects a company or opens a new company-specific saved report form.

**Refused when**

- The lookup denies callers without permission for that company.

**Evidence** [bill_of_entry.js L69–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L69-L76) `<module>`; [gstr_3b_report.js L13–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L13-L21) `<module>`; [gstr_3b_report.js L83–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L83-L91) `<module>`; [gst_return_export.js L40–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L40-L46) `<module>`; [set_gstin_options.js L3–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/set_gstin_options.js#L3-L16) `<module>`; [utils.js L135–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L135-L147) `<module>`; [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `<module>`

---

<a id="i-gstr3b-isd-357"></a>

### I-GSTR3B-ISD-357 · Set available reporting years

`defaulting` · trigger `client` · applies to GSTR 3B Report · India-specific · confidence high

The client lists years descending from the year of the framework's current date through 2017. It sets only new reports to the preceding calendar month and corresponding year, counting back from the current month's first day.

**Conditions**

- The form initializes the period selectors.

**Evidence** [gstr_3b_report.js L131–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.js#L131-L140) `<module>`; [utils.js L604–616](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L604-L616) `<module>`; [utils.js L636–642](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L636-L642) `<module>`

---

<a id="i-gstr3b-isd-358"></a>

### I-GSTR3B-ISD-358 · Normalize export month inputs

`defaulting` · trigger `client` · applies to GST Return Export · India-specific · confidence high

Each control accepts strict `MM-YYYY` or `YYYY-MM-DD` input, stores the month's first day, displays month and year and clears invalid input. The start picker runs from the first available month to the chosen end or latest. The end picker runs from the chosen start or first available month to latest, which defaults to today.

**Conditions**

- The form installs month controls after applying its interval bounds.

**Evidence** [gst_return_export.js L70–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.js#L70-L84) `<module>`; [utils.js L789–805](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L789-L805) `<module>`

---

<a id="i-gstr3b-isd-360"></a>

### I-GSTR3B-ISD-360 · Convert and round financial values

`calculation` · trigger `called-by:flt` · applies to Bill of Entry, GSTR 3B Report, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

A null input or failed numeric conversion yields zero. The converter strips commas from strings before parsing a floating point value. Omitted precision leaves the parsed value unrounded. With precision, use the explicit method, then system choice, then legacy banker's rounding.

**Conditions**

- The caller uses the framework's `flt` conversion.

**Settings**

- System Settings `rounding_method` selects legacy or current banker's rounding or commercial rounding.

**Refused when**

- An unknown rounding method propagates an invalid method error instead of returning zero.

**Formula**

Result = parsed number rounded to the supplied integer decimal precision when specified.

**Evidence** [bill_of_entry.py L64–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L64-L65) `BillofEntry.outstanding_amount`; [isd_controller.py L503–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L503-L505) `ISDController.add_gl_entry`; [gstr_3b_report.py L267–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L267-L281) `format_values`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `<module>`; [data.py L1242–1261](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1261) `<module>`

---

<a id="i-gstr3b-isd-361"></a>

### I-GSTR3B-ISD-361 · Apply legacy rounding to signed amounts

`calculation` · trigger `called-by:flt` · applies to Bill of Entry, GSTR 3B Report, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Scale the signed value by 10 raised to the precision and round to 8 decimal places. At precision zero, exact halves go to the even integer. At other precisions exact halves go to the next greater integer, including for negative amounts. Otherwise use the nearest integer. Undo the scale.

**Conditions**

- Legacy banker's rounding is selected or no method is configured.

**Formula**

Result = selected integer ÷ (10 raised to precision).

**Evidence** [bill_of_entry.py L64–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L64-L65) `BillofEntry.outstanding_amount`; [isd_controller.py L503–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L503-L505) `ISDController.add_gl_entry`; [gstr_3b_report.py L267–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L267-L281) `format_values`; [data.py L1246–1253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1246-L1253) `<module>`; [data.py L1263–1280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1280) `<module>`

---
