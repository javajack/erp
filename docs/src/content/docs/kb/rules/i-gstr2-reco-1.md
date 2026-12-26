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

The optional `items` table contains GST Inward Supply Item children with an integer item number and floating taxable value, rate, IGST, CGST, SGST and cess. The child has no independent permission rows, mandatory fields or processing methods.

**Evidence** [gst_inward_supply_item.json L1–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply_item/gst_inward_supply_item.json#L1-L70) `<module>`; [gst_inward_supply_item.py L4–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply_item/gst_inward_supply_item.py#L4-L9) `<module>`; [gst_inward_supply.json L170–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L170-L184) `<module>`

---

<a id="i-gstr2-reco-005"></a>

### I-GSTR2-RECO-005 · Workspace permissions and filters

`data-model` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Both workspaces are singletons without submission or a standard toolbar. System Manager and Accounts Manager may create, read, write, email, export, print and share. Accounts User has the same rights except sharing. Company links and GSTIN autocompletes are optional, as is the IMS period. Only the reconciliation period is required and only Custom exposes editable boundary dates. The return selector allows GSTR 2B or both statements and ignored rows start excluded.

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

**Evidence** [gst_inward_supply.py L22–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L22-L26) `GSTInwardSupply.before_save`

---

<a id="i-gstr2-reco-009"></a>

### I-GSTR2-RECO-009 · Release a purchase on deletion

`state` · trigger `on_trash` · applies to GST Inward Supply · India-specific · confidence high

Deleting an inward record changes its linked purchase to Unreconciled by direct database update. A link to another GST Inward Supply is left alone, as is any incomplete link.

**Conditions**

- Both link fields must exist and the target type must differ from GST Inward Supply.

**Evidence** [gst_inward_supply.py L28–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L28-L39) `GSTInwardSupply.on_trash`

---

<a id="i-gstr2-reco-010"></a>

### I-GSTR2-RECO-010 · Refresh or create an inward record

`integration` · trigger `called-by:GSTR.create_transactions` · applies to GST Inward Supply · India-specific · confidence high

The importer loads one matching record when available and protects pending declarations before merging. Otherwise it creates an empty record. It evaluates the rejection action with the old link and action, overlays the incoming transaction and saves with permission checks disabled, returning the saved document.

**Steps**

1. Resolve identity.
2. Protect local edits on an existing record.
3. Apply rejection handling, merge and save.

**Porting notes**

- The lookup and insertion are separate and show no locking.

**Evidence** [gst_inward_supply.py L42–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L42-L52) `create_inward_supply`

**Tests cited** `TestGSTInvoiceManagementSystem.test_preserve_pending_itc_declaration`, `TestGSTR2a.test_bill_number_identifies_an_invoice_within_its_financial_year`

---

<a id="i-gstr2-reco-011"></a>

### I-GSTR2-RECO-011 · Determine inward identity for import

`data-model` · trigger `called-by:create_inward_supply` · applies to GST Inward Supply · India-specific · confidence high

Match bill number, classification, supplier GSTIN and bill date. For a populated date substitute the inclusive GST year from the first of April through the day before its next anniversary. Add document type only when supplied and supplier period when bill number is absent. For ISD or ISDA also match credit availability, requiring unset when missing. No recipient GSTIN appears in this key.

**Conditions**

- A date enables the fiscal window.
- A truthy type narrows identity.
- A missing number adds period.
- Distributor classes require matching availability.

**Edge cases**

- An absent date remains a literal filter value.

**Porting notes**

- Ambiguous keys across companies can select the same record.

**Evidence** [gst_inward_supply.py L55–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L55-L82) `get_inward_supply_filters`; [itc_claim.py L213–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L216) `get_gst_fy_start`

**Tests cited** `TestGSTR2a.test_bill_number_identifies_an_invoice_within_its_financial_year`, `TestGSTR2a.test_gstr2a_tds_tcs_across_periods`, `TestGSTR2b.test_isd_credit_note_sharing_the_invoice_number_is_its_own_row`, `TestGSTR2b.test_isd_number_reported_as_eligible_and_ineligible_settles_each_half_separately`, `TestGSTR2b.test_same_bill_number_of_another_financial_year_is_settled_on_its_own`, `TestIMS.test_same_bill_number_of_another_financial_year_is_settled_on_its_own`

---

<a id="i-gstr2-reco-012"></a>

### I-GSTR2-RECO-012 · Protect outstanding ITC declarations

`state` · trigger `called-by:create_inward_supply` · applies to GST Inward Supply · India-specific · confidence high

Only an existing nonempty IMS action different from the previous action protects edits. Compare the reduction switch and all four declared taxes as floats and compare remarks with missing treated as empty. If anything differs, remove those five numeric fields and remarks from the incoming update and set `is_declaration_pending_upload`. Otherwise leave the payload intact.

**Conditions**

- There is an outstanding action change and at least one declaration difference.

**Edge cases**

- A pending flag alone does not activate protection.

**Evidence** [gst_inward_supply.py L85–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L85-L101) `preserve_pending_itc_declaration`

**Tests cited** `TestGSTInvoiceManagementSystem.test_preserve_pending_itc_declaration`

---

<a id="i-gstr2-reco-013"></a>

### I-GSTR2-RECO-013 · Ignore an unlinked portal rejection

`state` · trigger `called-by:create_inward_supply` · applies to GST Inward Supply · India-specific · confidence high

Only when the incoming previous IMS action is Rejected and there is no existing link does the importer save the old reconciliation decision as `previous_action` and set Ignore. It leaves linked or nonrejected purchases alone.

**Conditions**

- The portal reports Rejected and the existing link name is empty.

**Evidence** [gst_inward_supply.py L104–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L104-L115) `update_reco_action`

---

<a id="i-gstr2-reco-014"></a>

### I-GSTR2-RECO-014 · Acknowledge uploaded actions

`state` · trigger `called-by:IMS.update_previous_ims_action` · applies to GST Inward Supply · India-specific · confidence high

For records selected by inward identity the acknowledgement stores the supplied previous IMS action or No Action when empty. It clears the pending declaration upload flag in the same update.

**Conditions**

- The caller supplies an acknowledged transaction.

**Evidence** [gst_inward_supply.py L118–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L118-L131) `update_previous_ims_action`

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

**Evidence** [gst_inward_supply.py L172–211](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L172-L211) `update_docs_for_amendment`

**Tests cited** `TestGSTR2a.test_gstr2a_ecom_runs_amendment_linking`

---

<a id="i-gstr2-reco-018"></a>

### I-GSTR2-RECO-018 · Process an original arriving after its amendment

`state` · trigger `called-by:GSTInwardSupply.before_save` · applies to GST Inward Supply · India-specific · confidence high

For a nonamended record in amendment processing, validate the receiver against itself and stop if already marked Amended. Otherwise set Amended and No Action even if no counterpart exists. Find the counterpart by supplier, counterpart class and original bill number and date equal to the current bill, and point to it only if found.

**Conditions**

- The incoming record is not an amendment and survives the receiver check.

**Evidence** [gst_inward_supply.py L213–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L213-L246) `update_docs_for_amendment`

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

**Porting notes**

- No financial reversal or update of the purchase is issued here.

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

Purchase Invoice validation reaches credit period assignment after transaction checks unless transaction validation returned false. Bills of Entry and ISD Recipient Invoices also call it during validation. For a GST out-of-scope document clear `itc_claim_period` and return. Otherwise calculate only an empty period and validate both supplied and calculated periods.

**Conditions**

- Document validation reached the credit step.
- Only in-scope documents proceed and only a missing value is defaulted.

**Evidence** [itc_claim.py L37–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L37-L48) `set_or_validate_itc_claim_period`; [purchase_invoice.py L68–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L68-L83) `validate`; [bill_of_entry.py L73–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L73-L80) `BillofEntry.validate`; [isd_recipient_invoice.py L35–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L35-L48) `ISDRecipientInvoice.validate`; [hooks.py L220–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L220-L225) `<module>`

**Tests cited** `TestITCClaim.test_calc_no_inward_supply`

---

<a id="i-gstr2-reco-022"></a>

### I-GSTR2-RECO-022 · Check submitted edits only on a change

`validation` · trigger `before_update_after_submit` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Before updating a submitted book document, validate the claim period only when a prior snapshot exists and the period changed. Purchase Invoice bypasses this call when GST validations are ignored. The edit path does not supply a default.

**Conditions**

- The document is submitted, has a previous version and its period changed.
- Purchase Invoice must pass the GST validation bypass check.

**Evidence** [itc_claim.py L311–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L311-L319) `validate_itc_claim_period_on_update_after_submit`; [purchase_invoice.py L104–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L104-L110) `before_update_after_submit`; [bill_of_entry.py L88–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L88-L89) `BillofEntry.before_update_after_submit`; [isd_recipient_invoice.py L50–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L50-L51) `ISDRecipientInvoice.before_update_after_submit`; [hooks.py L228–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L228-L231) `<module>`

---

<a id="i-gstr2-reco-023"></a>

### I-GSTR2-RECO-023 · Require a credit month or deferral

`validation` · trigger `called-by:validate_itc_claim_period` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Require `itc_claim_period` unless the mandatory check is bypassed by `ignore_mandatory`. Accept Deferred or a two-digit month from January through December followed immediately by four year digits. Empty values pass the format check itself. There is no year-range check. A single terminal newline is also tolerated by the end anchor of the pattern.

**Conditions**

- Mandatory enforcement is active unless bypassed.
- The pattern applies to nonempty values other than Deferred.

**Refused when**

- An empty mandatory claim period raises a required-field error naming the field.
- An invalid nonempty value raises a format error identifying the value and requiring MMYYYY.

**Evidence** [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L200–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L200-L205) `_validate_period_format`; [itc_claim.py L291–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L291-L293) `validate_itc_claim_period`; [transaction.py L205–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L205-L226) `validate_mandatory_fields`

**Tests cited** `TestITCClaim.test_validate_period_format`

---

<a id="i-gstr2-reco-024"></a>

### I-GSTR2-RECO-024 · Warn about filed months

`state` · trigger `called-by:validate_itc_claim_period` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

A missing or Deferred period is unfiled. Otherwise look for Filed on the GST Return Log for the GSTIN, period and GSTR3B. Batch processing instead loads the set of all such filed months per GSTIN. Validation shows an orange warning with month and year and a shortcut to the claim field only on a filed result. This does not block saving.

**Conditions**

- An actual month with Filed status triggers the warning.

**Refused when**

- For a filed period the user is advised of the existing filing and may navigate to the claim field.

**Evidence** [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L232–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L232-L238) `_is_gstr3b_filed`; [itc_claim.py L241–247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L241-L247) `_get_filed_periods`; [itc_claim.py L295–308](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L295-L308) `validate_itc_claim_period`

**Tests cited** `TestITCClaim.test_is_gstr3b_filed_deferred`, `TestITCClaim.test_is_gstr3b_filed_none_or_empty`

---

<a id="i-gstr2-reco-025"></a>

### I-GSTR2-RECO-025 · Calculate fiscal start and credit cutoff

`calculation` · trigger `called-by:get_itc_period_options` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Use April first of the posting year for dates in April or later and of the previous year otherwise. The section deadline is November of the following calendar year for April onward and November of the same calendar year otherwise.

**Conditions**

- The input is converted to a date.

**Formula**

Fiscal start year = date year minus one for January through March. Deadline year = fiscal start year plus one.

**Evidence** [itc_claim.py L213–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L216) `get_gst_fy_start`; [itc_claim.py L219–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L219-L224) `_get_section_16_4_deadline`

**Tests cited** `TestITCClaim.test_get_gst_fy_start`, `TestITCClaim.test_get_section_16_4_deadline`

---

<a id="i-gstr2-reco-026"></a>

### I-GSTR2-RECO-026 · Offer selectable credit periods

`report` · trigger `api:india_compliance.gst_india.utils.itc_claim.get_itc_period_options` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

After the return-log access check, missing GSTIN or posting date gives no choices. Otherwise offer Deferred first, then each month descending from the earlier of current month end and the statutory deadline month end through the earlier of GST year start and the first day three months before posting. Use MMYYYY values and add an amber badge only to labels of filed months. Do not reorder those months.

**Conditions**

- Both arguments are present and the permission check passes.
- The month loop continues while its date is at least the lower bound.

**Evidence** [itc_claim.py L120–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L120-L147) `get_itc_period_options`; [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L155-L156) `format_period`; [itc_claim.py L213–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L216) `get_gst_fy_start`; [itc_claim.py L219–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L219-L224) `_get_section_16_4_deadline`; [itc_claim.py L241–247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L241-L247) `_get_filed_periods`

**Tests cited** `TestITCClaim.test_get_itc_period_options`, `TestITCClaim.test_get_itc_period_options_empty_inputs`

---

<a id="i-gstr2-reco-027"></a>

### I-GSTR2-RECO-027 · Order credit periods

`calculation` · trigger `called-by:_calculate_itc_claim_period` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Format a date as a zero-padded month followed by its four-digit year. Move the first two characters to the end for chronological string comparison. Return negative one, zero or positive one for earlier, equal or later, and choose the greater key for the maximum period.

**Formula**

Comparison = indicator that the first key is greater minus indicator that the first key is smaller.

**Evidence** [itc_claim.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L155-L156) `format_period`; [itc_claim.py L190–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L190-L193) `compare_periods`; [itc_claim.py L196–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L196-L197) `_max_period`; [__init__.py L1491–1493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1491-L1493) `period_sort_key`

**Tests cited** `TestITCClaim.test_period_sort_key`, `TestITCClaim.test_compare_periods`, `TestITCClaim.test_format_period`, `TestITCClaim.test_max_period`

---

<a id="i-gstr2-reco-028"></a>

### I-GSTR2-RECO-028 · Select purchases by claim or posting date

`report` · trigger `called-by:apply_itc_period_filter` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Use claim-month filtering only for ITC Claim Period on Purchase Invoice, Bill of Entry or ISD Recipient Invoice. Compare null as empty against a supplied return period, otherwise use all months in the inclusive date range after exchanging reversed endpoints. Other modes and tables use the posting date range directly.

**Conditions**

- Both the filter mode and table must qualify.
- An explicit truthy period takes precedence over the range.

**Evidence** [itc_claim.py L32–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L33) `<module>`; [itc_claim.py L159–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L159-L187) `apply_period_filter`; [__init__.py L1467–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1467-L1479) `get_periods_between_dates`

**Tests cited** `TestITCClaim.test_apply_period_filter_uses_full_itc_period_range`, `TestITCClaim.test_apply_period_filter_uses_explicit_return_period`, `TestITCClaim.test_get_periods_between_date`, `TestITCClaim.test_get_periods_between_date_reversed`, `TestITCClaim.test_get_periods_between_date_same_month`

---

<a id="i-gstr2-reco-029"></a>

### I-GSTR2-RECO-029 · Prioritize filing protection and IMS decisions

`state` · trigger `called-by:set_itc_claim_period_on_match` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

If the supplied filed set contains the current nonempty claim period, return no change even on rejection. Otherwise an explicit Rejected or Pending action yields Deferred. Accepted or No Action with an IMS period uses that period directly. Only if none decides the result can a matched inward record with Rejected or Pending defer it.

**Conditions**

- Filing protection requires both a populated set and an existing filed value.
- An accepting decision needs an IMS month to override the matched record.

**Steps**

1. Protect the current filing.
2. Apply an explicit action.
3. Check the matched portal action.

**Evidence** [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L256–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L256-L280) `_calculate_itc_claim_period`

**Tests cited** `TestITCClaim.test_calc_skip_when_current_period_filed`, `TestITCClaim.test_calc_ims_rejected`, `TestITCClaim.test_calc_ims_pending`, `TestITCClaim.test_calc_ims_accepted`, `TestITCClaim.test_calc_ims_no_action`, `TestITCClaim.test_calc_inward_supply_rejected`

---

<a id="i-gstr2-reco-030"></a>

### I-GSTR2-RECO-030 · Choose the later credit month

`calculation` · trigger `called-by:set_itc_claim_period_on_match` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

When filing protection and action priority have not settled the result, start with the posting month. Use the later month if the matched supply has a GSTR 2B period. Missing supply or period leaves the posting month, even if that candidate month has been filed.

**Conditions**

- No earlier action or filing decision applies.
- A matched `return_period_2b` is required to move the result later.

**Formula**

Default credit month = chronological maximum of the posting month and any available statement month.

**Evidence** [itc_claim.py L278–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L278-L288) `_calculate_itc_claim_period`; [itc_claim.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L155-L156) `format_period`; [itc_claim.py L196–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L196-L197) `_max_period`

**Tests cited** `TestITCClaim.test_calc_2b_period_later_than_posting`, `TestITCClaim.test_calc_2b_period_earlier_than_posting`, `TestITCClaim.test_calc_unregistered_rcm`, `TestITCClaim.test_calc_no_inward_supply`, `TestITCClaim.test_calc_default_is_posting_period_even_if_filed`, `TestPurchaseReconciliationTool.test_itc_claim_period_posting_period_when_2b_earlier`

---

<a id="i-gstr2-reco-031"></a>

### I-GSTR2-RECO-031 · Recalculate on reconciliation

`state` · trigger `called-by:Reconciler.update_itc_claim_period` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Require book names, a mapping from inward names to book names and a supported type, defaulting to Purchase Invoice. Load book data and filed periods once per populated GSTIN, then inward name, statement period, IMS action and target fields by inward keys without requiring links. For each mapped book found calculate with its matching inward row if any and filed set or empty set. Group nonempty results into sets of names per period for audited reconciliation updates.

**Conditions**

- Both collections must be populated and the type supported.
- Skip unknown book names and empty calculation results.

**Steps**

1. Index purchases, filings and supplies.
2. Calculate a period for each resolved pair.
3. Write each nonempty period group.

**Porting notes**

- Different mapped supplies can put one name in different period groups.

**Evidence** [itc_claim.py L32–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L33) `<module>`; [itc_claim.py L51–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L51-L78) `set_itc_claim_period_on_match`; [itc_claim.py L393–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L393-L412) `_fetch_inward_supply_data`; [itc_claim.py L369–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L369-L390) `_fetch_document_data`

**Tests cited** `TestPurchaseReconciliationTool.test_itc_claim_period_on_reconciliation_match`, `TestPurchaseReconciliationTool.test_itc_claim_period_deferred_on_rejected_ims`, `TestPurchaseReconciliationTool.test_itc_claim_period_deferred_on_pending_ims`, `TestPurchaseReconciliationTool.test_itc_claim_period_no_change_when_filed`

---

<a id="i-gstr2-reco-032"></a>

### I-GSTR2-RECO-032 · Recalculate on IMS decisions

`state` · trigger `called-by:GSTInvoiceManagementSystem.update_action` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Skip empty selections or selections without links to supported book types with populated target names. Group links by type, fetch named books with posting date, company GSTIN and claim period, plus GST category and reverse charge for Purchase Invoice. Rejected and Pending consider only nonnull, nonempty, nondeferred existing claims. For each remaining book calculate with the explicit action and optional month, its registration’s filed set or an empty set and no inward row. Group nonempty results by period and type for audited updates.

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

**Evidence** [itc_claim.py L32–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L34) `<module>`; [itc_claim.py L81–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L81-L112) `set_itc_claim_period_on_ims_action`; [itc_claim.py L369–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L369-L390) `_fetch_document_data`; [itc_claim.py L393–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L393-L412) `_fetch_inward_supply_data`

**Tests cited** `TestGSTInvoiceManagementSystem.test_itc_claim_period_on_ims_action`, `TestGSTInvoiceManagementSystem.test_itc_claim_period_no_change_when_filed`

---

<a id="i-gstr2-reco-033"></a>

### I-GSTR2-RECO-033 · Audit bulk claim assignments

`state` · trigger `called-by:set_itc_claim_period_on_match` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

Empty updates do nothing. For each period set the claim and update modification time for every named book. Insert one informational comment per period and name, recording the period and source, with a random name of length 10, session user for all identities and a common current timestamp. Ignore duplicate inserts.

**Conditions**

- At least one period group exists.
- Insert only if comments were built.

**Steps**

1. Write all period groups directly.
2. Construct audit records.
3. Insert them together.

**Porting notes**

- No comparison suppresses equal-value writes or repeat comments.

**Evidence** [itc_claim.py L327–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L327-L366) `_bulk_update`

**Tests cited** `TestPurchaseReconciliationTool.test_itc_claim_period_on_reconciliation_match`, `TestGSTInvoiceManagementSystem.test_itc_claim_period_on_ims_action`

---

<a id="i-gstr2-reco-034"></a>

### I-GSTR2-RECO-034 · Choose the registration name

`defaulting` · trigger `called-by:ReconciledData.update_fields` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

A registration contributes its legal name if populated. Otherwise the display lookup takes its trade name, which may itself be absent.

**Conditions**

- Trade name is a fallback only.

**Evidence** [__init__.py L77–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L77-L79) `get_gstin_name`

**Tests cited** `TestPurchaseReconciliationTool.test_supplier_name_of_unbooked_invoice_is_the_supplier_title`

---

<a id="i-gstr2-reco-035"></a>

### I-GSTR2-RECO-035 · Request each supplier statement section

`integration` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

For every requested 2A period request B2B, B2BA, CDN, CDNA, ISD, IMPG, IMPGSEZ, ECOM, ECOMA, TDS and TCS in that order, mapping CDN and CDNA to CDNR and CDNRA. Initialize each payload with recipient GSTIN and period. Before each call send the session user cumulative API progress, period and whether its value equals the last period.

**Formula**

Progress percent = requests attempted × 100 divided by the product of period count and action count.

**Evidence** [__init__.py L82–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L82-L110) `download_gstr_2a`; [__init__.py L32–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L32-L44) `<module>`

**Tests cited** `TestGSTR2a.test_download_gstr_2a`

---

<a id="i-gstr2-reco-036"></a>

### I-GSTR2-RECO-036 · Separate empty and queued 2A categories

`integration` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

First stage an empty-category log for `no_docs_found`. Otherwise a token stages a request log with the token and integer estimated retry minutes and excludes that category from this save. Otherwise skip a `not_applicable` response without a log. Accumulate successful data under lower-case action keys, write the staged logs only after processing the period and then save with the queued exclusions.

**Conditions**

- The response tests run in the stated precedence.
- Only pending categories enter the exclusion list.

**Edge cases**

- Inapplicable and empty categories are not automatically protected from missing-row processing.

**Evidence** [__init__.py L109–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L109-L130) `download_gstr_2a`; [__init__.py L148–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L148-L158) `download_gstr_2a`; [__init__.py L96–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L96-L109) `download_gstr_2a`

**Tests cited** `TestGSTR2a.test_queued_category_keeps_other_categories`

---

<a id="i-gstr2-reco-037"></a>

### I-GSTR2-RECO-037 · Abort incomplete 2A periods

`validation` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

After the special responses, an outstanding error or a missing or false-valued lower-case action block stops the period before it is saved. Only valid blocks contribute data.

**Conditions**

- The response was neither empty by status, queued nor inapplicable.

**Refused when**

- A remaining portal error identifies the failed category, GSTIN and period and requests a retry.
- An absent or empty action block reports an invalid portal answer and suggests retrying or seeking support.

**Evidence** [__init__.py L128–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L128-L155) `download_gstr_2a`

**Tests cited** `TestGSTR2a.test_failed_category_keeps_unfiled_documents`, `TestGSTR2a.test_failed_category_leaves_the_month_to_download`, `TestGSTR2a.test_portal_system_failure_keeps_saved_documents`

---

<a id="i-gstr2-reco-038"></a>

### I-GSTR2-RECO-038 · Track ungenerated 2B periods

`integration` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Request each period in sequence, sending session progress and a last-period flag based on value equality before fetching. When the portal reports `not_generated`, record a no-data result protected from repeat downloads if the corresponding return is portal-filed. Otherwise remember only the first such period for regeneration and continue.

**Conditions**

- Only an ungenerated response invokes the portal filing test.
- Only the first unfiled candidate fills the regeneration slot.

**Formula**

Progress percent = attempted periods × 100 divided by requested periods.

**Evidence** [__init__.py L164–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L164-L201) `download_gstr_2b`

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

**Evidence** [__init__.py L295–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L295-L314) `is_gstr_3b_filed_on_portal`; [setup_wizard.py L123–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L123-L124) `can_fetch_gstin_info`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `is_api_enabled`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `can_enable_api`

**Tests cited** `TestGSTR2b.test_not_generated_period_with_3b_filed_is_not_regenerated`

---

<a id="i-gstr2-reco-040"></a>

### I-GSTR2-RECO-040 · Record unavailable and queued 2B results

`integration` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

A no-documents response records an empty month. An inapplicable response also prevents another download. A queued response records the portal request identifier and retry delay in minutes and schedules a consolidated notice. Each branch continues without saving transactions.

**Conditions**

- The response indicates no documents, inapplicability or a queue.

**Evidence** [__init__.py L202–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L202-L226) `download_gstr_2b`

---

<a id="i-gstr2-reco-041"></a>

### I-GSTR2-RECO-041 · Report a failed 2B month immediately

`integration` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

When a request is before cutoff, send an orange session alert identifying the period and advising later download. For any other remaining error send a red failure notification with GSTIN, period and portal explanation. In both cases skip the save and continue to later months.

**Conditions**

- An unhandled error remains after the earlier response branches.

**Refused when**

- A premature request cannot provide that month and asks the user to try later.
- Other portal errors prevent that month’s import and expose the portal reason.

**Evidence** [__init__.py L228–256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L228-L256) `download_gstr_2b`

**Tests cited** `TestGSTR2b.test_unhandled_portal_answer_is_reported_not_skipped`

---

<a id="i-gstr2-reco-042"></a>

### I-GSTR2-RECO-042 · Assemble every 2B part before saving

`integration` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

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

**Evidence** [__init__.py L258–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L258-L276) `download_gstr_2b`; [__init__.py L1192–1212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1192-L1212) `merge_dicts`

**Tests cited** `TestGSTR2b.test_multi_file_download_keeps_every_files_invoices`, `TestMultiFileRawMerge.test_docs_concat_summary_comes_with_the_first_file`

---

<a id="i-gstr2-reco-043"></a>

### I-GSTR2-RECO-043 · Finish download progress and prompt regeneration

`automation` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

After either return download, notify the session user once if requests were queued, explaining automatic retries and tracking. If the last period lacked data, send final transaction progress of 100 percent for it with the last flag. For 2B then emit a regeneration event with registration and the remembered candidate if any.

**Conditions**

- Each notice depends independently on queued work, the last period lacking data or a regeneration candidate.

**Edge cases**

- The loops expect at least one period because the final check uses variables initialized inside the loop.

**Evidence** [__init__.py L157–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L157-L161) `download_gstr_2a`; [__init__.py L278–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L278-L292) `download_gstr_2b`; [__init__.py L526–538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L526-L538) `publish_2a_2b_queued_message`; [__init__.py L560–574](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L560-L574) `end_transaction_progress`; [__init__.py L89–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L89-L93) `download_gstr_2a`; [__init__.py L171–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L171-L174) `download_gstr_2b`

**Tests cited** `TestGSTR2b.test_unhandled_portal_answer_is_reported_not_skipped`

---

<a id="i-gstr2-reco-044"></a>

### I-GSTR2-RECO-044 · Collect IMS categories

`integration` · trigger `called-by:download_invoices` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Request B2B, B2BA, CN, CNA, DN and DNA, expanding note keys with the B2B prefix. Skip no-document responses and log token-bearing categories under IMS for ALL periods with token and integer retry minutes. Store other results by lower-case category, save the collection with no period and create the IMS return log. Notify queued users to await retries and additionally retry upload when `for_upload` is true. Send completion for any nonqueued result and return whether any category queued.

**Conditions**

- No-document responses take precedence over tokens.
- Any other untokenized response counts toward completion.

**Steps**

1. Request and classify sections.
2. Save the available collection and establish the log.
3. Signal queued and completed outcomes separately.

**Edge cases**

- Both completion and queued notifications can fire in the same run.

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

`validation` · trigger `called-by:download_gstr_2a` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Before storing a statement require a nonempty payload whose GSTIN and `fp` exactly equal the requested registration and period. Only a matching envelope can proceed.

**Conditions**

- The data, registration and period checks must all succeed.

**Refused when**

- A missing payload or either mismatch reports invalid portal data and advises retry or support.

**Evidence** [__init__.py L375–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L375-L385) `save_gstr_2a`

**Tests cited** `TestPurchaseReconciliationTool.test_upload_is_saved_under_the_gstin_and_month_in_the_file`

---

<a id="i-gstr2-reco-047"></a>

### I-GSTR2-RECO-047 · Keep raw 2A keys intact

`integration` · trigger `called-by:download_gstr_2a` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Take a shallow copy before normalizing the working payload. Translate excluded categories to lower-case action keys, falling back to lower-case category values. For each action key present create a category log and move its data to the lower-case category key. Store the original data with the exclusion keys preserved and process the normalized data with the same skipped categories.

**Conditions**

- Only present action keys create successful import logs.

**Steps**

1. Snapshot the original keys.
2. Log and rename received sections.
3. Store the snapshot then import.

**Evidence** [__init__.py L386–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L386-L400) `save_gstr_2a`; [__init__.py L32–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L32-L44) `<module>`

**Tests cited** `TestGSTR2a.test_raw_stored_before_rename`, `TestGSTR2a.test_queued_category_keeps_other_categories`

---

<a id="i-gstr2-reco-048"></a>

### I-GSTR2-RECO-048 · Validate the 2B envelope

`validation` · trigger `called-by:download_gstr_2b` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Unwrap the response data and require a nonempty block with the requested GSTIN. This check does not compare a period in the payload.

**Conditions**

- Both content and registration must match expectations.

**Refused when**

- Missing content or a different GSTIN reports invalid portal data and requests a retry or support.

**Edge cases**

- The caller must provide a response object exposing its data attribute.

**Evidence** [__init__.py L403–414](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L403-L414) `save_gstr_2b`

**Tests cited** `TestPurchaseReconciliationTool.test_upload_is_saved_under_the_gstin_and_month_in_the_file`

---

<a id="i-gstr2-reco-049"></a>

### I-GSTR2-RECO-049 · Persist the 2B snapshot

`integration` · trigger `called-by:download_gstr_2b` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence medium

Store a copy under the supplied period, then create the import log. Pass `docdata`, `docRejdata` and `gendt` as documents, rejected documents and generation date, then refresh import history for the period.

**Steps**

1. Store raw data.
2. Log the month.
3. Import both document sets and update history.

**Edge cases**

- The document block has no explicit empty dictionary fallback at this call.

**Open questions**

- Does every accepted empty statement include a document map, even if it has no categories?

**Evidence** [__init__.py L415–426](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L415-L426) `save_gstr_2b`

**Tests cited** `TestGSTR2b.test_multi_file_download_keeps_every_files_invoices`

---

<a id="i-gstr2-reco-050"></a>

### I-GSTR2-RECO-050 · Dispatch even absent sections

`automation` · trigger `called-by:save_gstr_2b` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

IMS saving uses the same dispatcher as both returns. Resolve the company by GSTIN and traverse the category enumeration, skipping excluded categories and those without a handler for the return. Instantiate each handler with company, GSTIN, period, category and generation date and supply the lower-case document and rejection blocks, defaulting missing rejection data to an empty map. Add returned counts with missing treated as zero. If no records were created and a period exists, emit 100 percent transaction progress.

**Conditions**

- Only supported, nonexcluded categories run.
- An absent category in a populated map is still passed to its handler.
- The final event requires a period and a zero total.

**Edge cases**

- A null main map cannot support the category lookup.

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

**Evidence** [__init__.py L513–518](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L513-L518) `_download_gstr_2a`; [__init__.py L521–523](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L521-L523) `clear_gstr_2a_category`; [gstr_utils.py L100–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L100-L125) `download_queued_request`; [gstr_utils.py L128–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L128-L182) `_download_queued_request`; [hooks.py L504–508](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L508) `<module>`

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

**Evidence** [gstr.py L14–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L14-L23) `get_mapped_value`; [gstr.py L26–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L26-L28) `to_period`; [gstr.py L31–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L31-L36) `add_original_details`; [steps.py L23–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L23-L25) `take`; [steps.py L63–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L63-L67) `decode`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `parse_datetime`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [gstr.py L6–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr.py#L6-L12) `<module>`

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

**Evidence** [gstr_2a.py L35–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L35-L38) `GSTR2a.setup`; [gstr_2a.py L40–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L40-L49) `GSTR2a.get_supplier_details`; [gstr_2a.py L14–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L14-L20) `<module>`; [gstr_2a.py L82–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/gstr_2a.py#L82-L83) `GSTR2a.get_download_details`; [gstr2.py L89–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L89-L97) `<module>`; [gstr2.py L253–254](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L253-L254) `<module>`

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

**Formula**

Document value = IGST + CGST + SGST + cess with each false amount treated as zero.

**Evidence** [isd.py L16–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/isd.py#L16-L46) `get_document_details_2a`; [gstr2.py L108–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L108-L130) `<module>`; [gstr2.py L157–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L157-L161) `<module>`; [gstr2.py L253–262](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr2.py#L253-L262) `<module>`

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

For TDS take `gstin_deductor`, `deductor_name` and `month` as supplier identity and period. Use `amt_ded` for taxable value and document value and `iamt`, `camt` and `samt` for the three GST heads.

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

**Porting notes**

- A partial category feed can reset a broader population than it replaces.

**Evidence** [ims.py L50–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L50-L53) `IMS.__init__`; [ims.py L55–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L55-L68) `IMS.create_transactions`; [ims.py L216–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L216-L233) `IMS.get_existing_transactions`; [ims.py L235–240](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L235-L240) `IMS.handle_missing_transactions`; [ims.py L242–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L242-L255) `IMS.reset_previous_ims_action`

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

`state` · trigger `called-by:update_previous_ims_action` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

For each error supplier index each `inv` entry by `inum` joined with an underscore to `stin`. Convert uploaded rows to internal form and compare each bill number and supplier GSTIN pair to that set. Skip failures and update previous actions only for the remainder.

**Conditions**

- The uploaded pair is absent from the error set.

**Edge cases**

- No date participates in the error key.

**Evidence** [ims.py L78–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L78-L93) `IMS.update_previous_ims_action`; [ims.py L23–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/ims.py#L23-L40) `<module>`

**Tests cited** `TestGSTInvoiceManagementSystem.test_upload_clears_declaration_flag`, `TestGSTInvoiceManagementSystem.test_update_previous_ims_action`

---

<a id="i-gstr2-reco-088"></a>

### I-GSTR2-RECO-088 · Match IMS in category order

`automation` · trigger `called-by:GSTInvoiceManagementSystem.autoreconcile_and_get_data` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Run invoice B2B, debit CDNR then credit CDNR passes. In each, select portal rows for the recipient and document type with blank or null match status, attach fiscal year from bill date and group by supplier GSTIN. Skip a pass without inward rows. Match purchases using GSTIN rules first, regroup both remaining sides by PAN and then use PAN rules.

**Conditions**

- Only a nonempty portal group triggers purchase lookup and matching.

**Steps**

1. Select unpaired inward rows.
2. Run registration comparisons.
3. Run PAN comparisons.

**Edge cases**

- The unmatched portal lookup filters by document type rather than classification.

**Evidence** [__init__.py L20–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L20-L46) `IMSReconciler.reconcile`; [__init__.py L111–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L111-L122) `InwardSupply.get_unmatched`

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

**Evidence** [__init__.py L50–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L50-L51) `InwardSupply.__init__`; [__init__.py L53–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L53-L72) `InwardSupply.get_all`; [__init__.py L124–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L124-L143) `InwardSupply.get_query`; [__init__.py L145–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L145-L175) `InwardSupply.get_fields`

**Tests cited** `TestGSTInvoiceManagementSystem.test_credit_note_is_signed_on_screen_but_not_for_upload`, `TestGSTInvoiceManagementSystem.test_linked_purchase_invoice_on_another_company_gstin_is_shown`

---

<a id="i-gstr2-reco-090"></a>

### I-GSTR2-RECO-090 · Sign portal credit notes for IMS

`calculation` · trigger `called-by:InwardSupply.get_fields` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Negate the taxable amount and the four GST amounts for Credit Note and ISD Credit Note. Keep the stored sign on every other type. The last non-ad-valorem component in the tax type list is excluded.

**Conditions**

- The document type belongs to the credit note pair.

**Formula**

Displayed component = stored component multiplied by negative one for a credit and positive one otherwise.

**Evidence** [__init__.py L177–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L177-L185) `InwardSupply.get_tax_fields`; [__init__.py L100–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L100-L100) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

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

Require Unreconciled and one of Registered Regular, Tax Deductor, Tax Collector or Input Service Distributor. Exclude the specific place-of-supply credit restriction while allowing a missing reason. Credit Note requires a return and the other passes require nonreturns. Attach fiscal year by bill date and group by supplier GSTIN.

**Conditions**

- The row passes the base query, category, status, eligibility and return tests.

**Evidence** [__init__.py L206–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L206-L227) `PurchaseInvoice.get_unmatched`

**Tests cited** `TestGSTInvoiceManagementSystem.test_auto_reconciliation`

---

<a id="i-gstr2-reco-095"></a>

### I-GSTR2-RECO-095 · Clamp declared tax amounts

`calculation` · trigger `called-by:apply_declared_overrides` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Convert each requested IGST, CGST, SGST and cess and each stored cap to floats. Limit each request to its cap with a lower bound of zero, then reduce both central and state amounts to the smaller of the two. Set reduction required only if any final amount is nonzero.

**Steps**

1. Apply individual bounds.
2. Equalize central and state amounts.
3. Derive the required flag.

**Edge cases**

- There is no explicit rounding at this stage.

**Formula**

Each head = maximum of zero and the smaller of requested and document amount. Both split heads then equal their minimum.

**Evidence** [__init__.py L362–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L362-L376) `_clean_declared`

**Tests cited** `TestGSTInvoiceManagementSystem.test_update_action_with_declared_overrides`

---

<a id="i-gstr2-reco-096"></a>

### I-GSTR2-RECO-096 · Mark changed declarations for upload

`state` · trigger `called-by:GSTInvoiceManagementSystem.update_action` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

Fetch the inward records named by the overrides and skip absent records or those with reduction blocked. Clean each override and use an empty string for missing remarks. Compare normalized remarks and floating reduction flag and declared amounts. Only on a difference write the cleaned values, remarks and a pending upload flag of one.

**Conditions**

- The stored row exists and permits reduction.
- A numeric or remarks change is needed.

**Edge cases**

- A remarks-only change suffices. The override lookup uses the override keys themselves.

**Evidence** [__init__.py L309–335](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L309-L335) `_declaration_changed`; [__init__.py L338–359](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L338-L359) `apply_declared_overrides`

**Tests cited** `TestGSTInvoiceManagementSystem.test_update_action_with_declared_overrides`, `TestGSTInvoiceManagementSystem.test_declaration_change_requeues_upload`

---

<a id="i-gstr2-reco-097"></a>

### I-GSTR2-RECO-097 · Generate the IMS view

`automation` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.autoreconcile_and_get_data` · applies to GST Invoice Management System · India-specific · confidence high

Require IMS write permission, then reconcile using the form’s company and GSTIN. Return refreshed invoice data and the pending action types. The displayed period is not part of these match filters.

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

**Evidence** [gst_invoice_management_system.py L94–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L94-L138) `GSTInvoiceManagementSystem.get_invoice_data`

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

Require IMS write permission and accept only Accepted, Rejected, Pending and No Action. Parse the selected invoice names only after validating the action.

**Conditions**

- The caller can write and the action belongs to the configured map.

**Refused when**

- Missing write permission denies changes.
- An unknown decision is identified as an invalid IMS choice.

**Porting notes**

- The handler receives an unrestricted list of inward names. Its local validation does not repeat the eligibility tests used by the browser.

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

**Evidence** [gst_invoice_management_system.py L165–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L165-L190) `GSTInvoiceManagementSystem.update_action`

**Tests cited** `TestGSTInvoiceManagementSystem.test_update_action`

---

<a id="i-gstr2-reco-102"></a>

### I-GSTR2-RECO-102 · Propagate an IMS decision

`state` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.update_action` · applies to GST Invoice Management System · India-specific · confidence high

After setting the decision, recalculate claims for the named invoices using the form period and new action. If declaration overrides were provided parse and apply them next. Return a fresh invoice view for the selected inward names so it shows persisted values.

**Conditions**

- The decision was accepted for processing.
- Only truthy overrides are applied.

**Steps**

1. Write the action.
2. Recalculate credit periods.
3. Apply overrides and reload.

**Porting notes**

- The override map is forwarded independently of the selection. The update helper checks the stored reduction block for each override name.

**Evidence** [gst_invoice_management_system.py L189–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L189-L201) `GSTInvoiceManagementSystem.update_action`; [__init__.py L338–352](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L338-L352) `apply_declared_overrides`

**Tests cited** `TestGSTInvoiceManagementSystem.test_update_action_with_declared_overrides`, `TestGSTInvoiceManagementSystem.test_itc_claim_period_on_ims_action`, `TestGSTInvoiceManagementSystem.test_itc_claim_period_no_change_when_filed`

---

<a id="i-gstr2-reco-103"></a>

### I-GSTR2-RECO-103 · Preview an IMS pairing

`report` · trigger `api:india_compliance.gst_india.doctype.gst_invoice_management_system.gst_invoice_management_system.GSTInvoiceManagementSystem.get_invoice_details` · applies to GST Invoice Management System · India-specific · confidence high

With IMS write access, fetch a supplied inward name within the registration and a supplied purchase name within the company. Leave each absent or unfound side empty. Process one comparison with both source objects retained and return that row.

**Conditions**

- Only populated names cause lookups.

**Refused when**

- Without write permission the preview is denied.

**Evidence** [gst_invoice_management_system.py L203–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L203-L232) `GSTInvoiceManagementSystem.get_invoice_details`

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

Require IMS write permission. Search Purchase Invoices regardless of requested type, using the supplier GSTIN as a substring and adding GST category and return status. Apply a posting range only when both dates exist, with no fallback. Unless showing matched rows require Unreconciled. Return formatted options and the filters.

**Conditions**

- Both dates must exist for date filtering.
- The matched toggle removes only the status restriction.

**Refused when**

- Without IMS write access search is denied.

**Edge cases**

- The query call supplies no company or recipient filter.

**Evidence** [gst_invoice_management_system.py L268–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L268-L289) `GSTInvoiceManagementSystem.get_link_options`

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

**Porting notes**

- Completion depends on the client receiving the event.

**Evidence** [gst_invoice_management_system.py L336–349](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L336-L349) `sync_with_gstn_and_reupload`; [gst_invoice_management_system.py L409–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L409-L429) `download_and_upload_ims_invoices`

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

**Evidence** [gst_invoice_management_system.py L352–363](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L352-L363) `check_action_status`; [gst_invoice_management_system.py L510–531](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L510-L531) `process_save_or_reset_ims`; [gst_return_log.py L212–215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L212-L215) `GSTReturnLog.get_unprocessed_action`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L79-L85) `<module>`; [gstr_utils.py L185–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L185-L210) `publish_action_status_notification`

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

**Evidence** [gst_invoice_management_system.py L366–371](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L366-L371) `download_excel_report`; [gst_invoice_management_system.py L570–585](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L570-L585) `BuildExcelIMS.export_data`; [gst_invoice_management_system.py L587–589](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L587-L589) `BuildExcelIMS.set_headers`; [gst_invoice_management_system.py L591–598](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L591-L598) `BuildExcelIMS.set_filters`; [gst_invoice_management_system.py L600–602](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L600-L602) `BuildExcelIMS.get_file_name`; [gst_invoice_management_system.py L604–668](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L604-L668) `BuildExcelIMS.get_invoice_columns`

---

<a id="i-gstr2-reco-118"></a>

### I-GSTR2-RECO-118 · Displace existing manual links

`state` · trigger `called-by:PurchaseReconciliationTool.link_documents` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

If purchase name, inward name or target type is absent return two empty lists. Otherwise, when the inward row already links somewhere, mark the old book name Unreconciled using the supplied target type and unlink that row. Find every other inward row linked to the requested target type and name and unlink them as well, tracking displaced names.

**Conditions**

- All three arguments are required.
- Displacement requires existing links.

**Steps**

1. Verify the three inputs.
2. Release the old book associated with this inward document.
3. Release any inward documents associated with the requested book.

**Porting notes**

- The first status update uses the new type even if the previous type differed.

**Evidence** [purchase_reconciliation_utils.py L22–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L22-L42) `link_documents`

**Tests cited** `TestGSTInvoiceManagementSystem.test_link_documents_with_none_purchase_invoice_name`, `TestGSTInvoiceManagementSystem.test_link_documents_with_none_link_doctype`, `TestPurchaseReconciliationTool.test_link_documents_with_none_inward_supply_name`, `TestPurchaseReconciliationTool.test_link_documents_with_none_purchase_invoice_name`, `TestPurchaseReconciliationTool.test_link_documents_with_none_link_doctype`, `TestPurchaseReconciliationTool.test_linking_a_2b_invoice_replaces_the_match_missing_from_2b`

---

<a id="i-gstr2-reco-119"></a>

### I-GSTR2-RECO-119 · Install a manual match

`state` · trigger `called-by:PurchaseReconciliationTool.link_documents` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Set the inward target and Manual Match, then mark the selected purchase Match Found. Recalculate its credit period using the new association and requested type. Append both new names to the displaced collections and return book names first.

**Conditions**

- Complete link arguments have passed the preceding check.
- Status updates skip empty name sets.

**Steps**

1. Write the target and status.
2. Recalculate the claim.
3. Return all affected names.

**Evidence** [purchase_reconciliation_utils.py L43–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L43-L58) `link_documents`; [purchase_reconciliation_utils.py L310–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L310-L314) `set_reconciliation_status`; [purchase_reconciliation_utils.py L22–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L22-L27) `link_documents`; [purchase_reconciliation_utils.py L35–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L35-L42) `link_documents`

**Tests cited** `TestPurchaseReconciliationTool.test_linking_a_2b_invoice_replaces_the_match_missing_from_2b`, `TestPurchaseReconciliationTool.test_isd_invoice_manual_link_and_unlink`

---

<a id="i-gstr2-reco-120"></a>

### I-GSTR2-RECO-120 · Release both sides of matched rows

`state` · trigger `called-by:PurchaseReconciliationTool.unlink_documents` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Parse the rows and exclusion option. Skip rows lacking either name and deduplicate remaining inward names and book names separately. Set Purchase Invoice, Bill of Entry and ISD Recipient Invoice groups to Unreconciled, then clear inward links using the exclusion option. Keep the claim period and return the union of book names and the inward set.

**Conditions**

- Both names are present.
- Only recognized purchase types receive a status write.

**Edge cases**

- Unknown book types still contribute an inward name.

**Evidence** [purchase_reconciliation_utils.py L61–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L61-L93) `unlink_documents`; [purchase_reconciliation_utils.py L310–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L310-L314) `set_reconciliation_status`

**Tests cited** `TestGSTInvoiceManagementSystem.test_unlink_documents`, `TestPurchaseReconciliationTool.test_unlink_documents_skips_rows_with_nothing_to_unlink`, `TestPurchaseReconciliationTool.test_isd_invoice_manual_link_and_unlink`

---
