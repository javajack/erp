---
title: "I-GSTR2-RECO: rules 121 to 240"
description: "Rule catalogue for Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management](/kb/india-gst/i-gstr2-reco/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr2-reco-121"></a>

### I-GSTR2-RECO-121 · Choose whether to allow rematching

`state` · trigger `called-by:PurchaseReconciliationTool.unlink_documents` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

For nonempty inward names clear both link fields. Set Unlinked when exclusion is true, otherwise blank the match status. Reset the local action to No Action except for Ignore or Pending and reset only an Accepted IMS decision to No Action.

**Conditions**

- The name set is nonempty.
- Local and IMS decisions are reset by separate predicates.

**Edge cases**

- The local exclusion uses a database not-in comparison, which may leave null unchanged.

**Evidence** [purchase_reconciliation_utils.py L96–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L96-L129) `_unlink_documents`

**Tests cited** `TestGSTInvoiceManagementSystem.test_unlink_documents`, `TestPurchaseReconciliationTool.test_unlink_documents_skips_rows_with_nothing_to_unlink`, `TestPurchaseReconciliationTool.test_isd_invoice_manual_link_and_unlink`

---

<a id="i-gstr2-reco-122"></a>

### I-GSTR2-RECO-122 · Restrict copyable fields

`validation` · trigger `called-by:copy_details` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Parse a string field selection first. Require a nonempty list containing only `bill_no` and `bill_date`. Return the requested fields once each in that canonical order, irrespective of input ordering.

**Conditions**

- The parsed value must be a nonempty list of allowed fields.

**Refused when**

- A different data type is refused with a list requirement.
- An empty selection is refused because a field must be chosen.
- Disallowed names are identified in sorted order.

**Evidence** [purchase_reconciliation_utils.py L139–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L139-L142) `copy_details`; [purchase_reconciliation_utils.py L180–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L180-L190) `_validate_copy_fields`; [purchase_reconciliation_utils.py L14–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L14-L19) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_copy_details_for_purchase_invoice`, `TestPurchaseReconciliationTool.test_copy_details_for_a_single_field`

---

<a id="i-gstr2-reco-123"></a>

### I-GSTR2-RECO-123 · Derive corrections from persisted links

`state` · trigger `called-by:copy_details` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Keep distinct inward names from rows containing both names. Join each to its stored target name and type and read the booked company. For Purchase Invoice use the same bill fields, for Bill of Entry translate to `bill_of_entry_no` and `bill_of_entry_date`. Retain only populated reported values different from the booked value and omit unchanged pairs. Other target types are outside the mapping.

**Conditions**

- Both names exist and the stored target joins a supported type.
- Each reported field is populated and differs.

**Refused when**

- An empty matched selection gives a selection notice and stops.
- No actual corrections gives a no-change notice and stops.

**Evidence** [purchase_reconciliation_utils.py L143–159](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L143-L159) `copy_details`; [purchase_reconciliation_utils.py L193–221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L193-L221) `_get_changes_to_copy`; [purchase_reconciliation_utils.py L224–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L224-L244) `_get_linked_details`; [purchase_reconciliation_utils.py L14–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L14-L19) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_copy_details_for_purchase_invoice`, `TestPurchaseReconciliationTool.test_copy_details_for_a_single_field`, `TestPurchaseReconciliationTool.test_copy_details_for_bill_of_entry`, `TestPurchaseReconciliationTool.test_copy_details_uses_the_stored_link_doctype`

---

<a id="i-gstr2-reco-124"></a>

### I-GSTR2-RECO-124 · Preflight book and field permissions

`permission` · trigger `called-by:copy_details` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

For every distinct changed type and company, check company-scoped write access when company is supplied and require general type write access. Except for Administrator, require write access to every requested translated field even if only some differ. Finish all checks before applying any changes.

**Conditions**

- There are corrections to apply.
- Administrator bypasses only the field test here.

**Refused when**

- Denied company write access identifies the company.
- Denied type write access prevents updating that book type.
- Restricted fields are reported by label and document type.

**Evidence** [purchase_reconciliation_utils.py L161–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L161-L169) `copy_details`; [change_log_utils.py L65–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L65-L86) `validate_update_access`; [__init__.py L299–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L312) `validate_company_access`

**Tests cited** `TestPurchaseReconciliationTool.test_copy_details_permission_checks`

---

<a id="i-gstr2-reco-125"></a>

### I-GSTR2-RECO-125 · Check corrected invoice numbers for duplicates

`validation` · trigger `called-by:_apply_changes` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Only a Purchase Invoice number change with uniqueness enabled loads the invoice and overlays all proposed changes for validation. For a populated bill number find another invoice of that supplier with the same number, status below 2 and posting date within the inclusive fiscal year determined by company and posting date. The duplicate query has no separate company predicate. Skip a failing row and retain its reason for the batch notice.

**Conditions**

- The target is Purchase Invoice, its number changes, the new number exists and the switch is enabled.

**Settings**

- Accounts Settings `check_supplier_invoice_uniqueness` enables the duplicate check.

**Refused when**

- A duplicate prevents changing that invoice and identifies the conflicting invoice.

**Porting notes**

- Validation precedes batch writing, so proposed duplicates within a batch may escape detection.

**Evidence** [purchase_reconciliation_utils.py L284–295](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L284-L295) `_validate_purchase_invoice`; [purchase_invoice.py L2159–2188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2159-L2188) `PurchaseInvoice.validate_supplier_invoice`; [purchase_reconciliation_utils.py L252–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L252-L258) `_apply_changes`

**Tests cited** `TestPurchaseReconciliationTool.test_copy_details_bulk`

---

<a id="i-gstr2-reco-126"></a>

### I-GSTR2-RECO-126 · Apply successful corrections and report skips

`state` · trigger `called-by:copy_details` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Catch validation errors per change, clear their immediate messages and collect linked reasons. Group passing values by type then name, retaining the last values for repeated targets, and bulk write with the requesting tool as audit reference when supplied. Recheck metadata and access, skip missing records and type-equivalent values, update time and user, clear caches and insert versions for tracked differences. Show an orange list with skipped and total counts when needed. Return passing purchase and inward names or nothing if none passed.

**Conditions**

- Only validation successes enter the update map.
- Only existing, different values change storage.
- Version records require change tracking and a recorded difference.

**Steps**

1. Validate each proposed change.
2. Write passing changes grouped by type.
3. Report skips and return the accepted pairs.

**Refused when**

- Invalid metadata fields abort and identify the fields and type.
- Failed write checks abort the bulk update.
- Validation failures are skipped and listed with their document links and reasons.

**Porting notes**

- The returned list reflects validation successes even if the write found no difference.

**Evidence** [purchase_reconciliation_utils.py L247–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L247-L281) `_apply_changes`; [purchase_reconciliation_utils.py L169–177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L169-L177) `copy_details`; [change_log_utils.py L115–173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L115-L173) `update_docs`; [change_log_utils.py L31–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L31-L62) `add_versions_in_bulk`

**Tests cited** `TestPurchaseReconciliationTool.test_copy_details_bulk`, `TestGSTInvoiceManagementSystem.test_copy_details`

---

<a id="i-gstr2-reco-127"></a>

### I-GSTR2-RECO-127 · Format candidates for manual pairing

`report` · trigger `called-by:PurchaseReconciliationTool.get_link_options` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Use each candidate name for both value and label. Infer classification if missing. Include bill number and date, taxable amount, computed total tax and classification in the description and return the enriched rows.

**Conditions**

- Classification inference runs only for an empty classification.

**Formula**

Total tax = sum of all projected GST components including non-ad-valorem cess, with absent keys counted as zero.

**Evidence** [purchase_reconciliation_utils.py L298–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L298-L307) `get_formatted_options`; [__init__.py L1504–1510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1504-L1510) `BaseUtil.get_total_tax`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

---

<a id="i-gstr2-reco-128"></a>

### I-GSTR2-RECO-128 · Limit the inward population

`report` · trigger `called-by:InwardSupply.with_period_filter` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Exclude Amended matches and TDS and TCS. A specific registration must match exactly. All with company uses distinct populated registration numbers from its linked addresses, prepending the company default if present and missing, including ISD. All without company accepts any nonnull recipient. When `include_ignored` equals zero, exclude Ignore while allowing blank actions.

**Conditions**

- Company permission is needed for the registration list.
- Only the All option uses that list or the nonnull fallback.
- Ignored actions are removed only with the switch at zero.

**Refused when**

- Missing company permission blocks registration lookup.

**Evidence** [__init__.py L339–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L339-L365) `InwardSupply.get_query`; [__init__.py L74–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L74-L74) `<module>`; [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `get_gstin_list`; [__init__.py L281–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L281-L284) `InwardSupply.__init__`; [__init__.py L714–715](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L714-L715) `BaseReconciliation.__init__`; [__init__.py L717–725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L717-L725) `BaseReconciliation.get_all_inward_supply`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-129"></a>

### I-GSTR2-RECO-129 · Select inward periods and missing statement links

`report` · trigger `called-by:ReconciledData.get_all_inward_supply` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Collect all months between the dates inclusive, swapping reversed dates. In GSTR 2B mode require statement membership, except that the full view also admits rows with no statement period, no amendment flag, a populated link and an in-range supplier period. Combined mode accepts any in-range statement, supplier or other period. Explicit names further narrow the results and names-only mode without names returns nothing.

**Conditions**

- The extra missing-statement branch requires `include_not_in_2b` and all four row tests.
- Name selection is additional to period selection.

**Evidence** [__init__.py L286–294](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L286-L294) `InwardSupply.get_all`; [__init__.py L313–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L313-L337) `InwardSupply.with_period_filter`; [__init__.py L1589–1591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1589-L1591) `BaseUtil._get_periods`; [__init__.py L1467–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1467-L1479) `get_periods_between_dates`

**Tests cited** `TestPurchaseReconciliationTool.test_matched_invoice_missing_from_2b_is_shown`, `TestPurchaseReconciliationTool.test_match_missing_from_2b_shows_in_the_month_the_supplier_reported_it`, `TestPurchaseReconciliationTool.test_amendment_missing_from_2b_is_not_shown`, `TestPurchaseReconciliationTool.test_matched_bill_of_entry_and_isd_invoice_missing_from_2b_are_shown`

---

<a id="i-gstr2-reco-130"></a>

### I-GSTR2-RECO-130 · Index unmatched portal documents

`report` · trigger `called-by:BaseReconciliation.get_unmatched_inward_supply` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Start with the period-filtered inward population without the linked exception. Require null or blank match status and the original class or supplied amended class. If given, require the selected document type. Fetch bill coordinates, name, both GSTINs, reverse charge, supply place, requested extras and amounts. Attach fiscal year from bill date and group by supplier registration then document name.

**Conditions**

- Only rows with no match status and matching class enter.
- Document type restricts only when populated.

**Edge cases**

- A missing amendment class contributes a null list element.

**Evidence** [__init__.py L296–311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L296-L311) `InwardSupply.get_unmatched`; [__init__.py L367–384](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L367-L384) `InwardSupply.get_fields`; [__init__.py L727–735](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L727-L735) `BaseReconciliation.get_unmatched_inward_supply`; [__init__.py L1496–1501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1496-L1501) `BaseUtil.get_dict_for_key`

**Tests cited** `TestPurchaseReconciliationTool.test_cdnr_debit_note_matches_regular_purchase_invoice`, `TestPurchaseReconciliationTool.test_cdnr_credit_note_is_signed_on_both_sides`, `TestPurchaseReconciliationTool.test_isd_credit_note_matching`

---

<a id="i-gstr2-reco-131"></a>

### I-GSTR2-RECO-131 · Sign inward comparison amounts

`calculation` · trigger `called-by:InwardSupply.get_fields` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

For Credit Note and ISD Credit Note negate stored CGST, SGST, IGST, cess and taxable value. Preserve all other signs and omit non-ad-valorem cess from this projection.

**Conditions**

- Only those two document types reverse the sign.

**Formula**

Comparison amount = negative stored amount for credits, stored amount otherwise.

**Evidence** [__init__.py L386–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L386-L394) `InwardSupply.get_tax_fields`; [__init__.py L98–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L98-L100) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_cdnr_credit_note_is_signed_on_both_sides`, `TestPurchaseReconciliationTool.test_credit_note_nets_off_the_invoice_in_books`, `TestPurchaseReconciliationTool.test_isd_credit_note_matching`

---

<a id="i-gstr2-reco-132"></a>

### I-GSTR2-RECO-132 · Select Purchase Invoice lines

`report` · trigger `called-by:BaseReconciliation.get_all_purchase_invoice` · applies to Purchase Reconciliation Tool, Purchase Invoice · India-specific · confidence high

Join invoice items to their parent and retain submitted, GST in-scope invoices whose reconciliation status is not Not Applicable, allowing null status. Require the Purchase Invoice parent type and Taxable or Zero-Rated treatment on joined items before grouping by invoice name. Apply the common company, ignored and registration filters.

**Conditions**

- Submission, scope, treatment, parent type and status must qualify.

**Edge cases**

- An invoice without qualifying children cannot pass the item predicates.

**Evidence** [__init__.py L398–402](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L398-L402) `PurchaseInvoice.__init__`; [__init__.py L404–405](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L404-L405) `PurchaseInvoice.get_all`; [__init__.py L434–453](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L434-L453) `PurchaseInvoice.get_query`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-133"></a>

### I-GSTR2-RECO-133 · Pick Purchase Invoice candidates

`report` · trigger `called-by:BaseReconciliation.get_unmatched_purchase` · applies to Purchase Reconciliation Tool, Purchase Invoice · India-specific · confidence high

For B2B, CDNR, ISD and ECOM allow Registered Regular, Tax Deductor, Tax Collector and Input Service Distributor. For other categories allow SEZ, Overseas and UIN Holders. Require the requested return flag, default zero, an in-range posting date and status other than Reconciled or Match Found with null as blank. Determine fiscal year from bill date or posting date.

**Conditions**

- The GST category, return flag, date and status predicates must all hold.

**Evidence** [__init__.py L407–432](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L407-L432) `PurchaseInvoice.get_unmatched`

**Tests cited** `TestPurchaseReconciliationTool.test_cdnr_debit_note_matches_regular_purchase_invoice`, `TestPurchaseReconciliationTool.test_cdnr_credit_note_is_signed_on_both_sides`, `TestPurchaseReconciliationTool.test_purchase_posted_after_period_is_not_matched`, `TestPurchaseReconciliationTool.test_legacy_isd_credit_booked_as_a_purchase_invoice_still_matches`, `TestPurchaseReconciliationTool.test_legacy_isd_credit_note_matches_the_return_invoice_only`

---

<a id="i-gstr2-reco-134"></a>

### I-GSTR2-RECO-134 · Project book invoice amounts and date

`calculation` · trigger `called-by:PurchaseInvoice.get_query` · applies to Purchase Reconciliation Tool, Purchase Invoice · India-specific · confidence high

Sum taxable value and each item tax amount separately, retaining the sign and non-ad-valorem cess. Carry name, supplier and recipient GSTINs, bill number, place, reverse charge, ITC classification and requested additions. Return-mode matching always uses posting date for bill date. Otherwise substitute posting date only for null bill date.

**Conditions**

- The caller specifies return mode, defaulting off.

**Formula**

Each projected amount is the sum of that item column for the invoice without explicit rounding.

**Evidence** [__init__.py L455–488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L455-L488) `PurchaseInvoice.get_fields`; [__init__.py L490–491](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L490-L491) `PurchaseInvoice.query_tax_amount`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_cdnr_credit_note_is_signed_on_both_sides`, `TestPurchaseReconciliationTool.test_credit_note_nets_off_the_invoice_in_books`

---

<a id="i-gstr2-reco-135"></a>

### I-GSTR2-RECO-135 · Select Bill of Entry candidates

`report` · trigger `called-by:BaseReconciliation.get_unmatched_bill_of_entry` · applies to Purchase Reconciliation Tool, Bill of Entry · India-specific · confidence high

Require a submitted Bill of Entry with status other than Not Applicable, joining correctly typed Taxable or Zero-Rated items to their purchase invoices. Group by entry name. For unmatched selection require SEZ purchases for IMPGSEZ and Overseas otherwise, posting within range and neither Reconciled nor Match Found, treating null as blank. Add fiscal year from bill or posting date.

**Conditions**

- The item must have a purchase join.
- Unmatched queries additionally test purchase category, posting dates and reconciliation status.

**Evidence** [__init__.py L513–518](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L513-L518) `BillOfEntry.__init__`; [__init__.py L520–521](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L520-L521) `BillOfEntry.get_all`; [__init__.py L523–538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L523-L538) `BillOfEntry.get_unmatched`; [__init__.py L540–557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L540-L557) `BillOfEntry.get_query`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_bill_of_entry_over_multiple_invoices_is_one_row`, `TestPurchaseReconciliationTool.test_linked_bill_of_entry_on_another_company_gstin_is_shown`

---

<a id="i-gstr2-reco-136"></a>

### I-GSTR2-RECO-136 · Consolidate an import across purchases

`calculation` · trigger `called-by:BillOfEntry.get_query` · applies to Purchase Reconciliation Tool, Bill of Entry · India-specific · confidence high

Use the entry number, date, header taxable total, posting date and company GSTIN. Take supplier, supplier name and reverse charge from the joined purchase and expose its GSTIN, GST category and supply place only for SEZ, otherwise null. Add requested attributes only if present on the entry table. Sum each item tax column including non-ad-valorem cess before taking its absolute value.

**Conditions**

- Only SEZ exposes supplier registration and place.
- Extra columns must exist.

**Porting notes**

- Several joined purchases can contribute different unaggregated supplier fields.

**Formula**

Tax per head = absolute value of the signed item sum for the entry.

**Evidence** [__init__.py L559–590](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L559-L590) `BillOfEntry.get_fields`; [__init__.py L592–593](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L592-L593) `BillOfEntry.query_tax_amount`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_bill_of_entry_over_multiple_invoices_is_one_row`

---

<a id="i-gstr2-reco-137"></a>

### I-GSTR2-RECO-137 · Select distributor recipient candidates

`report` · trigger `called-by:BaseReconciliation.get_unmatched_isd_invoice` · applies to Purchase Reconciliation Tool, ISD Recipient Invoice · India-specific · confidence high

Read submitted ISD Recipient Invoices except Not Applicable, with a left join to source items on parent and matching parent type, grouped by name. For unmatched rows require posting within the interval, credit-note flag equal to the integer return choice and no inward link to this invoice type and name in the posting window. Derive fiscal year from bill date or posting date.

**Conditions**

- The unmatched query adds date, return and link checks.
- The credit choice defaults to zero.

**Edge cases**

- The link exclusion does not require an inward statement period.

**Evidence** [__init__.py L615–619](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L615-L619) `ISDInvoice.__init__`; [__init__.py L621–622](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L621-L622) `ISDInvoice.get_all`; [__init__.py L624–637](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L624-L637) `ISDInvoice.get_unmatched`; [__init__.py L639–655](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L639-L655) `ISDInvoice.get_query`; [__init__.py L695–710](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L695-L710) `ISDInvoice.query_match_isd_invoices`

**Tests cited** `TestPurchaseReconciliationTool.test_unmatched_isd_invoice_is_reported_as_missing_in_2b`, `TestPurchaseReconciliationTool.test_isd_invoice_matched_against_2b_isd_row`, `TestPurchaseReconciliationTool.test_isd_credit_note_matching`

---

<a id="i-gstr2-reco-138"></a>

### I-GSTR2-RECO-138 · Represent a distributor invoice

`calculation` · trigger `called-by:ISDInvoice.get_query` · applies to Purchase Reconciliation Tool, ISD Recipient Invoice · India-specific · confidence high

Prefer a nonblank distribution invoice reference to the external number. Use party GSTIN as supplier GSTIN, posting date as bill date, null place of supply and zero taxable amount and reverse charge. Sum each distributed tax component with its sign. Add requested fields only when they exist in the recipient table.

**Conditions**

- Reference fallback includes both null and empty strings.

**Formula**

Each tax equals the sum of its distributed source-item column grouped by recipient invoice.

**Evidence** [__init__.py L657–689](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L657-L689) `ISDInvoice.get_fields`; [__init__.py L691–692](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L691-L692) `ISDInvoice.query_tax_amount`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_isd_invoice_matched_against_2b_isd_row`, `TestPurchaseReconciliationTool.test_isd_credit_note_matching`, `TestPurchaseReconciliationTool.test_one_2b_isd_row_against_an_eligible_and_an_ineligible_book_invoice`

---

<a id="i-gstr2-reco-139"></a>

### I-GSTR2-RECO-139 · List linked books by type

`report` · trigger `called-by:PurchaseReconciliationTool.get_link_options` · applies to Purchase Reconciliation Tool, Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

For each of Purchase Invoice, Bill of Entry and ISD Recipient Invoice select inward link names joined to existing books of exactly that type. Apply a posting-date interval on the book only if both bounds were supplied. These subqueries do not filter by match status.

**Conditions**

- A stored type and name match is required.
- A single date does not narrow results.

**Evidence** [__init__.py L494–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L494-L509) `PurchaseInvoice.query_matched_purchase_invoice`; [__init__.py L596–611](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L596-L611) `BillOfEntry.query_matched_bill_of_entry`; [__init__.py L695–710](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L695-L710) `ISDInvoice.query_match_isd_invoices`

---

<a id="i-gstr2-reco-140"></a>

### I-GSTR2-RECO-140 · Reinclude explicitly linked books

`report` · trigger `called-by:ReconciledData.get_all_purchase_invoice_and_bill_of_entry` · applies to Purchase Reconciliation Tool, Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Filter by company when set and exclude Ignored when `include_ignored` equals zero. A normal query also requires the selected GSTIN or a populated GSTIN for All unless the caller bypasses that predicate. The full report bypasses it first, then admits an in-range, registration-matching book neither Reconciled nor Match Found, or any explicitly named book. Names-only mode returns just named books or nothing when names are absent.

**Conditions**

- Base company and ignored filters still apply to named books.
- The date, registration and unmatched criteria apply to the unnamed population.

**Edge cases**

- An explicit link can bring in a different posting period or recipient GSTIN.

**Evidence** [__init__.py L1569–1579](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1569-L1579) `BaseUtil._apply_filters`; [__init__.py L1582–1586](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1582-L1586) `BaseUtil.get_company_gstin_criterion`; [__init__.py L1547–1566](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1547-L1566) `BaseUtil._get_all`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`, `TestPurchaseReconciliationTool.test_linked_purchase_invoice_on_another_company_gstin_is_shown`, `TestPurchaseReconciliationTool.test_linked_bill_of_entry_on_another_company_gstin_is_shown`, `TestPurchaseReconciliationTool.test_linked_isd_recipient_invoice_on_another_company_gstin_is_shown`

---

<a id="i-gstr2-reco-141"></a>

### I-GSTR2-RECO-141 · Look back for unmatched purchases

`calculation` · trigger `called-by:BaseReconciliation.get_unmatched_purchase_or_bill_of_entry` · applies to Purchase Reconciliation Tool, Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

For automatic matching across all three book types, subtract a year from the report start and move to the start of that GST fiscal year. Keep the report end unchanged. Full book views use the actual report start instead.

**Conditions**

- The wider window applies only to unmatched candidate retrieval.

**Formula**

Lower bound = GST fiscal start for the date obtained by subtracting one year from the report start. Upper bound = report end.

**Evidence** [__init__.py L744–751](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L744-L751) `BaseReconciliation.get_all_purchase_invoice`; [__init__.py L754–755](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L754-L755) `BaseReconciliation.purchase_from_date`; [__init__.py L757–764](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L757-L764) `BaseReconciliation.get_unmatched_purchase`; [__init__.py L766–771](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L766-L771) `BaseReconciliation.query_purchase_invoice`; [__init__.py L773–780](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L773-L780) `BaseReconciliation.get_all_bill_of_entry`; [__init__.py L782–789](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L782-L789) `BaseReconciliation.get_unmatched_bill_of_entry`; [__init__.py L791–796](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L791-L796) `BaseReconciliation.query_bill_of_entry`; [__init__.py L798–805](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L798-L805) `BaseReconciliation.get_all_isd_invoice`; [__init__.py L807–814](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L807-L814) `BaseReconciliation.get_unmatched_isd_invoice`; [itc_claim.py L213–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L216) `get_gst_fy_start`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_posted_after_period_is_not_matched`

---

<a id="i-gstr2-reco-142"></a>

### I-GSTR2-RECO-142 · Select match passes by category

`automation` · trigger `called-by:PurchaseReconciliationTool.reconcile` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

For CDNR run debit against nonreturns then credit against returns. For ISD categories run ISD Invoice then ISD Credit Note with the same return split. Other categories use no type restriction and nonreturns. Skip passes without inward candidates. Group distributor recipient documents followed by legacy purchases for ISD, entries alone for imports and purchase invoices otherwise, by supplier GSTIN then name. Run registration rules first and PAN rules on survivors except IMPG and ISD categories.

**Conditions**

- Only nonempty inward groups trigger book queries.
- IMPG and ISD skip the second stage, IMPGSEZ does not.

**Edge cases**

- Repeated document names within a key replace earlier rows.

**Evidence** [__init__.py L823–836](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L823-L836) `BaseReconciliation.get_unmatched_purchase_or_bill_of_entry`; [__init__.py L840–864](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L840-L864) `Reconciler.reconcile`; [__init__.py L89–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L89-L96) `<module>`; [__init__.py L70–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L70-L72) `<module>`; [__init__.py L1496–1501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1496-L1501) `BaseUtil.get_dict_for_key`

**Tests cited** `TestPurchaseReconciliationTool.test_cdnr_debit_note_matches_regular_purchase_invoice`, `TestPurchaseReconciliationTool.test_cdnr_credit_note_is_signed_on_both_sides`, `TestPurchaseReconciliationTool.test_isd_invoice_matched_against_2b_isd_row`, `TestPurchaseReconciliationTool.test_legacy_isd_credit_booked_as_a_purchase_invoice_still_matches`, `TestPurchaseReconciliationTool.test_legacy_isd_credit_note_matches_the_return_invoice_only`, `TestPurchaseReconciliationTool.test_isd_credit_note_matching`

---

<a id="i-gstr2-reco-143"></a>

### I-GSTR2-RECO-143 · Prioritize exact and suggested matches

`automation` · trigger `called-by:Reconciler.reconcile` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

With both populations present, within a supplier registration require identical fiscal year, supplier and company GSTINs, place of supply and reverse charge. Compare bill number, taxable value and the four heads CGST, SGST, IGST and cess. The first pass uses exact number and exact amounts for Exact Match. The following three passes produce Suggested Match by trying fuzzy number with exact amounts, exact number with rounding tolerance, then fuzzy number with rounding tolerance. Bill date is not a separate equality field.

**Conditions**

- Both groups exist and the five common equality fields pass.
- Each successive pass sees only remaining candidates.

**Steps**

1. Try complete equality.
2. Relax number only.
3. Relax amounts only.
4. Relax both.

**Evidence** [__init__.py L866–876](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L866-L876) `Reconciler.reconcile_for_rules`; [__init__.py L878–904](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L878-L904) `Reconciler.reconcile_for_rule`; [__init__.py L102–166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L102-L166) `<module>`; [__init__.py L34–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L34-L63) `<module>`

**Tests cited** `TestGSTInvoiceManagementSystem.test_auto_reconciliation`, `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`, `TestPurchaseReconciliationTool.test_one_2b_isd_row_against_an_eligible_and_an_ineligible_book_invoice`

---

<a id="i-gstr2-reco-144"></a>

### I-GSTR2-RECO-144 · Assign registration-level mismatches

`automation` · trigger `called-by:Reconciler.reconcile` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

After suggested passes, assign Mismatch first for equal fiscal year, supplier GSTIN and bill number alone. Next allow a fuzzy number with those same year and supplier requirements. Finally omit the number and require identical year, both GSTINs, supply place and reverse charge plus rounding tolerance on taxable value and each of the four taxes. Only this numberless pass additionally rejects dates more than 10 days apart unless the category is CDNR.

**Conditions**

- Earlier passes left the pair available.
- The date guard for an omitted number excludes CDNR.

**Evidence** [__init__.py L167–215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L167-L215) `<module>`; [__init__.py L866–876](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L866-L876) `Reconciler.reconcile_for_rules`; [__init__.py L878–904](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L878-L904) `Reconciler.reconcile_for_rule`; [__init__.py L34–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L34-L63) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-145"></a>

### I-GSTR2-RECO-145 · Match remaining supplier registrations by PAN

`automation` · trigger `called-by:Reconciler.reconcile` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Drop empty GSTIN groups and merge remaining name maps under the registration stripped of its first two and final three characters. All PAN passes assign Mismatch and require the fiscal year. First require recipient, supply place and reverse charge equality and tolerance for taxable value, combined GST and cess, with an exact then fuzzy bill number. Third require only year and fuzzy number. Last use the first pass without the number, with dates at most 10 days apart except for CDNR.

**Conditions**

- PAN matching is enabled and the supplier key is populated.
- Only residual pairs participate.

**Edge cases**

- No explicit inequality check excludes equal supplier GSTINs.

**Evidence** [__init__.py L218–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L218-L277) `<module>`; [__init__.py L858–864](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L858-L864) `Reconciler.reconcile`; [__init__.py L866–876](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L866-L876) `Reconciler.reconcile_for_rules`; [__init__.py L1029–1039](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1029-L1039) `Reconciler.get_pan_level_data`; [__init__.py L894–901](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L894-L901) `Reconciler.reconcile_for_rule`; [__init__.py L34–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L34-L63) `<module>`

---

<a id="i-gstr2-reco-146"></a>

### I-GSTR2-RECO-146 · Consume the first qualifying pair

`automation` · trigger `called-by:Reconciler.reconcile` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence medium

Stop on an empty side. For each rule in order, walk purchase groups with matching inward keys, then books and inward rows in their existing iteration order. Skip numberless comparisons more than 10 days apart except CDNR. On the first success write the match, collect names by book type and map supported inward names to purchases. Remove both entries immediately, stop searching for that book and update book statuses then claims after the rule.

**Conditions**

- Both groups exist, dates qualify and all enabled fields pass.

**Steps**

1. Compare copies of the groups.
2. Record the first match and remove both original entries.
3. Flush statuses and credit periods.

**Porting notes**

- Candidate iteration has no explicit tie-break order or row lock.

**Open questions**

- Which candidate wins when the database returns more than one valid match in an unspecified order?

**Evidence** [__init__.py L866–876](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L866-L876) `Reconciler.reconcile_for_rules`; [__init__.py L878–923](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L878-L923) `Reconciler.reconcile_for_rule`; [itc_claim.py L32–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L32) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`, `TestPurchaseReconciliationTool.test_one_2b_isd_row_against_an_eligible_and_an_ineligible_book_invoice`

---

<a id="i-gstr2-reco-147"></a>

### I-GSTR2-RECO-147 · Require every enabled comparison

`validation` · trigger `called-by:Reconciler.reconcile_for_rule` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Check fields in the rule in order and stop at the first failure. Exact equality converts each false value to the empty string, so zero, null and blank can compare alike. Fuzzy delegates to bill similarity and rounding accepts an absolute difference at most one. An empty field list passes.

**Conditions**

- Each field must have a recognized comparison mode.

**Refused when**

- An unsupported comparison refuses matching and identifies the mode and field.

**Evidence** [__init__.py L925–938](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L925-L938) `Reconciler.is_doc_matching`; [__init__.py L940–958](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L940-L958) `Reconciler.is_field_matching`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-148"></a>

### I-GSTR2-RECO-148 · Label a matching fiscal year

`calculation` · trigger `called-by:InwardSupply.get_unmatched` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

For dates before April label the previous and current years separated by a hyphen. Otherwise use the current and next years. An absent date gives no fiscal year.

**Conditions**

- A date is needed for a label.

**Formula**

Start year = calendar year less one when month is below four, otherwise calendar year. End year = start year plus one.

**Evidence** [__init__.py L1457–1465](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1457-L1465) `BaseUtil.get_fy`

---

<a id="i-gstr2-reco-149"></a>

### I-GSTR2-RECO-149 · Clean fiscal markers from bill numbers

`calculation` · trigger `called-by:Reconciler.fuzzy_match` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Split the fiscal year into start and end. Replace every occurrence of both full years together, then full start and short end, then both short years, each time trying a hyphen, slash and no separator in that order. Replace remaining slashes then hyphens with spaces. Collapse whitespace and strip leading zero characters only. Preserve case and trailing zeroes.

**Conditions**

- The fuzzy comparison needs an uncached cleaned number and uses the fiscal-year label.

**Steps**

1. Replace full and shortened fiscal-year variants.
2. Remove separators and normalize spaces.
3. Strip leading zeroes.

**Edge cases**

- Leading zeros are stripped after whitespace normalization, without another trim.

**Formula**

Short year = characters after the first two digits of the full year.

**Evidence** [__init__.py L1468–1493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1468-L1493) `BaseUtil.get_cleaner_bill_no`; [__init__.py L967–977](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L967-L977) `Reconciler.fuzzy_match`

---

<a id="i-gstr2-reco-150"></a>

### I-GSTR2-RECO-150 · Score approximate bill matches

`calculation` · trigger `called-by:Reconciler.is_field_matching` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence medium

Reject absent numbers or dates separated by more than 10 days. Cache each cleaned bill number when not already populated. Accept a RapidFuzz partial ratio of exactly 100. Otherwise compare the purchase string with the single inward candidate using the default `extractOne` scorer and accept a score of at least 90.0. There is no separate calendar-month equality test.

**Conditions**

- Both numbers exist and absolute date distance is at most 10 days.
- Only a nonperfect partial comparison needs the second score.

**Open questions**

- Which installed RapidFuzz version and default scorer must a replacement emulate for borderline inputs?

**Formula**

Success = partial score equals 100 or fallback score is at least 90.0 after passing the guards.

**Evidence** [__init__.py L960–983](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L960-L983) `Reconciler.fuzzy_match`; [__init__.py L16–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L16-L16) `<module>`

---

<a id="i-gstr2-reco-151"></a>

### I-GSTR2-RECO-151 · Normalize tolerance components

`calculation` · trigger `called-by:Reconciler.is_field_matching` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

When comparing cess, add any nonzero purchase `cess_non_advol` into cess and zero that extra field. For combined GST, populate a missing or false total on either side from central, state and integrated tax only. Compare the absolute difference using zero for absent keys. Accept at most one without rounding first.

**Conditions**

- Only the cess and combined GST comparisons mutate inputs.
- Combined GST is recomputed only when false.

**Edge cases**

- Exact comparisons do not perform these normalizations. The mutations persist for later candidates.

**Formula**

Difference = absolute value of purchase amount minus inward amount. Combined GST = CGST + SGST + IGST.

**Evidence** [__init__.py L985–993](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L985-L993) `Reconciler.get_amount_difference`; [__init__.py L1513–1516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1513-L1516) `BaseUtil.update_cess_amount`; [__init__.py L1519–1521](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1519-L1521) `BaseUtil.update_total_gst_amount`; [__init__.py L955–956](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L955-L956) `Reconciler.is_field_matching`

---

<a id="i-gstr2-reco-152"></a>

### I-GSTR2-RECO-152 · Persist automatic matches

`state` · trigger `called-by:Reconciler.reconcile_for_rules` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Write the rule status, target type and target name on the inward document. Batch the matched names per book type and set Match Found, including mismatches. Then restrict the supported inward-to-book map by names within each nonempty type group and recalculate claims only for nonempty mappings.

**Conditions**

- A successful match triggers the link.
- Credit updates require a supported type and nonempty filtered mapping.

**Porting notes**

- The final mapping filters by book name, so duplicate names across types can collide.

**Evidence** [__init__.py L905–923](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L905-L923) `Reconciler.reconcile_for_rule`; [__init__.py L995–1003](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L995-L1003) `Reconciler.update_matching_doc`; [__init__.py L1005–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1005-L1017) `Reconciler.update_reconciliation_status`; [__init__.py L1019–1027](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1019-L1027) `Reconciler.update_itc_claim_period`; [itc_claim.py L32–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L32) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_itc_claim_period_on_reconciliation_match`, `TestPurchaseReconciliationTool.test_auto_reconcile_matches_without_storing_the_company`, `TestPurchaseReconciliationTool.test_itc_claim_period_deferred_on_rejected_ims`, `TestPurchaseReconciliationTool.test_itc_claim_period_no_change_when_filed`

---

<a id="i-gstr2-reco-153"></a>

### I-GSTR2-RECO-153 · Flatten comparisons for export

`report` · trigger `called-by:BuildExcel.get_invoice_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Initialize empty supplier and registration caches and accounting dimensions plus cost center and project. Retrieve the comparison rows, remove retained source objects, format both bill dates and expose book fields with a purchase prefix and inward fields with the caller’s prefix, separated by underscores. Derive PAN from a populated supplier registration by dropping two initial and three final characters.

**Conditions**

- Only a populated registration yields PAN.

**Edge cases**

- Without retained documents the extracted side objects default to empty maps.

**Evidence** [__init__.py L1043–1047](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1043-L1047) `ReconciledData.__init__`; [__init__.py L1049–1068](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1049-L1068) `ReconciledData.get_consolidated_data`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-154"></a>

### I-GSTR2-RECO-154 · Build a single manual comparison

`report` · trigger `called-by:PurchaseReconciliationTool.get_invoice_details` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Use names-only queries with singleton lists for supplied names and no names otherwise. Combine the first inward result and the named purchase into one comparison, using empty maps on missing sides. Process and return that single row with both documents retained.

**Conditions**

- Either name may be absent.

**Evidence** [__init__.py L1070–1090](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1070-L1090) `ReconciledData.get_manually_matched_data`

**Tests cited** `TestPurchaseReconciliationTool.test_get_invoice_details_with_none_inward_supply_name`, `TestPurchaseReconciliationTool.test_get_invoice_details_with_none_purchase_name`

---

<a id="i-gstr2-reco-155"></a>

### I-GSTR2-RECO-155 · Assemble reconciliation rows

`report` · trigger `called-by:PurchaseReconciliationTool.reconcile_and_generate_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

When either name collection is nonempty, restrict both queries to names and retain underlying documents. Otherwise use the full view. For each inward row consume the book keyed by its link name once. Omit a missing-statement row when its purchase was not loaded. Add every remaining purchase as book-only and process all rows.

**Conditions**

- Named mode requires at least one populated collection.
- Suppress a missing-statement exception only if the linked purchase is absent.

**Edge cases**

- An ignored or cancelled linked book may leave no row for a missing statement.

**Evidence** [__init__.py L1092–1126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1092-L1126) `ReconciledData.get`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`, `TestPurchaseReconciliationTool.test_matched_invoice_missing_from_2b_is_shown`, `TestPurchaseReconciliationTool.test_match_missing_from_2b_shows_in_the_month_the_supplier_reported_it`, `TestPurchaseReconciliationTool.test_matched_bill_of_entry_and_isd_invoice_missing_from_2b_are_shown`

---

<a id="i-gstr2-reco-156"></a>

### I-GSTR2-RECO-156 · Identify the missing-statement exception

`report` · trigger `called-by:ReconciledData.get` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Fetch supplier name, recipient, classification, type, match and action, links, filing indicators, ITC availability and reason, IRN data and statement month with each inward comparison. Only in the GSTR 2B view flag an empty statement month as `is_not_in_2b`. Combined views leave this indicator unset.

**Conditions**

- Only the statement-only mode and a missing month produce a true marker.

**Evidence** [__init__.py L1128–1155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1128-L1155) `ReconciledData.get_all_inward_supply`

**Tests cited** `TestPurchaseReconciliationTool.test_matched_invoice_missing_from_2b_is_shown`, `TestPurchaseReconciliationTool.test_amendment_missing_from_2b_is_not_shown`

---

<a id="i-gstr2-reco-157"></a>

### I-GSTR2-RECO-157 · Collect linked and unmatched book rows

`report` · trigger `called-by:ReconciledData.get` · applies to Purchase Reconciliation Tool · India-specific · confidence high

In full mode partition inward links by target type. In names-only mode offer the same requested names to all three book queries. Request supplier data, recipient, return and GST category, status, claim period and dimensions. Merge purchases then entries then distributor invoices keyed by name with later results replacing collisions. Return an empty map if all are missing.

**Conditions**

- Only full mode derives distinct linked names from inward records.

**Porting notes**

- A later lookup joins by name alone, so a collision between types can change which book appears.

**Evidence** [__init__.py L1157–1198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1157-L1198) `ReconciledData.get_all_purchase_invoice_and_bill_of_entry`

**Tests cited** `TestPurchaseReconciliationTool.test_bill_of_entry_over_multiple_invoices_is_one_row`, `TestPurchaseReconciliationTool.test_linked_purchase_invoice_on_another_company_gstin_is_shown`, `TestPurchaseReconciliationTool.test_linked_bill_of_entry_on_another_company_gstin_is_shown`, `TestPurchaseReconciliationTool.test_linked_isd_recipient_invoice_on_another_company_gstin_is_shown`

---

<a id="i-gstr2-reco-158"></a>

### I-GSTR2-RECO-158 · Sequence comparison processing

`report` · trigger `called-by:ReconciledData.get` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Load supplier registration details once and initialize comparison fields to blanks. Retrieve the two sides, removing them unless retention is requested. Derive displayed values, amount differences and difference labels in that order. Only then override the match display to Matched but Not in 2B for marked inward rows. Combine extra cess into retained purchases after calculations.

**Conditions**

- The override requires the missing-statement marker.
- Only retained purchases receive the final cess normalization.

**Steps**

1. Initialize and resolve sides.
2. Compute fields, amounts and labels.
3. Override the exceptional status and normalize retained cess.

**Evidence** [__init__.py L1200–1271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1200-L1271) `ReconciledData.process_data`; [__init__.py L56–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L56-L63) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_matched_invoice_missing_from_2b_is_shown`, `TestPurchaseReconciliationTool.test_matched_bill_of_entry_and_isd_invoice_missing_from_2b_are_shown`

---

<a id="i-gstr2-reco-159"></a>

### I-GSTR2-RECO-159 · Project comparison details

`report` · trigger `called-by:ReconciledData.process_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Set accounting dimensions, cost center and project from the purchase or blank. For registration, bill number, date and reverse charge prefer a truthy book value then the inward value. Show recipient GSTINs separately, both names and the purchase type, local match, action, classification or inferred class, supplier filing indicators, eligibility and reason, statement and book claim months. Attach IRN source and number, formatted IRN date and registration status and cancellation date.

**Conditions**

- Classification is inferred only when absent on the inward row.

**Edge cases**

- A false purchase reverse-charge flag falls back to the inward value.

**Evidence** [__init__.py L1283–1329](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1283-L1329) `ReconciledData.update_fields`; [__init__.py L1043–1047](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1043-L1047) `ReconciledData.__init__`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`, `TestPurchaseReconciliationTool.test_supplier_name_of_unbooked_invoice_is_the_supplier_title`

---

<a id="i-gstr2-reco-160"></a>

### I-GSTR2-RECO-160 · Resolve supplier identity

`report` · trigger `called-by:ReconciledData.process_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Collect distinct nonblank GSTINs preferring purchases and load registration status, cancellation date and legal and trading names. Use the book as party or cache a Supplier lookup by direct GSTIN then first address link and fetch its supplier title. Prefer the party title, inward name, registration legal name and trade name in order, finally Unknown. For a missing supplier registration display the resolved name or blank instead.

**Conditions**

- Look up Supplier only without a purchase.
- A missing registration set avoids the bulk lookup.

**Refused when**

- Missing Supplier read permission can block party lookup.

**Evidence** [__init__.py L1296–1308](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1296-L1308) `ReconciledData.update_fields`; [__init__.py L1340–1355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1340-L1355) `ReconciledData.get_gstin_status_map`; [__init__.py L1398–1407](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1398-L1407) `ReconciledData.guess_supplier`; [__init__.py L77–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L77-L79) `get_gstin_name`; [__init__.py L272–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L272-L296) `get_party_for_gstin`

**Tests cited** `TestPurchaseReconciliationTool.test_supplier_name_of_unbooked_invoice_is_the_supplier_title`

---

<a id="i-gstr2-reco-161"></a>

### I-GSTR2-RECO-161 · Recover unknown supplier names

`report` · trigger `called-by:ReconciledData.process_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

For remaining Unknown rows with GSTIN, search all inward records for those registrations with populated supplier names, across companies. Group by registration and name and order by maximum bill date ascending. Retain the last name for each registration and replace Unknown only when one exists.

**Conditions**

- Only unresolved rows with registration trigger the query.

**Porting notes**

- No secondary order resolves equal latest dates.

**Evidence** [__init__.py L1273–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1273-L1281) `ReconciledData.process_data`; [__init__.py L1357–1370](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1357-L1370) `ReconciledData.get_inward_supply_names`

**Tests cited** `TestPurchaseReconciliationTool.test_supplier_name_of_unbooked_invoice_is_the_supplier_title`

---

<a id="i-gstr2-reco-162"></a>

### I-GSTR2-RECO-162 · Display one-sided records

`state` · trigger `called-by:ReconciledData.process_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

A missing purchase sets Only in 2A/2B. Otherwise a missing inward document sets Only in Books and displays Ignore for an Ignored book or No Action for any other status. A paired row retains its existing action and match at this stage.

**Conditions**

- The missing-purchase branch has precedence.

**Evidence** [__init__.py L1331–1338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1331-L1338) `ReconciledData.update_fields`; [__init__.py L56–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L56-L63) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_unmatched_isd_invoice_is_reported_as_missing_in_2b`, `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-163"></a>

### I-GSTR2-RECO-163 · Infer classification from a book

`defaulting` · trigger `called-by:ReconciledData.update_fields` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Map Registered Regular, UIN Holders, Tax Deductor, Tax Collector and Input Service Distributor to B2B, SEZ to IMPGSEZ and Overseas to IMPG. Change a B2B return to CDNR. For unresolved categories default Bill of Entry to IMPG and ISD Recipient Invoice to ISD. An Input Service Distributor ITC classification overrides every preceding choice with ISD. Other unresolved cases remain unset.

**Conditions**

- The return adjustment applies only to B2B.
- Type defaults require no existing classification.
- The ITC override has final precedence.

**Evidence** [__init__.py L1410–1434](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1410-L1434) `ReconciledData.guess_classification`

**Tests cited** `TestPurchaseReconciliationTool.test_unmatched_isd_invoice_is_reported_as_missing_in_2b`, `TestPurchaseReconciliationTool.test_legacy_isd_credit_booked_as_a_purchase_invoice_still_matches`, `TestPurchaseReconciliationTool.test_legacy_isd_credit_note_matches_the_return_invoice_only`

---

<a id="i-gstr2-reco-164"></a>

### I-GSTR2-RECO-164 · Calculate statement less books

`calculation` · trigger `called-by:ReconciledData.process_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

On each side add CGST, SGST, IGST, cess and non-ad-valorem cess, using zero for missing keys. Subtract the purchase from the inward amount separately for taxable value and total tax. Round each resulting difference to two places using system rounding. No conversion between currencies occurs.

**Formula**

Taxable difference = round(inward taxable minus book taxable, 2). Tax difference = round(inward tax sum minus book tax sum, 2).

**Evidence** [__init__.py L1372–1381](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1372-L1381) `ReconciledData.update_amount_difference`; [__init__.py L1504–1510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1504-L1510) `BaseUtil.get_total_tax`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`, `TestPurchaseReconciliationTool.test_cdnr_credit_note_is_signed_on_both_sides`, `TestPurchaseReconciliationTool.test_credit_note_nets_off_the_invoice_in_books`

---

<a id="i-gstr2-reco-165"></a>

### I-GSTR2-RECO-165 · Apply system rounding to differences and declarations

`calculation` · trigger `called-by:ReconciledData.update_amount_difference` · applies to Purchase Reconciliation Tool · India-specific · confidence high

At two places the default legacy method scales by ten squared and rounds the intermediate to eight decimals. Round the result to the nearest integer with exact halves going toward positive infinity and divide by the scale. A float conversion strips commas from strings and returns zero for null or ordinary conversion errors, rounding only when precision is supplied.

**Conditions**

- The legacy rule applies when selected or when the system provides no rounding method. Float conversion invokes rounding only with supplied precision.

**Settings**

- System Settings `rounding_method` selects legacy banker’s rounding by default, banker’s rounding or commercial rounding.

**Refused when**

- An unknown rounding method raises an invalid-method error even through float conversion.

**Formula**

At two decimal places, multiply by ten squared, round the scaled intermediate to eight places, round to an integer with upward ties and divide by ten squared.

**Evidence** [__init__.py L1372–1381](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1372-L1381) `ReconciledData.update_amount_difference`; [ims.py L207–208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L207-L208) `IMS.set_itc_reduction`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`

---

<a id="i-gstr2-reco-166"></a>

### I-GSTR2-RECO-166 · Honor alternate rounding methods

`calculation` · trigger `called-by:ReconciledData.update_amount_difference` · applies to Purchase Reconciliation Tool · India-specific · confidence high

For banker’s rounding scale the absolute value by ten to the precision, round to 12 places and return zero if zero. If epsilon is below 0.5 and the fractional part is strictly within epsilon of 0.5 choose the even neighbour, otherwise use nearest-even integer rounding, then restore scale and sign. Commercial rounding leaves zero alone and adds one signed unit of last place before rounding to precision. For finite inputs whose unit is at least a quarter rounding step it instead quantizes the exact floating value in decimal with half-up rounding.

**Conditions**

- Only the corresponding selected rounding method runs.

**Formula**

Banker’s epsilon = two raised to the base-two logarithm of the scaled intermediate minus 52.0 in the exponent. Commercial step = ten raised to negative precision.

**Evidence** [__init__.py L1372–1381](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1372-L1381) `ReconciledData.update_amount_difference`; [data.py L1250–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1250-L1255) `rounded`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

---

<a id="i-gstr2-reco-167"></a>

### I-GSTR2-RECO-167 · Label field discrepancies

`report` · trigger `called-by:ReconciledData.process_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Only Exact Match, Suggested Match, Mismatch and Manual Match receive labels. For exact or suggested rows prepend Rounding Difference if either absolute displayed difference strictly exceeds 0.01. Append each unequal field’s enumeration name in fiscal year, supplier GSTIN, recipient GSTIN, bill number, bill date, supply place, reverse charge, taxable value, CGST, SGST, IGST, cess and combined GST order, separated by commas and spaces. Compare raw values here without false-value normalization.

**Conditions**

- Only paired statuses qualify.
- The rounding label requires an exact or suggested status and a strict threshold breach.

**Evidence** [__init__.py L1383–1396](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1383-L1396) `ReconciledData.update_differences`; [__init__.py L1436–1441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1436-L1441) `ReconciledData.is_exact_or_suggested_match`; [__init__.py L1444–1448](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1444-L1448) `ReconciledData.is_mismatch_or_manual_match`; [__init__.py L1451–1452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1451-L1452) `ReconciledData.has_rounding_difference`; [__init__.py L34–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L34-L63) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-168"></a>

### I-GSTR2-RECO-168 · Bound available download periods

`calculation` · trigger `called-by:PurchaseReconciliationTool.get_import_history` · applies to Purchase Reconciliation Tool · India-specific · confidence high

No date range yields no periods. Limit the end to today for 2A. For 2B limit it to today shifted back one month from day 14 onward or two months earlier in the month. Return no periods when the first day of the starting month exceeds that end. Generate inclusive MMYYYY months, reversing only when requested, then apply filing preference.

**Conditions**

- The date range exists and its first month starts on or before the effective end.
- The generation cutoff applies only to 2B.
- Reverse the generated order only when requested.

**Formula**

Effective end = earlier of requested end and the return-specific availability date.

**Evidence** [__init__.py L1524–1544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1524-L1544) `BaseUtil.get_periods`; [__init__.py L1589–1591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1589-L1591) `BaseUtil._get_periods`; [__init__.py L1594–1597](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1594-L1597) `BaseUtil._reversed`; [__init__.py L1600–1608](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1600-L1608) `BaseUtil._getdate`; [__init__.py L1467–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1467-L1479) `get_periods_between_dates`

**Tests cited** `TestPurchaseReconciliationTool.test_import_history_lists_only_generated_2b_months`, `TestPurchaseReconciliationTool.test_missing_2b_alert_follows_custom_dates`

---

<a id="i-gstr2-reco-169"></a>

### I-GSTR2-RECO-169 · Restrict quarterly filing months

`report` · trigger `called-by:BaseUtil.get_periods` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Return all requested 2A periods unchanged. For other returns query GSTR3B logs for the GSTINs and periods and map each period to filing preference. If no logs exist preserve all periods. Otherwise use only mapped periods and retain a Quarterly month only if its integer month is divisible by three. Keep all other mapped preferences.

**Conditions**

- Only non-2A with at least one matching log is restricted.
- Quarterly requires a quarter end.

**Porting notes**

- Several GSTINs for the same period collapse to one preference and the database query has no ordering.

**Evidence** [__init__.py L1611–1643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1611-L1643) `BaseUtil.get_filtered_periods`; [gstr_utils.py L29–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L29-L35) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_import_history_lists_only_generated_2b_months`

---

<a id="i-gstr2-reco-170"></a>

### I-GSTR2-RECO-170 · Initialize reconciliation context

`defaulting` · trigger `called-by:PurchaseReconciliationTool.onload` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Construct the comparison service from company, registration, return choice, start date, end date and ignored toggle. On form load evaluate missing 2B documents for the stored dates, company and registration and expose the result as `has_missing_2b_documents`.

**Evidence** [purchase_reconciliation_tool.py L81–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L81-L83) `PurchaseReconciliationTool.__init__`; [purchase_reconciliation_tool.py L85–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L85-L94) `PurchaseReconciliationTool.get_reco_doc`; [purchase_reconciliation_tool.py L96–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L96-L102) `PurchaseReconciliationTool.onload`

**Tests cited** `TestPurchaseReconciliationTool.test_missing_2b_alert_follows_custom_dates`

---

<a id="i-gstr2-reco-171"></a>

### I-GSTR2-RECO-171 · Run purchase reconciliation

`automation` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.reconcile_and_generate_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require write permission and skip execution during install or migration. Otherwise process original and amendment pairs in B2B, CDNR, ISD, IMPG, IMPGSEZ and ECOM order. The import classes have no separate amendment class. Rebuild the comparison service from the latest filters after matching and return its rows.

**Conditions**

- Tool write permission is required and neither install nor migration may be active.

**Refused when**

- Without write access generation is denied.

**Evidence** [purchase_reconciliation_tool.py L104–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L104-L115) `PurchaseReconciliationTool.reconcile_and_generate_data`; [purchase_reconciliation_tool.py L117–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L117-L120) `PurchaseReconciliationTool.reconcile`; [__init__.py L1500–1525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1500-L1525) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`, `TestPurchaseReconciliationTool.test_auto_reconcile_matches_without_storing_the_company`

---

<a id="i-gstr2-reco-172"></a>

### I-GSTR2-RECO-172 · Probe an attached return

`report` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.get_return_period_from_file` · applies to Purchase Reconciliation Tool · India-specific · confidence high

With no path return nothing. Convert the requested return type, then read JSON. For GSTR2a reject sales-shaped data by returning no month, otherwise use `fp`. For GSTR2b use `rtnprd` under `data`. Catch read and extraction exceptions and return nothing. This probe has no explicit tool permission check.

**Conditions**

- A path must exist.
- Only the two inward types have extraction logic.

**Edge cases**

- Enumeration conversion precedes the exception handler.

**Evidence** [purchase_reconciliation_tool.py L257–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L257-L275) `PurchaseReconciliationTool.get_return_period_from_file`; [gstr_utils.py L29–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L29-L35) `<module>`; [__init__.py L956–957](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L956-L957) `get_json_from_file`

**Tests cited** `TestPurchaseReconciliationTool.test_upload_is_saved_under_the_gstin_and_month_in_the_file`

---

<a id="i-gstr2-reco-173"></a>

### I-GSTR2-RECO-173 · Import the month and registration in the file

`validation` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.upload_gstr` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require tool write permission. Compare the requested month to the probed one before rereading the file. Obtain the GSTIN from top-level data for 2A or the nested data block for 2B, validate that registration against the selection and company, and dispatch the complete JSON to the corresponding saver using the file GSTIN.

**Conditions**

- The probed month matches, the user has write access and the registration passes validation.

**Steps**

1. Check the supplied month against the file.
2. Read and authorize its recipient.
3. Dispatch by return type.

**Refused when**

- Missing tool write access blocks upload.
- An unequal or unreadable month is refused with the selected period and a request to attach again.

**Evidence** [purchase_reconciliation_tool.py L122–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L122-L144) `PurchaseReconciliationTool.upload_gstr`

**Tests cited** `TestPurchaseReconciliationTool.test_upload_is_saved_under_the_gstin_and_month_in_the_file`, `TestGstinPermission.test_2b_upload_checks_the_gstin_in_the_file`

---

<a id="i-gstr2-reco-174"></a>

### I-GSTR2-RECO-174 · Validate the file registration

`validation` · trigger `called-by:PurchaseReconciliationTool.upload_gstr` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require a file GSTIN. A populated selection must be All or that exact GSTIN. Require membership in the company’s distinct linked registrations excluding distributor addresses and excluding a distributor default, then validate company access for the actual GSTIN. All does not waive membership or permission.

**Conditions**

- The actual GSTIN must exist, agree with any specific selection and belong to the non-ISD company list.

**Refused when**

- Missing GSTIN prompts checking the file.
- Conflicting selection reports both registrations and asks for the file registration or All.
- An outside or excluded registration is refused with the company and GSTIN.
- Company permission failure blocks registration lookup or access.

**Evidence** [purchase_reconciliation_tool.py L146–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L146-L170) `PurchaseReconciliationTool.validate_gstin_in_file`; [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `get_gstin_list`

**Tests cited** `TestPurchaseReconciliationTool.test_upload_is_saved_under_the_gstin_and_month_in_the_file`, `TestGstinPermission.test_2b_upload_checks_the_gstin_in_the_file`

---

<a id="i-gstr2-reco-175"></a>

### I-GSTR2-RECO-175 · Queue a manual statement download

`automation` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.download_gstr` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require registration access and tool write permission, with OTP handling. Use one job key per GSTIN and return type, independent of dates. Report an existing job instead of starting another. Validate the token before enqueuing a deduplicated long job with dates, type, optional explicit period and force flag defaulting false. Set timeout to 1800 seconds and run immediately under the test flag.

**Conditions**

- Access, an available job key and valid authentication are required.

**Refused when**

- Missing access denies download.
- A duplicate job gives an in-progress notice identifying registration and return type.

**Evidence** [purchase_reconciliation_tool.py L172–208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L172-L208) `PurchaseReconciliationTool.download_gstr`

---

<a id="i-gstr2-reco-176"></a>

### I-GSTR2-RECO-176 · Present import history by month

`report` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.get_import_history` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require registration access and tool write permission and return nothing without a return type. Expand All to company GSTINs and ask for available periods in reverse order per registration. Index logs by month and registration, adding absent registrations to a pending set per month. Only for one registration collect the existing log timestamp in day-month-year and hours, minutes and seconds. Preserve map order as pairs and substitute no-pending or no-history text for empty results, using download wording by default and upload wording otherwise.

**Conditions**

- A return type is present.
- Timestamp history requires a single registration.
- Only missing logs enter pending sets.
- The user must have both registration access and write permission for the tool.

**Refused when**

- Access failure blocks history.

**Edge cases**

- Multiple category logs at one key collapse to the last row encountered.

**Evidence** [purchase_reconciliation_tool.py L210–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L210-L255) `PurchaseReconciliationTool.get_import_history`; [purchase_reconciliation_tool.py L249–250](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L249-L250) `PurchaseReconciliationTool.get_import_history.get_map`

**Tests cited** `TestPurchaseReconciliationTool.test_import_history_lists_only_generated_2b_months`

---

<a id="i-gstr2-reco-177"></a>

### I-GSTR2-RECO-177 · Resolve named periods

`report` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.get_date_range` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Return nothing for a blank period or Custom. Lowercase other labels and first use the framework timespan including full current or previous calendar month or quarter. For fiscal years use the supplied company or user default and the year containing today or today minus one year. For current fiscal year through last month, end on the preceding month’s last day unless the fiscal start exceeds today shifted back one month, then use the start itself. For current quarter through last month take the later of quarter start and previous month end. Unresolved labels yield no dates.

**Conditions**

- Custom has no automatic range.
- Fiscal calculations run only after the framework lookup misses.

**Evidence** [purchase_reconciliation_tool.py L277–285](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L277-L285) `PurchaseReconciliationTool.get_date_range`; [__init__.py L1119–1157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1119-L1157) `get_timespan_date_range`; [data.py L910–964](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L910-L964) `get_timespan_date_range`; [purchase_reconciliation_tool.json L39–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.json#L39-L45) `<module>`

---

<a id="i-gstr2-reco-178"></a>

### I-GSTR2-RECO-178 · Preview book and portal details

`report` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.get_invoice_details` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require tool write permission and compare the supplied book and inward names using names-only retrieval. Return one processed pair with the underlying documents retained and an empty object for each missing side.

**Conditions**

- The user can write the tool.

**Refused when**

- Without write access the preview is denied.

**Evidence** [purchase_reconciliation_tool.py L287–291](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L287-L291) `PurchaseReconciliationTool.get_invoice_details`; [__init__.py L1070–1090](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1070-L1090) `ReconciledData.get_manually_matched_data`

**Tests cited** `TestPurchaseReconciliationTool.test_get_invoice_details_with_none_inward_supply_name`, `TestPurchaseReconciliationTool.test_get_invoice_details_with_none_purchase_name`

---

<a id="i-gstr2-reco-179"></a>

### I-GSTR2-RECO-179 · Manually link purchases

`state` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.link_documents` · applies to Purchase Reconciliation Tool · India-specific · confidence high

With tool write access submit purchase name, inward name and target type for shared linking. Refresh comparisons for both returned name collections. The wrapper delegates incomplete selections without adding a refusal.

**Conditions**

- The caller can write the tool.

**Refused when**

- Without write access linking is denied.

**Evidence** [purchase_reconciliation_tool.py L293–304](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L293-L304) `PurchaseReconciliationTool.link_documents`

**Tests cited** `TestPurchaseReconciliationTool.test_link_documents_with_none_inward_supply_name`, `TestPurchaseReconciliationTool.test_link_documents_with_none_purchase_invoice_name`, `TestPurchaseReconciliationTool.test_link_documents_with_none_link_doctype`, `TestPurchaseReconciliationTool.test_linking_a_2b_invoice_replaces_the_match_missing_from_2b`, `TestPurchaseReconciliationTool.test_isd_invoice_manual_link_and_unlink`

---

<a id="i-gstr2-reco-180"></a>

### I-GSTR2-RECO-180 · Manually unlink purchases

`state` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.unlink_documents` · applies to Purchase Reconciliation Tool · India-specific · confidence high

With tool write permission submit the selected rows for unlinking. Default the exclusion from future matching to false and return the comparison query for the two sets of affected names.

**Conditions**

- The caller can write the tool.

**Refused when**

- Without write access unlinking is denied.

**Evidence** [purchase_reconciliation_tool.py L306–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L306-L312) `PurchaseReconciliationTool.unlink_documents`

**Tests cited** `TestPurchaseReconciliationTool.test_unlink_documents_skips_rows_with_nothing_to_unlink`, `TestPurchaseReconciliationTool.test_isd_invoice_manual_link_and_unlink`

---

<a id="i-gstr2-reco-181"></a>

### I-GSTR2-RECO-181 · Copy portal fields to books

`state` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.copy_details` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Check tool write permission and run the shared copy procedure with the selected rows, fields and tool type as audit source. Return no data if nothing passed, otherwise fetch comparisons using both returned name lists.

**Conditions**

- The user can write the tool and only a nonempty result triggers a reload.

**Refused when**

- Without write permission copying is denied.

**Evidence** [purchase_reconciliation_tool.py L314–325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L314-L325) `PurchaseReconciliationTool.copy_details`

**Tests cited** `TestPurchaseReconciliationTool.test_copy_details_for_purchase_invoice`, `TestPurchaseReconciliationTool.test_copy_details_for_a_single_field`, `TestPurchaseReconciliationTool.test_copy_details_for_bill_of_entry`, `TestPurchaseReconciliationTool.test_copy_details_bulk`, `TestPurchaseReconciliationTool.test_copy_details_uses_the_stored_link_doctype`, `TestPurchaseReconciliationTool.test_copy_details_permission_checks`

---

<a id="i-gstr2-reco-182"></a>

### I-GSTR2-RECO-182 · Filter action targets

`validation` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.apply_action` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require tool write access and parse the submitted rows. Treat a row as linked only when both names exist. Skip Ignore on linked rows and skip any action containing Accept on unlinked rows. Other decisions pass this filter, with no explicit allow-list check.

**Conditions**

- Both names are required for acceptance and at least one must be absent for Ignore.

**Refused when**

- Without write access the decision is denied.

**Evidence** [purchase_reconciliation_tool.py L327–350](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L327-L350) `PurchaseReconciliationTool.apply_action`

---

<a id="i-gstr2-reco-183"></a>

### I-GSTR2-RECO-183 · Write reconciliation decisions

`state` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.apply_action` · applies to Purchase Reconciliation Tool · India-specific · confidence high

For surviving rows, store the requested action on populated inward names. Group purchases by Purchase Invoice, Bill of Entry and ISD Recipient Invoice. Set their reconciliation status to Reconciled for Accept, Unreconciled for Pending and Ignored for Ignore, skipping empty groups. Unrecognized decisions map to a null status and unrecognized book types add no book update.

**Conditions**

- Only admitted rows participate.
- Each nonempty group is updated separately.

**Edge cases**

- The book grouping depends on supplied type and does not independently require a populated book name.

**Evidence** [purchase_reconciliation_tool.py L349–367](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L349-L367) `PurchaseReconciliationTool.apply_action`; [purchase_reconciliation_tool.py L73–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L73-L77) `<module>`; [purchase_reconciliation_tool.py L331–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L331-L337) `PurchaseReconciliationTool.apply_action`; [purchase_reconciliation_utils.py L310–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L310-L314) `set_reconciliation_status`; [purchase_reconciliation_tool.py L339–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L339-L348) `PurchaseReconciliationTool.apply_action`

---

<a id="i-gstr2-reco-184"></a>

### I-GSTR2-RECO-184 · Resolve candidate search dates

`report` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.get_link_options` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require tool write access. Fill missing lower and upper dates independently from the unmatched purchase start and form end. Dispatch Purchase Invoice, GST Inward Supply, Bill of Entry or ISD Recipient Invoice to its own lookup. Return the effective filters with formatted options, empty for unsupported types.

**Conditions**

- Only missing bounds receive defaults.

**Refused when**

- Missing tool write permission denies candidate search.

**Evidence** [purchase_reconciliation_tool.py L369–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L369-L394) `PurchaseReconciliationTool.get_link_options`

---

<a id="i-gstr2-reco-185"></a>

### I-GSTR2-RECO-185 · Find book candidates

`report` · trigger `called-by:PurchaseReconciliationTool.get_link_options` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Filter the corresponding base query by posting range. Purchase Invoice also matches supplier GSTIN by substring and includes GST category and return indicator. ISD Recipient Invoice uses a substring of party GSTIN with null treated as blank. Bill of Entry applies no supplier substring. Unless `show_matched` is set, omit names with inward links of the corresponding type regardless of the links’ dates. Format the surviving options.

**Conditions**

- The posting date is in range and any applicable supplier filter passes.
- Only the matched toggle removes link exclusion.

**Refused when**

- Tool write access is required before searching for targets.

**Evidence** [purchase_reconciliation_tool.py L396–407](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L396-L407) `PurchaseReconciliationTool.get_purchase_invoice_options`; [purchase_reconciliation_tool.py L434–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L434-L443) `PurchaseReconciliationTool.get_bill_of_entry_options`; [purchase_reconciliation_tool.py L445–456](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L445-L456) `PurchaseReconciliationTool.get_isd_recipient_invoice_options`; [__init__.py L766–771](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L766-L771) `BaseReconciliation.query_purchase_invoice`; [__init__.py L791–796](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L791-L796) `BaseReconciliation.query_bill_of_entry`; [__init__.py L816–821](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L816-L821) `BaseReconciliation.query_isd_invoice`; [purchase_reconciliation_tool.py L369–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L369-L394) `PurchaseReconciliationTool.get_link_options`

---

<a id="i-gstr2-reco-186"></a>

### I-GSTR2-RECO-186 · Find inward candidates

`report` · trigger `called-by:PurchaseReconciliationTool.get_link_options` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Use the base inward query with a supplier GSTIN substring treating null as blank, and bill date within the search range. In GSTR 2B mode additionally require a statement month in the form date range. Exclude IMPG and IMPGSEZ for Purchase Invoice, permit only those for Bill of Entry and only ISD or ISDA for distributor invoices. Unless matched results are requested, require an empty or null link name.

**Conditions**

- Classification restrictions depend on selected book type.
- Only statement-only mode filters the statement period.
- A populated link requires showing matched rows.

**Evidence** [purchase_reconciliation_tool.py L409–432](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L409-L432) `PurchaseReconciliationTool.get_inward_supply_options`; [__init__.py L70–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L70-L72) `<module>`; [__init__.py L737–742](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L737-L742) `BaseReconciliation.query_inward_supply`

---

<a id="i-gstr2-reco-187"></a>

### I-GSTR2-RECO-187 · Execute a download job

`integration` · trigger `called-by:PurchaseReconciliationTool.download_gstr` · applies to Purchase Reconciliation Tool · India-specific · confidence high

A supplied period becomes the entire list, bypassing date and history selection. Otherwise derive available periods and filter them using the force choice. Stop on an empty list. Check filing freshness for the chronologically latest period before dispatching the list to the 2A or 2B downloader. Catch downloader exceptions, log the failure and publish its explanation in red to the session user without rethrowing here.

**Conditions**

- Only a nonempty list proceeds.
- Only the actual download dispatch is inside the exception handler.

**Steps**

1. Resolve the months.
2. Refresh filing information if necessary.
3. Download and report any failure.

**Refused when**

- A downloader exception interrupts the job’s return processing and displays its error text.

**Porting notes**

- There is no explicit rollback in this catch.

**Evidence** [purchase_reconciliation_tool.py L459–497](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L459-L497) `download_gstr`

**Tests cited** `TestPurchaseReconciliationTool.test_auto_download_downloads_2a_again_until_3b_is_filed`

---

<a id="i-gstr2-reco-188"></a>

### I-GSTR2-RECO-188 · Refresh stale filing status

`automation` · trigger `called-by:download_gstr` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require a GSTIN and period, resolve the company and compare the latest local filing to the preceding month. Skip refresh if already at least that recent or live lookup is unavailable. Otherwise refresh for the preceding month’s fiscal year, logging exceptions without stopping download. Before April use previous full year and last two digits of current year, otherwise current year and the numeric last two digits plus one, separated by a hyphen.

**Conditions**

- Both inputs exist, latest filing is absent or older and live lookup is permitted.

**Settings**

- GST Settings `sandbox_mode` prevents the enabled API lookup.

**Evidence** [purchase_reconciliation_tool.py L500–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L500-L525) `_check_gstr3b_status`; [gstin_info.py L507–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L507-L513) `get_fy`; [setup_wizard.py L123–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L123-L124) `can_fetch_gstin_info`

---

<a id="i-gstr2-reco-189"></a>

### I-GSTR2-RECO-189 · Suppress unnecessary repeat requests

`report` · trigger `called-by:download_gstr` · applies to Purchase Reconciliation Tool · India-specific · confidence high

For 2B remove periods having any history row marked `dont_redownload` first, even for a forced range. If downloading all return the remaining list. Otherwise exclude any period present in import history, preserving input order.

**Conditions**

- Protected months are filtered for 2B only.
- Normal history exclusion applies only when `download_all` is false.

**Edge cases**

- A category log can suppress a whole period.

**Evidence** [purchase_reconciliation_tool.py L528–538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L528-L538) `get_periods_to_download`; [purchase_reconciliation_tool.py L541–548](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L541-L548) `filter_redownload_periods`

**Tests cited** `TestPurchaseReconciliationTool.test_auto_download_downloads_2a_again_until_3b_is_filed`

---

<a id="i-gstr2-reco-190"></a>

### I-GSTR2-RECO-190 · Read import log entries

`report` · trigger `called-by:PurchaseReconciliationTool.get_import_history` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Wrap a single registration string in a list. Select GSTR Import Log rows by included GSTIN, exact return enum value and included periods. Allow a field selection or single-column extraction, defaulting to return period, classification, no-data flag, last update time, request ID and registration.

**Conditions**

- All three query predicates must pass.
- The default projection requires neither fields nor a requested single column.

**Evidence** [purchase_reconciliation_tool.py L551–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L551-L581) `get_import_history`

**Tests cited** `TestPurchaseReconciliationTool.test_import_history_lists_only_generated_2b_months`

---

<a id="i-gstr2-reco-191"></a>

### I-GSTR2-RECO-191 · Resolve a date range with a completeness flag

`report` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.get_date_range_and_check_missing_documents` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Check registration access and tool read permission. Custom uses the two explicit dates. Other periods use the lower-case timespan and company. Return nothing if either endpoint is missing, otherwise return both dates and the result of the 2B completeness check.

**Conditions**

- Both endpoints must be truthy after resolution.

**Refused when**

- Missing registration or tool read access blocks the check.

**Evidence** [purchase_reconciliation_tool.py L584–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L584-L609) `get_date_range_and_check_missing_documents`

**Tests cited** `TestPurchaseReconciliationTool.test_missing_2b_alert_follows_custom_dates`

---

<a id="i-gstr2-reco-192"></a>

### I-GSTR2-RECO-192 · Detect missing 2B documents

`validation` · trigger `called-by:get_date_range_and_check_missing_documents` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Expand All to company registrations or use the single selected GSTIN. For each, obtain applicable periods in reverse order and skip an empty list. Return true on absent history or any missing, no-data or request-pending month. Return false if all applicable months for every registration pass, including when none apply.

**Conditions**

- At least one applicable period with absent, empty or pending history is required for a warning.

**Edge cases**

- History is collapsed by period and registration before evaluation.

**Evidence** [purchase_reconciliation_tool.py L612–632](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L612-L632) `has_missing_2b_documents`

**Tests cited** `TestPurchaseReconciliationTool.test_missing_2b_alert_follows_custom_dates`

---

<a id="i-gstr2-reco-193"></a>

### I-GSTR2-RECO-193 · Generate a supplier email attachment

`integration` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.generate_excel_attachment` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require tool email permission and generate a supplier-specific workbook in email mode. Save its bytes as a nonprivate File attached to the tool singleton, using the generated XLSX name, supplied folder or Home and supplied file URL or empty text. Bypass file permissions and return a list containing the saved file.

**Conditions**

- Tool email permission is required.

**Refused when**

- Without email access attachment creation is denied.

**Porting notes**

- This endpoint creates a file and does not itself send a message.

**Evidence** [purchase_reconciliation_tool.py L635–661](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L635-L661) `generate_excel_attachment`

---

<a id="i-gstr2-reco-194"></a>

### I-GSTR2-RECO-194 · Download the purchase workbook

`report` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.download_excel_report` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require tool export permission. Build and export the supplied document and report selection, using the general workbook unless the caller requests supplier-specific output.

**Conditions**

- The caller has export rights.

**Refused when**

- Missing export permission denies workbook download.

**Evidence** [purchase_reconciliation_tool.py L664–671](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L664-L671) `download_excel_report`

---

<a id="i-gstr2-reco-195"></a>

### I-GSTR2-RECO-195 · Schedule the daily download worker

`automation` · trigger `scheduler:daily 02:00` · applies to Purchase Reconciliation Tool · India-specific · confidence high

At two in the morning daily enqueue the automatic download worker on the long queue. Use `auto_download_gstr` as a fixed deduplication key and a timeout of 1800 seconds. The worker initializes the automatic reconciliation service and invokes its download routine.

**Conditions**

- The cron entry fires daily and duplicate jobs are suppressed.

**Evidence** [purchase_reconciliation_tool.py L791–800](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L791-L800) `auto_download_gstr`; [purchase_reconciliation_tool.py L803–804](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L803-L804) `download_gst_returns`; [hooks.py L504–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L505) `<module>`; [hooks.py L513–515](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L513-L515) `<module>`

---

<a id="i-gstr2-reco-196"></a>

### I-GSTR2-RECO-196 · Choose automatic company and date scope

`calculation` · trigger `called-by:download_gst_returns` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Read cached GST Settings and today. Start on the first day of the current month shifted back by the integer value of the configured month count less one. Use distinct companies with at least one Returns service credential, without checking session expiry in this step.

**Conditions**

- Only Returns credentials contribute company names.

**Settings**

- GST Settings `inward_supply_period` defaults to two months including this month. The `credentials` table supplies companies.

**Formula**

Start month = current month minus integer conversion of (`inward_supply_period` minus one).

**Evidence** [purchase_reconciliation_tool.py L684–692](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L684-L692) `AutoReconcile.__init__`; [purchase_reconciliation_tool.py L769–776](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L769-L776) `AutoReconcile.get_reconciliation_company_list`; [gst_settings.json L475–482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L475-L482) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_auto_reconcile_matches_without_storing_the_company`, `TestPurchaseReconciliationTool.test_auto_download_downloads_2a_again_until_3b_is_filed`

---

<a id="i-gstr2-reco-197"></a>

### I-GSTR2-RECO-197 · Gate automatic work by day

`validation` · trigger `called-by:download_gst_returns` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require enabled API access with a configured secret, sandbox off, automatic reconciliation enabled and the flag named by appending today’s lower-case weekday to `reconcile_on_`. Otherwise skip automatic work. Enabling automatic reconciliation also sets login retention in the dependent-settings update.

**Conditions**

- Every API, environment, feature and weekday condition passes.

**Settings**

- GST Settings `enable_api` requires `api_secret` or site `ic_api_secret`. GST Settings `sandbox_mode` disables automatic work.
- GST Settings `enable_auto_reconciliation` defaults off and turns on `keep_gst_login_till_api_access_ends`. Only `reconcile_on_tuesday` and `reconcile_on_friday` default on among the seven weekday switches.

**Evidence** [purchase_reconciliation_tool.py L778–788](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L778-L788) `AutoReconcile.is_reconciliation_enabled`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `is_api_enabled`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `can_enable_api`; [gst_settings.json L449–531](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L449-L531) `<module>`; [gst_settings.py L133–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L133-L139) `GSTSettings.update_dependant_fields`; [gst_settings.py L52–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L53) `GSTSettings.validate`

---

<a id="i-gstr2-reco-198"></a>

### I-GSTR2-RECO-198 · Choose live registrations

`automation` · trigger `called-by:AutoReconcile.download_gst_returns` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Inspect every credential and collect unique GSTINs whose company belongs to the Returns company set and whose populated session expiry is at least the current date and time. Skip expired and missing sessions. The individual credential need not itself be a Returns credential.

**Conditions**

- The company qualifies and expiry is populated and has not passed.

**Settings**

- GST Settings `credentials` controls registration eligibility.

**Evidence** [purchase_reconciliation_tool.py L729–738](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L729-L738) `AutoReconcile.get_gstins_with_valid_credentials`; [purchase_reconciliation_tool.py L740–746](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L740-L746) `AutoReconcile.is_authenticated_credential`; [purchase_reconciliation_tool.py L769–776](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L769-L776) `AutoReconcile.get_reconciliation_company_list`

---

<a id="i-gstr2-reco-199"></a>

### I-GSTR2-RECO-199 · Repeat open 2A months then fill gaps

`automation` · trigger `called-by:AutoReconcile.download_gst_returns` · applies to Purchase Reconciliation Tool · India-specific · confidence high

When automatic work is enabled, for each qualifying GSTIN force 2A from the later of the configured start and the first day after the latest filed month through today. With no filing start at the configured boundary. Then request normal 2A followed by 2B for the whole configured window through today, filling gaps including previously undownloaded filed months.

**Conditions**

- The daily gate is open and the registration has a valid session.
- The later boundary applies only with a local filing.

**Steps**

1. Force open supplier months.
2. Fill 2A gaps.
3. Fill 2B gaps.

**Refused when**

- A missing or incorrectly sized period passed for date conversion is refused as invalid MMYYYY.

**Evidence** [purchase_reconciliation_tool.py L694–717](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L694-L717) `AutoReconcile.download_gst_returns`; [purchase_reconciliation_tool.py L719–727](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L719-L727) `AutoReconcile.get_first_day_without_3b_filed`; [__init__.py L1482–1488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1482-L1488) `period_to_date`

**Tests cited** `TestPurchaseReconciliationTool.test_auto_download_downloads_2a_again_until_3b_is_filed`

---

<a id="i-gstr2-reco-200"></a>

### I-GSTR2-RECO-200 · Schedule company reconciliation

`automation` · trigger `scheduler:daily 04:00` · applies to Purchase Reconciliation Tool · India-specific · confidence high

At four in the morning daily invoke automatic purchase reconciliation. If the daily gate passes, build a transient Purchase Reconciliation Tool for each selected company, with All registrations, both statements, configured start through today and ignored rows excluded. Call reconciliation without persisting the tool. This loop has no separate live-session check.

**Conditions**

- The automatic gate passes and at least one company qualifies.

**Evidence** [purchase_reconciliation_tool.py L807–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L807-L809) `auto_reconcile`; [purchase_reconciliation_tool.py L748–754](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L748-L754) `AutoReconcile.reconcile_purchases`; [purchase_reconciliation_tool.py L756–767](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L756-L767) `AutoReconcile.reconcile_purchases_for_company`; [hooks.py L504–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L505) `<module>`; [hooks.py L516–518](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L516-L518) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_auto_reconcile_matches_without_storing_the_company`

---

<a id="i-gstr2-reco-201"></a>

### I-GSTR2-RECO-201 · Construct purchase workbook sheets

`report` · trigger `called-by:download_excel_report` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Initialize the workbook from the supplied document and data, defaulting supplier-specific and email modes off. Prepare headers and filters for company, GSTIN and the start-to-end range labelled for 2B or combined statements. Write match summary, then supplier data unless supplier-specific, then invoice details, removing the default sheet. Email mode returns saved workbook data and name while ordinary mode exports directly.

**Conditions**

- The supplier sheet is included only for general workbooks.
- Email mode returns the workbook and generated name without a direct download.

**Evidence** [purchase_reconciliation_tool.py L815–828](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L815-L828) `BuildExcel.__init__`; [purchase_reconciliation_tool.py L830–869](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L830-L869) `BuildExcel.export_data`; [purchase_reconciliation_tool.py L871–876](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L871-L876) `BuildExcel.set_headers`; [purchase_reconciliation_tool.py L878–890](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L878-L890) `BuildExcel.set_filters`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-202"></a>

### I-GSTR2-RECO-202 · Use supplied workbook summaries

`report` · trigger `called-by:BuildExcel.export_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Take status rows from `match_summary` and supplier rows from `supplier_summary`. Key the first sheet by match status and the second by supplier name and GSTIN. Both show inward and purchase counts as integers, taxable and tax differences to two places and action share as a two-place percentage. The server projects values supplied by the caller.

**Evidence** [purchase_reconciliation_tool.py L901–905](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L901-L905) `BuildExcel.get_match_summary_data`; [purchase_reconciliation_tool.py L907–908](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L907-L908) `BuildExcel.get_supplier_data`; [purchase_reconciliation_tool.py L968–1027](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L968-L1027) `BuildExcel.get_match_summary_columns`; [purchase_reconciliation_tool.py L1029–1087](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L1029-L1087) `BuildExcel.get_supplier_columns`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-203"></a>

### I-GSTR2-RECO-203 · Prepare invoice sheet values

`report` · trigger `called-by:BuildExcel.export_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Requery consolidated rows for requested purchases and inward names with the inward supply prefix. For each populated dataset project only header fields, assigning null to absent or null values. Translate nonnull reverse-charge fields and the two supplier filing flags to Yes or No by truth value. Preserve other values and return nothing for empty input to the projection.

**Conditions**

- The formatter converts only nonnull switch fields.
- The row loop requires data.

**Evidence** [purchase_reconciliation_tool.py L910–924](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L910-L924) `BuildExcel.get_invoice_data`; [purchase_reconciliation_tool.py L926–943](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L926-L943) `BuildExcel.process_data`; [purchase_reconciliation_tool.py L945–958](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L945-L958) `BuildExcel.assign_value`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-204"></a>

### I-GSTR2-RECO-204 · Name purchase workbook downloads

`naming` · trigger `called-by:BuildExcel.export_data` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Choose the first supplied supplier summary row or fall back to the first consolidated invoice. Remove angle and square brackets, question marks, colons, vertical bars and asterisks from the supplier name. For supplier files join that name and supplier GSTIN with an underscore and replace spaces with underscores. Otherwise join company GSTIN, period range and report with underscores.

**Conditions**

- A supplier-specific request selects the supplier naming branch.

**Edge cases**

- The first row is accessed even before general file naming, so two empty inputs have no fallback.

**Evidence** [purchase_reconciliation_tool.py L917–924](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L917-L924) `BuildExcel.get_invoice_data`; [purchase_reconciliation_tool.py L960–966](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L960-L966) `BuildExcel.get_file_name`; [purchase_reconciliation_tool.py L881–889](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L881-L889) `BuildExcel.set_filters`

**Tests cited** `TestPurchaseReconciliationTool.test_supplier_file_is_named_as_in_the_supplier_tab`

---

<a id="i-gstr2-reco-205"></a>

### I-GSTR2-RECO-205 · Lay out the paired invoice export

`report` · trigger `called-by:BuildExcel.set_headers` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Show action, match, supplier name, PAN, classification, project, cost center and accounting dimensions, both record names, taxable and tax differences, field discrepancies, statement and claim periods, ITC availability and reason, filing flags and IRN source, number and generation date. Follow with grouped inward then purchase columns for bill number, date, supplier GSTIN, supply place, reverse charge, taxable amount, central, state and integrated GST and cess. Only for All insert company GSTIN after each supplier GSTIN. Pair corresponding columns for comparison and present amounts to two decimals.

**Conditions**

- Both recipient columns are added only for All.

**Evidence** [purchase_reconciliation_tool.py L1089–1238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L1089-L1238) `BuildExcel.get_invoice_columns`; [purchase_reconciliation_tool.py L1240–1376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L1240-L1376) `BuildExcel.get_invoice_columns`; [purchase_reconciliation_tool.py L1378–1517](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L1378-L1517) `BuildExcel.get_invoice_columns`; [purchase_reconciliation_tool.py L1519–1556](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L1519-L1556) `BuildExcel.get_invoice_columns`; [purchase_reconciliation_tool.py L892–899](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L892-L899) `BuildExcel.get_merge_headers`

**Tests cited** `TestPurchaseReconciliationTool.test_purchase_reconciliation_tool`

---

<a id="i-gstr2-reco-206"></a>

### I-GSTR2-RECO-206 · Apply shared grid filters

`report` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Default the filter field to supplier name and derive distinct truthy autocomplete values from the full dataset. Include cost center and project. Without filters show all rows. Otherwise require every condition including an optional supplier filter, treating false inputs on either side as empty text. Use browser equality, inequality, relational, membership and set tests, with case-insensitive pattern matching that uses suffix for leading percent only, prefix for trailing percent only and containment for both or neither.

**Conditions**

- All filters must pass.
- The set test uses truthiness and its inverse for unset.

**Porting notes**

- Additional dimensions are requested asynchronously by field name but the callback appends a different property after returning the options.

**Evidence** [gst_invoice_management_system.js L136–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L136-L150) `<module>`; [purchase_reconciliation_tool.js L253–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L253-L267) `<module>`; [tabs.js L100–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L100-L161) `<module>`; [tabs.js L272–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L272-L280) `<module>`; [filter_group.js L3–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/filter_group.js#L3-L21) `<module>`; [filter_group.js L129–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/filter_group.js#L129-L142) `<module>`

---

<a id="i-gstr2-reco-207"></a>

### I-GSTR2-RECO-207 · Sort summaries and documents

`report` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Order match groups as Exact Match, Suggested Match, Mismatch, Manual Match, Matched but Not in 2B, Only in 2A/2B, Only in Books and Suggested Mark as Pending. Unlisted labels follow. Sort supplier and invoice lists ascending by locale string comparison of supplier GSTIN, then bill date, then bill number, substituting blank for false values.

**Evidence** [gst_invoice_management_system.js L316–316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L316-L316) `<module>`; [gst_invoice_management_system.js L406–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L406-L406) `<module>`; [purchase_reconciliation_tool.js L408–408](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L408-L408) `<module>`; [tabs.js L4–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L4-L17) `<module>`; [tabs.js L206–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L206-L231) `<module>`

---

<a id="i-gstr2-reco-208"></a>

### I-GSTR2-RECO-208 · Show registration status at bill date

`report` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Display a Cancelled registration as Active only if both dates exist and the bill strictly predates cancellation. Retain the current cancellation date note in details and suppress a missing registration or one equal to the name there. Show supplier filing status only on populated inward links. An Unknown supplier with a registration can expose a refresh button. A successful forced lookup updates status and cancellation date for all rows of that registration and fills Unknown names with legal then trade name.

**Conditions**

- Both dates and strict chronological precedence are needed to override cancellation.
- Refresh requires returned data and a matching GSTIN.

**Evidence** [gst_invoice_management_system.js L410–424](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L410-L424) `<module>`; [purchase_reconciliation_tool.js L564–571](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L564-L571) `<module>`; [tabs.js L19–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L19-L36) `<module>`; [tabs.js L182–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L182-L204) `<module>`; [tabs.js L240–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L240-L270) `<module>`; [tabs.js L361–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L361-L386) `<module>`

---

<a id="i-gstr2-reco-209"></a>

### I-GSTR2-RECO-209 · Expand selections on the open tab

`report` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Use checked invoice rows directly. On summary tabs select only filtered rows matching a checked group, by status in both tools, by registration for purchase suppliers or by mapped document type for IMS categories. Return no rows without a summary matcher.

**Conditions**

- The active tab determines how checked entries expand.

**Evidence** [gst_invoice_management_system.js L81–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L81-L85) `<module>`; [purchase_reconciliation_tool.js L210–214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L210-L214) `<module>`; [actions.js L7–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L7-L18) `<module>`

---

<a id="i-gstr2-reco-210"></a>

### I-GSTR2-RECO-210 · Preview missing link choices

`report` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Load the selected names and translate defined reverse-charge flags to Yes or No. For a missing side default its type and supplier registration, lock a single type choice and reload options on type, dates, supplier or matched-toggle changes. Send blank bounds when unset and include the current purchase type. Enable linking only with a chosen name, substitute it on the missing side and refresh the comparison. Show difference cards only for complete pairs using system currency and zero as the success criterion.

**Conditions**

- Missing-side controls require an inferred type.
- Both names are required for difference cards.

**Evidence** [gst_invoice_management_system.js L232–235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L232-L235) `<module>`; [purchase_reconciliation_tool.js L313–316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L313-L316) `<module>`; [tabs.js L283–331](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L283-L331) `<module>`; [tabs.js L388–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L388-L472) `<module>`; [tabs.js L540–584](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L540-L584) `<module>`

---

<a id="i-gstr2-reco-211"></a>

### I-GSTR2-RECO-211 · Refresh after a manual link

`state` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Only the invoice tab submits the two names and target type. Remove existing rows matching either selected side, append all returned rows and refresh. With alerts enabled clear the checked rows and indicate success.

**Conditions**

- The invoice tab must be active.
- The success helper runs only with alerts enabled.

**Evidence** [gst_invoice_management_system.js L861–871](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L861-L871) `<module>`; [purchase_reconciliation_tool.js L804–814](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L804-L814) `<module>`; [actions.js L183–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L183-L206) `<module>`

---

<a id="i-gstr2-reco-212"></a>

### I-GSTR2-RECO-212 · Confirm unlink intent

`state` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Take explicit rows or the active selection and retain complete pairs. Show the count and any skipped rows and offer exclusion from automatic rematching, off by default. Cancellation does nothing. On confirmation send valid pairs and the exclusion flag, remove stale rows containing any affected name on either side, append returned rows and refresh.

**Conditions**

- At least one complete pair and confirmation are required.

**Refused when**

- Without linked rows the user is asked to select complete pairs.

**Evidence** [gst_invoice_management_system.js L638–648](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L638-L648) `<module>`; [purchase_reconciliation_tool.js L733–742](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L733-L742) `<module>`; [actions.js L20–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L20-L66) `<module>`; [actions.js L147–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L147-L181) `<module>`

---

<a id="i-gstr2-reco-213"></a>

### I-GSTR2-RECO-213 · Restrict interactive copy

`state` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

In paired details compare numbers at two-place float precision if either side is numeric, otherwise use browser equality. Permit selecting only marked differences with populated portal values when Copy is offered and enable submission only for a nonempty selection. Bulk copy keeps complete pairs and prompts for bill number and date, both checked initially, unless fields are supplied. Cancel or no server result leaves rows untouched. Replace rows by returned inward names and show the fields and returned count against selected pairs.

**Conditions**

- Both names, copyable values and a field selection are needed for detail copy.
- Bulk copy prompts only without supplied fields.

**Refused when**

- No complete pair prompts selection of matched documents.
- An empty confirmed field list prompts selection of at least one value.

**Evidence** [gst_invoice_management_system.js L879–882](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L879-L882) `<module>`; [purchase_reconciliation_tool.js L822–824](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L822-L824) `<module>`; [tabs.js L601–660](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L601-L660) `<module>`; [actions.js L3–4](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L3-L4) `<module>`; [actions.js L68–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L68-L145) `<module>`

---

<a id="i-gstr2-reco-214"></a>

### I-GSTR2-RECO-214 · Start a Purchase Invoice from the portal

`defaulting` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool, Purchase Invoice · India-specific · confidence high

Only a portal-only row can open a new Purchase Invoice. Find a company address using the supplied GSTIN and company-address flag and default both billing and shipping to it. Populate company, supplier, bill number and date and set reverse charge only for Yes or numeric one. Credit Note alone makes a return. Carry an inward comparison snapshot with names, registrations, place, source tool and amounts, multiplying taxable amount and four taxes by negative one for credit notes or positive one otherwise.

**Conditions**

- The selected row is Only in 2A/2B.

**Evidence** [gst_invoice_management_system.js L872–878](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L872-L878) `<module>`; [purchase_reconciliation_tool.js L815–821](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L815-L821) `<module>`; [actions.js L208–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L208-L265) `<module>`; [tabs.js L321–331](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L321-L331) `<module>`

---

<a id="i-gstr2-reco-215"></a>

### I-GSTR2-RECO-215 · Warn when a new purchase differs

`validation` · trigger `validate` · applies to GST Inward Supply, Purchase Invoice · India-specific · confidence high

Before save copy the form’s inward snapshot onto the document if present. When present, compare company, both registrations, bill number and date, reverse charge and supply place directly. Compare the sum of item taxable values rounded to inward taxable precision and each tax sum rounded to inward IGST precision. Warn with each mismatched field and expected value, or on matching submission show a positive notice. With no snapshot skip this comparison.

**Conditions**

- The document carries the snapshot.
- Only submission with no mismatches gives a success alert.

**Refused when**

- Differences produce an advisory list of expected inward values without preventing save.

**Formula**

Each tax is the sum of base tax after discount on rows of that GST tax type, adding non-ad-valorem cess to cess before rounding.

**Evidence** [gst_invoice_management_system.js L872–878](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L872-L878) `<module>`; [actions.js L248–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L248-L261) `<module>`; [purchase_invoice.js L101–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L101-L104) `<module>`; [purchase_invoice.py L273–329](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L273-L329) `validate_with_inward_supply`; [purchase_invoice.py L331–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L331-L337) `get_tax_amount`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

---

<a id="i-gstr2-reco-216"></a>

### I-GSTR2-RECO-216 · Return to the source after submission

`state` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool, Purchase Invoice · India-specific · confidence high

When a submitted Purchase Invoice has an inward snapshot, wait 2000 milliseconds and return to the source form. On its load request linking of that invoice and inward record without the success alert only if reconciliation tabs exist. The shared link helper additionally requires the invoice tab.

**Conditions**

- A snapshot exists, the source has reconciliation tabs and the invoice tab is active.

**Evidence** [gst_invoice_management_system.js L872–878](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L872-L878) `<module>`; [purchase_invoice.js L106–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L106-L122) `<module>`; [actions.js L183–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L183-L191) `<module>`

---

<a id="i-gstr2-reco-217"></a>

### I-GSTR2-RECO-217 · Initialize book eligibility

`state` · trigger `validate` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

During Purchase Invoice validation after the GST transaction gate, set Unreconciled only if supplier GSTIN is neither empty nor null, category is outside Registered Composition, Unregistered and Overseas, and the invoice is in GST scope. Otherwise set Not Applicable. Bill of Entry validation sets Unreconciled and ISD Recipient Invoice validation does so only in draft.

**Conditions**

- Purchase validation did not return early.
- Distributor initialization requires draft status.

**Evidence** [__init__.py L434–453](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L434-L453) `PurchaseInvoice.get_query`; [purchase_invoice.py L68–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L68-L83) `validate`; [purchase_invoice.py L126–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L126-L132) `set_reconciliation_status`; [purchase_invoice.py L170–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L170-L175) `is_b2b_invoice`; [bill_of_entry.py L73–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L73-L80) `BillofEntry.validate`; [isd_recipient_invoice.py L35–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L35-L48) `ISDRecipientInvoice.validate`; [hooks.py L220–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L220-L225) `<module>`; [__init__.py L639–655](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L639-L655) `ISDInvoice.get_query`; [__init__.py L540–555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L540-L555) `BillOfEntry.get_query`

---

<a id="i-gstr2-reco-218"></a>

### I-GSTR2-RECO-218 · Release inward links on book cancellation

`state` · trigger `on_cancel` · applies to GST Inward Supply, Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

When a Purchase Invoice, Bill of Entry or ISD Recipient Invoice is cancelled, find inward records linked by that type and name. Blank match status, link type and name and set local action to No Action. This makes the status eligible for matching again. These updates do not reset the IMS decision.

**Conditions**

- The stored type and name identify the cancelled book.

**Edge cases**

- Cancellation releases the current association without assigning it to a replacement document.

**Evidence** [__init__.py L296–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L296-L305) `InwardSupply.get_unmatched`; [purchase_invoice.py L113–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L113-L123) `on_cancel`; [bill_of_entry.py L96–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L96-L105) `BillofEntry.on_cancel`; [isd_recipient_invoice.py L57–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L57-L70) `ISDRecipientInvoice.on_cancel`; [hooks.py L232–236](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L232-L236) `<module>`; [bill_of_entry.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L91) `BillofEntry.on_cancel`

---

<a id="i-gstr2-reco-219"></a>

### I-GSTR2-RECO-219 · Round browser action percentages

`calculation` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Use the browser system rounding method at two decimals. Legacy banker’s rounding uses the absolute scaled value fixed to eight decimals and rounds halves up. Banker’s rounding chooses even at a half, treating distance strictly below epsilon as a tie if epsilon is below 0.5, and otherwise uses exact halves. Commercial rounding adds epsilon to the absolute scaled number unless epsilon is at least 0.25, then rounds. Restore scale and sign.

**Conditions**

- The browser displays an action percentage using two decimal places.

**Settings**

- Browser `rounding_method` defaults to legacy banker’s rounding.

**Refused when**

- Unknown rounding methods cause a client error identifying the unsupported method.

**Formula**

Scale = ten squared. Epsilon = two raised to the base-two logarithm of the absolute scaled number minus 52.0 in the exponent.

**Evidence** [gst_invoice_management_system.js L280–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L280-L286) `<module>`; [purchase_reconciliation_tool.js L446–452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L446-L452) `<module>`; [number_format.js L208–270](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L270) `<module>`

---

<a id="i-gstr2-reco-220"></a>

### I-GSTR2-RECO-220 · Initialize and reset IMS selection

`defaulting` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Load the user’s default company and the three IMS tabs and disable ordinary saving. Company changes clear results and, for a populated company, choose the first registration excluding ISD with no All option. With both company and registration present load period choices and select the first. Registration changes clear the view and refresh periods, while period changes clear the view. Clearing resets stored invoice data, display state and action cards.

**Conditions**

- Company is needed for registrations and both company and GSTIN for periods.

**Evidence** [gst_invoice_management_system.js L22–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L22-L34) `<module>`; [gst_invoice_management_system.js L54–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L54-L78) `<module>`; [gst_invoice_management_system.js L895–902](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L895-L902) `<module>`; [gst_invoice_management_system.js L1202–1212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1202-L1212) `<module>`; [set_gstin_options.js L3–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/set_gstin_options.js#L3-L16) `<module>`

---

<a id="i-gstr2-reco-221"></a>

### I-GSTR2-RECO-221 · Require all three IMS filters

`validation` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Before downloading, generating, uploading or exporting check company, company GSTIN and period in order. Stop at the first missing value even though some requests only transmit the registration.

**Conditions**

- Each action requires three populated filters.

**Refused when**

- Missing company prompts company selection.
- Missing registration prompts GSTIN selection.
- Missing period prompts month selection.

**Evidence** [gst_invoice_management_system.js L597–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L597-L609) `<module>`; [gst_invoice_management_system.js L672–678](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L672-L678) `<module>`; [gst_invoice_management_system.js L692–696](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L692-L696) `<module>`; [gst_invoice_management_system.js L709–712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L709-L712) `<module>`; [gst_invoice_management_system.js L820–824](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L820-L824) `<module>`; [gst_invoice_management_system.js L620–628](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L620-L628) `<module>`

---

<a id="i-gstr2-reco-222"></a>

### I-GSTR2-RECO-222 · Drive IMS loading and continuation

`automation` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Use Show Invoices before any data state and Upload Invoices after either result state. Download resets the view and asks for the selected registration, showing any returned notice. Display queue messages, reload on completion and reload then start upload on the continuation event. Generation stores and renders rows and sets available for nonempty results or unavailable otherwise. Begin status handling when unresolved requests exist.

**Conditions**

- The empty-view download link appears only with API access.
- Unresolved actions initiate polling.

**Settings**

- GST Settings `enable_api` plus `api_secret` or boot `ic_api_enabled_from_conf` exposes the empty-state link.

**Evidence** [gst_invoice_management_system.js L36–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L36-L51) `<module>`; [gst_invoice_management_system.js L616–633](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L616-L633) `<module>`; [gst_invoice_management_system.js L672–707](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L672-L707) `<module>`; [gst_invoice_management_system.js L1188–1200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1188-L1200) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-gstr2-reco-223"></a>

### I-GSTR2-RECO-223 · Filter and inspect IMS documents

`report` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Start on Match Summary with Actions Summary and Document View also available. Offer supplier name and registration, match status including the pending suggestion, IMS action, document type, pending upload, pending eligibility, classification and supplier filing filters. Clicking registration, status, action, category or classification toggles the corresponding equality filter. List supplier and bill identity, match, decision, inward and linked book, posting date, tax and taxable differences and classification. Index details by inward name.

**Evidence** [gst_invoice_management_system.js L99–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L99-L200) `<module>`; [gst_invoice_management_system.js L203–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L203-L243) `<module>`; [gst_invoice_management_system.js L319–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L319-L429) `<module>`

---

<a id="i-gstr2-reco-224"></a>

### I-GSTR2-RECO-224 · Suggest deferral for later bills

`state` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

When data and period exist, use the selected month’s last day as reference. For a linked purchase with a later inward bill date display Suggested Mark as Pending and skip the second test. Otherwise a populated purchase posting date strictly after the reference gives the same suggestion. Equal or earlier dates do not cause a change here.

**Conditions**

- Either the named purchase has a later portal bill or a populated posting date is later.
- A selected month is required.

**Edge cases**

- This changes the displayed match, without submitting a decision.

**Evidence** [gst_invoice_management_system.js L562–587](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L562-L587) `<module>`; [gst_invoice_management_system.js L1214–1216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1214-L1216) `<module>`

---

<a id="i-gstr2-reco-225"></a>

### I-GSTR2-RECO-225 · Summarize IMS matching

`calculation` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Group filtered rows by displayed match status. Count populated inward and purchase names separately, sum each difference using zero for absent amounts and count decisions other than No Action, including Pending. Sort the groups by match order and show action coverage to two decimal places.

**Conditions**

- No source rows gives an empty report.

**Formula**

Coverage percent = round(100 × rows with a decision divided by all rows in the group, 2).

**Evidence** [gst_invoice_management_system.js L245–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L245-L317) `<module>`

---

<a id="i-gstr2-reco-226"></a>

### I-GSTR2-RECO-226 · Summarize IMS actions

`calculation` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Count rows by document category in invoice, credit note and debit note order, with separate No Action, Accepted, Pending and Rejected counters. Use filtered rows for the tab unless data is supplied. For cards aggregate category counts over all data. Ignore zero-count clicks, otherwise remove any conflicting decision filter and toggle equality for the clicked decision.

**Conditions**

- Only nonzero cards alter filters.

**Formula**

Each action card equals the sum of that action’s counts over categories in the full dataset.

**Evidence** [gst_invoice_management_system.js L431–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L431-L512) `<module>`; [gst_invoice_management_system.js L539–551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L539-L551) `<module>`

---

<a id="i-gstr2-reco-227"></a>

### I-GSTR2-RECO-227 · Choose available IMS decisions

`state` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

With rows present offer bulk reset, acceptance, pending and rejection, adding unlink and copy on the invoice tab. In detail omit the current reset or rejection, allow acceptance only for a non-portal-only row not already accepted and allow pending only when permitted and not already pending. A portal-only row offers creation or linking of a Purchase Invoice only. Other rows offer unlink and copy.

**Conditions**

- Rows must exist for bulk actions.
- The detail choices depend on current decision, pending permission and whether a purchase is missing.

**Evidence** [gst_invoice_management_system.js L635–660](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L635-L660) `<module>`; [gst_invoice_management_system.js L842–893](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L842-L893) `<module>`; [gst_invoice_management_system.js L15–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L15-L20) `<module>`

---

<a id="i-gstr2-reco-228"></a>

### I-GSTR2-RECO-228 · Filter selected IMS actions

`validation` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Require affected invoices. For Pending remove rows whose pending permission is off. For Accepted remove Only in 2A/2B rows. Stop if none remain. Independently collect selected unfiled suppliers before removing rows and warn for 10 seconds on acceptance when any were found, without blocking remaining rows. Clear bulk selections after initiating the action.

**Conditions**

- At least one allowed name remains.
- Filing is advisory only on acceptance.

**Refused when**

- No selected invoices prompts selection.
- Blocked pending decisions are skipped with a warning.
- Unlinked acceptance is skipped with a request to link the purchase.
- An unfiled supplier produces an advisory alert.

**Evidence** [gst_invoice_management_system.js L904–973](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L904-L973) `<module>`; [gst_invoice_management_system.js L1008–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1008-L1017) `<module>`; [gst_invoice_management_system.js L15–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L15-L20) `<module>`

---

<a id="i-gstr2-reco-229"></a>

### I-GSTR2-RECO-229 · Request review of material credit differences

`validation` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Only when accepting, review a linked credit note or any amended linked record with reduction enabled if at least one signed IGST, CGST, SGST or cess difference exceeds one in absolute value. Treat missing amounts as zero. If any such row exists defer the whole action for confirmation, otherwise submit without overrides.

**Conditions**

- Acceptance, a purchase name, credit or amendment, no reduction block and a strict difference above one are all required.

**Formula**

Review when any absolute book-minus-inward head exceeds 1.

**Evidence** [gst_invoice_management_system.js L974–987](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L974-L987) `<module>`; [gst_invoice_management_system.js L1019–1037](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1019-L1037) `<module>`

---

<a id="i-gstr2-reco-230"></a>

### I-GSTR2-RECO-230 · Initialize interactive reduction review

`defaulting` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence medium

Display supplier and bill with the four editable declarations initialized from stored values or zero, showing book and supplier references with zero fallbacks and prior remarks or empty text. Set numeric input minimum zero and maximum to the supplied signed amount. Require trimmed nonblank remarks if any entered head falls below the corresponding supplier value. The table’s custom validity loop runs only explicit validation callbacks.

**Conditions**

- A declaration below the supplier amount triggers the remarks requirement.

**Edge cases**

- The displayed signed cap for credits may be negative even though the minimum is zero.

**Open questions**

- How should different browsers present inconsistent numeric input limits on signed credit notes?

**Evidence** [gst_invoice_management_system.js L1047–1136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1047-L1136) `<module>`; [action_table.js L105–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/action_table.js#L105-L120) `<module>`; [action_table.js L162–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/action_table.js#L162-L180) `<module>`; [gst_invoice_management_system.js L1019–1020](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1019-L1020) `<module>`

---

<a id="i-gstr2-reco-231"></a>

### I-GSTR2-RECO-231 · Fill all declared heads from one side

`calculation` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

The supplier shortcut copies every supplier head and clears a remark only when its trimmed text matches the localized automatic book suggestion. The books shortcut uses the lower book or supplier amount for each head with zero fallbacks and adds a localized book-basis remark only when reduced and current remarks trim to blank.

**Conditions**

- The shortcut is applied to every review row.
- Only a reduction with blank remarks generates a suggestion.

**Formula**

Book shortcut amount per head = minimum of book and supplier reference.

**Evidence** [gst_invoice_management_system.js L1138–1158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1138-L1158) `<module>`; [gst_invoice_management_system.js L1019–1020](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1019-L1020) `<module>`

---

<a id="i-gstr2-reco-232"></a>

### I-GSTR2-RECO-232 · Commit or abandon reviewed decisions

`state` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Closing without confirmation abandons the action with an alert. Refuse invalid cells and keep the dialog open. On confirmation build overrides by inward name and row index, mark confirmed, close and submit the full selection. Merge returned cleaned rows over existing rows by inward name and refresh, leaving other rows unchanged.

**Conditions**

- For a reviewed selection the user must confirm and the table must pass validation.
- When no review is required the browser commits without overrides.

**Refused when**

- Invalid review advises adding remarks on reductions.
- Dismissal warns that neither the decision nor reduction was saved.

**Evidence** [gst_invoice_management_system.js L1066–1073](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1066-L1073) `<module>`; [gst_invoice_management_system.js L1160–1179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1160-L1179) `<module>`; [gst_invoice_management_system.js L990–1006](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L990-L1006) `<module>`; [gst_invoice_management_system.js L974–987](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L974-L987) `<module>`

---

<a id="i-gstr2-reco-233"></a>

### I-GSTR2-RECO-233 · Sequence IMS upload and recovery

`integration` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Check pending upload across the entire dataset. If present call save and await its status, then reset and await its status. Status handling independently polls for either missing result. An ER or PE from either offers a fresh synchronization and reupload that clears the view and calls the server for that GSTIN. Otherwise invoke success handling.

**Conditions**

- At least one pending row is needed to start upload.
- Either failure or partial success triggers recovery.

**Steps**

1. Check whether any records need upload.
2. Complete the save and status cycle.
3. Complete the reset and status cycle.
4. Choose synchronization or success handling.

**Refused when**

- No pending invoices stops upload with an empty-data notice.
- A failed or partial result prompts redownload and resubmission.

**Evidence** [gst_invoice_management_system.js L709–748](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L709-L748) `<module>`; [gst_invoice_management_system.js L777–799](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L777-L799) `<module>`

---

<a id="i-gstr2-reco-234"></a>

### I-GSTR2-RECO-234 · Poll IMS request state

`automation` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Delay successive status calls by 2000, 3000, 15000, 30000, 60000, 120000, 300000, 600000 and 720000 milliseconds. An immediate request uses zero delay. Convert missing status to ER. On IP recurse while the current index is less than the array length. Return the response otherwise.

**Conditions**

- Only IP triggers retry within the index limit.

**Edge cases**

- The last defined index can schedule another call with undefined delay. A final IP is outside the failure set.

**Evidence** [gst_invoice_management_system.js L591–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L591-L591) `<module>`; [gst_invoice_management_system.js L738–775](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L738-L775) `<module>`

---

<a id="i-gstr2-reco-235"></a>

### I-GSTR2-RECO-235 · Acknowledge grid changes on success

`state` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

For each pending row clear its pending marker and copy the current IMS action into the previous action. Leave nonpending rows untouched. Refresh the grid and show a success alert.

**Conditions**

- Success handling was reached and only pending rows are changed.

**Porting notes**

- This local update can precede the asynchronous server acknowledgement.

**Evidence** [gst_invoice_management_system.js L802–818](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L802-L818) `<module>`

---

<a id="i-gstr2-reco-236"></a>

### I-GSTR2-RECO-236 · Export filtered IMS data

`report` · trigger `client` · applies to GST Invoice Management System · India-specific · confidence high

Generate the view first when filtered data is absent. Require at least one filtered row and post the filtered data plus company and GSTIN to the workbook endpoint. An existing empty array is not regenerated.

**Conditions**

- The filtered collection must be nonempty.

**Refused when**

- An empty result stops export with an explanation that nothing can be exported.

**Evidence** [gst_invoice_management_system.js L820–839](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L820-L839) `<module>`

---

<a id="i-gstr2-reco-237"></a>

### I-GSTR2-RECO-237 · Initialize the reconciliation form

`defaulting` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Set the user default company before asynchronous setup and default a missing period to This Fiscal Year. Reset cached results and state on company, GSTIN, period, return or ignored-toggle changes. For a populated company fetch non-ISD registrations, prepend All and choose the first option. Refresh on tab changes, disabling normal save. A date change rechecks the period only for Custom.

**Conditions**

- Only populated companies fetch options.
- Only Custom reacts to date edits by recalculating.

**Evidence** [purchase_reconciliation_tool.js L54–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L54-L122) `<module>`; [purchase_reconciliation_tool.js L1281–1287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1281-L1287) `<module>`; [purchase_reconciliation_tool.js L1381–1386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1381-L1386) `<module>`; [set_gstin_options.js L3–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/set_gstin_options.js#L3-L16) `<module>`

---

<a id="i-gstr2-reco-238"></a>

### I-GSTR2-RECO-238 · Reject stale completeness responses

`state` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

On registration or period change, if a period exists increment a request counter and send company, registration, period and dates for the range and missing-data check. Ignore replies superseded by a later request. Store the returned missing flag but never replace Custom dates. For populated preset replies write both endpoints and describe the range in user date format. Blank and Custom periods have no description.

**Conditions**

- Only the latest request can affect the form.
- Noncustom dates are applied only on a response.

**Evidence** [purchase_reconciliation_tool.js L98–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L98-L118) `<module>`; [purchase_reconciliation_tool.js L1223–1252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1223-L1252) `<module>`

---

<a id="i-gstr2-reco-239"></a>

### I-GSTR2-RECO-239 · Offer missing-data recovery

`automation` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Remove the 2B alert unless a period and missing flag are present. Avoid duplicates and, when API access is enabled, include a link requesting missing 2B data for the current range and registration and then remove the alert. Offer a download dialog with API access and a file upload dialog otherwise.

**Conditions**

- Both a selected period and a missing-document flag are required for an alert.
- An existing alert prevents adding a duplicate.
- The shortcut requires enabled API access.

**Settings**

- GST Settings `enable_api` plus `api_secret` or boot `ic_api_enabled_from_conf` selects download mode.

**Evidence** [purchase_reconciliation_tool.js L6–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L6-L52) `<module>`; [purchase_reconciliation_tool.js L711–723](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L711-L723) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-gstr2-reco-240"></a>

### I-GSTR2-RECO-240 · Validate and display reconciliation

`validation` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require at least one of company or company GSTIN, a return selection and both dates. Report all missing filter groups together. On success request reconciliation, cache and render returned rows and set the state to available for a positive count or unavailable otherwise.

**Conditions**

- Company or GSTIN, return and both date bounds must exist.

**Refused when**

- With neither company nor GSTIN the missing-filter list requires one.
- No return selection adds the return field to that list.
- A missing date adds the period field to the refusal.

**Evidence** [purchase_reconciliation_tool.js L685–717](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L685-L717) `<module>`; [purchase_reconciliation_tool.js L767–777](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L767-L777) `<module>`

---
