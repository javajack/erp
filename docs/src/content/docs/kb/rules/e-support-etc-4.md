---
title: "E-SUPPORT-ETC: rules 369 to 372"
description: "Rule catalogue for Support, maintenance, quality and telephony, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Support, maintenance, quality and telephony](/kb/setup-crm/e-support-etc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-support-etc-369"></a>

### E-SUPPORT-ETC-369 · Fetching warranty claims into a draft visit

`integration` · trigger `client` · applies to Maintenance Visit, Warranty Claim · confidence medium

A draft Maintenance Visit offers to get items from Warranty Claims. The claim picker is limited to the company of the visit and to the statuses written as Open and Work in Progress, is dated by `complaint_date`, and presets the `customer` filter when the visit already has a customer. The chosen claims are mapped one after another into the same visit: each call receives the result of the previous one as its target.

**Conditions**

- The visit is a draft (`docstatus` 0).

**Edge cases**

- A claim that is blocked because it already has a fully completed visit makes the method return nothing: the rows gathered before it are lost for the next claim, which starts a new visit, and when it is the last one nothing is returned.
- The picker spells the status Work in Progress while the claim stores Work In Progress, so matching depends on the database ignoring letter case.

**Evidence** [maintenance_visit.js L79–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_visit/maintenance_visit.js#L79-L120) `<module>`; [mapper.py L52–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L52-L55) `map_docs`; [warranty_claim.py L144–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L144-L157) `make_maintenance_visit`; [utils.js L1170–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1170-L1178) `<module>`; [warranty_claim.json L63–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.json#L63-L73) `<module>`

---

<a id="e-support-etc-370"></a>

### E-SUPPORT-ETC-370 · Call popup: caller identity and record creation

`integration` · trigger `client` · applies to Call Log, Contact, Customer, Lead · confidence high

The popup names the caller after the first Contact row in the links of the call, using its title or else its name, and shows an unknown caller when there is none. With a linked contact it offers to open that contact. Without one it offers to create a Contact whose phone row holds the caller number (`from`) and is marked as primary mobile, a Customer with `mobile_no` set to that number, or a Lead with `mobile_no` set to that number.

**Evidence** [call_popup.js L2–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L2-L4) `CallPopup`; [call_popup.js L76–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L76-L85) `CallPopup`; [call_popup.js L110–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L110-L146) `CallPopup`; [call_popup.js L212–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/call_popup/call_popup.js#L212-L225) `CallPopup`; [call_log.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L141-L142) `CallLog.trigger_call_popup`

---

<a id="e-support-etc-371"></a>

### E-SUPPORT-ETC-371 · Which visit rows block cancelling a claim

`validation` · trigger `validate` · applies to Warranty Claim · confidence high

The check that stops a claim from being cancelled (see [E-SUPPORT-ETC-304](/kb/rules/e-support-etc-3/#e-support-etc-304)) finds visits by the purpose row value `prevdoc_docname` alone; the row document type is not compared. It returns one visit name per matching row, and the refusal lists those names joined by commas, so a visit with several matching rows is named several times.

**Refused when**

- Refused when at least one purpose row of a visit that is not cancelled carries the claim name; the user is told to cancel the listed visits first.

**Evidence** [warranty_claim.py L113–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/warranty_claim/warranty_claim.py#L113-L122) `WarrantyClaim.validate_no_active_visits`

---

<a id="e-support-etc-372"></a>

### E-SUPPORT-ETC-372 · Repeated call summaries replace the field and add comments

`automation` · trigger `api:erpnext.telephony.doctype.call_log.call_log.add_call_summary_and_call_type` · applies to Call Log · confidence high

Each successful use of the summary method (see [E-SUPPORT-ETC-345](/kb/rules/e-support-etc-3/#e-support-etc-345)) overwrites the `summary` field of the call with the new text and adds one more comment carrying that text. Comments from earlier uses are not changed or removed, so the timeline keeps every version while the field holds only the latest.

**Evidence** [call_log.py L165–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/telephony/doctype/call_log/call_log.py#L165-L169) `add_call_summary_and_call_type`

---
