---
title: "I-GSTR2-RECO: rules 001 to 120"
description: "Rule catalogue for Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management](/kb/india-gst/i-gstr2-reco/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr2-reco-001"></a>

### I-GSTR2-RECO-001 · Inward identity and document kinds

`data-model` · trigger `before_save` · applies to GST Inward Supply · India-specific · confidence high

Each GST Inward Supply has a random hash name, tracks changes and uses the supplier name as title. Company is a link and both GSTINs are text. The optional document type distinguishes invoices, credit and debit notes, ISD invoices and ISD credit notes, and bills of entry. Supply type permits blank, regular, SEZ with or without tax, deemed export and intra-state IGST. Classification allows blank, B2B, B2BA, CDNR, CDNRA, ISD, ISDA, IMPG, IMPGSEZ, ECOM, ECOMA, TDS and TCS.

**Evidence** [gst_inward_supply.json L1–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L1-L95) `<module>`; [gst_inward_supply.json L97–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L97-L224) `<module>`; [gst_inward_supply.json L562–610](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L562-L610) `<module>`; [gst_inward_supply.py L14–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L14-L16) `GSTInwardSupply.before_save`

---

<a id="i-gstr2-reco-002"></a>

### I-GSTR2-RECO-002 · Rights to inward records

`permission` · trigger `called-by:create_inward_supply` · applies to GST Inward Supply · India-specific · confidence high

System Manager can create, read, write, delete, email, export, print, report and share inward records. Accounts Manager lacks create, write and delete from that list. Accounts User has read, report and export only. The import save explicitly bypasses document permissions.

**Evidence** [gst_inward_supply.json L563–610](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L563-L610) `<module>`; [gst_inward_supply.py L42–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L42-L52) `create_inward_supply`

---

<a id="i-gstr2-reco-003"></a>

### I-GSTR2-RECO-003 · Separate reconciliation and portal fields

`data-model` · trigger `before_save` · applies to GST Inward Supply · India-specific · confidence high

The inward record stores ITC availability as blank, Yes, No or Temporary. Original type allows blank, credit or debit note and both ISD types. The local action defaults to No Action and also allows Accept, Ignore and Pending. Match status permits blank, Exact Match, Suggested Match, Mismatch, Manual Match, Unlinked and Amended. The dynamic target uses `link_doctype` and `link_name`. Checkboxes start off and the IMS actions, download flags, prior local action, supplier filing indicator, reduction switches, declared amounts and remarks are read-only.

**Evidence** [gst_inward_supply.json L225–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L225-L353) `<module>`; [gst_inward_supply.json L354–496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L354-L496) `<module>`; [gst_inward_supply.json L497–564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L497-L564) `<module>`; [gst_inward_supply.py L14–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L14-L26) `GSTInwardSupply.before_save`

---

<a id="i-gstr2-reco-004"></a>

### I-GSTR2-RECO-004 · Inward tax breakdown

`data-model` · trigger `called-by:GSTInwardSupplyItem` · applies to GST Inward Supply, GST Inward Supply Item · India-specific · confidence high

The optional `items` table contains GST Inward Supply Item children with an integer item number and floating taxable value, rate, IGST, CGST, SGST and cess. The child has no independent permission rows, mandatory fields or processing methods. The child grid lists taxable value, rate, IGST, CGST and SGST as columns, not cess or the item number.

**Evidence** [gst_inward_supply_item.json L1–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply_item/gst_inward_supply_item.json#L1-L70) `<module>`; [gst_inward_supply_item.py L4–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply_item/gst_inward_supply_item.py#L4-L9) `<module>`; [gst_inward_supply.json L170–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L170-L184) `<module>`

---

<a id="i-gstr2-reco-005"></a>

### I-GSTR2-RECO-005 · Workspace permissions and filters

`data-model` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Both workspaces are singletons without submission or a standard toolbar. System Manager and Accounts Manager may create, read, write, email, export, print and share. Accounts User has the same rights except sharing. Company links and GSTIN autocompletes are optional, as is the IMS period. Only the reconciliation period is required and only Custom exposes editable boundary dates. The return selector allows GSTR 2B or both statements and ignored rows start excluded. The period list is blank, This Month, This Quarter to Last Month, This Quarter, This Fiscal Year to Last Month, This Fiscal Year, Last Month, Last Quarter, Last Fiscal Year and Custom. `from_date` and `to_date` are shown only for Custom and are otherwise also flagged read-only. `gst_return` has no default and `include_ignored` defaults to 0.

**Evidence** [gst_invoice_management_system.json L1–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.json#L1-L108) `<module>`; [purchase_reconciliation_tool.json L1–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.json#L1-L145) `<module>`; [gst_invoice_management_system.js L54–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L54-L78) `<module>`; [purchase_reconciliation_tool.js L74–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L74-L96) `<module>`

---

<a id="i-gstr2-reco-006"></a>

### I-GSTR2-RECO-006 · Workspace display states

`defaulting` · trigger `client` · applies to GST Invoice Management System, GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

With no data state the workspace prompts for generation. The available state shows results and unavailable shows an empty result, with an initially hidden download link in IMS. The inward supply form script registers no active refresh behaviour.

**Evidence** [gst_invoice_management_system.json L18–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.json#L18-L64) `<module>`; [purchase_reconciliation_tool.json L68–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.json#L68-L101) `<module>`; [gst_inward_supply.js L4–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.js#L4-L7) `<module>`

---

<a id="i-gstr2-reco-007"></a>

### I-GSTR2-RECO-007 · Derive amendment and filing flags

`state` · trigger `before_save` · applies to GST Inward Supply · India-specific · confidence high

Before saving an inward record, a classification ending in A sets `is_amended`. A supplier filing date sets both `gstr_1_filled` and `is_supplier_return_filed`. Neither test clears existing flags when false.

**Conditions**

- The suffix and filing date are tested independently.

**Edge cases**

- `classification` is read with a string method, so saving a record whose `classification` is missing fails with a runtime error rather than a validation message.
- The flags `is_amended`, `gstr_1_filled` and `is_supplier_return_filed` are never cleared by this step when the classification or the filing date later changes.

**Evidence** [gst_inward_supply.py L14–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L14-L21) `GSTInwardSupply.before_save`

**Tests cited** `TestGSTR2a.test_gstr2a_b2ba`, `TestGSTR2a.test_gstr2a_b2b`

---

<a id="i-gstr2-reco-008"></a>

### I-GSTR2-RECO-008 · Retain local decisions before amendment processing

`defaulting` · trigger `before_save` · applies to GST Inward Supply · India-specific · confidence high

A missing local IMS action inherits a nonempty previous IMS action. Amendment processing runs only if the match status is not Amended and either the other return period or the amendment flag is present. Otherwise the existing match survives this step.

**Conditions**

- The fallback requires an empty current action and a known previous action.
- Amendment processing requires a nonterminal match with a counterpart period or amendment flag.

**Edge cases**

- An incoming record that carries `previous_ims_action` but no `ims_action` never replaces a local decision that is already filled. After a portal download the local decision can therefore differ from the portal decision, which makes the record eligible for upload.

**Evidence** [gst_inward_supply.py L22–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L22-L26) `GSTInwardSupply.before_save`

---

<a id="i-gstr2-reco-009"></a>

### I-GSTR2-RECO-009 · Release a purchase on deletion

`state` · trigger `on_trash` · applies to GST Inward Supply · India-specific · confidence high

When an inward record that is linked to a book document is deleted, the reconciliation status (`reconciliation_status`) of that document is set to Unreconciled by a direct database update. The update is made whatever status the document had before. A link to another GST Inward Supply (an original pointing at its amendment) is skipped, as is a record missing either the link type or the link name. The step changes no field other than the status on the book document.

**Conditions**

- Both link fields must exist and the target type must differ from GST Inward Supply.

**Edge cases**

- The step does not look for other inward records linked to the same document before releasing it.
- The ITC claim period of the book document is not recalculated.

**Evidence** [gst_inward_supply.py L28–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L28-L39) `GSTInwardSupply.on_trash`

---

<a id="i-gstr2-reco-010"></a>

### I-GSTR2-RECO-010 · Refresh or create an inward record

`integration` · trigger `called-by:create_transactions of the GSTR 2A, GSTR 2B and IMS import handlers` · applies to GST Inward Supply · India-specific · confidence high

For each imported transaction the importer looks up an existing GST Inward Supply with the identity filters. When one exists it loads it and first protects a pending ITC declaration; otherwise it starts a new empty record. It then applies the portal-rejection handling using the loaded record link and local action (`action`, which is No Action on a new record), copies every incoming field over the record, and saves it with permission checks disabled. The save runs the before-save steps (flags, inherited IMS decision and amendment linking), and the saved document is returned.

**Steps**

1. Resolve identity.
2. Protect local edits on an existing record.
3. Apply rejection handling, merge and save.

**Edge cases**

- Fields present in the incoming transaction overwrite stored values, including with empty values.
- When several records satisfy the filters only one of them is updated.

**Porting notes**

- The lookup and insertion are separate and show no locking.

**Open questions**

- Which record the framework returns when the identity filters match several records is not established from the application code.

**Evidence** [gst_inward_supply.py L42–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L42-L52) `create_inward_supply`; [ims.py L62–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L62-L66) `IMS.create_transactions`; [gstr.py L57–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L57-L87) `GSTR.create_transactions`; [gst_inward_supply.json L278–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L278-L286) `<module>`

**Tests cited** `TestGSTInvoiceManagementSystem.test_preserve_pending_itc_declaration`, `TestGSTR2a.test_bill_number_identifies_an_invoice_within_its_financial_year`

---

<a id="i-gstr2-reco-011"></a>

### I-GSTR2-RECO-011 · Determine inward identity for import

`data-model` · trigger `called-by:create_inward_supply, update_previous_ims_action (and the GSTR 2B rejected-document deletion)` · applies to GST Inward Supply · India-specific · confidence high

Match bill number, classification, supplier GSTIN and bill date. For a populated date substitute the inclusive GST year from the first of April through the day before its next anniversary. Add document type only when supplied and supplier period when bill number is absent. For ISD or ISDA also match credit availability, requiring unset when missing. No recipient GSTIN appears in this key.

**Conditions**

- A date enables the fiscal window.
- A truthy type narrows identity.
- A missing number adds period.
- Distributor classes require matching availability.

**Edge cases**

- An absent date remains a literal filter value.
- The same filters are reused to acknowledge an IMS upload, where they select every matching record rather than one ([I-GSTR2-RECO-014](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-014)).

**Porting notes**

- Ambiguous keys across companies can select the same record.

**Evidence** [gst_inward_supply.py L55–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L55-L82) `get_inward_supply_filters`; [itc_claim.py L213–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L216) `get_gst_fy_start`; [gst_inward_supply.py L123–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L123-L131) `update_previous_ims_action`

**Tests cited** `TestGSTR2a.test_bill_number_identifies_an_invoice_within_its_financial_year`, `TestGSTR2a.test_gstr2a_tds_tcs_across_periods`, `TestGSTR2b.test_isd_credit_note_sharing_the_invoice_number_is_its_own_row`, `TestGSTR2b.test_isd_number_reported_as_eligible_and_ineligible_settles_each_half_separately`, `TestGSTR2b.test_same_bill_number_of_another_financial_year_is_settled_on_its_own`, `TestIMS.test_same_bill_number_of_another_financial_year_is_settled_on_its_own`

---

<a id="i-gstr2-reco-012"></a>

### I-GSTR2-RECO-012 · Protect outstanding ITC declarations

`state` · trigger `called-by:create_inward_supply` · applies to GST Inward Supply · India-specific · confidence high

This protection runs only when an imported transaction matches an existing record whose local IMS decision (`ims_action`) is non-empty and differs from `previous_ims_action`. The stored reduction switch `itc_reduction_required` and the four declared amounts `declared_igst`, `declared_cgst`, `declared_sgst` and `declared_cess` are compared with the incoming values as floats (missing counts as zero), and `remarks` are compared with missing treated as empty. If all are equal the payload is left intact. If any differ, those five fields and `remarks` are removed from the incoming update, so the stored values survive, and `is_declaration_pending_upload` is set to 1.

**Conditions**

- The existing record has a non-empty `ims_action` that differs from `previous_ims_action`.
- At least one of the five declaration values or the remarks differs from the incoming transaction.

**Edge cases**

- A pending flag alone does not activate protection.
- A pending upload flag alone does not activate the protection.
- An IMS download first blanks `previous_ims_action` on every stored row of the registration, category and document type, so every such row with any filled decision, including No Action, counts as outstanding. A local declaration or remark that differs from the portal therefore survives the download and is queued for upload even if the user changed nothing since the last upload.
- An incoming transaction that carries none of these keys is compared as zeros and empty remarks, so a stored non-zero declaration or remark on an outstanding record raises the pending upload flag.

**Evidence** [gst_inward_supply.py L85–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L85-L101) `preserve_pending_itc_declaration`; [ims.py L242–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L242-L255) `IMS.reset_previous_ims_action`; [ims.py L55–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L55-L66) `IMS.create_transactions`

**Tests cited** `TestGSTInvoiceManagementSystem.test_preserve_pending_itc_declaration`

---

<a id="i-gstr2-reco-013"></a>

### I-GSTR2-RECO-013 · Ignore an unlinked portal rejection

`state` · trigger `called-by:create_inward_supply` · applies to GST Inward Supply · India-specific · confidence high

Rejection handling applies only when the imported transaction has `previous_ims_action` equal to Rejected and the loaded record has no linked book document. The importer then copies the current local action (`action`) of the record into the incoming `previous_action` and sets the incoming `action` to Ignore. Linked records and transactions that are not rejected are left unchanged.

**Conditions**

- The portal reports Rejected and the existing link name is empty.

**Edge cases**

- A later import in which the portal no longer reports Rejected does not restore the earlier local action; the record stays on Ignore.
- Importing a still-rejected record again stores Ignore as `previous_action`, losing the action that preceded the first rejection.

**Evidence** [gst_inward_supply.py L104–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L104-L115) `update_reco_action`

---

<a id="i-gstr2-reco-014"></a>

### I-GSTR2-RECO-014 · Acknowledge uploaded actions

`state` · trigger `called-by:IMS.update_previous_ims_action` · applies to GST Inward Supply · India-specific · confidence high

After a successful upload, every GST Inward Supply that satisfies the identity filters of the acknowledged transaction gets `previous_ims_action` set to the action carried by the transaction, or to No Action when it carries none (as for a reset, which sends no action). The same direct database update sets `is_declaration_pending_upload` to 0. The filters contain bill number, bill date window, classification, supplier GSTIN and document type, but no recipient GSTIN or company.

**Conditions**

- The caller supplies an acknowledged transaction converted from the uploaded request.

**Edge cases**

- Records of another recipient registration or company with the same supplier, number, financial year, classification and type are updated too.
- The direct update runs none of the before-save steps.
- The local decision `ims_action` is not changed, so a decision edited between upload and acknowledgement shows as pending again.

**Evidence** [gst_inward_supply.py L118–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L118-L131) `update_previous_ims_action`; [gst_inward_supply.py L61–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L61-L70) `get_inward_supply_filters`; [ims.py L162–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L162-L163) `IMS.convert_data_to_gov_format`

**Tests cited** `TestGSTInvoiceManagementSystem.test_upload_clears_declaration_flag`, `TestGSTInvoiceManagementSystem.test_update_previous_ims_action`

---

<a id="i-gstr2-reco-015"></a>

### I-GSTR2-RECO-015 · Resolve the counterpart section

`data-model` · trigger `called-by:update_docs_for_amendment` · applies to GST Inward Supply · India-specific · confidence high

For an amendment take the first original code contained in its classification, in B2B, CDNR, ISD, IMPG, IMPGSEZ, ECOM order. Otherwise or on a miss, match an original exactly and return the corresponding A-suffixed code, except that the two import codes map to themselves. No match yields no value.

**Conditions**

- Substring lookup runs first only for amendments.

**Edge cases**

- An amended IMPGSEZ string contains IMPG first.

**Evidence** [gst_inward_supply.py L279–287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L279-L287) `get_other_classification`; [__init__.py L1500–1525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1500-L1525) `<module>`

**Tests cited** `TestGSTR2a.test_gstr2a_ecom_runs_amendment_linking`

---

<a id="i-gstr2-reco-016"></a>

### I-GSTR2-RECO-016 · Find the predecessor of an amendment

`state` · trigger `called-by:GSTInwardSupply.before_save` · applies to GST Inward Supply · India-specific · confidence high

For an amended document, look up a record by original bill number and exact date against the predecessor’s current bill, supplier GSTIN and counterpart class. If missing, search another record of this amendment class sharing supplier and original bill coordinates, excluding the current name. Stop if neither exists.

**Conditions**

- The incoming document is amended.
- Only a failed original lookup permits the fallback.

**Edge cases**

- Neither lookup restricts the recipient GSTIN or company, so a predecessor belonging to another registration can be selected. When several records qualify only one is used.

**Open questions**

- Which record is returned when several predecessors qualify is not established from the application code.

**Evidence** [gst_inward_supply.py L134–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L134-L170) `update_docs_for_amendment`

**Tests cited** `TestGSTR2a.test_gstr2a_ecom_runs_amendment_linking`

---

<a id="i-gstr2-reco-017"></a>

### I-GSTR2-RECO-017 · Move the purchase match to a replacement

`state` · trigger `called-by:GSTInwardSupply.before_save` · applies to GST Inward Supply · India-specific · confidence high

For a new amendment whose already amended predecessor points elsewhere, redirect that predecessor to the incoming record and continue with its former target. Stop if the resulting predecessor is already Amended. Otherwise set it to Amended with No Action and link it to the new inward record. Transfer its prior match, action and link fields to the replacement, fill only a missing other period from the supplier period and check receiver validity.

**Conditions**

- A predecessor was found.
- Redirection requires a new document and a nonempty different prior link.
- Transfer requires a predecessor not already Amended.

**Steps**

1. Redirect an earlier pointer if applicable.
2. Retire the predecessor.
3. Transfer and validate the old match.

**Edge cases**

- The copied match status, local action, link type and link name replace whatever the incoming record held, including an Ignore action that rejection handling had just set, and empty values of the predecessor.
- All lookups and writes on the predecessor are direct database operations that run none of its before-save steps.
- Saving an already-stored amendment again makes no redirection; if its predecessor is already Amended nothing is transferred.

**Evidence** [gst_inward_supply.py L172–211](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L172-L211) `update_docs_for_amendment`

**Tests cited** `TestGSTR2a.test_gstr2a_ecom_runs_amendment_linking`

---

<a id="i-gstr2-reco-018"></a>

### I-GSTR2-RECO-018 · Process an original arriving after its amendment

`state` · trigger `called-by:GSTInwardSupply.before_save` · applies to GST Inward Supply · India-specific · confidence high

This branch handles a record that is not flagged as amended but has another return period. If its amendment type is Receiver GSTIN Amended, the receiver check marks it Amended and the branch stops. A record already marked Amended also stops. Otherwise the record is set to match status Amended with action No Action, even when no amendment is stored. The amendment is then looked up by supplier GSTIN, counterpart classification, and original bill number and date equal to this record bill number and date; only if found do `link_doctype` and `link_name` point to it.

**Conditions**

- The incoming record is not an amendment and survives the receiver check.

**Edge cases**

- When no amendment is found, an existing link to a purchase stays on the now Amended record, and nothing changes the status of that purchase.
- When an amendment is found, the record link is replaced by the link to the amendment without transferring or releasing the previous book link.
- The amendment lookup does not restrict the recipient GSTIN.

**Evidence** [gst_inward_supply.py L213–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L213-L246) `update_docs_for_amendment`; [gst_inward_supply.py L254–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L254-L276) `ensure_valid_match`

---

<a id="i-gstr2-reco-019"></a>

### I-GSTR2-RECO-019 · Invalidate a changed recipient

`validation` · trigger `called-by:update_docs_for_amendment` · applies to GST Inward Supply · India-specific · confidence high

When the amendment type is Receiver GSTIN Amended, clear both target fields on the document being processed and mark it Amended with No Action. If the predecessor has a target type, warn about reversal of its claim and identify the linked record and inward record. Other amendment types leave the match intact.

**Conditions**

- The receiver change type matches exactly.
- The warning additionally requires a prior target type.

**Refused when**

- A prior link on a receiver change produces an invalid-match warning without stopping the save.

**Edge cases**

- A book document that had been matched keeps its reconciliation status, because only fields on the inward record being processed are cleared, despite the warning saying the claim is reversed.
- The warning is raised from a background or bulk import in the same way, with no stop to the save.

**Porting notes**

- No financial reversal or update of the purchase is issued here.

**Open questions**

- Whether the warning is visible to anyone when the save runs in a background import is not established from the code.

**Evidence** [gst_inward_supply.py L249–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L249-L276) `ensure_valid_match`

---

<a id="i-gstr2-reco-020"></a>

### I-GSTR2-RECO-020 · Check company access at decorated APIs

`permission` · trigger `called-by:validate_gstin_permission` · applies to GST Return Log, GST Invoice Management System, GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

The GSTIN guard uses `company_gstin` in preference to `gstin`. All requires an explicit company or the bound document’s company. For a concrete GSTIN require Company read permission, resolve the company directly or via the first matching address link and check read access against a local document for that company. The default type is GST Inward Supply, overridden here by GST Return Log. Empty GSTIN skips company resolution.

**Conditions**

- The endpoint uses `validate_gstin_permission`.
- All takes the company branch and a specific nonempty value takes the registration branch.

**Refused when**

- A decorated method with neither parameter fails setup because the registration argument is missing.
- All without a company raises a permission error requiring one.
- Missing Company read permission blocks party lookup.
- An unlinked registration raises a validation error identifying that GSTIN.
- Denied company-specific read access raises a permission error naming the company.

**Evidence** [itc_claim.py L120–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L120-L124) `get_itc_period_options`; [__init__.py L330–368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L330-L368) `validate_gstin_permission`; [__init__.py L272–297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L272-L297) `get_party_for_gstin`; [__init__.py L299–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L312) `validate_company_access`; [__init__.py L315–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L315-L327) `validate_company_gstin_access`

**Tests cited** `TestGstinPermission.test_decorator_gates_the_method`, `TestGstinPermission.test_decorator_honours_doctype_override`, `TestGstinPermission.test_all_sentinel_validates_company_argument`, `TestGstinPermission.test_all_sentinel_resolves_company_from_bound_method`, `TestGstinPermission.test_all_sentinel_fails_closed_without_company`, `TestGstinPermission.test_decorator_requires_gstin_parameter`

---

<a id="i-gstr2-reco-021"></a>

### I-GSTR2-RECO-021 · Default input credit on validation

`defaulting` · trigger `validate` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Purchase Invoice validation reaches credit period assignment after transaction checks unless transaction validation returned false. Bills of Entry and ISD Recipient Invoices also call it during validation. For a GST out-of-scope document the routine clears `itc_claim_period` and returns. Otherwise it fills only an empty period and then validates the period, whether supplied or calculated (see [I-GSTR2-RECO-023](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-023) and [I-GSTR2-RECO-024](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-024)). With no inward record and no IMS action at this point, the calculated default is the month of the posting date as MMYYYY.

**Conditions**

- Document validation reached the credit step.
- Only in-scope documents proceed and only a missing value is defaulted.

**Edge cases**

- The default is taken even when the return for that month is already filed; validation then only warns.
- A period already on the document is never recalculated here, even after the posting date changes.

**Evidence** [itc_claim.py L37–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L37-L48) `set_or_validate_itc_claim_period`; [purchase_invoice.py L68–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L68-L83) `validate`; [bill_of_entry.py L73–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L73-L80) `BillofEntry.validate`; [isd_recipient_invoice.py L35–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L35-L48) `ISDRecipientInvoice.validate`; [hooks.py L220–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L220-L225) `<module>`; [itc_claim.py L279–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L279-L288) `_calculate_itc_claim_period`; [itc_claim.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L155-L156) `format_period`

**Tests cited** `TestITCClaim.test_calc_no_inward_supply`

---

<a id="i-gstr2-reco-022"></a>

### I-GSTR2-RECO-022 · Check submitted edits only on a change

`validation` · trigger `before_update_after_submit` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Before a submitted book document is updated, the claim period (`itc_claim_period`) is validated only when a saved earlier version exists and the new value differs from it; otherwise nothing is checked, not even for a month that has since been filed. The validation is the one used on save ([I-GSTR2-RECO-023](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-023) and [I-GSTR2-RECO-024](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-024)). A Purchase Invoice skips the whole step when GST validations are ignored for it: it is an opening entry (`is_opening` is Yes), or it has no `company_gstin` and its company is outside India or has GST category Unregistered. Bill of Entry and ISD Recipient Invoice have no such bypass. No default is filled in on this path.

**Conditions**

- The document is submitted, has a previous version and its period changed.
- Purchase Invoice must pass the GST validation bypass check.

**Refused when**

- The changed claim period is empty (and `ignore_mandatory` is not set): the update is refused because the field is required.
- The changed claim period is neither Deferred nor in MMYYYY form: the update is refused with a format error.

**Edge cases**

- Clearing the claim period of a submitted document is therefore refused.
- The comparison is a plain equality with the earlier value, so a change between a null value and empty text counts as a change.
- This path does not look at `is_out_of_scope_of_gst`, so a well formed period typed on a submitted out-of-scope document is accepted.

**Evidence** [itc_claim.py L311–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L311-L319) `validate_itc_claim_period_on_update_after_submit`; [purchase_invoice.py L104–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L104-L110) `before_update_after_submit`; [bill_of_entry.py L88–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L88-L89) `BillofEntry.before_update_after_submit`; [isd_recipient_invoice.py L50–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L50-L51) `ISDRecipientInvoice.before_update_after_submit`; [hooks.py L228–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L228-L231) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `ignore_gst_validations`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L205–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L205-L226) `validate_mandatory_fields`; [itc_claim.py L291–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L291-L293) `validate_itc_claim_period`; [itc_claim.py L200–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L200-L205) `_validate_period_format`; [itc_claim.py L40–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L40-L43) `set_or_validate_itc_claim_period`; [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`

---

<a id="i-gstr2-reco-023"></a>

### I-GSTR2-RECO-023 · Require a credit month or deferral

`validation` · trigger `called-by:validate_itc_claim_period` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

The claim period (`itc_claim_period`) is first required to be present, then checked for form. An empty value is refused as a missing field unless the document carries the `ignore_mandatory` flag, in which case it passes both checks. A present value must be exactly Deferred (case sensitive) or a two-digit month number for January to December followed immediately by four digits. There is no range check on the year, so any four digits are accepted.

**Conditions**

- Mandatory enforcement is active unless bypassed.
- The pattern applies to nonempty values other than Deferred.

**Refused when**

- An empty mandatory claim period raises a required-field error naming the field.
- An invalid nonempty value raises a format error identifying the value and requiring MMYYYY.

**Edge cases**

- The pattern ends with an end anchor that also allows one trailing newline, and its year digits match any Unicode decimal digit, not only 0 to 9.
- On save the period is calculated first when empty, so the required-field refusal is met in practice on the edit of a submitted document ([I-GSTR2-RECO-022](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-022)).

**Evidence** [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L200–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L200-L205) `_validate_period_format`; [itc_claim.py L291–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L291-L293) `validate_itc_claim_period`; [transaction.py L205–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L205-L226) `validate_mandatory_fields`; [itc_claim.py L45–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L45-L48) `set_or_validate_itc_claim_period`

**Tests cited** `TestITCClaim.test_validate_period_format`

---

<a id="i-gstr2-reco-024"></a>

### I-GSTR2-RECO-024 · Warn about filed months

`state` · trigger `called-by:validate_itc_claim_period, ISDRecipientInvoice.onload, get_itc_period_options, set_itc_claim_period_on_match, set_itc_claim_period_on_ims_action` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

A claim month counts as filed when a GST Return Log for the same `gstin`, `return_period` and return type GSTR3B has filing status Filed; a missing or Deferred period is never filed. After the required-field and format checks, validation looks this up for the document's `company_gstin`. When the month is filed it shows an orange message naming the month as `MMM YYYY`, with a button that scrolls to the claim field. It is only a warning and the save continues. The same test sets the onload flag `is_itc_period_filed` on a submitted ISD Recipient Invoice that has a claim period. Bulk recalculation instead reads once, per registration, the set of all `return_period` values with a filed GSTR3B, without a permission check.

**Conditions**

- The warning needs a period that is not empty or Deferred and a matching log with status Filed.
- The onload flag is set only when the document status is submitted and a claim period exists.

**Edge cases**

- The warning repeats on every validation of a document whose month is filed, whether or not the period changed; on the edit of a submitted document it appears only after a change ([I-GSTR2-RECO-022](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-022)).

**Evidence** [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L232–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L232-L238) `_is_gstr3b_filed`; [itc_claim.py L241–247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L241-L247) `_get_filed_periods`; [itc_claim.py L295–308](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L295-L308) `validate_itc_claim_period`; [itc_claim.py L291–294](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L291-L294) `validate_itc_claim_period`; [__init__.py L1482–1488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1482-L1488) `period_to_date`; [isd_recipient_invoice.py L25–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L25-L33) `ISDRecipientInvoice.onload`; [itc_claim.py L59–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L59-L61) `set_itc_claim_period_on_match`; [itc_claim.py L102–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L102-L103) `set_itc_claim_period_on_ims_action`; [itc_claim.py L135–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L135-L135) `get_itc_period_options`; [itc_claim.py L241–248](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L241-L248) `_get_filed_periods`

**Tests cited** `TestITCClaim.test_is_gstr3b_filed_deferred`, `TestITCClaim.test_is_gstr3b_filed_none_or_empty`

---

<a id="i-gstr2-reco-025"></a>

### I-GSTR2-RECO-025 · Calculate fiscal start and credit cutoff

`calculation` · trigger `called-by:get_itc_period_options, get_inward_supply_filters, purchase_from_date` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

The GST fiscal year of a date starts on 1 April of the date's year for April to December and of the previous year for January to March. The deadline month for claiming credit (computed by `_get_section_16_4_deadline`) is November of the year after the posting year for postings from April, and November of the posting year for January to March. The deadline only limits the list of months offered ([I-GSTR2-RECO-026](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-026)); saving a document does not enforce it. The fiscal start is also used to build the date window for finding an existing inward supply by bill date and the look-back start of unmatched purchases in reconciliation.

**Conditions**

- The input is converted to a date.

**Edge cases**

- An empty date is read as today's date.
- A bill-date window is built only when the inward record has a bill date.

**Formula**

Fiscal start year = date year minus one for January through March. Deadline year = fiscal start year plus one.

**Evidence** [itc_claim.py L213–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L216) `get_gst_fy_start`; [itc_claim.py L219–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L219-L224) `_get_section_16_4_deadline`; [itc_claim.py L129–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L129-L133) `get_itc_period_options`; [gst_inward_supply.py L56–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L56-L59) `get_inward_supply_filters`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [__init__.py L754–755](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L754-L755) `BaseReconciliation.purchase_from_date`

**Tests cited** `TestITCClaim.test_get_gst_fy_start`, `TestITCClaim.test_get_section_16_4_deadline`

---

<a id="i-gstr2-reco-026"></a>

### I-GSTR2-RECO-026 · Offer selectable credit periods

`report` · trigger `api:india_compliance.gst_india.utils.itc_claim.get_itc_period_options` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

`get_itc_period_options` supplies the suggestions for the claim period field. After the access check, a missing company GSTIN or posting date gives an empty list. Otherwise the first choice is Deferred, followed by months in descending order. The newest is the earlier of the current month and the November deadline month. The oldest is the earlier of the start month of the posting date's GST fiscal year and the month three months before the posting month; both bounds are inclusive. Each value is MMYYYY, and a filed month keeps its place and stays selectable, with an amber Filed badge added to its label only.

**Conditions**

- Both arguments are present and the permission check passes.
- The month loop continues while its date is at least the lower bound.

**Edge cases**

- The list can include months earlier than the posting month.
- When the newest bound falls before the oldest, only Deferred is offered.
- The list is only a suggestion: the save checks form, not membership of this list ([I-GSTR2-RECO-023](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-023)).

**Porting notes**

- The browser form passes its `company_gstin` and `posting_date` to the query, switches off option validation for the field and shows the bare period in the input.

**Evidence** [itc_claim.py L120–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L120-L147) `get_itc_period_options`; [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L155-L156) `format_period`; [itc_claim.py L213–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L216) `get_gst_fy_start`; [itc_claim.py L219–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L219-L224) `_get_section_16_4_deadline`; [itc_claim.py L241–247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L241-L247) `_get_filed_periods`; [itc_claim.py L291–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L291-L293) `validate_itc_claim_period`; [utils.js L477–489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L477-L489) `<module>`

**Tests cited** `TestITCClaim.test_get_itc_period_options`, `TestITCClaim.test_get_itc_period_options_empty_inputs`

---

<a id="i-gstr2-reco-027"></a>

### I-GSTR2-RECO-027 · Order credit periods

`calculation` · trigger `called-by:get_itc_period_options, _calculate_itc_claim_period, _check_gstr3b_status` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

A date is turned into a claim period as a zero-padded month followed by the four-digit year. Periods are ordered by moving the first two characters (the month) to the end and comparing the resulting texts, so year counts before month. `compare_periods` returns -1, 0 or 1 for earlier, equal or later, and the later of two periods is chosen with the same key.

**Edge cases**

- An empty date is formatted as the current month.
- The inputs of the comparison are not checked for form.

**Formula**

Comparison = indicator that the first key is greater minus indicator that the first key is smaller.

**Evidence** [itc_claim.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L155-L156) `format_period`; [itc_claim.py L190–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L190-L193) `compare_periods`; [itc_claim.py L196–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L196-L197) `_max_period`; [__init__.py L1491–1493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1491-L1493) `period_sort_key`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [purchase_reconciliation_tool.py L513–517](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L513-L517) `_check_gstr3b_status`; [itc_claim.py L142–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L142-L142) `get_itc_period_options`; [itc_claim.py L282–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L282-L286) `_calculate_itc_claim_period`

**Tests cited** `TestITCClaim.test_period_sort_key`, `TestITCClaim.test_compare_periods`, `TestITCClaim.test_format_period`, `TestITCClaim.test_max_period`

---

<a id="i-gstr2-reco-028"></a>

### I-GSTR2-RECO-028 · Select purchases by claim or posting date

`report` · trigger `called-by:GSTR-3B inward data apply_itc_period_filter, Summary of ITC Availed apply_itc_period_filter` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

`apply_period_filter` restricts a purchase query by period. It filters on the claim period only when `filter_by` is ITC Claim Period and the queried table belongs to Purchase Invoice, Bill of Entry or ISD Recipient Invoice. Then a given `return_period` is matched exactly and both dates are ignored; without one, the claim period must be one of the months from `from_date` to `to_date`, both months included and counted whole, with reversed dates swapped. A null claim period is compared as empty text. In every other case, including the default of no `filter_by` and any other table such as Journal Entry, the posting date must lie between `from_date` and `to_date`.

**Conditions**

- Both the filter mode and table must qualify.
- An explicit truthy period takes precedence over the range.

**Edge cases**

- Documents whose claim period is empty or Deferred never match a month filter, whatever their posting date.
- In claim-period mode without `return_period`, a missing date is read as today.
- The function adds no document status condition; the caller's query must do that.

**Porting notes**

- Neither of the two callers passes `return_period`, so they always use the month range.

**Evidence** [itc_claim.py L32–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L33) `<module>`; [itc_claim.py L159–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L159-L187) `apply_period_filter`; [__init__.py L1467–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1467-L1479) `get_periods_between_dates`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [gstr3b_inward_data.py L236–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L236-L243) `GSTR3BInwardQuery.apply_itc_period_filter`; [summary_of_itc_availed.py L117–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/summary_of_itc_availed/summary_of_itc_availed.py#L117-L124) `ITCAvailedData.apply_itc_period_filter`

**Tests cited** `TestITCClaim.test_apply_period_filter_uses_full_itc_period_range`, `TestITCClaim.test_apply_period_filter_uses_explicit_return_period`, `TestITCClaim.test_get_periods_between_date`, `TestITCClaim.test_get_periods_between_date_reversed`, `TestITCClaim.test_get_periods_between_date_same_month`

---

<a id="i-gstr2-reco-029"></a>

### I-GSTR2-RECO-029 · Prioritize filing protection and IMS decisions

`state` · trigger `called-by:set_or_validate_itc_claim_period, set_itc_claim_period_on_match, set_itc_claim_period_on_ims_action` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

The claim period of a book document is decided in this order. If a set of filed months is supplied and the document's current non-empty `itc_claim_period` is in it, no change is made, even on a rejection. Otherwise an explicit IMS action of Rejected or Pending gives Deferred. An action of Accepted or No Action, when an IMS period is supplied, gives that period. Failing these, a matched inward record whose `ims_action` is Rejected or Pending gives Deferred, and anything left takes the default of [I-GSTR2-RECO-030](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-030).

**Conditions**

- Filing protection requires both a populated set and an existing filed value.
- An accepting decision needs an IMS month to override the matched record.

**Steps**

1. Protect the current filing.
2. Apply an explicit action.
3. Check the matched portal action.

**Edge cases**

- Only the current period is protected: the supplied IMS period is written even if that month is itself filed or earlier than the posting month.
- The IMS action path passes no inward record, so Accepted or No Action without an IMS period sets the posting month.
- In bulk recalculation an unfiled value chosen by the user, including Deferred, has no protection: a reconciliation match, or an Accepted or No Action decision, recalculates it.

**Evidence** [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L256–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L256-L280) `_calculate_itc_claim_period`; [itc_claim.py L106–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L106-L110) `set_itc_claim_period_on_ims_action`; [itc_claim.py L73–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L73-L76) `set_itc_claim_period_on_match`; [itc_claim.py L45–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L45-L46) `set_or_validate_itc_claim_period`; [itc_claim.py L281–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L281-L288) `_calculate_itc_claim_period`

**Tests cited** `TestITCClaim.test_calc_skip_when_current_period_filed`, `TestITCClaim.test_calc_ims_rejected`, `TestITCClaim.test_calc_ims_pending`, `TestITCClaim.test_calc_ims_accepted`, `TestITCClaim.test_calc_ims_no_action`, `TestITCClaim.test_calc_inward_supply_rejected`

---

<a id="i-gstr2-reco-030"></a>

### I-GSTR2-RECO-030 · Choose the later credit month

`calculation` · trigger `called-by:set_or_validate_itc_claim_period, set_itc_claim_period_on_match, set_itc_claim_period_on_ims_action` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

When neither filing protection nor an action decides ([I-GSTR2-RECO-029](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-029)), the default claim period is the month of the posting date. If a matched inward record has a GSTR-2B period (`return_period_2b`), the later of the two months is used. The month is not moved past filed months.

**Conditions**

- No earlier action or filing decision applies.
- A matched `return_period_2b` is required to move the result later.

**Edge cases**

- Defaulting on save and the IMS action path supply no inward record, so they give the posting month.
- A missing posting date is read as today.

**Formula**

Default credit month = chronological maximum of the posting month and any available statement month.

**Evidence** [itc_claim.py L278–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L278-L288) `_calculate_itc_claim_period`; [itc_claim.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L155-L156) `format_period`; [itc_claim.py L196–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L196-L197) `_max_period`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [itc_claim.py L45–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L45-L46) `set_or_validate_itc_claim_period`; [itc_claim.py L107–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L107-L107) `set_itc_claim_period_on_ims_action`

**Tests cited** `TestITCClaim.test_calc_2b_period_later_than_posting`, `TestITCClaim.test_calc_2b_period_earlier_than_posting`, `TestITCClaim.test_calc_unregistered_rcm`, `TestITCClaim.test_calc_no_inward_supply`, `TestITCClaim.test_calc_default_is_posting_period_even_if_filed`, `TestPurchaseReconciliationTool.test_itc_claim_period_posting_period_when_2b_earlier`

---

<a id="i-gstr2-reco-031"></a>

### I-GSTR2-RECO-031 · Recalculate on reconciliation

`state` · trigger `called-by:Reconciler.update_itc_claim_period, link_documents (manual match)` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Require book names, a mapping from inward names to book names and a supported type, defaulting to Purchase Invoice. Load book data and filed periods once per populated GSTIN, then inward name, statement period, IMS action and target fields by inward keys without requiring links. For each mapped book found calculate with its matching inward row if any and filed set or empty set. Group nonempty results into sets of names per period for audited reconciliation updates.

**Conditions**

- Both collections must be populated and the type supported.
- Skip unknown book names and empty calculation results.

**Steps**

1. Index purchases, filings and supplies.
2. Calculate a period for each resolved pair.
3. Write each nonempty period group.

**Edge cases**

- A book whose stored period is Deferred, or any other month whose return is not filed, is overwritten by the new result.
- A book whose current period is in the filed set keeps it.
- An inward record marked Rejected or Pending in IMS gives the result Deferred.

**Porting notes**

- Different mapped supplies can put one name in different period groups.

**Evidence** [itc_claim.py L32–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L33) `<module>`; [itc_claim.py L51–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L51-L78) `set_itc_claim_period_on_match`; [itc_claim.py L393–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L393-L412) `_fetch_inward_supply_data`; [itc_claim.py L369–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L369-L390) `_fetch_document_data`; [itc_claim.py L256–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L256-L288) `_calculate_itc_claim_period`; [purchase_reconciliation_utils.py L49–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L49-L53) `link_documents`

**Tests cited** `TestPurchaseReconciliationTool.test_itc_claim_period_on_reconciliation_match`, `TestPurchaseReconciliationTool.test_itc_claim_period_deferred_on_rejected_ims`, `TestPurchaseReconciliationTool.test_itc_claim_period_deferred_on_pending_ims`, `TestPurchaseReconciliationTool.test_itc_claim_period_no_change_when_filed`

---

<a id="i-gstr2-reco-032"></a>

### I-GSTR2-RECO-032 · Recalculate on IMS decisions

`state` · trigger `called-by:GSTInvoiceManagementSystem.update_action` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

The routine skips an empty selection, and a selection with no link to a supported book type with a populated book name. It groups the links by book type and loads the named books with posting date, company GSTIN and claim period, plus GST category and reverse charge for Purchase Invoice. For Rejected and Pending it considers only books whose claim period is set, not blank and not Deferred. A book whose current period is in its registration's filed set is left unchanged. Otherwise Rejected and Pending give Deferred; Accepted and No Action give the IMS tool's month when one is passed, and the posting month when none is. Nonempty results are written grouped by period and type with an audit comment.

**Conditions**

- At least one supported complete link exists.
- Only adverse actions restrict existing claim values.
- Only nonempty results are written.

**Steps**

1. Find supported links and group by type.
2. Filter the books for the chosen action.
3. Calculate one result per book and write grouped changes.

**Edge cases**

- The book fetch has no submission-status predicate.
- For an acceptance the passed month is used as it is, even when it is earlier than the posting month.
- Several inward records linked to one book give one update for it.

**Evidence** [itc_claim.py L32–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L34) `<module>`; [itc_claim.py L81–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L81-L112) `set_itc_claim_period_on_ims_action`; [itc_claim.py L369–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L369-L390) `_fetch_document_data`; [itc_claim.py L393–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L393-L412) `_fetch_inward_supply_data`; [itc_claim.py L256–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L256-L288) `_calculate_itc_claim_period`

**Tests cited** `TestGSTInvoiceManagementSystem.test_itc_claim_period_on_ims_action`, `TestGSTInvoiceManagementSystem.test_itc_claim_period_no_change_when_filed`

---

<a id="i-gstr2-reco-033"></a>

### I-GSTR2-RECO-033 · Audit bulk claim assignments

`state` · trigger `called-by:set_itc_claim_period_on_match, set_itc_claim_period_on_ims_action` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Bulk recalculation writes its results straight to the database. For each period it sets `itc_claim_period` on every named document and updates the modification stamp, without running document validation or hooks, so neither the format check nor the filed-month warning applies. It then adds one Info comment per document naming the period and the source, which is Reconciliation or IMS Action with the action in brackets. The comments are bulk inserted with random names of length 10, the session user as author and owner, one shared timestamp, and duplicates ignored. Nothing happens when there are no updates.

**Conditions**

- At least one period group exists.
- Insert only if comments were built.

**Steps**

1. Write all period groups directly.
2. Construct audit records.
3. Insert them together.

**Porting notes**

- A value equal to the stored one is still written and commented again on each run.

**Evidence** [itc_claim.py L327–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L327-L366) `_bulk_update`; [itc_claim.py L78–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L78-L78) `set_itc_claim_period_on_match`; [itc_claim.py L112–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L112-L112) `set_itc_claim_period_on_ims_action`; [database.py L958–973](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L958-L973) `Database.set_value`; [document.py L3804–3818](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3804-L3818) `bulk_insert`

**Tests cited** `TestPurchaseReconciliationTool.test_itc_claim_period_on_reconciliation_match`, `TestGSTInvoiceManagementSystem.test_itc_claim_period_on_ims_action`

---

<a id="i-gstr2-reco-034"></a>

### I-GSTR2-RECO-034 · Choose the registration name

`defaulting` · trigger `called-by:ReconciledData.update_fields, ReconciledData.guess_supplier, GSTR-2 export name columns` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

A registration contributes its legal name if populated. Otherwise the display lookup takes its trade name, which may itself be absent.

**Conditions**

- Trade name is a fallback only.

**Edge cases**

- A record with neither name yields nothing, leaving the caller to apply its own fallback.

**Evidence** [__init__.py L77–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L77-L79) `get_gstin_name`

**Tests cited** `TestPurchaseReconciliationTool.test_supplier_name_of_unbooked_invoice_is_the_supplier_title`

---

<a id="i-gstr2-reco-035"></a>

### I-GSTR2-RECO-035 · Request each supplier statement section

`integration` · trigger `called-by:download_gstr, GSTR2AAdapter.download (GST return export sync)` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

For every requested 2A period request B2B, B2BA, CDN, CDNA, ISD, IMPG, IMPGSEZ, ECOM, ECOMA, TDS and TCS in that order, mapping CDN and CDNA to CDNR and CDNRA. Initialize each payload with recipient GSTIN and period. Before each call send the session user cumulative API progress, period and whether its value equals the last period.

**Formula**

Progress percent = requests attempted × 100 divided by the product of period count and action count.

**Evidence** [__init__.py L82–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L82-L110) `download_gstr_2a`; [__init__.py L32–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L32-L44) `<module>`; [return_adapters.py L231–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L231-L232) `GSTR2AAdapter.download`

**Tests cited** `TestGSTR2a.test_download_gstr_2a`

---

<a id="i-gstr2-reco-036"></a>

### I-GSTR2-RECO-036 · Separate empty and queued 2A categories

`integration` · trigger `called-by:download_gstr, GSTR2AAdapter.download` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

First stage an empty-category log for `no_docs_found`. Otherwise a token stages a request log with the token and integer estimated retry minutes and excludes that category from this save. Otherwise skip a `not_applicable` response without a log. Accumulate successful data under lower-case action keys, write the staged logs only after processing the period and then save with the queued exclusions.

**Conditions**

- The response tests run in the stated precedence.
- Only pending categories enter the exclusion list.

**Edge cases**

- Inapplicable and empty categories are not excluded from the save, so their handlers run with no rows and delete the unfiled rows of that category and month (see [I-GSTR2-RECO-063](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-063)).
- The logs for empty and queued categories are written only after all categories of the month are fetched, so a later failure in the same month leaves none of them.

**Evidence** [__init__.py L109–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L109-L130) `download_gstr_2a`; [__init__.py L148–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L148-L158) `download_gstr_2a`; [__init__.py L96–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L96-L109) `download_gstr_2a`; [return_adapters.py L231–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L231-L232) `GSTR2AAdapter.download`

**Tests cited** `TestGSTR2a.test_queued_category_keeps_other_categories`

---

<a id="i-gstr2-reco-037"></a>

### I-GSTR2-RECO-037 · Abort incomplete 2A periods

`validation` · trigger `called-by:download_gstr, GSTR2AAdapter.download` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

After the special responses, an outstanding error or a missing or false-valued lower-case action block stops the period before it is saved. Only valid blocks contribute data.

**Conditions**

- The response was neither empty by status, queued nor inapplicable.

**Refused when**

- A remaining portal error identifies the failed category, GSTIN and period and requests a retry.
- An absent or empty action block reports an invalid portal answer and suggests retrying or seeking support.

**Edge cases**

- The refusal ends the whole run: months already saved stay processed, later months are not requested, and the queued notice and final progress event at the end of the run are not sent.

**Evidence** [__init__.py L128–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L128-L155) `download_gstr_2a`; [return_adapters.py L231–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L231-L232) `GSTR2AAdapter.download`

**Tests cited** `TestGSTR2a.test_failed_category_keeps_unfiled_documents`, `TestGSTR2a.test_failed_category_leaves_the_month_to_download`, `TestGSTR2a.test_portal_system_failure_keeps_saved_documents`

---

<a id="i-gstr2-reco-038"></a>

### I-GSTR2-RECO-038 · Track ungenerated 2B periods

`integration` · trigger `called-by:download_gstr, GSTR2BAdapter.download` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Request each period in sequence, sending session progress and a last-period flag based on value equality before fetching. When the portal reports `not_generated`, record a no-data result protected from repeat downloads if the corresponding return is portal-filed. Otherwise remember only the first such period for regeneration and continue.

**Conditions**

- Only an ungenerated response invokes the portal filing test.
- Only the first unfiled candidate fills the regeneration slot.

**Edge cases**

- No log is written for an ungenerated month whose return is not filed, so a later download asks for it again.
- Only one month per run is offered for regeneration.

**Formula**

Progress percent = attempted periods × 100 divided by requested periods.

**Evidence** [__init__.py L164–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L164-L201) `download_gstr_2b`; [return_adapters.py L245–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L245-L246) `GSTR2BAdapter.download`

**Tests cited** `TestGSTR2b.test_not_generated_period_with_3b_filed_is_not_regenerated`

---

<a id="i-gstr2-reco-039"></a>

### I-GSTR2-RECO-039 · Require portal filing evidence

`validation` · trigger `called-by:download_gstr_2b` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Accept a Filed GSTR3B log named by return type, period and GSTIN joined with hyphens when it has an acknowledgement number. Otherwise, only if enabled outside sandbox, resolve the company and refresh filing information for the period’s financial year with throwing disabled. Require a row with exactly the same return type and period and Filed status. Missing information counts as unfiled.

**Conditions**

- A missing acknowledgement triggers the refresh path only when permitted.

**Settings**

- GST Settings requires `enable_api` and `api_secret` or the site’s `ic_api_secret` as its credential. GST Settings `sandbox_mode` prevents refresh.

**Edge cases**

- Resolving the company requires read permission on Company (see [I-GSTR2-RECO-160](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-160) for the same party lookup).

**Evidence** [__init__.py L295–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L295-L314) `is_gstr_3b_filed_on_portal`; [setup_wizard.py L123–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L123-L124) `can_fetch_gstin_info`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `is_api_enabled`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `can_enable_api`

**Tests cited** `TestGSTR2b.test_not_generated_period_with_3b_filed_is_not_regenerated`

---

<a id="i-gstr2-reco-040"></a>

### I-GSTR2-RECO-040 · Record unavailable and queued 2B results

`integration` · trigger `called-by:download_gstr, GSTR2BAdapter.download` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

A no-documents response records the month as data not found, which does not block a later forced download. An inapplicable response records it as data not found and also sets the flag that prevents another download. A queued response records the portal request identifier and the retry delay in minutes and marks that a consolidated notice is due. Each of these branches moves on to the next month without saving transactions, so stored rows of that month are left as they are.

**Conditions**

- The response indicates no documents, inapplicability or a queue.

**Evidence** [__init__.py L202–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L202-L226) `download_gstr_2b`; [return_adapters.py L245–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L245-L246) `GSTR2BAdapter.download`

---

<a id="i-gstr2-reco-041"></a>

### I-GSTR2-RECO-041 · Report a failed 2B month immediately

`integration` · trigger `called-by:download_gstr, GSTR2BAdapter.download` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

When a request is before cutoff, send an orange session alert identifying the period and advising later download. For any other remaining error send a red failure notification with GSTIN, period and portal explanation. In both cases skip the save and continue to later months.

**Conditions**

- An unhandled error remains after the earlier response branches.

**Refused when**

- A premature request cannot provide that month and asks the user to try later.
- Other portal errors prevent that month’s import and expose the portal reason.

**Edge cases**

- No import log is written for either failure, so the month stays pending.

**Evidence** [__init__.py L228–256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L228-L256) `download_gstr_2b`; [return_adapters.py L245–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L245-L246) `GSTR2BAdapter.download`

**Tests cited** `TestGSTR2b.test_unhandled_portal_answer_is_reported_not_skipped`

---

<a id="i-gstr2-reco-042"></a>

### I-GSTR2-RECO-042 · Assemble every 2B part before saving

`integration` · trigger `called-by:download_gstr, GSTR2BAdapter.download` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

A successful response with a truthy file count requests files from one through that count in order. Recursively combine dictionaries, append lists and add numeric pairs. Keep an existing value on incoming null, otherwise copy new or replacement values. Save the combined data once, or use the original response unchanged when no count exists.

**Conditions**

- A multipart download requires response data and a truthy `fc`.
- Every part must carry data.

**Steps**

1. Fetch in numerical order.
2. Fold each part into the accumulated payload.
3. Save only after the last part.

**Refused when**

- A missing part aborts before saving and identifies the file position, count, registration and month for retry.

**Edge cases**

- When parts are used, the first response is discarded and only the combined part data is saved, so the registration check of the save step relies on the parts.
- Each part is tested only for data; its error type is not examined.
- Numbers that appear under the same key in two parts are added together, whatever they mean.
- A missing part ends the whole run, so later months are not requested.

**Evidence** [__init__.py L258–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L258-L276) `download_gstr_2b`; [__init__.py L1192–1212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1192-L1212) `merge_dicts`; [return_adapters.py L245–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L245-L246) `GSTR2BAdapter.download`

**Tests cited** `TestGSTR2b.test_multi_file_download_keeps_every_files_invoices`, `TestMultiFileRawMerge.test_docs_concat_summary_comes_with_the_first_file`

---

<a id="i-gstr2-reco-043"></a>

### I-GSTR2-RECO-043 · Finish download progress and prompt regeneration

`automation` · trigger `called-by:download_gstr, GSTR2AAdapter.download, GSTR2BAdapter.download` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

After either return download, notify the session user once if requests were queued, explaining automatic retries and tracking. If the last period lacked data, send final transaction progress of 100 percent for it with the last flag. For 2B then emit a regeneration event with registration and the remembered candidate if any.

**Conditions**

- Each notice depends independently on queued work, the last period lacking data or a regeneration candidate.

**Edge cases**

- The loops expect at least one period because the final check uses variables initialized inside the loop.
- Only the last month of the run decides whether the final progress event is sent.

**Evidence** [__init__.py L157–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L157-L161) `download_gstr_2a`; [__init__.py L278–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L278-L292) `download_gstr_2b`; [__init__.py L526–538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L526-L538) `publish_2a_2b_queued_message`; [__init__.py L560–574](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L560-L574) `end_transaction_progress`; [__init__.py L89–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L89-L93) `download_gstr_2a`; [__init__.py L171–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L171-L174) `download_gstr_2b`; [return_adapters.py L231–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L231-L232) `GSTR2AAdapter.download`; [return_adapters.py L245–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L245-L246) `GSTR2BAdapter.download`

**Tests cited** `TestGSTR2b.test_unhandled_portal_answer_is_reported_not_skipped`

---

<a id="i-gstr2-reco-044"></a>

### I-GSTR2-RECO-044 · Collect IMS categories

`integration` · trigger `called-by:download_invoices, download_and_upload_ims_invoices` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

The IMS download requests B2B, B2BA, CN, CNA, DN and DNA, which map to the categories B2B, B2BA, B2BCN, B2BCNA, B2BDN and B2BDNA. A no-documents response is skipped. A response with a token is logged as a queued IMS category for period ALL with the token and the integer retry minutes. Every other response is taken as data under its lower-case category. The collection is saved with no period, and then the IMS return log is created. When anything was queued the user is told to await the retry, with advice to upload again when `for_upload` is true. A completion message is sent when at least one category was taken as data, and the routine returns whether any category was queued.

**Conditions**

- No-document responses take precedence over tokens.
- Any other untokenized response counts toward completion.

**Steps**

1. Request and classify sections.
2. Save the available collection and establish the log.
3. Signal queued and completed outcomes separately.

**Edge cases**

- Both completion and queued messages can fire in the same run.
- When every category has no documents, no completion message is sent.
- Any other portal error type is not tested here: the category is treated as data, and if the response has no list the category is handled as empty (see [I-GSTR2-RECO-285](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-285)).

**Evidence** [__init__.py L317–360](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L317-L360) `download_ims_invoices`; [__init__.py L54–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L54-L61) `<module>`; [__init__.py L541–557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L541-L557) `publish_ims_queued_message`

---

<a id="i-gstr2-reco-045"></a>

### I-GSTR2-RECO-045 · Detect a sales return masquerading as 2A

`validation` · trigger `called-by:PurchaseReconciliationTool.get_return_period_from_file` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Treat top-level exp, b2cl, b2cs, nil, cdnr, cdnur, at, txpd, hsn, `doc_issue`, supeco, `sec_sum`, `fil_dt`, `filing_typ`, gt or `cur_gt` as sales-return evidence. Otherwise inspect b2b and b2ba supplier lists and classify as sales if any supplier lacks the `cfs` key. Empty lists alone do not qualify.

**Conditions**

- A single matching key or a single supplier missing filing status suffices.

**Evidence** [__init__.py L363–372](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L363-L372) `is_gstr_1_file`; [__init__.py L46–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L46-L52) `<module>`; [gstr1.py L219–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L233) `<module>`; [gstr2.py L89–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L89-L94) `<module>`

**Tests cited** `TestPurchaseReconciliationTool.test_upload_is_saved_under_the_gstin_and_month_in_the_file`

---

<a id="i-gstr2-reco-046"></a>

### I-GSTR2-RECO-046 · Validate the 2A envelope

`validation` · trigger `called-by:download_gstr_2a, upload_gstr, _download_gstr_2a (queued file), clear_gstr_2a_category` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Before storing a statement require a nonempty payload whose GSTIN and `fp` exactly equal the requested registration and period. Only a matching envelope can proceed.

**Conditions**

- The data, registration and period checks must all succeed.

**Refused when**

- A missing payload or either mismatch reports invalid portal data and advises retry or support.

**Evidence** [__init__.py L375–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L375-L385) `save_gstr_2a`; [purchase_reconciliation_tool.py L138–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L138-L141) `PurchaseReconciliationTool.upload_gstr`; [__init__.py L513–518](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L513-L518) `_download_gstr_2a`; [__init__.py L521–523](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L521-L523) `clear_gstr_2a_category`

**Tests cited** `TestPurchaseReconciliationTool.test_upload_is_saved_under_the_gstin_and_month_in_the_file`

---

<a id="i-gstr2-reco-047"></a>

### I-GSTR2-RECO-047 · Keep raw 2A keys intact

`integration` · trigger `called-by:save_gstr_2a (portal download, file upload, queued file, category clear)` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Take a shallow copy before normalizing the working payload. Translate excluded categories to lower-case action keys, falling back to lower-case category values. For each action key present create a category log and move its data to the lower-case category key. Store the original data with the exclusion keys preserved and process the normalized data with the same skipped categories.

**Conditions**

- Only present action keys create successful import logs.

**Steps**

1. Snapshot the original keys.
2. Log and rename received sections.
3. Store the snapshot then import.

**Edge cases**

- A category absent from the payload and not excluded, for example in a partial uploaded file, is processed as empty, so its unfiled rows for the month are deleted (see [I-GSTR2-RECO-063](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-063)).
- An excluded category keeps its previously stored raw section only when the new payload lacks that key.

**Evidence** [__init__.py L386–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L386-L400) `save_gstr_2a`; [__init__.py L32–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L32-L44) `<module>`

**Tests cited** `TestGSTR2a.test_raw_stored_before_rename`, `TestGSTR2a.test_queued_category_keeps_other_categories`

---

<a id="i-gstr2-reco-048"></a>

### I-GSTR2-RECO-048 · Validate the 2B envelope

`validation` · trigger `called-by:download_gstr_2b, upload_gstr, _download_queued_request (queued file)` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Unwrap the response data and require a nonempty block with the requested GSTIN. This check does not compare a period in the payload.

**Conditions**

- Both content and registration must match expectations.

**Refused when**

- Missing content or a different GSTIN reports invalid portal data and requests a retry or support.

**Edge cases**

- The caller must provide a response object exposing its data attribute.

**Evidence** [__init__.py L403–414](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L403-L414) `save_gstr_2b`; [purchase_reconciliation_tool.py L143–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L143-L144) `PurchaseReconciliationTool.upload_gstr`; [gstr_utils.py L137–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L137-L142) `_download_queued_request`

**Tests cited** `TestPurchaseReconciliationTool.test_upload_is_saved_under_the_gstin_and_month_in_the_file`

---

<a id="i-gstr2-reco-049"></a>

### I-GSTR2-RECO-049 · Persist the 2B snapshot

`integration` · trigger `called-by:download_gstr_2b, upload_gstr, _download_queued_request` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence medium

Store a copy under the supplied period, then create the import log. Pass `docdata`, `docRejdata` and `gendt` as documents, rejected documents and generation date, then refresh import history for the period.

**Steps**

1. Store raw data.
2. Log the month.
3. Import both document sets and update history.

**Edge cases**

- The document block has no explicit empty dictionary fallback at this call.
- The month log is written without flags or request identifier, which resets an earlier data-not-found, no-redownload or queued state for that month.
- A payload without a document map fails when the categories are read.

**Open questions**

- Does every accepted empty statement include a document map, even if it has no categories?

**Evidence** [__init__.py L415–426](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L415-L426) `save_gstr_2b`; [gstr_import_log.py L40–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L40-L43) `create_import_log`; [__init__.py L451–465](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L451-L465) `save_gstr`

**Tests cited** `TestGSTR2b.test_multi_file_download_keeps_every_files_invoices`

---

<a id="i-gstr2-reco-050"></a>

### I-GSTR2-RECO-050 · Dispatch even absent sections

`automation` · trigger `called-by:save_gstr_2a, save_gstr_2b, save_ims_invoices` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

IMS saving uses the same dispatcher as both returns. Resolve the company by GSTIN and traverse the category enumeration, skipping excluded categories and those without a handler for the return. Instantiate each handler with company, GSTIN, period, category and generation date and supply the lower-case document and rejection blocks, defaulting missing rejection data to an empty map. Add returned counts with missing treated as zero. If no records were created and a period exists, emit 100 percent transaction progress.

**Conditions**

- Only supported, nonexcluded categories run.
- An absent category in a populated map is still passed to its handler.
- The final event requires a period and a zero total.

**Edge cases**

- A null main map cannot support the category lookup.
- Because every supported category is run, one that the payload does not contain is processed as an empty list, with the removals that the return type applies to an empty list.

**Evidence** [__init__.py L429–430](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L429-L430) `save_ims_invoices`; [__init__.py L433–471](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L433-L471) `save_gstr`; [__init__.py L474–475](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L474-L475) `get_data_handler`; [__init__.py L64–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L64-L68) `<module>`; [gstr.py L151–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L151-L152) `GSTR.get_data_handler`; [gstr2.py L6–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L6-L27) `<module>`

**Tests cited** `TestEmptyPeriodProgress.test_month_with_nothing_to_save_still_reports_done`

---

<a id="i-gstr2-reco-051"></a>

### I-GSTR2-RECO-051 · Repair earlier 2A availability

`state` · trigger `called-by:save_gstr_2b` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Find distinct supplier-period and classification pairs for inward records with the given recipient and 2B period membership. Clear `data_not_found` only for matching 2A import logs of that GSTIN currently flagged as empty. Stop without writing when there are no pairs or no matching logs.

**Conditions**

- Recipient, statement period membership, supplier period and category must qualify.
- Only flagged 2A logs change.

**Porting notes**

- The caller passes a single period to a membership filter.

**Evidence** [__init__.py L478–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L478-L510) `update_import_history`; [__init__.py L426–426](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L426-L426) `save_gstr_2b`; [__init__.py L403–405](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L403-L405) `save_gstr_2b`

---

<a id="i-gstr2-reco-052"></a>

### I-GSTR2-RECO-052 · Retry queued downloads

`automation` · trigger `scheduler:every five minutes` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Every five minutes the shared scheduler loads import logs with request IDs and enqueues one deduplicated long job per log, stopping scheduled work when none exist. Fetch by period and request ID with the IMS or returns API. Leave queued responses alone, log empty results and additionally clear only the named 2A category for an empty 2A response. Other errors delete the log. Success clears the request ID and dispatches to the return saver, with 2A filling GSTIN and period and excluding every unreceived category.

**Conditions**

- An outstanding request identifier is required.
- Only a no-documents 2A response invokes a category clear.

**Refused when**

- A download exception issues log deletion then propagates the underlying error.
- Other nonqueued portal failures drop the request log without saving data.

**Edge cases**

- The stored retry time is read with each log but is not compared with the current time, so a queued request is polled on every run.
- For an IMS file the handlers of the other categories run with no rows (see [I-GSTR2-RECO-285](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-285)).

**Evidence** [__init__.py L513–518](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L513-L518) `_download_gstr_2a`; [__init__.py L521–523](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L521-L523) `clear_gstr_2a_category`; [gstr_utils.py L100–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L100-L125) `download_queued_request`; [gstr_utils.py L128–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L128-L182) `_download_queued_request`; [hooks.py L504–508](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L508) `<module>`; [__init__.py L451–464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L451-L464) `save_gstr`

**Tests cited** `TestGSTR2a.test_queued_category_keeps_other_categories`

---

<a id="i-gstr2-reco-053"></a>

### I-GSTR2-RECO-053 · Ask the portal to regenerate 2B

`integration` · trigger `api:india_compliance.gst_india.utils.gstr_2.__init__.regenerate_gstr_2b` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

After the inward-supply GSTIN guard and permission check for the supplied document type, request regeneration for the given GSTIN and period and return the API response. The OTP wrapper returns challenge and invalid-code responses to the caller and propagates unrelated exceptions.

**Conditions**

- Registration access and supplied document type permission are required.

**Refused when**

- Insufficient access blocks the method with a permission error.
- A validation failure replaces the last message with the underlying error under a period-specific regeneration failure.

**Evidence** [__init__.py L577–589](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L577-L589) `regenerate_gstr_2b`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`

---

<a id="i-gstr2-reco-054"></a>

### I-GSTR2-RECO-054 · Poll regeneration by reference

`integration` · trigger `api:india_compliance.gst_india.utils.gstr_2.__init__.check_regenerate_status` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Check registration access for inward supplies and permission for the supplied document type before inspecting the reference. Return nothing for a blank reference, otherwise return the portal generation status for that registration and reference.

**Conditions**

- Both access checks must pass and a reference must exist to poll.

**Refused when**

- Missing access raises a permission error.
- A portal validation error replaces the last message with its reason identified as regeneration failure.

**Evidence** [__init__.py L592–606](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L592-L606) `check_regenerate_status`

---

<a id="i-gstr2-reco-055"></a>

### I-GSTR2-RECO-055 · Decode portal fields and dates

`integration` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Mapped fields absent from a record and unrecognized lookup codes yield null unless the mapping has an explicit fallback key. Convert a populated abbreviated month and two-digit year to MMYYYY, leaving false values unchanged. Amendment details overlay the specified original fields and parse the original date day first. The date parser returns nothing for blanks, otherwise parses with the requested day preference, converts Kolkata time to system time if different and removes timezone metadata.

**Conditions**

- Only nonblank dates are parsed.
- Timezone conversion requires different system and Indian zones.

**Refused when**

- A parse failure propagates its parser error unless throwing was disabled.

**Edge cases**

- Every listed field that the portal omits is written as null when the record is updated, so a re-import clears a stale stored value.
- On a system whose time zone is behind India, a date without a time is read as midnight in India and converted to the previous calendar day, so stored bill, filing and cancellation dates move back one day.

**Evidence** [gstr.py L14–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L14-L23) `get_mapped_value`; [gstr.py L26–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L26-L28) `to_period`; [gstr.py L31–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L31-L36) `add_original_details`; [steps.py L23–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L23-L25) `take`; [steps.py L63–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L63-L67) `decode`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `parse_datetime`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [gstr.py L6–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L6-L12) `<module>`; [gst_inward_supply.py L51–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L51-L52) `create_inward_supply`

**Tests cited** `TestGSTR2a.test_blanks_from_the_portal`

---

<a id="i-gstr2-reco-056"></a>

### I-GSTR2-RECO-056 · Run a category refresh

`automation` · trigger `called-by:save_gstr` · applies to GST Inward Supply · India-specific · confidence high

Initialize category context and download metadata and snapshot existing names before importing. Use an empty list for missing rejections. With no suppliers run missing-record handling immediately and return zero. Otherwise materialize transactions, update supplier registrations, upsert each inward record and report progress to the session user, removing saved names from the snapshot. Settle leftovers and return the transaction count.

**Conditions**

- Supplier absence takes the cleanup-only path.
- Each saved transaction emits progress for its period.

**Steps**

1. Collect prior names.
2. Build rows and refresh registrations.
3. Save and report progress.
4. Resolve missing names.

**Formula**

Category completion percent = saved count × 100 divided by category transaction count.

**Evidence** [gstr.py L46–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L46-L52) `GSTR.__init__`; [gstr.py L54–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L54-L55) `GSTR.setup`; [gstr.py L57–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L57-L87) `GSTR.create_transactions`

**Tests cited** `TestGSTR2a.test_download_gstr_2a`, `TestEmptyPeriodProgress.test_month_with_nothing_to_save_still_reports_done`

---

<a id="i-gstr2-reco-057"></a>

### I-GSTR2-RECO-057 · Expand supplier sections

`data-model` · trigger `called-by:GSTR.create_transactions` · applies to GST Inward Supply · India-specific · confidence high

Flat sections transform each record directly. For nested sections iterate each supplier’s document list or an empty list and overlay document details on supplier details. Use `inv` for B2B and ECOM families, `nt` for notes and `doclist` for ISD. Imports are flat except 2B IMPGSEZ under `boe`, and TDS and TCS exist only as flat 2A records. Only invoice and note families request items. Attach company, recipient GSTIN, classification, download attributes and items, with empty base metadata and no base cleanup or registration effects.

**Conditions**

- Nesting depends on a configured list key.
- Only sections marked for items extract them.

**Evidence** [gstr.py L89–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L89-L95) `GSTR.get_all_transactions`; [gstr.py L97–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L97-L103) `GSTR.read_suppliers`; [gstr.py L105–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L105-L114) `GSTR.get_transaction`; [gstr.py L120–121](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L120-L121) `GSTR.get_supplier_details`; [gstr.py L123–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L123-L124) `GSTR.get_items`; [gstr.py L141–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L141-L142) `GSTR.get_download_details`; [gstr.py L144–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L144-L145) `GSTR.handle_missing_transactions`; [gstr.py L147–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L147-L148) `GSTR.update_gstins`; [__init__.py L12–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/__init__.py#L12-L39) `<module>`; [gstr2.py L99–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L99-L102) `<module>`; [gstr2.py L187–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L187-L191) `<module>`

---

<a id="i-gstr2-reco-058"></a>

### I-GSTR2-RECO-058 · Replace totals with item sums

`calculation` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

When items are nonempty independently overwrite the invoice taxable value and each of IGST, CGST, SGST and cess with the sum of truthy corresponding item values. Empty sums become zero. With no items leave header amounts untouched. This step performs no rounding or currency conversion.

**Conditions**

- The transaction has at least one item.

**Formula**

Each header component equals the sum of all nonblank nonzero item components of the same kind.

**Evidence** [gstr.py L18–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L18-L19) `<module>`; [gstr.py L105–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L105-L118) `GSTR.get_transaction`; [steps.py L83–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L83-L88) `set_item_totals`

**Tests cited** `TestGSTR2a.test_gstr2a_b2b`, `TestGSTR2b.test_gstr2b_b2b`, `TestGSTR2b.test_gstr2b_b2b`

---

<a id="i-gstr2-reco-059"></a>

### I-GSTR2-RECO-059 · Scope prior rows for cleanup

`validation` · trigger `called-by:GSTR.create_transactions` · applies to GST Inward Supply · India-specific · confidence high

Select inward names matching recipient GSTIN, category and the return handler’s additional predicate. Index each by its name. The base class cannot choose the additional filter.

**Conditions**

- The handler must implement an existing-record filter.

**Refused when**

- Calling the base filter raises an unimplemented-operation exception without a user message.

**Evidence** [gstr.py L126–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L126-L136) `GSTR.get_existing_transaction`; [gstr.py L138–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L138-L139) `GSTR.get_existing_transaction_filter`

**Tests cited** `TestGSTR2a.test_another_gstins_download_keeps_unfiled_documents`

---

<a id="i-gstr2-reco-060"></a>

### I-GSTR2-RECO-060 · Read a 2A supplier

`integration` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Start with empty registration and cancellation collections and flag records as downloaded from 2A. Read `ctin` as supplier GSTIN, translate `cfs3b` from Y or N to one or zero, parse `fldtr1` and `dtcancel` as filing and cancellation dates with default date ordering, and convert `flprdr1` to a supplier period. Collect the resulting registration details.

**Edge cases**

- The 2A supplier block supplies no supplier name, so 2A rows are stored without one.
- These supplier fields apply only to the sections nested under a supplier; flat import, TDS and TCS records do not receive them.

**Evidence** [gstr_2a.py L35–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L35-L38) `GSTR2a.setup`; [gstr_2a.py L40–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L40-L49) `GSTR2a.get_supplier_details`; [gstr_2a.py L14–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L14-L20) `<module>`; [gstr_2a.py L82–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L82-L83) `GSTR2a.get_download_details`; [gstr2.py L89–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L89-L97) `<module>`; [gstr2.py L253–254](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L253-L254) `<module>`; [gstr.py L89–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L89-L95) `GSTR.get_all_transactions`

**Tests cited** `TestGSTR2a.test_gstr2a_b2b`, `TestGSTR2a.test_blanks_from_the_portal`

---

<a id="i-gstr2-reco-061"></a>

### I-GSTR2-RECO-061 · Extract nested 2A amounts

`integration` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Read each `itms` row’s `num`, defaulting an absent number to zero. From `itm_det` or an absent-key empty map read `rt`, `txval`, `iamt`, `camt`, `samt` and `csamt` as rate, taxable value, IGST, CGST, SGST and cess. A missing item list yields no children.

**Evidence** [gstr_2a.py L51–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L51-L59) `GSTR2a.get_items`; [gstr_2a.py L22–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L22-L29) `<module>`; [gstr2.py L152–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L152-L161) `<module>`

**Tests cited** `TestGSTR2a.test_gstr2a_b2b`

---

<a id="i-gstr2-reco-062"></a>

### I-GSTR2-RECO-062 · Refresh registration and cancellation information

`state` · trigger `called-by:GSTR.create_transactions` · applies to GST Inward Supply · India-specific · confidence high

Collect distinct supplier registrations and keep only the first populated cancellation date per GSTIN. With any registrations, set their last update time to the current timestamp. If cancellations exist, set the date and Cancelled status only on corresponding GSTIN records whose status differs from Cancelled.

**Conditions**

- Any collected registration triggers the time update.
- A supplied cancellation date and noncancelled database status are required to change status.

**Evidence** [gstr_2a.py L61–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L61-L65) `GSTR2a.update_gstins_list`; [gstr_2a.py L85–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L85-L113) `GSTR2a.update_gstins`

**Tests cited** `TestGSTR2a.test_gstr2a_b2b`

---

<a id="i-gstr2-reco-063"></a>

### I-GSTR2-RECO-063 · Remove withdrawn 2A supplies

`state` · trigger `called-by:GSTR.create_transactions` · applies to GST Inward Supply · India-specific · confidence high

Delete remaining names after import, including on an empty category, only from the recipient and classification snapshot whose supplier period equals the requested period and whose `gstr_1_filled` is zero. Use document deletion with permissions bypassed. Filed rows and names refreshed in the import escape cleanup.

**Conditions**

- The name remains in the unfiled period snapshot.

**Edge cases**

- The selection does not look at which source created a row, so an unfiled row of the same month and category that came only from 2B or IMS is also deleted by a 2A import that does not contain it.
- Deleting a row that is linked to a book sets the book back to Unreconciled (see [I-GSTR2-RECO-009](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-009)).
- A category the portal reports as empty or inapplicable, or one absent from an uploaded file, is cleaned in the same way; a queued category is excluded.

**Evidence** [gstr_2a.py L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L67-L68) `GSTR2a.get_existing_transaction_filter`; [gstr_2a.py L70–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L70-L80) `GSTR2a.handle_missing_transactions`; [gstr.py L126–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L126-L136) `GSTR.get_existing_transaction`; [gstr.py L57–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L57-L65) `GSTR.create_transactions`; [gstr.py L84–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L84-L87) `GSTR.create_transactions`

**Tests cited** `TestGSTR2a.test_another_gstins_download_keeps_unfiled_documents`, `TestGSTR2a.test_failed_category_keeps_unfiled_documents`, `TestGSTR2a.test_queued_category_keeps_other_categories`

---

<a id="i-gstr2-reco-064"></a>

### I-GSTR2-RECO-064 · Record 2B supplier and provenance

`integration` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Use `ctin` and `trdnm` for supplier GSTIN and name and `supprd` unchanged for supplier period. Parse `supfildt` and the supplied generation date day first. Mark the record as downloaded from 2B and attach the requested statement period and parsed generation date.

**Evidence** [gstr_2b.py L16–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L16-L21) `<module>`; [gstr_2b.py L37–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L37-L41) `GSTR2b.get_supplier_details`; [gstr_2b.py L87–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L87-L92) `GSTR2b.get_download_details`; [gstr2.py L181–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L181-L185) `<module>`

**Tests cited** `TestGSTR2b.test_gstr2b_b2b`, `TestGSTR2b.test_gstr2b_b2b`, `TestGSTR2b.test_impg_return_period_persists_on_redownload`

---

<a id="i-gstr2-reco-065"></a>

### I-GSTR2-RECO-065 · Read flat 2B item amounts

`integration` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Map each `items` element directly from `num`, `rt`, `txval`, `igst`, `cgst`, `sgst` and `cess` to number, rate, taxable value and the respective taxes. A missing list becomes empty and even sections passed no items explicitly receive an empty list.

**Evidence** [gstr_2b.py L23–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L23-L31) `<module>`; [gstr_2b.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L43-L44) `GSTR2b.get_items`; [gstr_2b.py L46–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L46-L47) `GSTR2b.get_transaction`; [gstr2.py L241–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L241-L249) `<module>`

**Tests cited** `TestGSTR2b.test_gstr2b_b2b`, `TestGSTR2b.test_gstr2b_b2b`

---

<a id="i-gstr2-reco-066"></a>

### I-GSTR2-RECO-066 · Remove stale statement membership

`state` · trigger `called-by:GSTR.create_transactions` · applies to GST Inward Supply · India-specific · confidence high

For names left from the recipient, classification and requested 2B month, first transform the rejected rows. Then blank `return_period_2b` and clear `is_downloaded_from_2b` on every leftover, without deleting solely because it disappeared. With no leftovers skip both the update and rejection handling.

**Conditions**

- At least one prior name in the month remains unseen.

**Edge cases**

- The two fields are cleared by a direct table update, so no document events run, and any book link on the row stays.

**Evidence** [gstr_2b.py L49–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L49-L50) `GSTR2b.get_existing_transaction_filter`; [gstr_2b.py L52–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L52-L75) `GSTR2b.handle_missing_transactions`; [gstr.py L126–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L126-L136) `GSTR.get_existing_transaction`

**Tests cited** `TestGSTR2b.test_rejecting_one_isd_document_leaves_the_others`, `TestGSTR2b.test_isd_number_reported_as_eligible_and_ineligible_settles_each_half_separately`, `TestGSTR2b.test_impg_return_period_persists_on_redownload`, `TestGSTR2b.test_same_bill_number_of_another_financial_year_is_settled_on_its_own`

---

<a id="i-gstr2-reco-067"></a>

### I-GSTR2-RECO-067 · Delete explicitly rejected 2B documents

`state` · trigger `called-by:GSTR.create_transactions` · applies to GST Inward Supply · India-specific · confidence high

When stale rows exist, look up each decoded rejected transaction by inward identity plus recipient GSTIN. Delete one found document bypassing permissions, skipping misses. The individual search is not constrained to the leftover names.

**Conditions**

- At least one stale name exists and the rejection lookup finds a record.

**Edge cases**

- Matching by identity can reach a different period.
- The identity used is bill number, fiscal year of the bill date, classification, supplier GSTIN and document type, with the further keys of [I-GSTR2-RECO-011](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-011).
- Deleting a linked row sets its book back to Unreconciled (see [I-GSTR2-RECO-009](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-009)).

**Evidence** [gstr_2b.py L61–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2b.py#L61-L85) `GSTR2b.handle_missing_transactions`; [gst_inward_supply.py L55–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L55-L82) `get_inward_supply_filters`; [gstr.py L57–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L57-L59) `GSTR.create_transactions`

**Tests cited** `TestGSTR2b.test_rejecting_one_isd_document_leaves_the_others`, `TestGSTR2b.test_isd_credit_note_sharing_the_invoice_number_is_its_own_row`, `TestGSTR2b.test_isd_number_reported_as_eligible_and_ineligible_settles_each_half_separately`, `TestGSTR2b.test_same_bill_number_of_another_financial_year_is_settled_on_its_own`, `TestGSTR2b.test_rejecting_an_amended_invoice_keeps_its_amendment`

---

<a id="i-gstr2-reco-068"></a>

### I-GSTR2-RECO-068 · Map 2A business and marketplace invoices

`integration` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

For B2B and ECOM invoices read `inum`, `idt` and `val` as bill number, day-first date and document value and mark Invoice. Decode `inv_typ` as R regular, SEZWP paid SEZ, SEZWOP unpaid SEZ, DE deemed export or CBW intra-state IGST. Decode `pos` to the state label, `aspd` to the other period, `atyp` as R receiver change, N number change or D other change, and `rchrg` as Y or N to one or zero. Keep `diff_percent` of 1 or 0.65 and default null to 1. Capture `srctyp`, `irn` and day-first `irngendate`. Amendments add `oinum` and `oidt` as original coordinates.

**Conditions**

- Only amended sections add original bill details.

**Evidence** [b2b.py L21–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/b2b.py#L21-L55) `get_invoice_details_2a`; [b2b.py L58–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/b2b.py#L58-L59) `get_amended_invoice_details_2a`; [__init__.py L13–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/__init__.py#L13-L24) `<module>`; [gstr2.py L99–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L99-L116) `<module>`; [gstr2.py L253–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L253-L265) `<module>`; [__init__.py L69–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L69-L75) `<module>`

**Tests cited** `TestGSTR2a.test_gstr2a_b2b`, `TestGSTR2a.test_gstr2a_b2ba`, `TestGSTR2a.test_gstr2a_ecom`, `TestGSTR2a.test_gstr2a_ecoma`

---

<a id="i-gstr2-reco-069"></a>

### I-GSTR2-RECO-069 · Map 2B business and marketplace invoices

`integration` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

For B2B and ECOM set Invoice and take `inum`, day-first `dt`, `val`, `txval` and the four direct tax amounts. Decode `typ` using the supply map, `pos` using states, `rev` as Y or N to one or zero and `diffprcnt` as 1 or 0.65 with null becoming 1. Take `srctyp`, `irn` and day-first `irngendate`. Decode `itcavl` as Y Yes, N No or T Temporary and `rsn` as P for supplier and supply state coinciding outside the recipient state or C for filing beyond the annual cutoff. Amendments include original `oinum` and `oidt`.

**Conditions**

- Only amended sections add original bill details.

**Evidence** [b2b.py L62–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/b2b.py#L62-L108) `get_invoice_details_2b`; [b2b.py L111–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/b2b.py#L111-L112) `get_amended_invoice_details_2b`; [__init__.py L28–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/__init__.py#L28-L39) `<module>`; [gstr2.py L187–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L187-L205) `<module>`; [gstr2.py L241–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L241-L265) `<module>`; [__init__.py L69–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L69-L75) `<module>`

**Tests cited** `TestGSTR2b.test_gstr2b_b2b`, `TestGSTR2b.test_gstr2b_b2ba`, `TestGSTR2b.test_gstr2b_b2b`, `TestGSTR2b.test_gstr2b_b2ba`, `TestGSTR2b.test_gstr2b_ecom`, `TestGSTR2b.test_gstr2b_ecoma`

---

<a id="i-gstr2-reco-070"></a>

### I-GSTR2-RECO-070 · Expand place codes

`data-model` · trigger `called-by:get_invoice_details_2a` · applies to GST Inward Supply · India-specific · confidence high

Map the two-character state number to the same number, a hyphen and the state name. The ordered codes from 01 through 38 correspond to Jammu and Kashmir, Himachal Pradesh, Punjab, Chandigarh, Uttarakhand, Haryana, Delhi, Rajasthan, Uttar Pradesh, Bihar, Sikkim, Arunachal Pradesh, Nagaland, Manipur, Mizoram, Tripura, Meghalaya, Assam, West Bengal, Jharkhand, Odisha, Chhattisgarh, Madhya Pradesh, Gujarat, an unused code, Dadra and Nagar Haveli and Daman and Diu, Maharashtra, an unused code, Karnataka, Goa, Lakshadweep Islands, Kerala, Tamil Nadu, Puducherry, Andaman and Nicobar Islands, Telangana, Andhra Pradesh and Ladakh. Codes 96 and 97 represent Other Countries and Other Territory respectively.

**Edge cases**

- A place code that is not in this list is stored blank.

**Evidence** [gstr.py L14–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L14-L16) `<module>`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`; [b2b.py L45–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/b2b.py#L45-L48) `get_invoice_details_2a`

---

<a id="i-gstr2-reco-071"></a>

### I-GSTR2-RECO-071 · Override invoice identity for 2A notes

`integration` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Start from invoice details and replace the number, type and date with `nt_num`, `ntty` and day-first `nt_dt`. C denotes Credit Note and D Debit Note. Amendments add original `ont_num` and `ont_dt` and reuse the current note code as original type.

**Conditions**

- Only amended notes populate the original fields.

**Evidence** [cdnr.py L14–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/cdnr.py#L14-L32) `get_note_details_2a`; [cdnr.py L35–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/cdnr.py#L35-L39) `get_amended_note_details_2a`; [gstr2.py L118–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L118-L123) `<module>`; [gstr2.py L255–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L255-L255) `<module>`

**Tests cited** `TestGSTR2a.test_gstr2a_cdn`, `TestGSTR2a.test_gstr2a_cdna`

---

<a id="i-gstr2-reco-072"></a>

### I-GSTR2-RECO-072 · Override invoice identity for 2B notes

`integration` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Keep the invoice transformation including its date but replace the bill number with `ntnum`. Use `typ` for C Credit Note or D Debit Note and `suptyp` for the supply classification. Amendments read original `ontnum`, `ontdt` and `onttyp` separately using the same note-type map.

**Conditions**

- Only amendments read original fields.

**Evidence** [cdnr.py L42–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/cdnr.py#L42-L62) `get_note_details_2b`; [cdnr.py L65–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/cdnr.py#L65-L69) `get_amended_note_details_2b`; [gstr2.py L192–212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L192-L212) `<module>`; [gstr2.py L255–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L255-L255) `<module>`

**Tests cited** `TestGSTR2b.test_gstr2b_cdnr`, `TestGSTR2b.test_gstr2b_cdnra`, `TestGSTR2b.test_gstr2b_cdnr`, `TestGSTR2b.test_gstr2b_cdnra`

---

<a id="i-gstr2-reco-073"></a>

### I-GSTR2-RECO-073 · Value imported goods

`calculation` · trigger `called-by:GSTR.get_all_transactions` · applies to GST Inward Supply · India-specific · confidence high

Set Bill of Entry and read number, day-first date, amendment flag and port from `benum`, `bedt`, `amd`, `portcd` in 2A or `boenum`, `boedt`, `isamd`, `portcode` in 2B. Map Y and N to one and zero. Sum `txval` with IGST and cess from `iamt` and `csamt` in 2A or `igst` and `cess` in 2B. The 2A SEZ variant adds supplier `sgstin` and `tdname`. The 2B variant always sets ITC availability to Yes.

**Conditions**

- SEZ supplier additions apply to the 2A SEZ handler.
- The credit default applies only in 2B.

**Formula**

Document value = taxable amount + IGST + cess, replacing each missing component with zero without explicit rounding.

**Evidence** [impg.py L10–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/impg.py#L10-L35) `get_entry_details_2a`; [impg.py L38–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/impg.py#L38-L42) `get_sez_entry_details_2a`; [impg.py L56–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/impg.py#L56-L66) `get_entry_details_2b`; [gstr2.py L134–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L134-L161) `<module>`; [gstr2.py L225–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L225-L253) `<module>`; [__init__.py L20–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/__init__.py#L20-L38) `<module>`

**Tests cited** `TestGSTR2a.test_gstr2a_impg`, `TestGSTR2a.test_gstr2a_impgsez`, `TestGSTR2b.test_gstr2b_impg`, `TestGSTR2b.test_gstr2b_impgsez`, `TestGSTR2b.test_gstr2b_impg`, `TestGSTR2b.test_gstr2b_impgsez`

---

<a id="i-gstr2-reco-074"></a>

### I-GSTR2-RECO-074 · Value 2A distributions

`calculation` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Read `isd_docty` as ISD Invoice for ISD or ISD Credit Note for ISDCN, `docnum` and day-first `docdt` as bill identity, `itc_elg` as Y Yes or N No and `aspd` as other period. Set the amendment flag from the presence of a truthy `atyp` before decoding its receiver, number or other change. Use `iamt`, `camt`, `samt` and `cess` for the four components.

**Conditions**

- A truthy amendment code sets the flag even before decoding.

**Edge cases**

- A document type, eligibility or amendment code that is not in its lookup table reads as empty; the amendment flag still follows the raw `atyp` value.

**Formula**

Document value = IGST + CGST + SGST + cess with each false amount treated as zero.

**Evidence** [isd.py L16–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/isd.py#L16-L46) `get_document_details_2a`; [gstr2.py L108–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L108-L130) `<module>`; [gstr2.py L157–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L157-L161) `<module>`; [gstr2.py L253–262](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L253-L262) `<module>`; [steps.py L63–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L63-L67) `<module>`

**Tests cited** `TestGSTR2a.test_gstr2a_isd`, `TestGSTR2a.test_gstr2a_isda`

---

<a id="i-gstr2-reco-075"></a>

### I-GSTR2-RECO-075 · Value 2B distributions

`calculation` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Use `doctyp` ISDI for ISD Invoice or ISDC for ISD Credit Note, `docnum` and day-first `docdt` as identity and `itcelg` Y or N for Yes or No. Sum the four direct tax amounts. For amendments add `odocnum`, `odocdt` and `odoctyp` with the same type mapping.

**Conditions**

- Original fields require the amended handler.

**Formula**

Document value = IGST + CGST + SGST + cess with missing components counted as zero.

**Evidence** [isd.py L49–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/isd.py#L49-L80) `get_document_details_2b`; [isd.py L83–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/isd.py#L83-L87) `get_amended_document_details_2b`; [gstr2.py L214–223](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L214-L223) `<module>`; [gstr2.py L246–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L246-L257) `<module>`

**Tests cited** `TestGSTR2b.test_gstr2b_isd`, `TestGSTR2b.test_gstr2b_isda`, `TestGSTR2b.test_gstr2b_isd`, `TestGSTR2b.test_gstr2b_isda`, `TestGSTR2b.test_gstr2b_isd_keeps_each_distribution_apart`

---

<a id="i-gstr2-reco-076"></a>

### I-GSTR2-RECO-076 · Capture deducted tax

`calculation` · trigger `called-by:GSTR.get_all_transactions` · applies to GST Inward Supply · India-specific · confidence high

For TDS the importer takes `gstin_deductor`, `deductor_name` and `month` as supplier GSTIN, supplier name and supplier period. It uses `amt_ded` as both the taxable value and the document value, and `iamt`, `camt` and `samt` as IGST, CGST and SGST.

**Edge cases**

- The month value is stored as the portal sends it, without the month conversion used for other supplier periods.
- No cess is read for TDS records, and they carry no bill number, bill date or document type.

**Formula**

Document value equals taxable value without adding the taxes.

**Evidence** [tds_tcs.py L7–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/tds_tcs.py#L7-L15) `<module>`; [tds_tcs.py L28–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/tds_tcs.py#L28-L32) `get_tds_details`; [gstr2.py L143–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L143-L161) `<module>`

**Tests cited** `TestGSTR2a.test_gstr2a_tds`, `TestGSTR2a.test_gstr2a_tds_tcs_across_periods`

---

<a id="i-gstr2-reco-077"></a>

### I-GSTR2-RECO-077 · Capture collector amounts

`integration` · trigger `called-by:GSTR.get_all_transactions` · applies to GST Inward Supply · India-specific · confidence high

For TCS use `etin` as supplier GSTIN, `tx_val` as taxable amount and `sup_val` as document value. Take `iamt`, `camt`, `samt` and `csamt` for IGST, CGST, SGST and cess. Use the request period as supplier period.

**Evidence** [tds_tcs.py L17–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/tds_tcs.py#L17-L25) `<module>`; [tds_tcs.py L35–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/tds_tcs.py#L35-L39) `get_tcs_details`; [gstr2.py L143–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L143-L161) `<module>`

**Tests cited** `TestGSTR2a.test_gstr2a_tcs`, `TestGSTR2a.test_gstr2a_tds_tcs_across_periods`

---

<a id="i-gstr2-reco-078"></a>

### I-GSTR2-RECO-078 · Route IMS documents

`data-model` · trigger `called-by:save_gstr` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Look up a handler by prefixing the category with IMS and derive the category back by removing that prefix. Missing handlers yield no class. B2B and B2BA are invoices under their own classification. B2BCN and B2BDN are credit and debit notes under CDNR, while B2BCNA and B2BDNA use CDNRA.

**Evidence** [ims.py L257–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L257-L258) `IMS.ims_category`; [ims.py L355–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L355-L356) `get_data_handler`; [ims.py L68–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L68-L75) `<module>`; [ims.py L103–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L103-L110) `IMS.convert_data_to_internal_format`

**Tests cited** `TestIMS.test_ims_b2b`, `TestIMS.test_ims_b2ba`, `TestIMS.test_ims_dn`, `TestIMS.test_ims_dna`, `TestIMS.test_ims_cn`, `TestIMS.test_ims_cna`

---

<a id="i-gstr2-reco-079"></a>

### I-GSTR2-RECO-079 · Replace an IMS category snapshot

`state` · trigger `called-by:save_gstr` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

At initialization retain names matching company GSTIN, classification and document type that came from IMS alone and have no filed supplier return. Before processing, blank the previous action and clear declaration upload flags for every row of that registration, class and type, without those source or filing restrictions. Convert and save each received invoice and remove its saved name from the snapshot. Delete every leftover document ignoring permissions, even when the incoming list is empty.

**Conditions**

- Deletion requires an unseen, unfiled IMS-only row with both statement flags off.
- Reset needs only the three identity predicates.

**Steps**

1. Snapshot deletable records.
2. Reset the baseline.
3. Upsert arrivals and delete leftovers.

**Edge cases**

- All six IMS category handlers run on every IMS save, including categories the input does not contain (see [I-GSTR2-RECO-285](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-285)).
- Deleting a linked row sets its book back to Unreconciled (see [I-GSTR2-RECO-009](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-009)).

**Porting notes**

- A partial category feed can reset a broader population than it replaces.

**Evidence** [ims.py L50–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L50-L53) `IMS.__init__`; [ims.py L55–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L55-L68) `IMS.create_transactions`; [ims.py L216–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L216-L233) `IMS.get_existing_transactions`; [ims.py L235–240](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L235-L240) `IMS.handle_missing_transactions`; [ims.py L242–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L242-L255) `IMS.reset_previous_ims_action`; [__init__.py L54–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L54-L61) `<module>`

**Tests cited** `TestIMS.test_same_bill_number_of_another_financial_year_is_settled_on_its_own`

---

<a id="i-gstr2-reco-080"></a>

### I-GSTR2-RECO-080 · Decode IMS invoice metadata

`integration` · trigger `called-by:IMS.create_transactions` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Merge category identity fields with common fields. Copy `stin`, `rtnprd`, `srcform`, `val`, `txval`, `iamt`, `camt`, `samt`, `cess` and remarks as supplier GSTIN, return period and form, document and taxable amounts, four tax heads and remarks. Stamp company, recipient and IMS origin, decode `inv_typ` and `pos` and map `action` A, R, P or N to the previous decision Accepted, Rejected, Pending or No Action. Permit pending only for `ispendactblocked` N. Treat every `srcfilstatus` except Not Filed as filed.

**Conditions**

- The pending switch requires exact N and the filing exception requires exact Not Filed.

**Edge cases**

- An absent filing status therefore counts as filed.

**Evidence** [ims.py L70–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L70-L76) `IMS.get_all_transactions`; [ims.py L95–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L95-L101) `IMS.get_transaction`; [ims.py L103–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L103-L123) `IMS.convert_data_to_internal_format`; [ims.py L32–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L32-L43) `<module>`; [ims.py L23–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L23-L64) `<module>`; [__init__.py L69–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L69-L78) `<module>`; [gstr.py L22–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L22-L23) `get_mapped_value`

**Tests cited** `TestIMS.test_ims_b2b`, `TestIMS.test_ims_cn`

---

<a id="i-gstr2-reco-081"></a>

### I-GSTR2-RECO-081 · Interpret declared reversals on download

`defaulting` · trigger `called-by:IMS.convert_data_to_internal_format` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Set reduction required, reduction blocked and remarks blocked independently only on Y in their respective indicators. For amended invoices, amended debit notes and both credit note classes, use the supplier tax for each absent or null declaration unless `itcRedReq` is N. Otherwise preserve the declared component as received, including zero.

**Conditions**

- The handler must emit declarations, the component must be null and the request indicator must differ from N to default.

**Edge cases**

- An omitted indicator can default the amount while leaving the required switch off.

**Evidence** [ims.py L120–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L120-L140) `IMS.convert_data_to_internal_format`; [ims.py L210–214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L210-L214) `IMS._declared_reversal`; [ims.py L46–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L46-L48) `<module>`; [ims.py L275–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L275-L276) `<module>`; [ims.py L314–315](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L314-L315) `<module>`; [ims.py L340–345](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L340-L345) `IMSB2BCNA.get_invoice_details`; [ims.py L56–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L56-L64) `<module>`

**Tests cited** `TestGSTInvoiceManagementSystem.test_download_declared_reversal`

---

<a id="i-gstr2-reco-082"></a>

### I-GSTR2-RECO-082 · Exchange invoice bill identity

`integration` · trigger `called-by:IMS.get_transaction` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

IMS invoices read `inum` and day-first `idt` and export those fields with a two-digit day, two-digit month and four-digit year separated by hyphens. Amendments mark the record amended and additionally exchange `oinum` and `oidt` as original number and date in the same formats.

**Conditions**

- Only the amended handler adds original fields.

**Evidence** [ims.py L261–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L261-L266) `IMSB2B.get_invoice_details`; [ims.py L268–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L268-L272) `IMSB2B.get_category_details`; [ims.py L278–287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L278-L287) `IMSB2BA.get_invoice_details`; [ims.py L289–297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L289-L297) `IMSB2BA.get_category_details`; [ims.py L23–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L23-L35) `<module>`

**Tests cited** `TestIMS.test_ims_b2b`, `TestIMS.test_ims_b2ba`

---

<a id="i-gstr2-reco-083"></a>

### I-GSTR2-RECO-083 · Exchange note identity

`integration` · trigger `called-by:IMS.get_transaction` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Both note types exchange bill number and date via `nt_num` and `nt_dt`, parsing day first and writing day-month-year with two-digit day and month and four-digit year. Amendments set the amendment flag and exchange original coordinates through `ont_num` and `ont_dt`. Their original type defaults to Debit Note and the credit subclass replaces it with Credit Note.

**Conditions**

- Only amended handlers carry original coordinates and type.

**Evidence** [ims.py L300–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L300-L305) `IMSB2BDN.get_invoice_details`; [ims.py L307–311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L307-L311) `IMSB2BDN.get_category_details`; [ims.py L317–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L317-L327) `IMSB2BDNA.get_invoice_details`; [ims.py L329–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L329-L337) `IMSB2BDNA.get_category_details`; [ims.py L345–352](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L345-L352) `IMSB2BCNA.get_invoice_details`; [ims.py L36–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L36-L40) `<module>`

**Tests cited** `TestIMS.test_ims_dn`, `TestIMS.test_ims_dna`, `TestIMS.test_ims_cn`, `TestIMS.test_ims_cna`

---

<a id="i-gstr2-reco-084"></a>

### I-GSTR2-RECO-084 · Convert signed amounts for portal submission

`calculation` · trigger `called-by:get_data_for_upload` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Replace taxable value, CGST, SGST, IGST and cess in the input row with their absolute float values. Forward the document value unchanged along with supplier GSTIN, return form and period, and reverse-map supply type and previous action. Use the second hyphen-separated part of the supply place as state name to recover its code. Send the current action code only when the decision differs from No Action, then apply declaration rules.

**Conditions**

- Only a nonreset decision emits the action key.

**Edge cases**

- A missing or unsplit place cannot supply the required state component.
- The absolute values replace the amounts in the row before the declaration test, so declared amounts are compared with unsigned supplier taxes. The declared amounts themselves are not made absolute here.

**Formula**

Uploaded amount per taxable or tax field = absolute value of its floating representation.

**Evidence** [ims.py L142–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L142-L167) `IMS.convert_data_to_gov_format`; [ims.py L28–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L28-L29) `<module>`; [ims.py L23–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L23-L54) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [__init__.py L69–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L69-L78) `<module>`

**Tests cited** `TestGSTInvoiceManagementSystem.test_data_for_upload`, `TestGSTInvoiceManagementSystem.test_credit_note_is_signed_on_screen_but_not_for_upload`, `TestGSTInvoiceManagementSystem.test_full_reversal_on_a_signed_credit_note_omits_declared_values`

---

<a id="i-gstr2-reco-085"></a>

### I-GSTR2-RECO-085 · Attach permitted remarks independently

`integration` · trigger `called-by:IMS.convert_data_to_gov_format` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

For Accepted, Rejected or Pending attach nonempty remarks unless the remarks block is active. A reset or blank remark sends no text. This test precedes and is independent of the reduction restrictions.

**Conditions**

- The action is Accepted, Rejected or Pending, remarks are populated and the remarks block is off.

**Evidence** [ims.py L169–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L169-L185) `IMS.set_itc_reduction`

**Tests cited** `TestGSTInvoiceManagementSystem.test_gov_format_itc_reduction`

---

<a id="i-gstr2-reco-086"></a>

### I-GSTR2-RECO-086 · Encode zero, partial and full reductions

`calculation` · trigger `called-by:IMS.convert_data_to_gov_format` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Only an Accepted decision on a declaration-emitting class with no reduction block can send a reduction. Convert the four declared heads to floats. If all zero send `itcRedReq` N and omit amounts. Otherwise send Y and include all four declarations only when any corresponding pair differs at two decimal places. Equal pairs omit the entire amount block.

**Conditions**

- The handler supports declarations, the action is Accepted and the block is off.
- Explicit amounts require a nonzero declaration and at least one rounded difference.

**Edge cases**

- The precision test does not round the values actually sent.

**Formula**

Partial reversal exists if any declared head converted with two-place precision differs from the corresponding supplier head at that precision.

**Evidence** [ims.py L178–208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L178-L208) `IMS.set_itc_reduction`; [ims.py L275–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L275-L276) `<module>`; [ims.py L314–315](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L314-L315) `<module>`; [ims.py L340–345](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L340-L345) `IMSB2BCNA.get_invoice_details`; [ims.py L56–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L56-L64) `<module>`; [ims.py L46–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L46-L48) `<module>`

**Tests cited** `TestGSTInvoiceManagementSystem.test_full_reversal_on_a_signed_credit_note_omits_declared_values`, `TestGSTInvoiceManagementSystem.test_gov_format_itc_reduction`

---

<a id="i-gstr2-reco-087"></a>

### I-GSTR2-RECO-087 · Exclude failed invoices from acknowledgement

`state` · trigger `called-by:update_previous_ims_action job after process_save_or_reset_ims` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

For each error supplier index each `inv` entry by `inum` joined with an underscore to `stin`. Convert uploaded rows to internal form and compare each bill number and supplier GSTIN pair to that set. Skip failures and update previous actions only for the remainder.

**Conditions**

- The uploaded pair is absent from the error set.

**Edge cases**

- No date participates in the error key.
- The previous action stored is the action code found in the uploaded row; a reset sends none and is stored as No Action (see [I-GSTR2-RECO-014](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-014)).
- Error entries are keyed by `inum` for every category, while notes are uploaded under `nt_num`; if the portal lists a failed note only by `nt_num`, it is not excluded and is acknowledged as uploaded.
- The update selects rows by inward identity without the company GSTIN.

**Open questions**

- The shape of the portal error report for credit and debit notes is not shown in the code or tests read.

**Evidence** [ims.py L78–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L78-L93) `IMS.update_previous_ims_action`; [ims.py L23–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L23-L40) `<module>`; [ims.py L117–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L117-L117) `IMS.convert_data_to_internal_format`; [ims.py L307–311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L307-L311) `IMSB2BDN.get_category_details`; [gst_inward_supply.py L118–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L118-L130) `update_previous_ims_action`

**Tests cited** `TestGSTInvoiceManagementSystem.test_upload_clears_declaration_flag`, `TestGSTInvoiceManagementSystem.test_update_previous_ims_action`

---

<a id="i-gstr2-reco-088"></a>

### I-GSTR2-RECO-088 · Match IMS in category order

`automation` · trigger `called-by:GSTInvoiceManagementSystem.autoreconcile_and_get_data` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Automatic IMS matching makes three passes in order: Invoice under category B2B, Debit Note under CDNR, then Credit Note under CDNR. Each pass selects inward rows of the company GSTIN that have a non-empty `previous_ims_action`, a blank or null match status and the pass document type, attaches the fiscal year from the bill date and groups them by supplier GSTIN. A pass with no such rows is skipped without querying purchases. Otherwise the eligible Purchase Invoices are matched with the registration-level rules first, both remaining sides are regrouped by PAN, and the PAN rules are applied. Neither side is limited by any date or return period, and inward rows whose local action is Ignore still take part.

**Conditions**

- Only a non-empty group of unmatched inward rows triggers the purchase query and matching.

**Steps**

1. Select unpaired inward rows.
2. Run registration comparisons.
3. Run PAN comparisons.

**Edge cases**

- The inward selection filters by document type and not by classification, so amended documents (B2BA, CDNRA) take part in the same pass as originals.
- Each successful pair is written immediately: the inward record gets its match status and link, the purchase status and ITC claim period are updated ([I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146), [I-GSTR2-RECO-152](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-152)).

**Evidence** [__init__.py L20–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L20-L46) `IMSReconciler.reconcile`; [__init__.py L111–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L111-L122) `InwardSupply.get_unmatched`; [__init__.py L141–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L141-L142) `InwardSupply.get_query`

**Tests cited** `TestGSTInvoiceManagementSystem.test_auto_reconciliation`

---

<a id="i-gstr2-reco-089"></a>

### I-GSTR2-RECO-089 · Expose active IMS rows

`report` · trigger `called-by:GSTInvoiceManagementSystem.get_invoice_data` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Select inward rows by recipient GSTIN and a nonempty previous IMS action. Include identity, supplier, bill and original details, reverse charge, supply, links, decisions, filing and pending eligibility, taxes, local action, type, amendment status, declaration amounts, reduction block and remarks. Apply a name restriction only for a nonempty list. Report upload pending unless the actions are equal and the declaration flag is zero after null substitution.

**Conditions**

- The previous action must exist.
- Only supplied nonempty names narrow the query.

**Edge cases**

- An empty selection does not mean an empty result.
- Rows marked Amended, rows of any classification and rows with local action Ignore are all returned; only the previous IMS action and the recipient GSTIN decide membership. The full view applies no return period.

**Evidence** [__init__.py L50–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L50-L51) `InwardSupply.__init__`; [__init__.py L53–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L53-L72) `InwardSupply.get_all`; [__init__.py L124–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L124-L143) `InwardSupply.get_query`; [__init__.py L145–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L145-L175) `InwardSupply.get_fields`

**Tests cited** `TestGSTInvoiceManagementSystem.test_credit_note_is_signed_on_screen_but_not_for_upload`, `TestGSTInvoiceManagementSystem.test_linked_purchase_invoice_on_another_company_gstin_is_shown`

---

<a id="i-gstr2-reco-090"></a>

### I-GSTR2-RECO-090 · Sign portal credit notes for IMS

`calculation` · trigger `called-by:InwardSupply.get_fields` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

In every IMS inward query the taxable value and the IGST, CGST, SGST and cess amounts of a Credit Note or ISD Credit Note are returned multiplied by minus one; all other document types keep the stored sign. The non-ad-valorem cess member of the tax type list is left out because this query drops the last member of that list. The declared reversal amounts (`declared_igst` and the other declared fields) are selected as stored and are not negated.

**Conditions**

- The document type belongs to the credit note pair.

**Formula**

Displayed component = stored component multiplied by negative one for a credit and positive one otherwise.

**Evidence** [__init__.py L177–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L177-L185) `InwardSupply.get_tax_fields`; [__init__.py L100–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L100-L100) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [__init__.py L61–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L61-L64) `InwardSupply.get_all`

**Tests cited** `TestGSTInvoiceManagementSystem.test_credit_note_is_signed_on_screen_but_not_for_upload`

---

<a id="i-gstr2-reco-091"></a>

### I-GSTR2-RECO-091 · Divide pending IMS rows between requests

`report` · trigger `called-by:get_data_for_upload` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Within the recipient’s active rows, select unequal actions or a pending declaration flag equal to one. Save selects a current action other than No Action and reset selects exactly No Action. Include supplier period, document value, amendment and type, reversal indicators and components, remarks and block indicators.

**Conditions**

- Previous action is nonempty and the registration matches.
- The action changed or the declaration is dirty.
- The current decision determines the request type.

**Edge cases**

- A null current decision can fail both database comparisons even if the displayed upload marker is true.
- No return period, document type, match status or local action limits the upload set, so rows marked Amended or Ignore are uploaded when their decision or declaration is pending.

**Evidence** [__init__.py L74–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L74-L79) `InwardSupply.get_for_save`; [__init__.py L81–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L81-L86) `InwardSupply.get_for_reset`; [__init__.py L88–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L88-L109) `InwardSupply.get_query_for_upload`; [__init__.py L141–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L141-L143) `InwardSupply.get_query`

**Tests cited** `TestGSTInvoiceManagementSystem.test_data_for_upload`, `TestGSTInvoiceManagementSystem.test_declaration_change_requeues_upload`

---

<a id="i-gstr2-reco-092"></a>

### I-GSTR2-RECO-092 · Select eligible IMS books

`report` · trigger `called-by:GSTInvoiceManagementSystem.get_invoice_data` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Start with submitted Purchase Invoices whose reconciliation status differs from Not Applicable after null becomes blank. Require GST scope, no reverse charge and an item with Purchase Invoice parent type. Group by invoice name and independently apply populated company, recipient GSTIN and name filters. The full fetch adds accounting dimensions, cost center, project and posting date and indexes by name.

**Conditions**

- All scope, status and item predicates hold.
- Omitted filters impose no restriction.

**Edge cases**

- Unlike the Purchase Reconciliation query, no GST treatment filter applies, so exempt, nil-rated and non-GST items are included in the taxable value.
- Reverse charge purchases are never returned, so an inward record linked to one is shown without a purchase.
- The full fetch limits by company only, not by company GSTIN, and applies no date or reconciliation status filter beyond excluding Not Applicable.

**Evidence** [__init__.py L188–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L188-L191) `PurchaseInvoice.__init__`; [__init__.py L193–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L193-L204) `PurchaseInvoice.get_all`; [__init__.py L229–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L229-L252) `PurchaseInvoice.get_query`; [__init__.py L254–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L254-L261) `PurchaseInvoice.apply_filters`

**Tests cited** `TestGSTInvoiceManagementSystem.test_linked_purchase_invoice_on_another_company_gstin_is_shown`

---

<a id="i-gstr2-reco-093"></a>

### I-GSTR2-RECO-093 · Compute IMS purchase values and dates

`calculation` · trigger `called-by:PurchaseInvoice.get_query` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

For each invoice sum item taxable values and each tax amount including non-ad-valorem cess, without explicit rounding. Include supplier and company identities, supply place, reverse charge and invoice number. In return mode use posting date as bill date. In ordinary mode use posting date only when bill date is null.

**Conditions**

- The return alias depends on the caller’s return flag, which defaults off.

**Edge cases**

- The ordinary projection selects the date fallback even for a return when the caller leaves return mode off.

**Porting notes**

- The raw and computed dates share an alias.

**Formula**

Each amount equals the SQL sum of its item column grouped by invoice name.

**Evidence** [__init__.py L229–247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L229-L247) `PurchaseInvoice.get_query`; [__init__.py L263–298](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L263-L298) `PurchaseInvoice.get_fields`; [__init__.py L300–301](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L300-L301) `PurchaseInvoice.get_tax_fields`; [__init__.py L303–304](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L303-L304) `PurchaseInvoice.query_tax_amount`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `TestGSTInvoiceManagementSystem.test_credit_note_is_signed_on_screen_but_not_for_upload`

---

<a id="i-gstr2-reco-094"></a>

### I-GSTR2-RECO-094 · Filter IMS match candidates

`report` · trigger `called-by:IMSReconciler.reconcile` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

IMS match candidates are Purchase Invoices from the base IMS query (submitted, in GST scope, no reverse charge, of the selected company and company GSTIN) whose `reconciliation_status` is exactly Unreconciled, whose GST category is Registered Regular, Tax Deductor, Tax Collector or Input Service Distributor, and whose ineligibility reason is not the place-of-supply restriction (a missing reason passes). The Credit Note pass takes only return invoices, dated by posting date; the Invoice and Debit Note passes take only non-returns, dated by bill date or else posting date. The fiscal year is taken from that date and the rows are grouped by supplier GSTIN. No posting date range applies.

**Conditions**

- The row passes the base query, category, status, eligibility and return tests.

**Evidence** [__init__.py L206–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L206-L227) `PurchaseInvoice.get_unmatched`; [__init__.py L241–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L241-L261) `PurchaseInvoice.get_query`; [__init__.py L283–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L283-L296) `PurchaseInvoice.get_fields`

**Tests cited** `TestGSTInvoiceManagementSystem.test_auto_reconciliation`

---

<a id="i-gstr2-reco-095"></a>

### I-GSTR2-RECO-095 · Clamp declared tax amounts

`calculation` · trigger `called-by:apply_declared_overrides` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

For each of IGST, CGST, SGST and cess the requested declared amount and the amount stored on the inward record are converted to floats, and the result is the smaller of the two, raised to zero if negative. CGST and SGST are then both set to the smaller of their two results. `itc_reduction_required` is 1 if any of the four results is non-zero and 0 otherwise. No rounding is applied.

**Steps**

1. Apply individual bounds.
2. Equalize central and state amounts.
3. Derive the required flag.

**Edge cases**

- A head missing from the request is treated as zero, so it is declared as nil.
- A negative requested amount becomes zero, and a stored supplier amount that is negative caps the head at a negative value that is then raised to zero.
- See [I-GSTR2-RECO-270](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-270) for the effect on credit notes entered through the review dialog.

**Formula**

Each head = maximum of zero and the smaller of requested and document amount. Both split heads then equal their minimum.

**Evidence** [__init__.py L362–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L362-L376) `_clean_declared`

**Tests cited** `TestGSTInvoiceManagementSystem.test_update_action_with_declared_overrides`

---

<a id="i-gstr2-reco-096"></a>

### I-GSTR2-RECO-096 · Mark changed declarations for upload

`state` · trigger `called-by:GSTInvoiceManagementSystem.update_action` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

For declared-ITC overrides, keyed by inward record name, the server reads the named records and skips names that do not exist and records with `is_itc_reduction_blocked` set. Each override is clamped ([I-GSTR2-RECO-095](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-095)) and its remarks default to an empty string. A change exists when the remarks differ (missing treated as empty) or any of `itc_reduction_required` and the four declared amounts differs as a float. Only then are those six values and `is_declaration_pending_upload` equal to 1 written directly to the record. Nothing checks that the record belongs to the selected names or company GSTIN, is of a document type that can carry a reduction, or has the decision Accepted.

**Conditions**

- The stored row exists and permits reduction.
- A numeric or remarks change is needed.

**Edge cases**

- A remarks-only change suffices. The override lookup uses the override keys themselves.
- The direct write runs none of the before-save steps.

**Evidence** [__init__.py L309–335](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L309-L335) `_declaration_changed`; [__init__.py L338–359](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L338-L359) `apply_declared_overrides`

**Tests cited** `TestGSTInvoiceManagementSystem.test_declaration_change_requeues_upload`

---

<a id="i-gstr2-reco-097"></a>

### I-GSTR2-RECO-097 · Generate the IMS view

`automation` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.autoreconcile_and_get_data` · applies to GST Invoice Management System · India-specific · confidence high

The request that shows the IMS invoices is a write operation. It requires write permission on GST Invoice Management System, then runs automatic matching ([I-GSTR2-RECO-088](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-088)) for the `company` and `company_gstin` sent with the form values before it reads the rows, and returns the refreshed invoice data and the pending action types. The displayed period is not one of the match filters. The method itself makes no separate check that the user may access that company or GSTIN.

**Conditions**

- The caller can write the IMS singleton.

**Refused when**

- Without write access the system denies generation.

**Evidence** [gst_invoice_management_system.py L75–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L75-L92) `GSTInvoiceManagementSystem.autoreconcile_and_get_data`

**Tests cited** `TestGSTInvoiceManagementSystem.test_auto_reconciliation`

---

<a id="i-gstr2-reco-098"></a>

### I-GSTR2-RECO-098 · Assemble portal-led IMS results

`report` · trigger `called-by:GSTInvoiceManagementSystem.autoreconcile_and_get_data` · applies to GST Invoice Management System · India-specific · confidence high

Default missing filters from the form and fetch inward rows for its GSTIN and optional names. If purchase names were not supplied use the inward links. Fetch those purchases with the company filter alone, allowing a linked invoice under another registration. Consume each book at most once by link name, use an empty book on misses and omit book-only rows. Retain source documents alongside processed comparisons, posting date and action, upload and filing metadata.

**Conditions**

- Fetch books only when the list is nonempty.
- Every displayed row requires an inward record.

**Edge cases**

- A row whose linked purchase is not returned by the purchase query (no link, a link to another document type, reverse charge, cancelled or another company) is shown as Only in 2A/2B by the comparison step, whatever match status is stored ([I-GSTR2-RECO-162](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-162)).
- When a caller passes an empty list of inward names, as after a link or unlink request that changed nothing, every active row of the registration is returned.

**Evidence** [gst_invoice_management_system.py L94–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L94-L138) `GSTInvoiceManagementSystem.get_invoice_data`; [__init__.py L69–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L69-L70) `InwardSupply.get_all`; [__init__.py L1331–1333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1331-L1333) `ReconciledData.update_fields`

**Tests cited** `TestGSTInvoiceManagementSystem.test_linked_purchase_invoice_on_another_company_gstin_is_shown`

---

<a id="i-gstr2-reco-099"></a>

### I-GSTR2-RECO-099 · List unresolved portal actions

`report` · trigger `called-by:GSTInvoiceManagementSystem.autoreconcile_and_get_data` · applies to GST Invoice Management System · India-specific · confidence high

Return request types from GSTR Action rows under the GST Return Log named by IMS, ALL and the recipient GSTIN separated by hyphens. Require a populated token and unset status. Completed and tokenless rows do not appear.

**Conditions**

- Parent, parent type, token and status all qualify.

**Evidence** [gst_invoice_management_system.py L140–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L140-L150) `GSTInvoiceManagementSystem.get_pending_actions`

---

<a id="i-gstr2-reco-100"></a>

### I-GSTR2-RECO-100 · Authorize an IMS decision

`validation` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.update_action` · applies to GST Invoice Management System · India-specific · confidence high

Changing an IMS decision requires write permission on GST Invoice Management System and accepts only Accepted, Rejected, Pending or No Action. The selected inward record names are parsed after the action is validated. The server does not check that the named records belong to the form company or GSTIN, that the supplier has filed, that pending is allowed for the record, or that an accepted record is linked to a purchase; those restrictions exist only in the browser ([I-GSTR2-RECO-228](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-228)).

**Conditions**

- The caller can write and the action belongs to the configured map.

**Refused when**

- Missing write permission denies changes.
- An unknown decision is identified as an invalid IMS choice.

**Porting notes**

- A re-implementation that wants these restrictions enforced must add them on the server.

**Evidence** [gst_invoice_management_system.py L152–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L152-L163) `GSTInvoiceManagementSystem.update_action`; [__init__.py L77–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L77-L77) `<module>`; [gst_invoice_management_system.py L167–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L167-L174) `GSTInvoiceManagementSystem.update_action`; [gst_invoice_management_system.py L180–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L180-L190) `GSTInvoiceManagementSystem.update_action`

**Tests cited** `TestGSTInvoiceManagementSystem.test_update_action`

---

<a id="i-gstr2-reco-101"></a>

### I-GSTR2-RECO-101 · Reflect rejection in reconciliation

`state` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.update_action` · applies to GST Invoice Management System · India-specific · confidence high

For each selected unlinked inward row, Rejected saves its current local action then sets Ignore. Any other decision restores the saved action only when the old IMS decision was Rejected and the link name is empty or null. Regardless of link status, set the current IMS decision on all named rows.

**Conditions**

- An absent link is required to alter the local action.
- Restoration additionally requires a prior rejection and a new nonrejection.

**Edge cases**

- Repeated rejection can replace the stored prior decision with Ignore.
- Restoring copies `previous_action` even when it was never stored, so a record that reached the Rejected decision without passing through this step (for example inherited from the portal) can get an empty local action.
- These are bulk updates that run no document events, and they do not change the status of any purchase.
- Rejecting a linked record changes only its IMS decision; the link and local action stay.

**Evidence** [gst_invoice_management_system.py L165–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L165-L190) `GSTInvoiceManagementSystem.update_action`

**Tests cited** `TestGSTInvoiceManagementSystem.test_update_action`

---

<a id="i-gstr2-reco-102"></a>

### I-GSTR2-RECO-102 · Propagate an IMS decision

`state` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.update_action` · applies to GST Invoice Management System · India-specific · confidence high

After the decision is written, ITC claim periods of the purchase documents linked to the named records are recalculated with the new action and the form period (`period`) as the IMS period ([I-GSTR2-RECO-032](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-032) and [I-GSTR2-RECO-029](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-029)). If declared overrides were sent they are parsed and applied next. The server then returns the rebuilt IMS rows for the named records, using the form company and company GSTIN, so the grid shows the stored values.

**Conditions**

- The decision was accepted for processing.
- Only truthy overrides are applied.

**Steps**

1. Write the action.
2. Recalculate credit periods.
3. Apply overrides and reload.

**Edge cases**

- An empty list of names returns every active row of the form registration.
- The claim period step runs before the overrides are stored.

**Porting notes**

- The override map is forwarded independently of the selection. The update helper checks the stored reduction block for each override name.

**Evidence** [gst_invoice_management_system.py L189–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L189-L201) `GSTInvoiceManagementSystem.update_action`; [__init__.py L338–352](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L338-L352) `apply_declared_overrides`; [__init__.py L69–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L69-L70) `InwardSupply.get_all`

**Tests cited** `TestGSTInvoiceManagementSystem.test_itc_claim_period_on_ims_action`, `TestGSTInvoiceManagementSystem.test_itc_claim_period_no_change_when_filed`

---

<a id="i-gstr2-reco-103"></a>

### I-GSTR2-RECO-103 · Preview an IMS pairing

`report` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.get_invoice_details` · applies to GST Invoice Management System · India-specific · confidence high

With IMS write access, fetch a supplied inward name within the registration and a supplied purchase name within the company. Leave each absent or unfound side empty. Process one comparison with both source objects retained and return that row. The purchase lookup only returns submitted, non-reverse-charge, in-scope Purchase Invoices whose reconciliation status is not Not Applicable, so any other supplied name leaves the book side empty.

**Conditions**

- Only populated names cause lookups.

**Refused when**

- Without write permission the preview is denied.

**Evidence** [gst_invoice_management_system.py L203–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L203-L232) `GSTInvoiceManagementSystem.get_invoice_details`; [__init__.py L193–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L193-L204) `<module>`; [__init__.py L229–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L229-L252) `<module>`

**Tests cited** `TestGSTInvoiceManagementSystem.test_get_invoice_details_with_none_purchase_name`, `TestGSTInvoiceManagementSystem.test_get_invoice_details_with_none_inward_supply_name`

---

<a id="i-gstr2-reco-104"></a>

### I-GSTR2-RECO-104 · Link from IMS

`state` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.link_documents` · applies to GST Invoice Management System · India-specific · confidence high

Require IMS write permission and pass purchase name, inward name and target type to the shared link procedure. Return an IMS view using both collections it returns, including any displaced records.

**Conditions**

- The user has write permission.

**Refused when**

- A caller without IMS write access cannot link.

**Evidence** [gst_invoice_management_system.py L234–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L234-L245) `GSTInvoiceManagementSystem.link_documents`

**Tests cited** `TestGSTInvoiceManagementSystem.test_link_documents_with_none_purchase_invoice_name`, `TestGSTInvoiceManagementSystem.test_link_documents_with_none_link_doctype`

---

<a id="i-gstr2-reco-105"></a>

### I-GSTR2-RECO-105 · Unlink from IMS

`state` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.unlink_documents` · applies to GST Invoice Management System · India-specific · confidence high

Require IMS write permission, run shared unlinking with the supplied rows and exclusion choice, which defaults off, and reload IMS for the returned names.

**Conditions**

- The user has write permission.

**Refused when**

- A caller without IMS write access cannot unlink.

**Evidence** [gst_invoice_management_system.py L247–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L247-L253) `GSTInvoiceManagementSystem.unlink_documents`

**Tests cited** `TestGSTInvoiceManagementSystem.test_unlink_documents`

---

<a id="i-gstr2-reco-106"></a>

### I-GSTR2-RECO-106 · Copy from IMS

`state` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.copy_details` · applies to GST Invoice Management System · India-specific · confidence high

Require IMS write access, then submit the rows and field selection for shared copying with the IMS type as audit origin. Return refreshed pairs only when copying returned names. Otherwise return nothing.

**Conditions**

- Only a nonempty copy result prompts reload.

**Refused when**

- Missing IMS write permission denies copying.

**Evidence** [gst_invoice_management_system.py L255–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L255-L266) `GSTInvoiceManagementSystem.copy_details`

**Tests cited** `TestGSTInvoiceManagementSystem.test_copy_details`

---

<a id="i-gstr2-reco-107"></a>

### I-GSTR2-RECO-107 · Search for IMS link targets

`report` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.get_link_options` · applies to GST Invoice Management System · India-specific · confidence high

Require IMS write permission. Search Purchase Invoices regardless of requested type, using the supplier GSTIN as a substring and adding GST category and return status. Apply a posting range only when both dates exist, with no fallback. Unless showing matched rows require Unreconciled. The shared IMS purchase query also restricts candidates to submitted, non-reverse-charge, in-scope invoices whose reconciliation status is not Not Applicable. Return formatted options and the filters.

**Conditions**

- Both dates must exist for date filtering.
- The matched toggle removes only the status restriction.

**Refused when**

- Without IMS write access search is denied.

**Edge cases**

- The query call supplies no company or recipient filter.

**Evidence** [gst_invoice_management_system.py L268–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L268-L289) `GSTInvoiceManagementSystem.get_link_options`; [__init__.py L229–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L229-L252) `<module>`

---

<a id="i-gstr2-reco-108"></a>

### I-GSTR2-RECO-108 · Enqueue an IMS download

`automation` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.download_invoices` · applies to GST Invoice Management System · India-specific · confidence high

After GSTIN and IMS write checks, use a job key built from `gst_ims` and the registration. An existing job returns an in-progress notice without another enqueue. Otherwise validate the authentication token under OTP handling and enqueue a deduplicated long download for this GSTIN.

**Conditions**

- Access passes, no matching job is queued and the token validates.

**Refused when**

- Missing registration or write access denies download.
- A duplicate request returns a notice identifying the busy registration.

**Evidence** [gst_invoice_management_system.py L292–313](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L292-L313) `download_invoices`

---

<a id="i-gstr2-reco-109"></a>

### I-GSTR2-RECO-109 · Save explicit decisions to IMS

`integration` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.save_invoices` · applies to GST Invoice Management System · India-specific · confidence high

Require GSTIN access, write rights on IMS and GST Return Log and an existing IMS ALL log for that registration. Under OTP handling build the save payload and return without requesting if empty. Reject any action without status, then send the payload to the save API. Only with a returned reference append a save action with token, request ID and creation timestamp, saving the log with link checks disabled.

**Conditions**

- Access, log existence, nonempty data and absence of pending actions are required for submission.

**Steps**

1. Resolve the log and prepare the save group.
2. Check outstanding requests before sending.
3. Record the reference if present.

**Refused when**

- Missing access blocks submission.
- A missing log requires downloading invoices first.
- A pending request identifies its type and asks the user to wait.

**Edge cases**

- The pending-request check covers both save and reset entries, so an unfinished reset also blocks a save.
- The upload does not change the stored portal baseline or the pending declaration flag; that waits for the status poll ([I-GSTR2-RECO-113](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-113) and [I-GSTR2-RECO-114](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-114)).

**Porting notes**

- The pending check and the later append of the action entry are not locked, so two concurrent saves can both reach the portal.

**Evidence** [gst_invoice_management_system.py L316–323](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L316-L323) `save_invoices`; [gst_invoice_management_system.py L432–452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L432-L452) `save_ims_invoices`; [generate_gstr_1.py L1086–1100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1086-L1100) `verify_request_in_progress`; [gstr_action.py L12–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L12-L29) `set_gstr_actions`; [__init__.py L74–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L74-L79) `InwardSupply.get_for_save`

**Tests cited** `TestGSTInvoiceManagementSystem.test_data_for_upload`

---

<a id="i-gstr2-reco-110"></a>

### I-GSTR2-RECO-110 · Reset cleared portal decisions

`integration` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.reset_invoices` · applies to GST Invoice Management System · India-specific · confidence high

Require registration access and write permission on both IMS and GST Return Log under OTP handling. Load the registration’s IMS ALL log and build reset data. Return on empty data, otherwise check every existing action for completion before calling reset. A returned reference appends a timestamped reset action with token and request identifier and saves with link checks disabled. A missing reference adds nothing.

**Conditions**

- Access, an existing log, reset data and no pending actions are required.

**Steps**

1. Resolve the log and prepare the reset group.
2. Exclude concurrent requests.
3. Record a returned token.

**Refused when**

- Missing access denies reset.
- A missing log prompts an initial download.
- A pending request identifies its type and requires waiting.

**Edge cases**

- An unfinished save also blocks a reset.
- When the log is missing the operation is refused before any data is read.

**Porting notes**

- The pending check and the append of the action entry are not locked.

**Evidence** [gst_invoice_management_system.py L326–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L326-L333) `reset_invoices`; [gst_invoice_management_system.py L455–475](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L455-L475) `reset_ims_invoices`; [generate_gstr_1.py L1086–1100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1086-L1100) `verify_request_in_progress`; [gstr_action.py L12–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L12-L29) `set_gstr_actions`; [__init__.py L81–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L81-L86) `InwardSupply.get_for_reset`

---

<a id="i-gstr2-reco-111"></a>

### I-GSTR2-RECO-111 · Refresh before reupload

`automation` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.sync_with_gstn_and_reupload` · applies to GST Invoice Management System · India-specific · confidence high

Require registration access and write rights to IMS and GST Return Log. Validate the authentication token with OTP handling and queue a long job. It downloads in upload mode and stops if any invoices queued. Otherwise it signals the session client to upload and check status.

**Conditions**

- The authenticated user has both permissions.
- Only a download without queued results signals continuation.

**Refused when**

- Insufficient access denies synchronization.

**Edge cases**

- The job is queued without a job identifier or de-duplication, so repeated requests run repeatedly.
- The download in this job replaces the stored IMS snapshot, including deletions, even when the upload is then skipped because some categories were queued.

**Porting notes**

- Completion depends on the client receiving the event.

**Evidence** [gst_invoice_management_system.py L336–349](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L336-L349) `sync_with_gstn_and_reupload`; [gst_invoice_management_system.py L409–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L409-L429) `download_and_upload_ims_invoices`; [__init__.py L346–360](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L346-L360) `download_ims_invoices`

---

<a id="i-gstr2-reco-112"></a>

### I-GSTR2-RECO-112 · Group the outbound request

`integration` · trigger `called-by:save_ims_invoices` · applies to GST Invoice Management System · India-specific · confidence high

Select save rows for the save request and reset rows otherwise. Group by document type and amendment flag. Map invoice, debit and credit to B2B, B2BDN and B2BCN respectively, appending A for amendments. Combine common portal conversions with category bill details for each row and return only populated lists under lower-case category keys.

**Conditions**

- The request type selects the set and each group must have a supported type and flag.

**Edge cases**

- An unsupported combination has no fallback in the category lookup.

**Evidence** [gst_invoice_management_system.py L478–507](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L478-L507) `get_data_for_upload`; [gst_invoice_management_system.py L64–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L64-L71) `<module>`

**Tests cited** `TestGSTInvoiceManagementSystem.test_data_for_upload`, `TestGSTInvoiceManagementSystem.test_declaration_change_requeues_upload`

---

<a id="i-gstr2-reco-113"></a>

### I-GSTR2-RECO-113 · Poll a save or reset

`integration` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.check_action_status` · applies to GST Invoice Management System · India-specific · confidence high

Require registration access scoped to GST Return Log and write permission there, with OTP handling. Find the first action of the requested type lacking status on the registration’s IMS ALL log. If absent return P without a portal call. Otherwise poll by token and leave IP unchanged. For other codes write the mapped status and queue notification, using P for processed, PE for partial processing and ER for error, including the polling request identifier only on ER.

**Conditions**

- A matching unresolved action is required to poll.
- Only non-IP results update and notify.

**Refused when**

- Missing return-log access denies polling.

**Edge cases**

- The requested action type is not validated.
- A status code outside P, PE, ER and IP writes an empty status, leaving the entry unresolved so it is polled again, and still queues a notification.
- Access is checked against GST Return Log only, not the IMS workspace.
- The P answer given when nothing is outstanding is treated by the browser like a successful upload.

**Evidence** [gst_invoice_management_system.py L352–363](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L352-L363) `check_action_status`; [gst_invoice_management_system.py L510–531](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L510-L531) `process_save_or_reset_ims`; [gst_return_log.py L212–215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L212-L215) `GSTReturnLog.get_unprocessed_action`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L79-L85) `<module>`; [gstr_utils.py L185–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L185-L210) `publish_action_status_notification`; [gst_invoice_management_system.js L743–747](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L743-L747) `IMSAction.handle_upload_status`

---

<a id="i-gstr2-reco-114"></a>

### I-GSTR2-RECO-114 · Queue baseline updates after processing

`automation` · trigger `called-by:process_save_or_reset_ims` · applies to GST Invoice Management System · India-specific · confidence high

When the portal returns P or PE enqueue a long job using the original action request identifier and error report or an empty map. It loads the submitted invoice groups and dispatches each to its upper-case category handler with the corresponding errors or an empty list. Other codes do not advance local baselines.

**Conditions**

- Processing succeeded completely or partially.

**Evidence** [gst_invoice_management_system.py L532–543](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L532-L543) `process_save_or_reset_ims`; [gst_invoice_management_system.py L546–551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L546-L551) `update_previous_ims_action`

**Tests cited** `TestGSTInvoiceManagementSystem.test_upload_clears_declaration_flag`, `TestGSTInvoiceManagementSystem.test_update_previous_ims_action`

---

<a id="i-gstr2-reco-115"></a>

### I-GSTR2-RECO-115 · Recover the original IMS request

`validation` · trigger `called-by:update_previous_ims_action` · applies to GST Invoice Management System · India-specific · confidence high

Look up Integration Request data by request ID and parse it. Reject a missing result and parse again if the first result is still a string. Return `invdata` from the body’s data object.

**Conditions**

- A stored, parseable request is needed for acknowledgement.

**Refused when**

- Missing request data stops processing and identifies the missing upload request.

**Edge cases**

- The failure happens inside the queued acknowledgement job, after the action entry already has its final status, so the local baselines stay unchanged and the records remain pending upload.

**Evidence** [gst_invoice_management_system.py L554–567](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L554-L567) `get_uploaded_invoices`

**Tests cited** `TestGSTInvoiceManagementSystem.test_update_previous_ims_action`

---

<a id="i-gstr2-reco-116"></a>

### I-GSTR2-RECO-116 · Offer unfiled IMS months

`report` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.get_period_options` · applies to GST Invoice Management System · India-specific · confidence high

After registration access, use the latest Filed GSTR3B period by company and GSTIN sorted year first, or seven months before now when absent. If at least seven months old, refresh filing information without throwing when live registration lookup is available, but retain the original cutoff for this run. Begin this month if the cutoff is at least last month, otherwise last month. Return MMYYYY values descending while later than the cutoff and at least 201707 in year-first form.

**Conditions**

- Lookup permission is required.
- Only stale data and enabled nonsandbox access permit refresh.

**Refused when**

- Registration access failure denies the options.

**Edge cases**

- An old actual filing can yield more than six months.

**Evidence** [gst_invoice_management_system.py L374–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L374-L406) `get_period_options`; [gstin_info.py L394–414](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L394-L414) `get_latest_3b_filed_period`; [setup_wizard.py L123–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L123-L124) `can_fetch_gstin_info`

**Tests cited** `TestGSTInvoiceManagementSystem.test_get_period_options`

---

<a id="i-gstr2-reco-117"></a>

### I-GSTR2-RECO-117 · Export IMS comparisons

`report` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.download_excel_report` · applies to GST Invoice Management System · India-specific · confidence high

With IMS export permission create an Invoice Data sheet from supplied rows filtered in the header by company and GSTIN. Show supplier name and registration, bill number and date, match and action, inward and purchase links, posting date, taxable and tax differences displayed to two decimals and classification. Remove the default sheet and export with company, GSTIN and report joined by underscores.

**Conditions**

- The caller has IMS export permission.

**Refused when**

- Without export permission the download is denied.

**Edge cases**

- The rows are those sent by the browser; the server neither re-reads them nor checks access to the company or GSTIN named in the request.
- The differences are inward value minus purchase value as computed for the view ([I-GSTR2-RECO-164](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-164)).

**Evidence** [gst_invoice_management_system.py L366–371](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L366-L371) `download_excel_report`; [gst_invoice_management_system.py L570–585](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L570-L585) `BuildExcelIMS.export_data`; [gst_invoice_management_system.py L587–589](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L587-L589) `BuildExcelIMS.set_headers`; [gst_invoice_management_system.py L591–598](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L591-L598) `BuildExcelIMS.set_filters`; [gst_invoice_management_system.py L600–602](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L600-L602) `BuildExcelIMS.get_file_name`; [gst_invoice_management_system.py L604–668](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L604-L668) `BuildExcelIMS.get_invoice_columns`

---

<a id="i-gstr2-reco-118"></a>

### I-GSTR2-RECO-118 · Displace existing manual links

`state` · trigger `called-by:PurchaseReconciliationTool.link_documents, GSTInvoiceManagementSystem.link_documents` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

If purchase name, inward name or target type is absent return two empty lists. Otherwise, when the inward row already links somewhere, mark the old book name Unreconciled using the supplied target type and unlink that row. Find every other inward row linked to the requested target type and name and unlink them as well, tracking displaced names.

**Conditions**

- All three arguments are required.
- Displacement requires existing links.

**Steps**

1. Verify the three inputs.
2. Release the old book associated with this inward document.
3. Release any inward documents associated with the requested book.

**Edge cases**

- When the selected inward row was already linked to the very book now requested, the book is first set to Unreconciled and the row is unlinked, and both are then written again by the linking step, so the returned book list can hold the same name twice.
- Releasing the selected row also resets its stored decisions as described in [I-GSTR2-RECO-121](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-121); a row that had no link keeps its decisions.

**Porting notes**

- The first status update uses the new type even if the previous type differed.

**Evidence** [purchase_reconciliation_utils.py L22–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L22-L42) `link_documents`

**Tests cited** `TestGSTInvoiceManagementSystem.test_link_documents_with_none_purchase_invoice_name`, `TestGSTInvoiceManagementSystem.test_link_documents_with_none_link_doctype`, `TestPurchaseReconciliationTool.test_link_documents_with_none_inward_supply_name`, `TestPurchaseReconciliationTool.test_link_documents_with_none_purchase_invoice_name`, `TestPurchaseReconciliationTool.test_link_documents_with_none_link_doctype`, `TestPurchaseReconciliationTool.test_linking_a_2b_invoice_replaces_the_match_missing_from_2b`

---

<a id="i-gstr2-reco-119"></a>

### I-GSTR2-RECO-119 · Install a manual match

`state` · trigger `called-by:PurchaseReconciliationTool.link_documents, GSTInvoiceManagementSystem.link_documents` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Set the inward target and Manual Match, then mark the selected purchase Match Found. Recalculate its credit period using the new association and requested type. Append both new names to the displaced collections and return book names first.

**Conditions**

- Complete link arguments have passed the preceding check.
- Status updates skip empty name sets.

**Steps**

1. Write the target and status.
2. Recalculate the claim.
3. Return all affected names.

**Edge cases**

- This routine makes no check that the inward row or the book exists, that their company, registration, amounts or bill details agree, or that the book is submitted.
- Match Found overwrites whatever reconciliation status the book had before.

**Open questions**

- Checks made by the callers before this routine are limited to those described in their own rules (see [I-GSTR2-RECO-104](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-104) for the invoice management path).

**Evidence** [purchase_reconciliation_utils.py L43–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L43-L58) `link_documents`; [purchase_reconciliation_utils.py L310–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L310-L314) `set_reconciliation_status`; [purchase_reconciliation_utils.py L22–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L22-L27) `link_documents`; [purchase_reconciliation_utils.py L35–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L35-L42) `link_documents`

**Tests cited** `TestPurchaseReconciliationTool.test_linking_a_2b_invoice_replaces_the_match_missing_from_2b`, `TestPurchaseReconciliationTool.test_isd_invoice_manual_link_and_unlink`

---

<a id="i-gstr2-reco-120"></a>

### I-GSTR2-RECO-120 · Release both sides of matched rows

`state` · trigger `called-by:PurchaseReconciliationTool.unlink_documents, GSTInvoiceManagementSystem.unlink_documents` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

The unlinking routine parses the supplied rows and the exclusion option from text where needed. It skips every row that lacks either the inward name or the book name, and collects the remaining inward names and book names without duplicates. Books are grouped by the row's `purchase_doctype` into Purchase Invoice, Bill of Entry and ISD Recipient Invoice, and each group gets the reconciliation status Unreconciled. The inward rows are then released with the exclusion option. The ITC claim period of the books is left as it is, and the routine returns the book names and the inward names.

**Conditions**

- Both names are present.
- Only recognized purchase types receive a status write.

**Edge cases**

- A row whose book type is none of the three still releases its inward row, but no book status is changed.
- The book type and book name come from the caller's row and are not compared with the link stored on the inward row, so a stale or wrong row can reset one book while another book loses its link.
- When every row is skipped nothing is written and both returned collections are empty.

**Evidence** [purchase_reconciliation_utils.py L61–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L61-L93) `unlink_documents`; [purchase_reconciliation_utils.py L310–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L310-L314) `set_reconciliation_status`

**Tests cited** `TestPurchaseReconciliationTool.test_unlink_documents_skips_rows_with_nothing_to_unlink`

---
