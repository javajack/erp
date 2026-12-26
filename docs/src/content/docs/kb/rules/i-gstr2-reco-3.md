---
title: "I-GSTR2-RECO: rules 244 to 290"
description: "Rule catalogue for Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management](/kb/india-gst/i-gstr2-reco/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr2-reco-244"></a>

### I-GSTR2-RECO-244 · Show reconciliation document details

`report` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Sort filtered documents by supplier and index by purchase name joined to inward name with a tilde, falling back to registration when neither exists. Show supplier, bill number and date, classification, match, inward and purchase links, both differences, discrepancy labels, credit availability, IRN indicator and action. Leave the IRN indicator blank without an inward name, green for a populated IRN on an inward record and red for an absent IRN on that record.

**Conditions**

- Only inward records get an IRN indicator.

**Evidence** [purchase_reconciliation_tool.js L564–672](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L564-L672) `<module>`; [purchase_reconciliation_tool.js L1269–1279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1269-L1279) `<module>`

---

<a id="i-gstr2-reco-245"></a>

### I-GSTR2-RECO-245 · Export the selected reconciliation scope

`report` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Reapply active filters and any selected supplier registration equality condition. Collect each populated purchase and inward name and compute both summaries on the resulting rows. Submit those collections and the current form to export, setting supplier-specific mode exactly when a supplier row was supplied.

**Conditions**

- At least one filtered row must remain.
- Selecting a supplier additionally restricts rows to that registration and selects supplier-specific export.

**Refused when**

- No filtered data blocks export and reports an empty selection.

**Evidence** [purchase_reconciliation_tool.js L361–384](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L361-L384) `<module>`; [purchase_reconciliation_tool.js L779–791](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L779-L791) `<module>`

---

<a id="i-gstr2-reco-246"></a>

### I-GSTR2-RECO-246 · Prepare a supplier communication

`integration` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Request an attachment for the supplier-filtered view first. If a default email template exists render it with supplier data overlaying form data. Resolve the supplier’s default contact email when possible, otherwise use an empty recipient list. Open the communication composer with the returned attachment, subject, message and recipients and no automatic document print. No send occurs here.

**Conditions**

- A template must exist for rendering and supplier must exist for contact lookup.

**Settings**

- The form metadata `default_email_template` supplies the message template.

**Refused when**

- Missing Supplier read access blocks contact lookup.

**Evidence** [purchase_reconciliation_tool.js L1152–1221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1152-L1221) `<module>`; [__init__.py L371–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L371-L376) `get_party_contact_details`

---

<a id="i-gstr2-reco-247"></a>

### I-GSTR2-RECO-247 · Choose detail actions by missing side

`defaulting` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Book-only rows offer link to GST Inward Supply or Ignore. For portal-only rows default the missing book to Bill of Entry for IMPG or IMPGSEZ, ISD Recipient Invoice for ISD or ISDA and Purchase Invoice otherwise. Offer all three book types, link, Pending and Ignore, adding Create only when Purchase Invoice is the missing type. Complete pairs offer unlink, accept and pending plus copy except for distributor invoices. Copy does nothing without chosen fields.

**Conditions**

- The visible choices depend on match status and missing or linked book type.

**Evidence** [purchase_reconciliation_tool.js L794–842](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L794-L842) `<module>`

---

<a id="i-gstr2-reco-248"></a>

### I-GSTR2-RECO-248 · Screen bulk purchase decisions

`validation` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Expose row actions only with data. With an active tab use explicitly supplied rows or expand the checked selection. Keep only complete pairs for actions containing Accept, only incomplete pairs for Ignore, and exclude Only in Books for Pending. Notify the user of skipped rows, proceeding with valid survivors and stopping if none remain.

**Conditions**

- An active tab and nonempty selection are required.
- Each decision has its own row predicate.

**Refused when**

- An empty selection prompts row selection.
- Acceptance skips incomplete pairs and explains that a match is needed.
- Ignore skips pairs and explains that a side must be missing.
- Pending skips book-only rows and reports the restriction.

**Evidence** [purchase_reconciliation_tool.js L728–748](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L728-L748) `<module>`; [purchase_reconciliation_tool.js L1293–1359](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1293-L1359) `<module>`; [purchase_reconciliation_tool.js L1373–1375](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1373-L1375) `<module>`

---

<a id="i-gstr2-reco-249"></a>

### I-GSTR2-RECO-249 · Reflect actions optimistically

`state` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Send surviving rows and the requested action to the server. Without waiting for its reply update the displayed action on rows whose JSON serialization equals a selected row, keep all rows, refresh, clear checked items and show success.

**Conditions**

- At least one affected row remains.
- Only equal serialized rows get the local action.

**Porting notes**

- The immediate success indication does not establish that persistence succeeded.

**Evidence** [purchase_reconciliation_tool.js L1359–1379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1359-L1379) `<module>`; [actions.js L267–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/actions.js#L267-L273) `<module>`

---

<a id="i-gstr2-reco-250"></a>

### I-GSTR2-RECO-250 · Initialize the import dialog

`defaulting` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require company and start with 2B, allowing 2A. Default registration, period and dates from the form. Offer All before non-ISD company registrations. In download mode allow a date range for Custom and recalculate other period choices through the server. File mode hides the period selector, offers a read-only upload month and accepts JSON attachments. Refresh history on input changes.

**Conditions**

- A company is required.
- Only Custom exposes the date range and only file mode exposes attachment fields.

**Refused when**

- Without company the dialog stops and asks for one.

**Evidence** [purchase_reconciliation_tool.js L844–910](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L844-L910) `<module>`; [purchase_reconciliation_tool.js L1024–1096](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1024-L1096) `<module>`; [purchase_reconciliation_tool.js L22–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L22-L25) `<module>`

---

<a id="i-gstr2-reco-251"></a>

### I-GSTR2-RECO-251 · Cache dialog history requests

`report` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Require registration, return type and range and skip consecutive identical serialized requests including mode. Convert list replies to ordered maps and retain text replies as empty-state notices. Display pending periods with registrations, hiding dated history for All. A textual pending reply sets the no-pending flag.

**Conditions**

- All three inputs exist and the signature changed.
- History requires a specific registration.

**Porting notes**

- The signature is set before the request finishes.

**Evidence** [purchase_reconciliation_tool.js L951–992](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L951-L992) `<module>`; [purchase_reconciliation_tool.js L1098–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1098-L1117) `<module>`

---

<a id="i-gstr2-reco-252"></a>

### I-GSTR2-RECO-252 · Extract and submit an upload month

`validation` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

On attachment ask the server for the return-specific month. Clear the attachment and refuse if no month comes back, otherwise populate the read-only period. On upload require file and period, register transaction progress, submit type, selected GSTIN, period and path and close the dialog.

**Conditions**

- A populated attachment triggers period detection.
- Both a file and a detected month are required for submission.

**Refused when**

- An unrecognized file is removed and reported as unsuitable for the chosen type.
- A missing file prompts file selection.
- A missing month prompts checking the file.

**Evidence** [purchase_reconciliation_tool.js L892–909](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L892-L909) `<module>`; [purchase_reconciliation_tool.js L921–934](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L921-L934) `<module>`; [purchase_reconciliation_tool.js L994–1022](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L994-L1022) `<module>`

---

<a id="i-gstr2-reco-253"></a>

### I-GSTR2-RECO-253 · Dispatch downloads by registration

`automation` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Download All disables the missing-only option. Download Missing stops when the dialog has no pending periods. Expand All through company GSTIN lookup with distributor exclusion off by default, otherwise use one registration. For each independently start progress and submit type, dates, registration, explicit period if any and the inverse of missing-only as force. Show any returned job notice.

**Conditions**

- The missing-only option defaults true and the dialog checks the pending flag only in that mode.

**Refused when**

- An empty pending list on a missing-only request shows a notice and skips download.

**Edge cases**

- The All expansion can include distributor registrations excluded from the picker.

**Porting notes**

- Asynchronous calls share form progress without awaiting one another.

**Evidence** [purchase_reconciliation_tool.js L912–920](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L912-L920) `<module>`; [purchase_reconciliation_tool.js L936–949](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L936-L949) `<module>`; [purchase_reconciliation_tool.js L1120–1150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1120-L1150) `<module>`; [utils.js L150–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L150-L157) `<module>`

---

<a id="i-gstr2-reco-254"></a>

### I-GSTR2-RECO-254 · Track import progress and suppress false success

`state` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Clear the incomplete flag at start. Subscribe downloads to API and transaction progress and uploads only to transaction progress. Remember the period flagged last. On transaction progress exactly 100 for that period wait 1000 milliseconds, hide progress and refresh, showing success only if no incomplete flag. After another 2000 milliseconds clear the headline and retrigger registration checks. A download message hides progress and marks incomplete only for orange or red.

**Conditions**

- Completion needs non-API progress of 100 and the remembered final period.
- Only orange and red suppress the success headline.

**Porting notes**

- Listeners are added on each start. The upload branch has no independent last-period initialization.

**Evidence** [purchase_reconciliation_tool.js L124–173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L124-L173) `<module>`; [purchase_reconciliation_tool.js L1014–1021](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L1014-L1021) `<module>`

---

<a id="i-gstr2-reco-255"></a>

### I-GSTR2-RECO-255 · Regenerate and redownload a missing statement

`automation` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence medium

After a regeneration event wait 1000 milliseconds, notify the user and request generation for the registration, month and tool. Stop on an exception response or an OTP request. Poll the returned reference after delays of 2000, 3000, 15000, 30000, 60000, 120000, 300000, 600000 and 720000 milliseconds, advancing on IP. A P result redownloads only that period and an ER result shows the returned error. On the first IP reply, however, the waiting promise is settled with the value of the next polling call, which returns nothing, so the final callback receives an undefined status and fails when reading it. Later polls still run but their outcome is ignored.

**Conditions**

- A regeneration event starts the flow.
- A response with data initiates polling.
- A redownload happens only when the first status reply is already P.

**Refused when**

- A generation error other than an OTP request raises the portal explanation.
- An ER result delivered by the first reply displays a red failure message.

**Edge cases**

- The failure result prepared at the retry limit has no effect, because the promise was already settled at the first IP reply.
- A status other than P or ER does nothing.

**Porting notes**

- Resolve the promise only with a terminal status so that an intermediate IP does not end the wait.

**Evidence** [purchase_reconciliation_tool.js L175–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L175-L207) `<module>`; [gstr_2b.js L5–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gstr_2b.js#L5-L76) `<module>`

---

<a id="i-gstr2-reco-256"></a>

### I-GSTR2-RECO-256 · Maintain import attempts

`state` · trigger `called-by:create_import_log` · applies to GST Inward Supply, Purchase Reconciliation Tool, GST Return Log · India-specific · confidence high

Find or create one import log by GSTIN, return type and period, adding classification to the lookup only when supplied. A truthy retry estimate sets request time to now plus that many minutes. Replace request ID, no-data and no-redownload flags with supplied values or their null and false defaults, stamp the update time and save bypassing permissions. A request ID enables the scheduled queued-download job when the scheduler entry exists.

**Conditions**

- The retry estimate must be truthy to write a time.
- Only a populated request ID restarts polling.

**Edge cases**

- An omitted retry estimate does not erase an earlier request time.
- When no classification is given, the lookup can match any existing row of that registration, return type and period.

**Evidence** [__init__.py L152–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L152-L155) `download_gstr_2a`; [__init__.py L217–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L217-L225) `download_gstr_2b`; [__init__.py L330–341](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L330-L341) `download_ims_invoices`; [gstr_import_log.py L13–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L13-L47) `create_import_log`; [gstr_import_log.py L50–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L50-L59) `toggle_scheduled_jobs`

**Tests cited** `TestGSTR2a.test_queued_category_keeps_other_categories`, `TestGSTR2b.test_not_generated_period_with_3b_filed_is_not_regenerated`

---

<a id="i-gstr2-reco-257"></a>

### I-GSTR2-RECO-257 · Lock and replace the raw statement

`state` · trigger `called-by:store_raw_return_data` · applies to GST Inward Supply, Purchase Reconciliation Tool, GST Return Log · India-specific · confidence high

Within a file lock derived from the return type, period and registration log name, load or create the company’s return log. Retain requested keys from existing data when available and overlay the received payload so new keys win. Compress compact JSON using gzip and insert a private attachment or overwrite the existing one. Save its URL in `raw_gov_data` and clear `section_summary`. A missing file while reading retained values clears its reference.

**Conditions**

- Only a nonempty preservation list requests prior data.
- Existing file content is otherwise replaced by default.

**Steps**

1. Lock the log key.
2. Resolve any preserved sections.
3. Write the compressed attachment and invalidate the summary.

**Porting notes**

- The lock protects the raw snapshot, not the entire transaction matching process.

**Evidence** [__init__.py L386–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L386-L400) `save_gstr_2a`; [__init__.py L415–418](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L415-L418) `save_gstr_2b`; [gst_return_log.py L347–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L347-L356) `store_raw_return_data`; [gst_return_log.py L383–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L383-L397) `get_gst_return_log`; [gst_return_log.py L33–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L33-L35) `<module>`; [gst_return_log.py L64–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L64-L72) `GSTReturnLog.get_json_for`; [gst_return_log.py L74–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L74-L114) `GSTReturnLog.update_json_for`; [gst_return_log.py L337–340](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L337-L340) `get_compressed_data`

**Tests cited** `TestGSTR2a.test_raw_stored_before_rename`, `TestGSTR2a.test_queued_category_keeps_other_categories`

---

<a id="i-gstr2-reco-258"></a>

### I-GSTR2-RECO-258 · Initialize the IMS action log

`state` · trigger `called-by:download_ims_invoices` · applies to GST Invoice Management System, GST Return Log · India-specific · confidence high

After saving the received IMS collection resolve the company from the registration. If the IMS ALL return log already exists do nothing. Otherwise insert a GST Return Log with that company, GSTIN, period ALL and type IMS.

**Conditions**

- Creation requires no existing IMS ALL log for that registration.

**Evidence** [__init__.py L346–350](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L346-L350) `download_ims_invoices`; [gst_return_log.py L369–380](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L369-L380) `create_ims_return_log`

---

<a id="i-gstr2-reco-259"></a>

### I-GSTR2-RECO-259 · Cache validated portal sessions

`integration` · trigger `called-by:TaxpayerBaseAPI.validate_auth_token` · applies to GST Inward Supply, Purchase Reconciliation Tool, GST Return Log · India-specific · confidence high

When manual download reaches authentication check the GSTIN-specific authenticated cache. On a hit skip the probe. Otherwise request filing preference from returns with GETPREF for the current April-based year, expressed as full start year, hyphen and last two digits of end year. Cache a successful probe for 15 minutes.

**Conditions**

- The registration is not already cached and the probe succeeds before the cache is populated.

**Evidence** [purchase_reconciliation_tool.py L185–196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L185-L196) `PurchaseReconciliationTool.download_gstr`; [gst_invoice_management_system.py L298–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L298-L307) `download_invoices`; [taxpayer_base.py L503–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L503-L522) `TaxpayerBaseAPI.validate_auth_token`; [taxpayer_base.py L524–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L524-L525) `TaxpayerBaseAPI.fetch_filing_preference`; [taxpayer_base.py L527–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L527-L535) `TaxpayerBaseAPI.get_fy`

---

<a id="i-gstr2-reco-260"></a>

### I-GSTR2-RECO-260 · Address the statement APIs

`integration` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool, GST Return Log · India-specific · confidence high

For 2A issue GET to `returns/gstr2a` with the selected section action and period in `ret_period`. For 2B use `returns/gstr2b` and GET2B with `rtnprd` plus `file_num` only for a truthy part number. Regenerate by PUT with action GEN2B and data containing recipient `rtin` and month `itcprd`. Poll with GET action GENSTS2B, `gstin` and `int_tran_id`.

**Conditions**

- Part numbering is optional on 2B downloads.

**Evidence** [__init__.py L107–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L107-L112) `download_gstr_2a`; [__init__.py L185–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L185-L190) `download_gstr_2b`; [__init__.py L261–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L261-L264) `download_gstr_2b`; [__init__.py L583–585](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L583-L585) `regenerate_gstr_2b`; [__init__.py L600–602](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L600-L602) `check_regenerate_status`; [taxpayer_returns.py L66–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L66-L69) `<module>`; [taxpayer_returns.py L70–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L70-L81) `GSTR2bAPI.get_data`; [taxpayer_returns.py L83–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L83-L90) `GSTR2bAPI.regenerate`; [taxpayer_returns.py L92–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L92-L100) `GSTR2bAPI.generation_status`; [taxpayer_returns.py L106–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L106-L113) `GSTR2aAPI.get_data`

---

<a id="i-gstr2-reco-261"></a>

### I-GSTR2-RECO-261 · Interpret portal response codes

`integration` · trigger `called-by:download_gstr` · applies to GST Inward Supply, Purchase Reconciliation Tool, GST Return Log · India-specific · confidence high

The returns API maps RET11416, RET13508, RET13509, RET13510, RET2B1016, RT-3BAS1009, RET11417 and RETWEB_04 to no documents. RET2B1023 and GTR2B-002 indicate missing generation, RET2B1018 an early request and RTN_24 a queued request. GTR2B-001 and RTNECO-01 mean inapplicable. RET11402 and RET2B1010 indicate authorization failure and IMS2005 indicates no generation needed. These mappings extend the underlying taxpayer response handling.

**Edge cases**

- A failed portal response whose code is in no list raises an error carrying the portal message, which ends the download run.
- A response classed as authorization failure makes the request layer start OTP authentication instead of returning the response.

**Evidence** [__init__.py L109–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L109-L130) `download_gstr_2a`; [__init__.py L185–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L185-L200) `download_gstr_2b`; [__init__.py L217–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L217-L231) `download_gstr_2b`; [taxpayer_returns.py L12–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L12-L34) `<module>`; [taxpayer_base.py L355–395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L355-L395) `TaxpayerBaseAPI._request`; [taxpayer_base.py L451–463](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L451-L463) `TaxpayerBaseAPI.handle_error_response`

---

<a id="i-gstr2-reco-262"></a>

### I-GSTR2-RECO-262 · Address the IMS exchange

`integration` · trigger `called-by:get_data_for_upload` · applies to GST Invoice Management System, GST Return Log · India-specific · confidence high

Use `returns/ims`. GETINV reads one section by GSTIN and section. Submit grouped invoice data by PUT with `rtin`, `reqtyp` and `invdata` inside data. For save the action and request type are SAVE. For reset the action is RESETIMS and request type RESET. Poll using REQSTS with GSTIN and `int_tran_id`.

**Evidence** [__init__.py L317–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L317-L326) `download_ims_invoices`; [gst_invoice_management_system.py L448–452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L448-L452) `save_ims_invoices`; [gst_invoice_management_system.py L471–475](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L471-L475) `reset_ims_invoices`; [gst_invoice_management_system.py L516–519](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L516-L519) `process_save_or_reset_ims`; [taxpayer_returns.py L336–338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L336-L338) `<module>`; [taxpayer_returns.py L340–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L340-L348) `IMSAPI.get_data`; [taxpayer_returns.py L366–373](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L366-L373) `IMSAPI.save`; [taxpayer_returns.py L375–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L375-L386) `IMSAPI.reset`; [taxpayer_returns.py L388–393](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L388-L393) `IMSAPI.get_request_status`

---

<a id="i-gstr2-reco-263"></a>

### I-GSTR2-RECO-263 · Read queued portal files

`integration` · trigger `called-by:_download_queued_request` · applies to GST Inward Supply, Purchase Reconciliation Tool, GST Return Log · India-specific · confidence high

Use FILEDET with token and period for returns, or GSTIN and token for IMS. Both pass a queued response back unchanged and the general returns path also passes through a no-documents response. Otherwise retrieve the listed files in order and verify each downloaded hash before extracting, decrypting, decoding and parsing JSON. Use the first populated result as the base and merge later results recursively.

**Conditions**

- Outstanding queued responses bypass file retrieval.
- An empty response by status also bypasses it on the general returns path.

**Refused when**

- A file hash mismatch stops processing and identifies a potentially damaged or altered file.

**Edge cases**

- The IMS file fetch passes back only a queued response. Any other response without file details, including a no-documents one, goes on to file retrieval and fails there, after which the retry job deletes the request log.

**Evidence** [__init__.py L513–518](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L513-L518) `_download_gstr_2a`; [gstr_utils.py L152–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L152-L158) `_download_queued_request`; [taxpayer_returns.py L36–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L36-L37) `ReturnsAPI.download_files`; [taxpayer_base.py L489–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L489-L501) `TaxpayerBaseAPI.get_files`; [taxpayer_returns.py L350–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L350-L351) `IMSAPI.download_files`; [taxpayer_returns.py L353–364](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L353-L364) `IMSAPI.get_files`; [taxpayer_base.py L78–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L78-L92) `FilesAPI.get_all`; [taxpayer_base.py L94–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L94-L105) `FilesAPI.process_response`; [taxpayer_base.py L107–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L107-L109) `FilesAPI.decrypt_data`

---

<a id="i-gstr2-reco-264"></a>

### I-GSTR2-RECO-264 · Supplier, document and amount fields of an inward record

`data-model` · trigger `client` · applies to GST Inward Supply · India-specific · confidence high

Besides what [I-GSTR2-RECO-001](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-001) and [I-GSTR2-RECO-003](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-003) describe, GST Inward Supply holds `supplier_name`, an indexed `supplier_gstin` and `place_of_supply` as Data; `document_value` as Float; `diffprcnt`, `port_code`, `irn_source` and `irn_number` as Data; `irn_gen_date` as Date; `bill_no` and `original_bill_no` as Data; `bill_date` and `original_bill_date` as Date; the `is_reverse_charge` checkbox defaulting to 0; and `igst`, `cgst`, `sgst`, `cess` and `taxable_value` as Float. The `items` table is described in [I-GSTR2-RECO-004](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-004). These definitions declare no mandatory, fetched or edit-after-submit setting.

**Evidence** [gst_inward_supply.json L96–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L96-L224) `<module>`; [gst_inward_supply.json L360–421](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L360-L421) `<module>`; [gst_inward_supply.py L13–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L13-L26) `<module>`

---

<a id="i-gstr2-reco-265"></a>

### I-GSTR2-RECO-265 · Amendment, 2B and supplier filing fields

`data-model` · trigger `client` · applies to GST Inward Supply · India-specific · confidence high

GST Inward Supply records `reason_itc_unavailability`, `other_return_period` and `amendment_type` as Data and `is_amended` as a checkbox defaulting to 0. Supplier filing is held in `sup_return_period` as Data, the `gstr_1_filled` and `gstr_3b_filled` checkboxes defaulting to 0, and the `gstr_1_filing_date` and `registration_cancel_date` dates. The 2B origin is held in `return_period_2b` as Data and `gen_date_2b` as Date. These fields are not marked read-only or mandatory.

**Evidence** [gst_inward_supply.json L230–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L230-L269) `<module>`; [gst_inward_supply.json L314–359](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L314-L359) `<module>`; [gst_inward_supply.py L13–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L13-L26) `<module>`

---

<a id="i-gstr2-reco-266"></a>

### I-GSTR2-RECO-266 · System-maintained IMS and declaration fields

`data-model` · trigger `client` · applies to GST Inward Supply · India-specific · confidence high

Read-only Data fields `ims_action` and `supplier_return_form` show the portal state. Read-only checkboxes default to 0: `is_pending_action_allowed`, `is_supplier_return_filed`, `itc_reduction_required`, `is_itc_reduction_blocked` and `is_remarks_blocked`. `declared_igst`, `declared_cgst`, `declared_sgst` and `declared_cess` are read-only Float fields and `remarks` is read-only Small Text. Hidden read-only fields keep `previous_ims_action`, the local `previous_action` (No Action, Accept, Ignore or Pending), the download-origin flags `is_downloaded_from_ims`, `is_downloaded_from_2b` and `is_downloaded_from_2a`, and `is_declaration_pending_upload`, which marks declared credit changed after an upload so that it is sent again on the next save even if the decision is unchanged.

**Evidence** [gst_inward_supply.json L421–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L421-L494) `<module>`; [gst_inward_supply.json L495–563](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L495-L563) `<module>`; [gst_inward_supply.py L13–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L13-L26) `<module>`

---

<a id="i-gstr2-reco-267"></a>

### I-GSTR2-RECO-267 · Inward record list and search settings

`data-model` · trigger `client` · applies to GST Inward Supply · India-specific · confidence high

The list is sorted by `creation` descending with a `grid_page_length` of 50 and dynamic row format. Link search looks in `bill_date`, `supplier_name`, `bill_no` and `document_value`. `classification`, `match_status`, `bill_no` and `bill_date` are list columns. `classification`, `match_status` and `action` are standard filters. `supplier_gstin` and `link_name` carry search indexes.

**Evidence** [gst_inward_supply.json L564–611](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L564-L611) `<module>`; [gst_inward_supply.json L129–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L129-L168) `<module>`; [gst_inward_supply.json L281–313](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L281-L313) `<module>`; [gst_inward_supply.json L366–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.json#L366-L377) `<module>`; [gst_inward_supply.py L13–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_inward_supply/gst_inward_supply.py#L13-L26) `<module>`

---

<a id="i-gstr2-reco-268"></a>

### I-GSTR2-RECO-268 · Explain match statuses on hover

`report` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

Each match status in the grids carries a hover text. Exact Match means bill number, GSTIN, place of supply, reverse charge and every tax amount agree. Suggested Match means the same invoice with small gaps: a close bill number or tax amounts differing by up to 1 rupee. Mismatch means the same supplier and fiscal year but disagreement on those fields. Manual Match means the user linked the two. Matched but Not in 2B means matched with supplier data not yet in 2B. Only in 2A/2B means reported but not booked, Only in Books means booked but not reported, and Suggested Mark as Pending means the document belongs to a later period. An unlisted status gets an empty hover text.

**Evidence** [tabs.js L3–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L3-L17) `<module>`; [tabs.js L233–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L233-L238) `<module>`; [gst_invoice_management_system.js L341–347](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L341-L347) `<module>`; [purchase_reconciliation_tool.js L605–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L605-L609) `<module>`

---

<a id="i-gstr2-reco-269"></a>

### I-GSTR2-RECO-269 · Lay out the side-by-side comparison

`report` · trigger `client` · applies to GST Invoice Management System, Purchase Reconciliation Tool · India-specific · confidence high

The detail dialog shows the 2A/2B column before the book column. Both templates show company GSTIN, form links to each existing document, bill number, bill date, place of supply, reverse charge and taxable amount, with a dash for a false value. CGST, SGST, IGST and CESS rows appear only when either side is non-zero, and amounts are formatted to 2 decimals. The reconciliation template also shows supplier GSTIN and heads the book column with the book document type, else the missing type, else Books; the IMS template heads it Purchase. The reconciliation template adds, when present, the 2B return period, the books `itc_claim_period` and the ITC unavailability reason, then GSTR-1 and GSTR-3B filed as Yes or No, and whether an IRN exists when there is an inward record.

**Porting notes**

- Both tools name their template `invoice_detail_comparison` and the framework merges form templates into one shared registry by file name, so the form definition loaded later in a browser session can supply the layout to both dialogs. Give each layout its own name.

**Open questions**

- The template name collision was read from the code and not observed in a browser.

**Evidence** [invoice_detail_comparison.html L1–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/invoice_detail_comparison.html#L1-L76) `<module>`; [invoice_detail_comparison.html L77–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/invoice_detail_comparison.html#L77-L168) `<module>`; [invoice_detail_comparison.html L1–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/invoice_detail_comparison.html#L1-L107) `<module>`; [tabs.js L586–598](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L586-L598) `<module>`; [meta.py L129–141](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/meta.py#L129-L141) `<module>`; [model.js L265–272](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L265-L272) `<module>`; [gst_invoice_management_system.js L842–893](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L842-L893) `<module>`

---

<a id="i-gstr2-reco-270"></a>

### I-GSTR2-RECO-270 · Credit note reductions entered with negative values are declared as nil

`calculation` · trigger `client, then api:GSTInvoiceManagementSystem.update_action` · applies to GST Inward Supply, GST Invoice Management System · India-specific · confidence medium

In the review dialog the supplier amounts and book amounts come from the signed view rows, so for a credit note they are negative, while the declared amounts start from the positive stored values. The shortcut that copies supplier values writes the negative supplier amounts, and the shortcut that copies book values writes the lower of the negative book and supplier amounts. The server raises every negative request to zero, so confirming after either shortcut stores a declared reversal of zero for each head and `itc_reduction_required` of 0, provided the change test passes. Confirming the unchanged positive defaults keeps them, capped at the stored supplier amounts.

**Conditions**

- The record is a Credit Note sent to the review dialog and reduction is not blocked.
- The user confirms after using one of the two fill-all shortcuts or typing negative values.

**Edge cases**

- The number inputs carry minimum and maximum attributes, but only the remarks column has a validation callback, so confirmation does not reject values outside those bounds.

**Open questions**

- This follows from reading the browser and server code and was not observed by running it; whether zero is the intended outcome for credit notes is not stated.

**Evidence** [gst_invoice_management_system.js L1125–1158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1125-L1158) `<module>`; [gst_invoice_management_system.js L1160–1178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.js#L1160-L1178) `<module>`; [__init__.py L177–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L177-L185) `InwardSupply.get_tax_fields`; [__init__.py L363–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L363-L376) `_clean_declared`; [action_table.js L162–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/action_table.js#L162-L181) `<module>`

---

<a id="i-gstr2-reco-271"></a>

### I-GSTR2-RECO-271 · IMS link search is not limited to the company

`report` · trigger `api:GSTInvoiceManagementSystem.get_link_options` · applies to Purchase Invoice, GST Invoice Management System · India-specific · confidence high

The Purchase Invoice choices offered for linking in IMS are built from the IMS purchase query without any company or company GSTIN filter, so invoices of every company and registration can be offered. The query keeps its other limits: submitted invoices, in GST scope, not reverse charge, and reconciliation status other than Not Applicable. The supplier GSTIN, posting date and matched-status filters of [I-GSTR2-RECO-107](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-107) are added on top.

**Conditions**

- The caller has write permission on GST Invoice Management System.

**Edge cases**

- A reverse charge Purchase Invoice can never be offered here.
- A missing supplier GSTIN is placed into the substring pattern as its text form, so it does not mean any supplier.

**Evidence** [gst_invoice_management_system.py L270–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L270-L289) `GSTInvoiceManagementSystem.get_link_options`; [__init__.py L229–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L229-L252) `PurchaseInvoice.get_query`

---

<a id="i-gstr2-reco-273"></a>

### I-GSTR2-RECO-273 · Single IMS comparison with a missing side

`report` · trigger `api:GSTInvoiceManagementSystem.get_invoice_details` · applies to GST Invoice Management System · India-specific · confidence high

A detail request always returns exactly one comparison row. The inward side is looked up among the rows of the form company GSTIN that the IMS inward query returns, so a named record without a previous IMS action comes back empty. A side that is not named or not found is an empty object, and the comparison step then labels the row Only in 2A/2B when the purchase is empty, including when both sides are empty, or Only in Books when only the inward side is empty.

**Conditions**

- The caller has write permission on GST Invoice Management System.

**Refused when**

- The request is refused when the user lacks that write permission.

**Evidence** [gst_invoice_management_system.py L204–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L204-L232) `GSTInvoiceManagementSystem.get_invoice_details`; [__init__.py L141–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/__init__.py#L141-L142) `InwardSupply.get_query`; [__init__.py L1331–1337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1331-L1337) `ReconciledData.update_fields`

**Tests cited** `TestGSTInvoiceManagementSystem.test_get_invoice_details_with_none_purchase_name`, `TestGSTInvoiceManagementSystem.test_get_invoice_details_with_none_inward_supply_name`

---

<a id="i-gstr2-reco-274"></a>

### I-GSTR2-RECO-274 · IMS link, unlink and copy are gated by the workspace permission

`permission` · trigger `api:GSTInvoiceManagementSystem.link_documents, unlink_documents and copy_details` · applies to GST Invoice Management System, GST Inward Supply, Purchase Invoice · India-specific · confidence high

Linking, unlinking and copying from IMS each check write permission on GST Invoice Management System and then call the shared procedure with the names sent by the browser. These three methods do not themselves check that the names belong to the form company or GSTIN. Linking and unlinking change the inward links and book reconciliation statuses immediately ([I-GSTR2-RECO-118](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-118) to [I-GSTR2-RECO-121](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-121)). Copying has its own further access checks on the book documents inside the shared procedure.

**Refused when**

- Each of the three requests is refused when the user lacks write permission on GST Invoice Management System.

**Evidence** [gst_invoice_management_system.py L235–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L235-L245) `GSTInvoiceManagementSystem.link_documents`; [gst_invoice_management_system.py L248–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L248-L253) `GSTInvoiceManagementSystem.unlink_documents`; [gst_invoice_management_system.py L256–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L256-L266) `GSTInvoiceManagementSystem.copy_details`; [purchase_reconciliation_utils.py L162–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L162-L167) `copy_details`; [purchase_reconciliation_utils.py L30–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L30-L53) `link_documents`; [purchase_reconciliation_utils.py L86–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L86-L89) `unlink_documents`

**Tests cited** `TestGSTInvoiceManagementSystem.test_unlink_documents`, `TestGSTInvoiceManagementSystem.test_copy_details`

---

<a id="i-gstr2-reco-275"></a>

### I-GSTR2-RECO-275 · OTP prompts stop an IMS download before it is queued

`integration` · trigger `api:download_invoices` · applies to GST Invoice Management System · India-specific · confidence high

When validating the authentication token finds that a one-time password is requested or invalid, the OTP wrapper returns the response carried by that error instead of failing, and no download job is queued. Other errors are raised unchanged. When the job is queued the method returns nothing, so the caller learns of completion only through the events the job publishes ([I-GSTR2-RECO-044](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-044)).

**Conditions**

- No job with this registration key is already queued.

**Evidence** [gst_invoice_management_system.py L292–313](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L292-L313) `download_invoices`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`

---

<a id="i-gstr2-reco-276"></a>

### I-GSTR2-RECO-276 · Bounds of the IMS period list

`report` · trigger `api:get_period_options` · applies to GST Invoice Management System · India-specific · confidence high

The period list can be empty: when the latest filed GSTR3B period is the current month or later, the first candidate is not later than the cutoff and nothing is returned. When no filed period is recorded, the cutoff is seven months before today, so the list starts at last month and holds six months. The method checks registration access only and makes no GST Invoice Management System permission check.

**Edge cases**

- Candidates whose year-month form is earlier than 201707 are never offered.

**Evidence** [gst_invoice_management_system.py L374–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L374-L406) `get_period_options`

---

<a id="i-gstr2-reco-277"></a>

### I-GSTR2-RECO-277 · A statement upload is refused unless the typed month matches the file

`validation` · trigger `api:PurchaseReconciliationTool.upload_gstr` · applies to Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

The upload compares the requested `period` with the month probed from the attached file by exact text equality, before the registration in the file is validated. A file for which the probe yields nothing is therefore refused: an unreadable file, a GSTR 2A upload that looks like a GSTR-1 file, or a return type that is neither GSTR 2A nor GSTR 2B.

**Refused when**

- Without write permission on Purchase Reconciliation Tool the upload is refused.
- When the probed month differs from the requested one the user is told the return period is not the one in the file and to attach the file again.

**Evidence** [purchase_reconciliation_tool.py L123–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L123-L144) `PurchaseReconciliationTool.upload_gstr`; [purchase_reconciliation_tool.py L262–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L262-L275) `PurchaseReconciliationTool.get_return_period_from_file`

---

<a id="i-gstr2-reco-278"></a>

### I-GSTR2-RECO-278 · File probing and period helpers need no tool permission

`permission` · trigger `api:PurchaseReconciliationTool.get_return_period_from_file and get_date_range` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Reading the return month from an attached file and turning a named period into dates are callable methods that check no tool permission of their own. The file probe returns only the month or nothing, and swallows every error raised while reading the JSON. The date helper uses the company currently set on the tool.

**Evidence** [purchase_reconciliation_tool.py L257–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L257-L275) `PurchaseReconciliationTool.get_return_period_from_file`; [purchase_reconciliation_tool.py L277–285](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L277-L285) `PurchaseReconciliationTool.get_date_range`

---

<a id="i-gstr2-reco-279"></a>

### I-GSTR2-RECO-279 · Rows returned after link, unlink or copy still pass the view filters

`report` · trigger `api:PurchaseReconciliationTool.link_documents, unlink_documents and copy_details` · applies to Purchase Reconciliation Tool · India-specific · confidence high

After a link, unlink or copy the tool rebuilds only the comparisons for the returned purchase and inward names, but the inward names are still filtered by the tool period, recipient GSTIN and ignored setting. A changed inward record outside those filters is not returned. A copy returns only the documents actually corrected, and returns no rows when none were.

**Refused when**

- Without write permission on Purchase Reconciliation Tool each of the three requests is refused.

**Evidence** [purchase_reconciliation_tool.py L315–325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L315-L325) `PurchaseReconciliationTool.copy_details`; [purchase_reconciliation_tool.py L302–304](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L302-L304) `PurchaseReconciliationTool.link_documents`; [purchase_reconciliation_tool.py L310–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L310-L312) `PurchaseReconciliationTool.unlink_documents`; [__init__.py L287–294](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L287-L294) `InwardSupply.get_all`; [__init__.py L359–363](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L359-L363) `InwardSupply.get_query`

---

<a id="i-gstr2-reco-280"></a>

### I-GSTR2-RECO-280 · Default the manual search window and dispatch by target type

`defaulting` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.PurchaseReconciliationTool.get_link_options` · applies to Purchase Reconciliation Tool · India-specific · confidence high

The link search requires write permission on the tool. Each search date left blank is filled separately: the from date becomes 1 April of the GST fiscal year containing the date one year before the form's from date, and the to date becomes the form's to date. The requested document type selects the Purchase Invoice, GST Inward Supply, Bill of Entry or ISD Recipient Invoice search, and any other type gives an empty option list. The answer returns the options together with the filters, including the dates actually applied.

**Conditions**

- The user has write permission on Purchase Reconciliation Tool.

**Refused when**

- The search is refused when the user lacks write permission on the tool.

**Edge cases**

- A dialog that leaves the date range blank still searches a bounded window.

**Formula**

Default from date = 1 April of the GST fiscal year of (form from date minus one year); a month of April (4) or later starts the fiscal year in the same calendar year.

**Evidence** [purchase_reconciliation_tool.py L369–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L369-L394) `PurchaseReconciliationTool.get_link_options`; [__init__.py L753–755](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L753-L755) `BaseReconciliation.purchase_from_date`; [itc_claim.py L213–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L216) `get_gst_fy_start`

**Tests cited** `TestPurchaseReconciliationTool.test_linking_a_2b_invoice_replaces_the_match_missing_from_2b`

---

<a id="i-gstr2-reco-281"></a>

### I-GSTR2-RECO-281 · Create the supplier workbook attachment for email

`integration` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.generate_excel_attachment` · applies to Purchase Reconciliation Tool, File · India-specific · confidence high

The attachment method requires email permission on the tool. It builds a supplier-specific workbook in email mode from the supplied tool values and data, and stores it as a new File attached to the Purchase Reconciliation Tool, named with the workbook name and the extension xlsx. The folder is taken from the request and defaults to Home, and the file address is taken from the request and defaults to blank. The File is marked not private and is saved without checking the user's File permissions, and the method returns it in a list.

**Conditions**

- The user has email permission on Purchase Reconciliation Tool.

**Refused when**

- The request is refused when the user lacks email permission on the tool.

**Edge cases**

- Every call adds another File; nothing here removes earlier ones.
- This method has no registration or company access check of its own; only the tool email permission is checked before the data is read.

**Porting notes**

- A non-private file is served without a sign-in in the underlying framework, so a port should decide deliberately whether supplier reconciliation data may be stored this way.
- This method only creates a file and does not itself send a message.

**Evidence** [purchase_reconciliation_tool.py L635–661](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L635-L661) `generate_excel_attachment`

**Tests cited** `TestPurchaseReconciliationTool.test_supplier_file_is_named_as_in_the_supplier_tab`

---

<a id="i-gstr2-reco-282"></a>

### I-GSTR2-RECO-282 · Gate the purchase workbook download

`permission` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.download_excel_report` · applies to Purchase Reconciliation Tool · India-specific · confidence high

The workbook download requires export permission on the tool. It builds the workbook from the tool values and data sent by the browser, using supplier-specific mode only when the caller asks for it, and returns the file as a download. No File record is created on this path.

**Conditions**

- The user has export permission on Purchase Reconciliation Tool.

**Refused when**

- The download is refused when the user lacks export permission on the tool.

**Edge cases**

- The method itself checks no company or registration access for the tool values it receives.

**Porting notes**

- The tool values, including company and GSTIN, come from the request, so a port should check data access for them on the server.

**Evidence** [purchase_reconciliation_tool.py L664–671](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L664-L671) `download_excel_report`; [purchase_reconciliation_tool.py L864–869](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L864-L869) `BuildExcel.export_data`

---

<a id="i-gstr2-reco-283"></a>

### I-GSTR2-RECO-283 · Total and highlight workbook rows

`report` · trigger `called-by:BuildExcel.export_data` · applies to Purchase Reconciliation Tool, GST Invoice Management System · India-specific · confidence high

Each workbook sheet lists the filter lines, then a merged group heading where one is given, then the column headings and the data. When there is at least one data row a totals row follows: its first cell reads Totals, each column typed Float or Int holds a spreadsheet SUM formula over the data rows, and other columns are blank. For each column that names a counterpart to compare with, a data cell that is not blank and differs from the counterpart cell of the same row is shown bold in red.

**Conditions**

- Totals and highlighting apply only to sheets that have data.

**Edge cases**

- A blank cell is never highlighted, even when its counterpart holds a value.
- Columns with no numeric type, such as the action percentage, get no total.
- Totals are computed by the spreadsheet program from the cell values, not by the server.

**Porting notes**

- The workbook is flagged to recalculate all formulas when opened.

**Evidence** [exporter.py L174–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L174-L183) `Worksheet.create`; [exporter.py L248–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L248-L261) `Worksheet.get_totals`; [exporter.py L310–342](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L310-L342) `Worksheet.apply_conditional_formatting`; [exporter.py L76–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L76-L86) `ExcelExporter.save_workbook`; [purchase_reconciliation_tool.py L830–861](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L830-L861) `BuildExcel.export_data`

---

<a id="i-gstr2-reco-284"></a>

### I-GSTR2-RECO-284 · Access gate and empty-window outcome of the completeness request

`validation` · trigger `api:india_compliance.gst_india.doctype.purchase_reconciliation_tool.purchase_reconciliation_tool.get_date_range_and_check_missing_documents` · applies to Purchase Reconciliation Tool · India-specific · confidence high

This request adds to [I-GSTR2-RECO-191](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-191) as follows. Before the tool read check, the caller's access to the company of the supplied registration is verified, and for the selection All the supplied company is verified instead (see [I-GSTR2-RECO-020](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-020)). The method is a standalone request that returns values only and saves nothing on the form. A range whose start month begins after the latest month available for 2B yields no months, so the warning flag is false although nothing was checked.

**Conditions**

- Both range dates resolved to a value.

**Refused when**

- The request is refused when the user lacks tool read permission.

**Edge cases**

- A period that starts in the current month therefore never raises the missing 2B warning.

**Evidence** [purchase_reconciliation_tool.py L584–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L584-L609) `get_date_range_and_check_missing_documents`; [purchase_reconciliation_tool.py L615–632](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L615-L632) `has_missing_2b_documents`; [__init__.py L1530–1536](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1530-L1536) `BaseUtil.get_periods`; [__init__.py L1600–1608](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/__init__.py#L1600-L1608) `BaseUtil._getdate`

**Tests cited** `TestPurchaseReconciliationTool.test_missing_2b_alert_follows_custom_dates`

---

<a id="i-gstr2-reco-285"></a>

### I-GSTR2-RECO-285 · An IMS save also clears categories that brought no data

`state` · trigger `called-by:save_ims_invoices` · applies to GST Invoice Management System, GST Inward Supply · India-specific · confidence high

An IMS save runs every supported IMS category, not only those present in the collected payload. A category that was queued, had no documents or was not in a queued file is run with no invoices. That run blanks `previous_ims_action` and the pending upload flag for the category and deletes its unfiled rows that came only from IMS (see [I-GSTR2-RECO-079](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-079)).

**Conditions**

- The category has no list in the payload.

**Edge cases**

- A download in which one category is still queued removes that category's unfiled IMS-only rows until the queued file is saved.
- Saving one queued file runs the other categories empty, including any that the earlier download had just filled.

**Porting notes**

- Restrict removal to categories for which the portal actually returned a list or confirmed there are no documents.

**Evidence** [__init__.py L325–346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L325-L346) `download_ims_invoices`; [__init__.py L451–464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L451-L464) `save_gstr`; [__init__.py L429–430](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L429-L430) `save_ims_invoices`; [ims.py L55–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L55-L61) `IMS.create_transactions`; [ims.py L242–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/ims.py#L242-L255) `IMS.reset_previous_ims_action`

---

<a id="i-gstr2-reco-286"></a>

### I-GSTR2-RECO-286 · Choose which linked purchases a correction can reach

`state` · trigger `called-by:copy_details` · applies to GST Invoice Management System, Purchase Reconciliation Tool, GST Inward Supply · India-specific · confidence high

Candidates for copying are found separately for Purchase Invoice and Bill of Entry by an inner join on the link name, filtered by the `link_doctype` stored on the inward record. Only the requested fields are compared, and values are compared as stored, without trimming or case folding. The comparison and exclusion of blank reported values are described in [I-GSTR2-RECO-123](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-123).

**Conditions**

- The inward record is among the selected names and its stored link type matches the purchase type being read.

**Edge cases**

- A link to a purchase that no longer exists is left out without a message.
- The query has no submission status condition, so draft and cancelled purchases are candidates.
- When two inward records point to one purchase with different values, the later one processed supplies the update.

**Evidence** [purchase_reconciliation_utils.py L200–221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L200-L221) `_get_changes_to_copy`; [purchase_reconciliation_utils.py L224–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L224-L244) `_get_linked_details`; [purchase_reconciliation_utils.py L260–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L260-L261) `_apply_changes`

---

<a id="i-gstr2-reco-287"></a>

### I-GSTR2-RECO-287 · Set reconciliation status directly on many books

`state` · trigger `called-by:link_documents, unlink_documents, PurchaseReconciliationTool.apply_action` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

The shared status writer does nothing for an empty name set. Otherwise it writes `reconciliation_status` on all named books of one type with a single direct database update. No document is loaded, so document validations and events do not run. The callers and their status choices are described in [I-GSTR2-RECO-119](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-119), [I-GSTR2-RECO-120](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-120) and [I-GSTR2-RECO-183](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-183).

**Conditions**

- At least one name is given.

**Edge cases**

- The update has no submission status condition and no permission check of its own.

**Evidence** [purchase_reconciliation_utils.py L310–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_utils.py#L310-L314) `set_reconciliation_status`

---

<a id="i-gstr2-reco-288"></a>

### I-GSTR2-RECO-288 · Amended distributions from 2A keep no original document

`data-model` · trigger `called-by:GSTR.read_suppliers` · applies to GST Inward Supply · India-specific · confidence high

Both the ISD and the ISDA sections of GSTR-2A use the same detail reader, which takes no original document number, date or type. An amended distribution from 2A is therefore stored without the identity of the document it amends, unlike the 2B amended reader (see [I-GSTR2-RECO-075](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-075)). The amendment flag comes from the presence of an amendment type code (see [I-GSTR2-RECO-074](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-074)).

**Conditions**

- The row comes from the 2A distribution sections.

**Open questions**

- Whether the portal sends original document fields for amended distributions in 2A is not shown in the code read.

**Evidence** [__init__.py L18–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/__init__.py#L18-L19) `<module>`; [isd.py L30–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/sections/isd.py#L30-L46) `get_document_details_2a`

---

<a id="i-gstr2-reco-289"></a>

### I-GSTR2-RECO-289 · Guard regeneration and status calls

`permission` · trigger `api:india_compliance.gst_india.utils.gstr_2.__init__.regenerate_gstr_2b, api:india_compliance.gst_india.utils.gstr_2.__init__.check_regenerate_status` · applies to GST Inward Supply, Purchase Reconciliation Tool · India-specific · confidence high

Beyond the registration guard on GST Inward Supply, both methods check permission on whatever `doctype` name the caller sends, so the second check is chosen by the client. Only the regeneration call has `otp_handler`; the status check does not turn an OTP error into a response. In both, only a validation error is rethrown under a regeneration failure title (see [I-GSTR2-RECO-053](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-053) and [I-GSTR2-RECO-054](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-054)).

**Conditions**

- The caller supplies the `doctype` argument.

**Refused when**

- A validation error while requesting regeneration is shown under a failure title naming the return period.
- A validation error while reading the status is shown under a regeneration failure title.

**Porting notes**

- Fix the permission target on the server instead of accepting it from the caller.

**Evidence** [__init__.py L578–589](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L578-L589) `regenerate_gstr_2b`; [__init__.py L593–606](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L593-L606) `check_regenerate_status`

---

<a id="i-gstr2-reco-290"></a>

### I-GSTR2-RECO-290 · Bulk recalculation does not filter out out-of-scope or unsubmitted books

`state` · trigger `called-by:set_itc_claim_period_on_match, set_itc_claim_period_on_ims_action` · applies to Purchase Invoice, Bill of Entry, ISD Recipient Invoice · India-specific · confidence medium

The read of book documents for bulk recalculation filters by name only, with no condition on document status or on `is_out_of_scope_of_gst`. The clearing of the claim period for out-of-scope documents happens only on the validation path ([I-GSTR2-RECO-021](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-021)), so a reconciliation match, or an IMS action of Accepted or No Action, can give an out-of-scope document a claim month again. For Rejected and Pending only documents already holding a real period are read ([I-GSTR2-RECO-032](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-032)), so an empty period stays empty.

**Conditions**

- The document is named by a match or is linked to an inward record under an IMS action.

**Edge cases**

- Draft and cancelled documents are treated like submitted ones by the read.

**Porting notes**

- Behaviour read from code; no test of it was found.

**Open questions**

- Whether an out-of-scope document can be matched or linked in practice depends on the reconciliation queries, which this rule does not establish.

**Evidence** [itc_claim.py L369–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L369-L390) `_fetch_document_data`; [itc_claim.py L40–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L40-L43) `set_or_validate_itc_claim_period`; [itc_claim.py L100–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L100-L101) `set_itc_claim_period_on_ims_action`; [itc_claim.py L269–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L269-L288) `_calculate_itc_claim_period`; [itc_claim.py L393–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L393-L412) `_fetch_inward_supply_data`

---
