---
title: "I-GSTR2-RECO: rules 241 to 263"
description: "Rule catalogue for Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management](/kb/india-gst/i-gstr2-reco/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr2-reco-241"></a>

### I-GSTR2-RECO-241 · Navigate reconciliation tabs

`report` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Open the match summary first, with supplier and document views. Offer supplier name and registration, all seven reconciliation display statuses, the four local actions, classification covering both invoice, note, ISD, import and marketplace classes, reverse charge and the three purchase types as filters. Clicked status, action, registration or classification toggles an equality filter using trimmed text. Supplier controls select that registration’s export or email and the eye opens the chosen comparison.

**Evidence** [purchase_reconciliation_tool.js L210–309](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L210-L309) `<module>`; [purchase_reconciliation_tool.js L311–359](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L311-L359) `<module>`

---

<a id="i-gstr2-reco-242"></a>

### I-GSTR2-RECO-242 · Summarize filtered reconciliation rows

`calculation` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Group by displayed match status and order by match rank. Count populated inward and book names independently and accumulate signed taxable and tax differences with missing treated as zero. Count every row whose local action differs from No Action as acted on. Display the ratio as a percentage rounded to two places.

**Formula**

Coverage percent = round(100 × acted rows divided by group rows, 2).

**Evidence** [purchase_reconciliation_tool.js L386–455](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L386-L455) `<module>`

---

<a id="i-gstr2-reco-243"></a>

### I-GSTR2-RECO-243 · Summarize suppliers and select a title

`calculation` · trigger `client` · applies to Purchase Reconciliation Tool · India-specific · confidence high

Group the filtered rows by supplier GSTIN. Count populated names per side and all actions except No Action, count every row and sum both signed differences with zero fallbacks. Choose the first row with both purchase name and supplier, then the first with a supplier, then the first title other than Unknown, then the first row. Use that identity in the registration-sorted list with download and email options.

**Formula**

Supplier coverage percent = round(100 × acted rows divided by all rows for the registration, 2).

**Evidence** [purchase_reconciliation_tool.js L457–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L457-L502) `<module>`; [purchase_reconciliation_tool.js L504–562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.js#L504-L562) `<module>`; [tabs.js L221–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/reconciliation_components/tabs.js#L221-L231) `<module>`

---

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

After a regeneration event wait 1000 milliseconds, notify the user and request generation for the registration, month and tool. Stop on an exception response or OTP request. Poll the returned reference after successive delays of 2000, 3000, 15000, 30000, 60000, 120000, 300000, 600000 and 720000 milliseconds, advancing on IP. A processed P callback redownloads only that period and ER shows the returned error.

**Conditions**

- A generation event starts the flow.
- A response with data initiates polling.
- Only P requests a redownload.

**Refused when**

- A generation error other than an OTP request raises its portal explanation.
- The retry limit produces a regeneration failure result.
- An ER callback displays a red failure message.

**Porting notes**

- The IP branch resolves the promise with the return value of a timer-scheduling function, which can resolve before the next poll completes.

**Open questions**

- Does the deployed browser reach the final callback with a usable result after an intermediate IP response?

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

**Evidence** [__init__.py L109–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L109-L130) `download_gstr_2a`; [__init__.py L185–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L185-L200) `download_gstr_2b`; [__init__.py L217–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L217-L231) `download_gstr_2b`; [taxpayer_returns.py L12–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L12-L34) `<module>`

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

**Evidence** [__init__.py L513–518](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L513-L518) `_download_gstr_2a`; [gstr_utils.py L152–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L152-L158) `_download_queued_request`; [taxpayer_returns.py L36–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L36-L37) `ReturnsAPI.download_files`; [taxpayer_base.py L489–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L489-L501) `TaxpayerBaseAPI.get_files`; [taxpayer_returns.py L350–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L350-L351) `IMSAPI.download_files`; [taxpayer_returns.py L353–364](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L353-L364) `IMSAPI.get_files`; [taxpayer_base.py L78–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L78-L92) `FilesAPI.get_all`; [taxpayer_base.py L94–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L94-L105) `FilesAPI.process_response`; [taxpayer_base.py L107–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L107-L109) `FilesAPI.decrypt_data`

---
