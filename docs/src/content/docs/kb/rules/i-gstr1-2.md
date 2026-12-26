---
title: "I-GSTR1: rules 121 to 240"
description: "Rule catalogue for GSTR-1: data, sections, books mapping, filing and logs, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [GSTR-1: data, sections, books mapping, filing and logs](/kb/india-gst/i-gstr1/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr1-121"></a>

### I-GSTR1-121 · Guard OTP endpoints by company

`permission` · trigger `called-by:validate_gstin_permission` · applies to GST Credential, GSTR-1 · India-specific · confidence high

Bind the registration argument before invoking the OTP handler. A specific GSTIN must resolve to a Company and pass read permission on a local reference for that company. The normal request and authentication endpoints use GST Inward Supply. Electronic verification uses GST Return Log and additionally demands write access on GSTR-1.

**Conditions**

- An empty registration bypasses the company lookup. All requires a company argument or bound document company, absent on these endpoints.

**Refused when**

- An incompatible decorated signature lacks either registration field and raises a configuration error.
- All without a company is refused because company access cannot be checked.
- An unlinked GSTIN is rejected as lacking a company.
- Missing read access to company-scoped data raises a permission error naming the company.
- Missing GSTR-1 write access prevents electronic verification.

**Evidence** [gstr_utils.py L38–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L38-L60) `request_otp`; [__init__.py L299–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L312) `validate_company_access`; [__init__.py L315–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L315-L327) `validate_company_gstin_access`; [__init__.py L330–368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L330-L368) `validate_gstin_permission`

**Tests cited** `TestGstinPermission.test_decorator_gates_the_method`, `TestGstinPermission.test_decorator_honours_doctype_override`, `TestGstinPermission.test_all_sentinel_validates_company_argument`, `TestGstinPermission.test_all_sentinel_resolves_company_from_bound_method`, `TestGstinPermission.test_all_sentinel_fails_closed_without_company`, `TestGstinPermission.test_decorator_requires_gstin_parameter`

---

<a id="i-gstr1-122"></a>

### I-GSTR1-122 · Request a login code

`integration` · trigger `api:india_compliance.gst_india.utils.gstr_utils.request_otp` · applies to GST Credential, GSTR-1 · India-specific · confidence high

After the company check in [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121) send the taxpayer authentication request with application key and username. A success status of 1 becomes a response indicating a requested code and identifying the GSTIN. A different returned status yields no value.

**Conditions**

- The OTP wrapper also returns an invalid-code response when signalled.

**Refused when**

- The wrapper returns the requested-code signal as a response for user input.
- An invalid code returns its error response.
- Other failures propagate with their original explanation.

**Evidence** [gstr_utils.py L38–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L38-L42) `request_otp`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [taxpayer_base.py L130–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L130-L145) `TaxpayerAuthenticate.request_otp`

**Tests cited** `TestGstinPermission.test_otp_endpoints_check_only_the_gstin_company`

**Audit** round 1: incomplete

---

<a id="i-gstr1-123"></a>

### I-GSTR1-123 · Authenticate a supplied login code

`integration` · trigger `api:india_compliance.gst_india.utils.gstr_utils.authenticate_otp` · applies to GST Credential, GSTR-1 · India-specific · confidence high

After [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121) post the code, username and application key to obtain an authentication token. Cache the authenticated registration marker for 15 minutes and pass the response through error handling and decryption. A missing code outside a worker clears the credential token, updates the session IP, clears settings cache and requests a new code.

**Conditions**

- A false OTP enters the missing-code branch. A worker is detected from the current job.

**Refused when**

- A worker missing an OTP schedules token reset after the job and raises an invalid-token error.
- An OTP request interrupts authentication and returns its response.
- An invalid OTP returns its error response.
- Unrelated exceptions are propagated.

**Evidence** [gstr_utils.py L45–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L45-L52) `authenticate_otp`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [taxpayer_base.py L147–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L147-L190) `TaxpayerAuthenticate.autheticate_with_otp`; [taxpayer_base.py L408–411](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L408-L411) `TaxpayerBaseAPI.process_response`

**Tests cited** `TestGstinPermission.test_otp_endpoints_check_only_the_gstin_company`

---

<a id="i-gstr1-124"></a>

### I-GSTR1-124 · Request electronic verification

`integration` · trigger `api:india_compliance.gst_india.utils.gstr_utils.generate_evc_otp` · applies to GST Credential, GSTR-1 · India-specific · confidence high

After the registration and write checks in [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121) ask the taxpayer service for an EVCOTP using the PAN and the requested form type. Return the service response.

**Conditions**

- The GST Return Log permission decorator and GSTR-1 write check must both pass.

**Refused when**

- Missing write permission refuses the verification request.
- A login code request interrupts processing and returns its response.
- An invalid code returns its error response.
- Other failures retain their original exception.

**Evidence** [gstr_utils.py L55–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L55-L60) `generate_evc_otp`; [taxpayer_base.py L212–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L212-L217) `TaxpayerAuthenticate.initiate_otp_for_evc`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`

---

<a id="i-gstr1-125"></a>

### I-GSTR1-125 · Renew expiring Returns logins

`automation` · trigger `scheduler:*/10 * * * *` · applies to GST Credential, GSTR-1 · India-specific · confidence high

Every ten minutes select distinct registrations with a Returns token and expiry at or after now but strictly before now plus 60 minutes. Refresh each available token, resetting it on authorization failure. Log individual exceptions and continue. Commit per registration outside tests.

**Conditions**

- General API access requires the switch and either secret. Sandbox mode skips renewal. Unless extended login is selected, the current hour must be at least 8 and below 20.

**Steps**

1. Apply the API and hour checks.
2. Select distinct registrations within the renewal window.
3. Attempt renewal separately for each registration and isolate failures.
4. Commit each registration outside tests.

**Settings**

- GST Settings `enable_api`, `api_secret` or site `ic_api_secret` and `sandbox_mode` control availability. GST Settings `keep_gst_login_till_api_access_ends` permits renewal outside the hour window.

**Evidence** [gstr_utils.py L63–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L63-L97) `auto_refresh_authtoken`; [gstr_utils.py L26–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L26-L26) `<module>`; [hooks.py L510–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L510-L512) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `is_api_enabled`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `can_enable_api`; [taxpayer_base.py L192–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L192-L210) `TaxpayerAuthenticate.refresh_auth_token`

---

<a id="i-gstr1-126"></a>

### I-GSTR1-126 · Schedule outstanding token downloads

`automation` · trigger `scheduler:*/5 * * * *` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

Every five minutes select all GSTR Import Log rows with a request identifier. If there are none, stop the scheduled job when present. Otherwise enqueue one long-queue worker per row, deduplicating by a job identifier containing the log name.

**Conditions**

- Only a set request identifier is required. Request time is fetched but never compared to the current time.

**Evidence** [gstr_utils.py L100–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L100-L125) `download_queued_request`; [hooks.py L504–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L509) `<module>`; [gstr_import_log.py L50–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L50-L59) `toggle_scheduled_jobs`

---

<a id="i-gstr1-127"></a>

### I-GSTR1-127 · Download queued files by return type

`integration` · trigger `called-by:download_queued_request` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

Use the registration’s Returns client for GSTR2a, GSTR2b, filed or unfiled GSTR1 and the IMS client for IMS. Request files by period and token. The declared GSTR3B value has no dispatch entry.

**Conditions**

- The worker expects a supported import-log type and request identifier.

**Refused when**

- A client selection or download exception requests deletion of the import log and rethrows the original failure.

**Porting notes**

- Whether that deletion survives depends on the worker transaction.

**Evidence** [gstr_utils.py L128–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L128-L161) `_download_queued_request`; [gstr_utils.py L29–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L29-L35) `<module>`; [taxpayer_returns.py L36–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L36-L37) `ReturnsAPI.download_files`

---

<a id="i-gstr1-128"></a>

### I-GSTR1-128 · Complete or retain a queued request

`state` · trigger `called-by:_download_queued_request` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

On no documents clear the category for GSTR2a only and update or create an import log marked absent. A queued response leaves the request untouched. Any other returned error deletes its log. On success clear the token first and dispatch to the matching filed, unfiled, GSTR2a, GSTR2b or IMS saver with GSTIN, period and response.

**Conditions**

- The response’s `error_type` determines which branch runs. Only a response without an error reaches a saver.

**Evidence** [gstr_utils.py L163–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L163-L182) `_download_queued_request`; [gstr_utils.py L136–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L136-L150) `_download_queued_request`; [gstr_import_log.py L13–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L13-L47) `create_import_log`

---

<a id="i-gstr1-129"></a>

### I-GSTR1-129 · Notify the current user of action results

`automation` · trigger `called-by:publish_action_status_notification` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

Interpret P as success, PE as partial success and ER as failure. Use identical subject and body identifying return, action, GSTIN and period. Enqueue an alert on the long queue linked to the return screen or IMS screen. A matching request identifier redirects the alert to the Integration Request. Insert for the session user ignoring permissions.

**Conditions**

- The return must be GSTR-1 or IMS to initialise the target. Unknown status codes yield empty message values.

**Edge cases**

- A return other than the two recognised types leaves the notification target undefined.

**Evidence** [gstr_utils.py L185–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L185-L210) `publish_action_status_notification`; [__init__.py L1567–1585](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1567-L1585) `create_notification`

---

<a id="i-gstr1-130"></a>

### I-GSTR1-130 · Choose and assemble the local overview

`report` · trigger `called-by:GenerateGSTR1.summarize_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Use the portal overview only when the caller indicates filing and the data includes a truthy summary. Otherwise visit configured categories, appending each available subtype below a depth-zero parent. Sum each subtype’s record count and five amounts into its parent. Before May 1 of 2025 substitute the single legacy HSN subtype. Remove parents without children, blank zero parent counts and append the quarterly inclusion then exclusion rows if supplied. Round all numeric values in all rows to two places, including counts and flags.

**Conditions**

- Missing subtype keys are skipped. An existing empty subtype can still produce a parent.

**Steps**

1. Choose the portal overview when applicable.
2. For the local overview enumerate the date-appropriate subtypes and accumulate parents.
3. Remove empty parents and append any quarterly lists.
4. Round the numeric output.

**Formula**

Each parent amount equals the sum of its matching subtype amounts. The parent count sums subtype counts with a false count contributing zero.

**Evidence** [generate_gstr_1.py L51–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L51-L60) `SummarizeGSTR1.get_summarized_data`; [generate_gstr_1.py L62–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L62-L124) `SummarizeGSTR1.get_overall_summary`; [generate_gstr_1.py L43–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L43-L49) `<module>`; [__init__.py L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L23-L23) `<module>`; [gstr1.py L298–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L320) `<module>`; [gstr1.py L362–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L362-L365) `<module>`

**Tests cited** `TestSummary.test_overview_indents_subcategories_under_their_category`, `TestSummary.test_a_summary_without_subsections_falls_back_to_our_own`, `TestGSTR1BooksData.test_supecom_summary_counts_rows`

---

<a id="i-gstr1-131"></a>

### I-GSTR1-131 · Compute local subtype totals and record counts

`calculation` · trigger `called-by:SummarizeGSTR1.get_summarized_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Create an indented row for each enumerated subtype present. Skip upload placeholders missing in books. Add taxable value and all four taxes, treating false amounts as zero. Collect distinct truthy document numbers, otherwise count HSN and operator rows individually and delegate document ranges to [I-GSTR1-132](/kb/rules/i-gstr1-2/#i-gstr1-132). Remove the distinct set after counting. Apply the contribution exclusions in [I-GSTR1-090](/kb/rules/i-gstr1-1/#i-gstr1-090).

**Conditions**

- An absent subtype contributes no row. A nonempty distinct set overrides any count already accumulated.

**Formula**

Record count = distinct document count when positive, otherwise accumulated special count or zero. Each amount = sum of corresponding retained values.

**Evidence** [generate_gstr_1.py L126–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L126-L175) `SummarizeGSTR1.get_subcategory_summary`; [generate_gstr_1.py L208–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L208-L232) `SummarizeGSTR1.default_subcategory_summary`; [generate_gstr_1.py L251–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L251-L252) `SummarizeGSTR1.add_unique_count`; [generate_gstr_1.py L43–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L43-L49) `<module>`; [gstr1.py L367–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L367-L379) `<module>`; [gstr1.py L23–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L23-L44) `<module>`

**Tests cited** `TestGSTR1BooksData.test_supecom_summary_counts_rows`

---

<a id="i-gstr1-132"></a>

### I-GSTR1-132 · Exclude nonissued serials from the overview

`calculation` · trigger `called-by:SummarizeGSTR1.get_subcategory_summary` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Ignore ranges excluded for invalid numbers, identical registrations, opening entries or outside GST scope. Add the remaining net counts to the current record count using zero for missing components.

**Conditions**

- The nature must fall outside all four exclusion labels.

**Formula**

Count increment = total minus cancellations minus drafts.

**Evidence** [generate_gstr_1.py L235–248](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L235-L248) `SummarizeGSTR1.count_doc_issue_summary`

---

<a id="i-gstr1-133"></a>

### I-GSTR1-133 · Sum quarterly side lists

`calculation` · trigger `called-by:SummarizeGSTR1.get_summarized_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

For each present quarterly list initialise a top-level row with a human-readable key, zero count and both contribution flags enabled. Skip HSN, documents and collection-operator rows entirely. Take only taxable value for registered reverse charge and operator payment, and all five fields otherwise. The ordinary distinct-count cleanup precedes this pass.

**Conditions**

- Only present quarterly keys participate. Each row’s original `sub_category` controls exclusions.

**Formula**

Each allowed field accumulates the row amount or zero, without changing count.

**Evidence** [generate_gstr_1.py L177–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L177-L206) `SummarizeGSTR1.get_subcategory_summary`; [generate_gstr_1.py L208–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L208-L232) `SummarizeGSTR1.default_subcategory_summary`; [generate_gstr_1.py L43–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L43-L49) `<module>`; [gstr1.py L362–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L362-L379) `<module>`

**Audit** round 1: faithful

---

<a id="i-gstr1-134"></a>

### I-GSTR1-134 · Collapse multi-invoice groups for portal comparison

`calculation` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Only aggregate populated other-consumer, nil, received-advance and adjusted-advance sections. For each key retain a singleton list containing a copy of the first invoice with eligible numbers summed. Discover numeric keys from the first row, excluding tax rate and document value, and reuse that set across subsequent groups while nonempty.

**Conditions**

- A group needs a first row. Direct aggregation without a supplied nonempty key list derives keys from its own first row.

**Edge cases**

- An amount that is null on the first row can escape aggregation even if later rows contain numbers for that field.

**Formula**

Each selected value = sum over the group with absent and false values replaced by zero. No extra rounding occurs.

**Evidence** [generate_gstr_1.py L508–530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L508-L530) `AggregateInvoices.get_aggregate_data`; [generate_gstr_1.py L533–543](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L533-L543) `AggregateInvoices.get_aggregate_subcategory`; [generate_gstr_1.py L546–559](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L546-L559) `AggregateInvoices.get_aggregate_invoices`; [generate_gstr_1.py L562–574](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L562-L574) `AggregateInvoices.get_value_keys`; [generate_gstr_1.py L505–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L505-L505) `<module>`

**Tests cited** `TestGSTReturnLog.test_a_blank_portal_amount_reconciles_and_exports`

---

<a id="i-gstr1-135"></a>

### I-GSTR1-135 · Prepare reconciliation inputs

`state` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Reuse stored reconciliation only if marked latest and both the pointer and decoded content are truthy. Otherwise walk known subtypes, skipping those empty on both sides. Infer list shape from the first books value or the first government value. Remove books keys whose first row is a missing-books placeholder and strip prior upload statuses from every surviving row. Add null defaults for omitted port, bill number and bill date on export portal rows.

**Conditions**

- Sanitisation runs even on Filed returns. Only the paid and unpaid export subtypes get shipping defaults.

**Steps**

1. Check for a reusable comparison.
2. Determine the shape of each populated subtype.
3. Remove prior placeholders and upload annotations.
4. Supply defaults for omitted export shipping data.

**Evidence** [generate_gstr_1.py L266–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L266-L307) `ReconcileGSTR1.get_reconcile_gstr1_data`; [generate_gstr_1.py L361–369](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L361-L369) `ReconcileGSTR1.sanitize_books_data`; [generate_gstr_1.py L497–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L497-L501) `ReconcileGSTR1.is_list`; [exports.py L28–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L28-L37) `<module>`

**Tests cited** `TestGSTR1BooksData.test_portal_copy_of_books_reconciles`

---

<a id="i-gstr1-136"></a>

### I-GSTR1-136 · Construct a comparable row

`data-model` · trigger `called-by:ReconcileGSTR1.get_reconcile_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Prefer a truthy portal row for the template. Copy it or the books alternative, retaining rate and document value, zeroing other numbers and replacing items with a list containing one empty object. For list groups also clear transaction type, document number, date, buyer registration and name and reverse charge. Use only the first government element but aggregate the books list under [I-GSTR1-134](/kb/rules/i-gstr1-2/#i-gstr1-134).

**Conditions**

- List shape follows the preferred value. A missing side becomes an empty mapping.

**Evidence** [generate_gstr_1.py L372–405](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L372-L405) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L474–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L474-L494) `ReconcileGSTR1.get_empty_row`; [generate_gstr_1.py L257–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L257-L264) `<module>`; [generate_gstr_1.py L505–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L505-L505) `<module>`; [generate_gstr_1.py L546–559](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L546-L559) `AggregateInvoices.get_aggregate_invoices`

**Tests cited** `TestGSTReturnLog.test_a_blank_portal_amount_reconciles_and_exports`

---

<a id="i-gstr1-137"></a>

### I-GSTR1-137 · Compare drafts on the filing basis

`calculation` · trigger `called-by:ReconcileGSTR1.get_reconciled_row` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

When books contain a draft count, copy the row, remove the draft field from that copy and add drafts to cancellations. Use this adjusted copy in monetary and count comparison. Without a draft field use the original values.

**Conditions**

- Only books with the draft count key are altered for comparison.

**Formula**

Comparable cancellations = original cancellations or zero plus drafts or zero.

**Evidence** [generate_gstr_1.py L462–471](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L462-L471) `ReconcileGSTR1.comparable_books_values`; [generate_gstr_1.py L416–428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L416-L428) `ReconcileGSTR1.get_reconciled_row`

**Tests cited** `TestGSTReturnLog.test_a_document_range_holding_a_draft_reconciles`, `TestGSTReturnLog.test_a_genuinely_extra_cancellation_is_still_reported`

**Audit** round 1: incomplete

---

<a id="i-gstr1-138"></a>

### I-GSTR1-138 · Compute differences including null portal values

`calculation` · trigger `called-by:ReconcileGSTR1.get_reconcile_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Collect numeric fields across the template, comparable books and portal, checking template order first and extra numeric names alphabetically. Ignore rate and document value. For nonnumeric comparisons check buyer registration and place directly and shipping fields after string conversion. Ignore other fields. For present sides, mark any difference Mismatch and join the humanised field names with comma and space.

**Conditions**

- Only a nonzero rounded difference or unequal compared metadata counts. Missing statuses suppress the mismatch label and field list.

**Steps**

1. Build the ordered set of numeric comparison fields.
2. Calculate differences for eligible numbers.
3. Compare the selected identity, geography and shipping metadata.
4. Report changed fields only when both records exist.

**Formula**

Difference = books minus portal, replacing false values with zero and rounding to 2 decimals.

**Evidence** [generate_gstr_1.py L406–447](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L406-L447) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L505–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L505-L505) `<module>`; [exports.py L28–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L28-L28) `<module>`

**Tests cited** `TestGSTReturnLog.test_reconcile_compares_amounts_the_portal_sent_as_null`, `TestGSTReturnLog.test_a_document_range_holding_a_draft_reconciles`, `TestGSTReturnLog.test_a_genuinely_extra_cancellation_is_still_reported`, `TestGSTReturnLog.test_a_blank_portal_amount_reconciles_and_exports`, `TestGSTR1BooksData.test_portal_copy_of_books_reconciles`

---

<a id="i-gstr1-139"></a>

### I-GSTR1-139 · Return only exceptions with both source rows

`state` · trigger `called-by:ReconcileGSTR1.get_reconcile_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Start as Matched, change to missing in the return when government data is absent, then missing in books if books data is absent. Omit exact matches. For every exception include both comparison inputs and return a singleton list for grouped comparisons, otherwise one object.

**Conditions**

- Missing takes precedence over mismatch. List shape follows a truthy portal value or the books fallback.

**Evidence** [generate_gstr_1.py L391–417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L391-L417) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L440–459](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L440-L459) `ReconcileGSTR1.get_reconciled_row`

**Tests cited** `TestGSTReturnLog.test_reconcile_compares_amounts_the_portal_sent_as_null`, `TestGSTReturnLog.test_a_document_range_holding_a_draft_reconciles`, `TestGSTReturnLog.test_a_genuinely_extra_cancellation_is_still_reported`

---

<a id="i-gstr1-140"></a>

### I-GSTR1-140 · Persist reconciliation and book upload flags

`state` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Compare books keys first and keep exceptions only. Before filing set each underlying book row to Not Uploaded for absent portal data, Mismatch for an exception and Uploaded otherwise. For government-only keys always record a discrepancy and, before filing, insert a zeroed placeholder marked Missing in Books, preserving list shape. Save books then reconciliation, omitting empty discrepancy categories.

**Conditions**

- The upload flags and new placeholders require a status other than Filed. Saving occurs after a fresh comparison even on Filed returns.

**Steps**

1. Compare every books key and apply provisional upload labels when eligible.
2. Process additional government keys and create any required placeholders.
3. Store the updated books and then the exception mapping.

**Evidence** [generate_gstr_1.py L284–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L284-L289) `ReconcileGSTR1.get_reconcile_gstr1_data`; [generate_gstr_1.py L308–359](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L308-L359) `ReconcileGSTR1.get_reconcile_gstr1_data`; [generate_gstr_1.py L474–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L474-L494) `ReconcileGSTR1.get_empty_row`

**Tests cited** `TestGSTR1BooksData.test_portal_copy_of_books_reconciles`

---

<a id="i-gstr1-141"></a>

### I-GSTR1-141 · Return cached screen state

`state` · trigger `called-by:GSTR1.generate_gstr1` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

When applicable files yield data add filing status with Not Filed fallback, acknowledgement, nil flag and filing preference. Include a truthy upload-error attachment and a distinct set of unfinished reset, upload and proceed actions. Mark generation Generated and return the data.

**Conditions**

- Empty loaded data returns nothing without changing generation. Only actions with empty status and one of the three listed types are included.

**Evidence** [generate_gstr_1.py L578–603](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L578-L603) `GenerateGSTR1.get_gstr1_data`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-142"></a>

### I-GSTR1-142 · Choose books-only generation

`automation` · trigger `called-by:GSTR1._generate_gstr1` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

If API access fails [I-GSTR1-105](/kb/rules/i-gstr1-1/#i-gstr1-105), request the credential warning and generate only books. Otherwise resolve return status and preference and use books alone for a nonfiled period unless comparison equals 1. Books-only generation requests aggregates, normalises the result, assigns Not Filed in the working data, summarises it and calls the optional callback with the filters.

**Conditions**

- Filed status selects the filed field. Other statuses select unfiled when comparison is enabled. The callback runs only if supplied.

**Settings**

- GST Settings `compare_unfiled_data` must equal 1 to download nonfiled data.

**Evidence** [generate_gstr_1.py L605–636](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L605-L636) `GenerateGSTR1.generate_gstr1_data`; [generate_gstr_1.py L682–692](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L682-L692) `GenerateGSTR1.generate_only_books_data`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-143"></a>

### I-GSTR1-143 · Resolve missing filing preference

`defaulting` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Leave an existing log preference alone. Otherwise obtain the request-cached financial-year preference response for the GSTIN, update yearly logs and use the first matching quarter. Financial quarters begin in April, July, October and January in that order. Code Q means Quarterly and all other matched values mean Monthly. No match yields null.

**Conditions**

- Lookup requires the registration permission check and GST Return Log access. The OTP decorator handles login prompts.

**Refused when**

- Missing log access denies the preference lookup.
- A month outside 1 through 12 raises an invalid month error.

**Evidence** [generate_gstr_1.py L672–680](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L672-L680) `GenerateGSTR1.set_filing_preference`; [gstin_info.py L422–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L422-L433) `get_and_update_filing_preference`; [gstin_info.py L436–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L436-L441) `fetch_filing_preference`; [gstin_info.py L493–499](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L493-L499) `get_filing_preference`; [gstin_info.py L538–548](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L538-L548) `get_financial_quarter`

---

<a id="i-gstr1-144"></a>

### I-GSTR1-144 · Propagate portal preferences across the year

`state` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

For the April to March year of the selected period visit all months for GSTR1 and GSTR3B. Insert a missing log with its type, period, registration and resolved preference. A changed preference on an existing log clears its latest flag. Then backfill other unset preferences for this registration and those types except ALL by their own financial years, bulk updating without changing modification timestamps.

**Conditions**

- Skip missing preferences and identical values during the yearly pass. Backfill exits when no unset logs remain.

**Evidence** [generate_gstr_1.py L672–680](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L672-L680) `GenerateGSTR1.set_filing_preference`; [gstin_info.py L444–490](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L444-L490) `create_or_update_logs_for_year`; [gstin_info.py L522–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L522-L535) `get_logs_for_year`; [update_return_logs_with_filing_preference.py L10–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/v15/update_return_logs_with_filing_preference.py#L10-L31) `patch_filing_preference`

---

<a id="i-gstr1-145"></a>

### I-GSTR1-145 · Handle cached, failed and queued government data

`integration` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

For Filed read the filed attachment and otherwise the unfiled one. Reuse nonempty content without a freshness check or download anew. On a validation error generate only books without callback, commit Failed, log the failure and pass the error-log name and filters to any callback. On a normal result obtain books even if the portal work is queued and then stop for queued work.

**Conditions**

- The fallback catches validation errors during government retrieval only. A queued result bypasses comparison and completion callback.

**Steps**

1. Select the stored government attachment by filing status.
2. Download only if the decoded attachment is empty.
3. On validation failure fall back to books and report the logged failure.
4. Otherwise obtain books before testing whether to wait for deferred work.

**Refused when**

- A validation failure stops portal generation and reports a referenced error log while keeping books available.

**Porting notes**

- The normal completion callback can subsequently set Generated even after Failed was committed.

**Evidence** [generate_gstr_1.py L695–709](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L695-L709) `GenerateGSTR1.get_gov_gstr1_data`; [generate_gstr_1.py L637–654](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L637-L654) `GenerateGSTR1.generate_gstr1_data`; [gstr_1.py L184–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L184-L198) `GSTR1.on_generate`

**Tests cited** `TestGSTReturnLog.test_portal_system_failure_stops_gstr1_download`, `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

**Audit** round 1: incomplete

---

<a id="i-gstr1-146"></a>

### I-GSTR1-146 · Cache or rebuild books

`state` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Reuse readable nonempty books when latest and linked, even if aggregates are requested. Otherwise compute dates using the log preference, seed the new filters with dates and preference and overlay caller fields last. Prepare books, attach aggregates only on request and store the snapshot with reconciliation reset.

**Conditions**

- The cache requires `is_latest_data`, the books pointer and truthy decoded data. The `aggregate` flag defaults off.

**Evidence** [generate_gstr_1.py L711–746](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L711-L746) `GenerateGSTR1.get_books_gstr1_data`

**Tests cited** `TestGSTR1.test_recompute_replaces_stored_books`, `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-147"></a>

### I-GSTR1-147 · Finish a synchronous comparison

`automation` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

After obtaining books and an immediate government result, reconcile them. For nonfiled periods add the aggregated groups and save books again. Assemble status and normalised discrepancy, government and book data, summarise and invoke the optional callback with the filters.

**Conditions**

- Queued work exits before comparison. Filed results skip the aggregate update.

**Evidence** [generate_gstr_1.py L651–670](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L651-L670) `GenerateGSTR1.generate_gstr1_data`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-148"></a>

### I-GSTR1-148 · Flatten keyed subtypes in place

`data-model` · trigger `called-by:GenerateGSTR1.normalize_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Recurse into `aggregate_data`. Leave lists, tuples and strings as they are. For each remaining mapping, concatenate its values if the first value is a list or tuple, otherwise replace it with a list of its values in encounter order. Empty mappings become empty lists.

**Conditions**

- Only the first value determines flattening, so each mapping is expected to be homogeneous.

**Evidence** [generate_gstr_1.py L789–812](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L789-L812) `GenerateGSTR1.normalize_data`

---

<a id="i-gstr1-149"></a>

### I-GSTR1-149 · Cache and regenerate summary files

`state` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Visit filed, reconciliation, unfiled and books in that order. Skip absent or empty details and summaries already supplied. Reuse a truthy stored summary only on a latest log. Otherwise summarise using the first day of the selected month and the log’s Filed test. Append a negative amendment row to newly calculated reconciliation when available, then attach and return each new summary in the working mapping.

**Conditions**

- The stored path requires both the summary pointer and nonempty content. Only the reconciliation key gets an amendment adjustment.

**Evidence** [generate_gstr_1.py L749–786](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L749-L786) `GenerateGSTR1.summarize_data`

---

<a id="i-gstr1-150"></a>

### I-GSTR1-150 · Reverse filed amendment totals in reconciliation

`calculation` · trigger `called-by:GenerateGSTR1.summarize_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Find the first net amendment liability row in the stored filed overview. Negate its taxable value and four tax fields when present, leaving all other metadata intact. No reversal row is supplied without the attachment, its content or a matching row.

**Conditions**

- A nonempty `filed_summary` and matching description are required.

**Formula**

Reconciliation component = negative filed amendment component.

**Evidence** [generate_gstr_1.py L814–831](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L814-L831) `GenerateGSTR1.get_net_liability_from_amendments`; [generate_gstr_1.py L43–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L43-L49) `<module>`

**Audit** round 1: faithful

---

<a id="i-gstr1-151"></a>

### I-GSTR1-151 · Enforce one unfinished action

`validation` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Inspect every child request without status. Without force stop at the first and identify the request in progress. With force set each unfinished child to Ignored in the database and continue. Case-insensitive true and 1 convert to true, false and 0 to false, and other inputs retain their ordinary truth value.

**Conditions**

- Rows already carrying status never block or change.

**Refused when**

- An unfinished action without force prevents a new request and asks the user to wait for that action to complete.

**Evidence** [generate_gstr_1.py L1086–1100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1086-L1100) `verify_request_in_progress`; [data.py L1218–1239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1218-L1239) `sbool`

---

<a id="i-gstr1-152"></a>

### I-GSTR1-152 · Record portal request tokens

`state` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

For reset, upload and proceed, store the reference token and API request identifier. Filing uses its acknowledgement instead of a reference. Append the request type, token, request identifier, current time and any supplied status, then save with link checks bypassed.

**Conditions**

- An absent or false token prevents any action row or save, including a processed row.

**Evidence** [generate_gstr_1.py L835–845](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L835-L845) `FileGSTR1.reset_gstr1`; [generate_gstr_1.py L895–897](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L895-L897) `FileGSTR1.upload_gstr1`; [generate_gstr_1.py L949–959](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L949-L959) `FileGSTR1.proceed_to_file_gstr1`; [generate_gstr_1.py L1044–1052](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1044-L1052) `FileGSTR1.file_gstr1`; [gstr_action.py L12–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L12-L29) `set_gstr_actions`

---

<a id="i-gstr1-153"></a>

### I-GSTR1-153 · Request a portal reset

`integration` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Apply [I-GSTR1-151](/kb/rules/i-gstr1-2/#i-gstr1-151), then set filing status to Not Filed and store the boolean-converted nil choice. Send RESET with GSTIN and return period and register its response under reset per [I-GSTR1-152](/kb/rules/i-gstr1-2/#i-gstr1-152).

**Conditions**

- The pending-action check must pass. Status changes precede the API response.

**Evidence** [generate_gstr_1.py L835–845](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L835-L845) `FileGSTR1.reset_gstr1`; [taxpayer_returns.py L159–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L159-L171) `GSTR1API.reset_gstr_1_data`; [data.py L1218–1239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1218-L1239) `sbool`

---

<a id="i-gstr1-154"></a>

### I-GSTR1-154 · Poll reset and clear the portal copy

`state` · trigger `called-by:check_action_status` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

With actions present locate the first unfinished reset and query RETSTATUS by period and token. IP leaves it pending. Otherwise store Processed for P, Processed with Errors for PE, Error for ER or null for unknown codes and enqueue a notification. P additionally writes an empty unfiled detail with reconciliation reset. Return the response.

**Conditions**

- An empty table or absent pending reset yields nothing. Other statuses do not replace unfiled detail.

**Evidence** [generate_gstr_1.py L847–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L847-L874) `FileGSTR1.process_reset_gstr1`; [__init__.py L79–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L79-L84) `<module>`; [taxpayer_returns.py L39–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L39-L46) `ReturnsAPI.get_return_status`

---

<a id="i-gstr1-155"></a>

### I-GSTR1-155 · Require a recognised upload section

`validation` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

An empty payload returns immediately. Otherwise enforce [I-GSTR1-151](/kb/rules/i-gstr1-2/#i-gstr1-151) and check for at least one recognised portal key including the summary key. Key presence suffices even when its value is empty.

**Conditions**

- The pending-request test precedes the key test on nonempty payloads.

**Refused when**

- A nonempty payload lacking any recognised section produces a red notice that nothing can be uploaded and ends processing.

**Evidence** [generate_gstr_1.py L876–885](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L876-L885) `FileGSTR1.upload_gstr1`; [gstr1.py L219–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L233) `<module>`

---

<a id="i-gstr1-156"></a>

### I-GSTR1-156 · Send prepared return data

`integration` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

After upload validation reset filing status to Not Filed and remove any old upload-error attachment. Send RETSAVE with the JSON data by PUT for the period and register the upload action under [I-GSTR1-152](/kb/rules/i-gstr1-2/#i-gstr1-152).

**Conditions**

- The payload must pass [I-GSTR1-155](/kb/rules/i-gstr1-2/#i-gstr1-155).

**Evidence** [generate_gstr_1.py L887–897](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L887-L897) `FileGSTR1.upload_gstr1`; [taxpayer_returns.py L151–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L151-L157) `GSTR1API.save_gstr_1_data`

---

<a id="i-gstr1-157"></a>

### I-GSTR1-157 · Poll an upload

`state` · trigger `called-by:check_action_status` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Query status for the first unfinished upload. IP leaves the child untouched. Otherwise store Processed for P, Processed with Errors for PE, Error for ER or null for an unknown code. Publish an upload notification, including the API request identifier only for ER.

**Conditions**

- No actions or no unfinished upload yields nothing.

**Evidence** [generate_gstr_1.py L899–924](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L899-L924) `FileGSTR1.process_upload_gstr1`; [__init__.py L79–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L79-L84) `<module>`

---

<a id="i-gstr1-158"></a>

### I-GSTR1-158 · Apply partial and full upload outcomes

`state` · trigger `called-by:check_action_status` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

For PE replace the response’s error report with rejected canonical rows and store the response as upload error. For P mark Uploaded, copy books and books summary to unfiled detail and summary, and write empty reconciliation detail and summary. Return the response without these changes for other statuses.

**Conditions**

- Only P changes filing status here. Only PE persists a new error report.

**Evidence** [generate_gstr_1.py L925–938](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L925-L938) `FileGSTR1.process_upload_gstr1`

**Tests cited** `TestUploadErrorReport.test_a_rejected_invoice_is_reported`, `TestUploadErrorReport.test_a_rejected_row_in_a_list_category_is_reported`, `TestUploadErrorReport.test_rows_without_an_error_are_left_out`

---

<a id="i-gstr1-159"></a>

### I-GSTR1-159 · Ask the portal to prepare filing

`integration` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

After the pending-action guard convert the nil choice to a boolean and send RETNEWPTF with GSTIN, period and a Y nil marker only for nil filing. When the response reports RET00003 or the request was nil, register a Processed action and immediately compare the authenticated summary. Otherwise register an unfinished proceed action.

**Conditions**

- A nil request takes the immediate path independently of the response code. Token presence controls action creation.

**Evidence** [generate_gstr_1.py L940–959](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L940-L959) `FileGSTR1.proceed_to_file_gstr1`; [taxpayer_returns.py L48–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L48-L63) `ReturnsAPI.proceed_to_file`

---

<a id="i-gstr1-160"></a>

### I-GSTR1-160 · Poll readiness for filing

`state` · trigger `called-by:check_action_status` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Locate the first pending proceed action and ask for status. Return IP immediately. Otherwise write the mapped child status and pass the response into authenticated summary comparison, including for partial or failed processing.

**Conditions**

- An empty table or no pending proceed action returns nothing. P maps to Processed, PE to Processed with Errors, ER to Error and other completed codes to null.

**Evidence** [generate_gstr_1.py L961–980](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L961-L980) `FileGSTR1.process_proceed_to_file_gstr1`; [__init__.py L79–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L79-L84) `<module>`

---

<a id="i-gstr1-161"></a>

### I-GSTR1-161 · Capture the authenticated filing summary

`state` · trigger `called-by:FileGSTR1.proceed_to_file_gstr1` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Use an empty response mapping when none was supplied. Fetch RETSUM and update the nil flag from exact equality with Y before examining errors. If successful, store the original authenticated payload, read the books summary and turn the portal summary values into an overview for comparison.

**Conditions**

- A truthy summary error returns immediately without storing or comparing the new payload.

**Refused when**

- A portal summary error stops readiness processing without a new local explanation.

**Evidence** [generate_gstr_1.py L982–998](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L982-L998) `FileGSTR1.fetch_and_compare_summary`

---

<a id="i-gstr1-162"></a>

### I-GSTR1-162 · Compare top-level filing amounts exactly

`validation` · trigger `called-by:FileGSTR1.fetch_and_compare_summary` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Index only depth-zero portal rows by description. Compare depth-zero books rows by description, excluding amendment liability and the two quarterly side lists. Check only taxable value for nil supplies and only record count for documents. Else check taxable value and integrated, central, state and cess totals. Include unvisited portal categories with any nonzero checked field. Return a distinct set of differences.

**Conditions**

- Both passes ignore the excluded descriptions. Missing or false values count as zero. Any unequal checked value suffices without tolerance or rounding.

**Steps**

1. Index government parent rows.
2. Skip excluded book categories and compare the remaining parent fields using the category-specific set.
3. Inspect unvisited government parents for nonzero amounts.
4. Return the distinct differing categories.

**Evidence** [generate_gstr_1.py L1103–1166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1103-L1166) `get_differing_categories`; [gstr1.py L362–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L362-L365) `<module>`

**Tests cited** `TestRETSUM.test_matching_nil_summary`, `TestRETSUM.test_differing_nil_summary`, `TestRETSUM.test_missing_value_compared_as_zero`

---

<a id="i-gstr1-163"></a>

### I-GSTR1-163 · Gate readiness on agreement

`state` · trigger `called-by:FileGSTR1.proceed_to_file_gstr1` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

An empty difference set sets both log and response to Ready to File. Otherwise set both to Not Filed, return the differing categories and queue a proceed notification with status and API request identifier. Return the augmented response.

**Conditions**

- Only the mismatch branch notifies.

**Evidence** [generate_gstr_1.py L998–1021](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L998-L1021) `FileGSTR1.fetch_and_compare_summary`

**Tests cited** `TestRETSUM.test_matching_nil_summary`, `TestRETSUM.test_differing_nil_summary`

---

<a id="i-gstr1-164"></a>

### I-GSTR1-164 · Submit the authenticated summary

`integration` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

After [I-GSTR1-151](/kb/rules/i-gstr1-2/#i-gstr1-151) read the authenticated attachment and send it for the period as RETFILE using EVC and a signing identifier made from PAN and OTP separated by a vertical bar. If error RET09001 arrives set Not Filed and overwrite the authenticated summary with null. Return the portal response.

**Conditions**

- The reset requires an error with exactly that code. There is no separate local readiness check in this method.

**Refused when**

- An unavailable latest summary invalidates filing readiness and requires a fresh summary.

**Evidence** [generate_gstr_1.py L1023–1034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1023-L1034) `FileGSTR1.file_gstr1`; [generate_gstr_1.py L1054–1054](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1054-L1054) `FileGSTR1.file_gstr1`; [taxpayer_returns.py L173–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L173-L183) `GSTR1API.file_gstr_1`

---

<a id="i-gstr1-165"></a>

### I-GSTR1-165 · Finalise a portal acknowledgement

`state` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Store the PAN on the GSTIN. Mark the log Filed with today’s date and the returned acknowledgement. Advance the lock as in [I-GSTR1-111](/kb/rules/i-gstr1-1/#i-gstr1-111) and record a Processed filing action keyed by the acknowledgement. Return the response.

**Conditions**

- Only a truthy `ack_num` triggers these writes. Without it no successful filing is recorded.

**Evidence** [generate_gstr_1.py L1035–1054](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1035-L1054) `FileGSTR1.file_gstr1`; [gstr_action.py L12–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L12-L29) `set_gstr_actions`

---

<a id="i-gstr1-166"></a>

### I-GSTR1-166 · Separate amendment and ordinary liability

`calculation` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Convert the stored authenticated summary to the portal overview. Retain the net amendment row separately or an empty object if absent. For each other row with either contribution flag set, add any of the four tax components present to zero-initialised totals. Return both groups.

**Conditions**

- A row qualifying for taxable value alone also contributes its taxes here. Rows with neither flag are skipped.

**Formula**

Ordinary liability per tax = sum of the eligible row values for that component without extra rounding.

**Evidence** [generate_gstr_1.py L1056–1083](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1056-L1083) `FileGSTR1.get_amendment_data`

---

<a id="i-gstr1-167"></a>

### I-GSTR1-167 · Define the return workspace

`data-model` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

GSTR-1 is a singleton with hidden toolbar and no submission lifecycle. Company link, company GSTIN and year autocompletes and the period select are mandatory. Optional filing preference offers blank, Monthly and Quarterly. The hidden nil checkbox defaults off. With no GST data show the generation prompt, with an empty data object show the no-results panel and with keys show the tabs.

**Conditions**

- These panels depend on the presence and key count of `__gst_data`. No conditional mandatory expression is declared.

**Evidence** [gstr_1.js L107–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L107-L122) `<module>`; [gstr_1.json L1–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.json#L1-L113) `<module>`; [gstr_1.json L114–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.json#L114-L147) `<module>`

---

<a id="i-gstr1-168"></a>

### I-GSTR1-168 · Assign workspace permissions

`permission` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

System Manager, Accounts Manager, Accounts User and Auditor each receive create, read, write and export access to the singleton. This definition grants no delete or submission rights.

**Conditions**

- The grants apply to the listed GSTR-1 roles.

**Evidence** [gstr_1.js L107–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L107-L122) `<module>`; [gstr_1.json L105–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.json#L105-L147) `<module>`

---

<a id="i-gstr1-169"></a>

### I-GSTR1-169 · Resolve periods and book date windows

`calculation` · trigger `called-by:get_gstr_1_from_and_to_date` · applies to GSTR-1 · India-specific · confidence high

A period identifier uses the two-digit final month of the selected month or quarter followed by year. Without year the period helper returns start and end months. The books window instead indexes a calendar month name. Start on its first day and end on its last day, extending the start back two months only for a quarterly closing month.

**Conditions**

- Quarterly extension requires `filing_preference` equal to Quarterly and month divisible by 3. Other choices keep a single month.

**Edge cases**

- The date-window function expects a month name even though the period helper accepts quarter labels.

**Formula**

Start month = selected month minus 2 for a quarterly close, otherwise selected month. End month always equals selected month.

**Evidence** [gstr_1.py L499–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L499-L513) `get_gstr_1_from_and_to_date`; [__init__.py L1431–1452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1431-L1452) `get_month_or_quarter_dict`; [__init__.py L1455–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1455-L1464) `get_period`

---

<a id="i-gstr1-170"></a>

### I-GSTR1-170 · Recompute from books

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.recompute_books` · applies to GSTR-1 · India-specific · confidence high

The document method asks generation to recompute books. Once generation reaches the removal step it deletes the linked books snapshot and its dependent summary before checking for reusable data.

**Conditions**

- The request sets `recompute_books` to true. The normal generation busy check still applies.

**Evidence** [gstr_1.py L41–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L41-L45) `GSTR1.recompute_books`; [gstr_1.py L127–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L127-L129) `GSTR1.generate_gstr1`

**Tests cited** `TestGSTR1.test_recompute_replaces_stored_books`

---

<a id="i-gstr1-171"></a>

### I-GSTR1-171 · Synchronise a selected government snapshot

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.sync_with_gstn` · applies to GSTR-1 · India-specific · confidence high

Pass the requested target into generation and force books recomputation. On reaching invalidation, remove a truthy target first, then remove books. An empty target still requests books recomputation.

**Conditions**

- The `sync_for` argument controls target removal.

**Evidence** [gstr_1.py L48–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L48-L52) `GSTR1.sync_with_gstn`; [gstr_1.py L124–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L124-L129) `GSTR1.generate_gstr1`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-172"></a>

### I-GSTR1-172 · Mark a return filed manually

`state` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.mark_as_filed` · applies to GSTR-1 · India-specific · confidence high

Check registration access against GST Return Log, resolve the period and query the public status even when forced. When the portal does not list a Filed return, return a false listing indicator unless forced. Otherwise mark the log Filed, advance its lock and request generation. No acknowledgement is supplied by this method.

**Conditions**

- Force defaults off. The company lookup skips an empty or All registration.

**Refused when**

- An unlinked registration is refused as having no associated company.
- The company access check refuses users without read access to the log for that company.

**Evidence** [gstr_1.py L55–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L55-L71) `GSTR1.mark_as_filed`; [__init__.py L315–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L315-L327) `validate_company_gstin_access`; [__init__.py L299–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L312) `validate_company_access`; [gstin_info.py L343–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L343-L351) `get_gstr_1_return_status`

**Tests cited** `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`, `TestGstinPermission.test_gstr_1_filing_marks_check_the_gstin_company`

---

<a id="i-gstr1-173"></a>

### I-GSTR1-173 · Prevent simultaneous generation

`validation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

Resolve the registration-period log, passing company and preference for creation. In Progress and Queued each stop processing before any cache removal. Other generation states continue.

**Conditions**

- The check inspects generation status independently of filing status.

**Refused when**

- In Progress displays a wait notice for ongoing preparation.
- Queued displays a wait notice explaining the pending download.

**Porting notes**

- This is a read then a later update, without an explicit row lock.

**Evidence** [gstr_1.py L75–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L75-L100) `GSTR1.generate_gstr1`

**Audit** round 1: faithful

---

<a id="i-gstr1-174"></a>

### I-GSTR1-174 · Backfill a manual filing acknowledgement

`automation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

On an existing Filed log without an acknowledgement, refresh public returns information for the period’s financial year if the general API is enabled outside sandbox. Request nonthrowing lookup so failures are logged and the last message cleared. A response schedules log processing after commit.

**Conditions**

- All three checks must hold. The public helper exits in tests and skips queueing on an empty response.

**Settings**

- GST Settings `sandbox_mode` prevents this lookup.
- The general `enable_api` switch requires a settings `api_secret` or the site value `ic_api_secret`.

**Evidence** [gstr_1.py L102–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L102-L110) `GSTR1.generate_gstr1`; [setup_wizard.py L123–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L123-L124) `can_fetch_gstin_info`; [gstin_info.py L354–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L354-L391) `update_gstr_returns_info`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `is_api_enabled`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `can_enable_api`

**Tests cited** `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`, `TestGstinInfo.test_failed_returns_lookup_is_logged_once_per_request`

---

<a id="i-gstr1-175"></a>

### I-GSTR1-175 · Apply preference and snapshot invalidation

`defaulting` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

Default the form’s empty filing preference to Monthly. When it differs from the log, persist it and force books recomputation. Also force recomputation for a still-empty log preference. Remove the requested synchronisation target if supplied and remove books whenever recomputation was requested or forced.

**Conditions**

- These steps run after the busy guard and before any books-only or cache return.

**Steps**

1. Resolve the form preference and compare it with the stored value.
2. Persist changes and determine whether books must be rebuilt.
3. Remove a supplied synchronisation target before removing books.

**Evidence** [gstr_1.py L112–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L112-L129) `GSTR1.generate_gstr1`

**Tests cited** `TestGSTR1.test_recompute_replaces_stored_books`, `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-176"></a>

### I-GSTR1-176 · Serve cached data before login

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

A books-only request immediately loads books and summary with stored status or Not Filed fallback. Otherwise return nonempty cached screen data if all applicable files are current. On a cache miss validate authentication only if [I-GSTR1-107](/kb/rules/i-gstr1-1/#i-gstr1-107) requires it. Validation skips a cached authenticated GSTIN, otherwise requests current financial-year preference and caches authentication for 15 minutes.

**Conditions**

- `only_books_data` bypasses freshness checks. Token validation requires a login need and no earlier return. The current check year begins in April.

**Evidence** [gstr_1.py L130–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L130-L145) `GSTR1.generate_gstr1`; [taxpayer_base.py L503–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L503-L522) `TaxpayerBaseAPI.validate_auth_token`; [taxpayer_base.py L524–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L524-L525) `TaxpayerBaseAPI.fetch_filing_preference`; [taxpayer_base.py L527–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L527-L535) `TaxpayerBaseAPI.get_fy`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-177"></a>

### I-GSTR1-177 · Start asynchronous generation

`automation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

After any required authentication retain the log on the form, set generation In Progress and enqueue the worker on the long queue. Alert the user with the supplied message or a default preparation notice. The OTP handler can return a code request or invalid-code response instead.

**Conditions**

- The method must reach the queue step without an earlier return or authentication interruption.

**Refused when**

- A requested code pauses generation and returns the login prompt.
- An invalid code returns the authentication error response.
- Other exceptions propagate with their original explanation.

**Evidence** [gstr_1.py L143–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L143-L155) `GSTR1.generate_gstr1`; [gstr_1.py L73–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L73-L81) `GSTR1.generate_gstr1`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-178"></a>

### I-GSTR1-178 · Commit worker failure and signal the user

`state` · trigger `called-by:GSTR1.generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

Pass company, company GSTIN, month selection, year and preference to the log generator with the completion callback. On any escaping exception commit Failed, send `gstr1_generation_failed` with filters and error text to the current user, then propagate that exception.

**Conditions**

- Failure handling requires an uncaught worker exception.

**Refused when**

- An escaping exception terminates generation and the user receives its error text.

**Evidence** [gstr_1.py L157–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L157-L182) `GSTR1._generate_gstr1`

---

<a id="i-gstr1-179"></a>

### I-GSTR1-179 · Publish prepared data

`state` · trigger `called-by:GSTR1._generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

Use the form itself if no filters were supplied. When the form holds a log, set generation to Generated and latest to 1. Always send `gstr1_data_prepared` with filters and any error log to the session user.

**Conditions**

- The state update requires a truthy attached log. An error-log argument does not prevent completion.

**Evidence** [gstr_1.py L184–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L184-L198) `GSTR1.on_generate`

**Tests cited** `TestGSTR1.test_recompute_replaces_stored_books`, `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-180"></a>

### I-GSTR1-180 · Dispatch a filing action

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.perform_gstr1_action` · applies to GSTR-1 · India-specific · confidence high

Require the registration access check for GST Return Log and write permission on the log. Load the existing period log and remove the framework command argument. For `upload_gstr1` build the JSON server-side with deletion of missing records enabled and replace the data argument. Invoke the named log method with the remaining arguments under OTP handling.

**Conditions**

- Upload alone rebuilds data. The command argument must exist.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Steps**

1. Validate access and open the existing log.
2. Discard the framework command parameter.
3. For uploads replace caller data with the server payload.
4. Invoke the chosen method with the remaining arguments.

**Refused when**

- Insufficient log write permission prevents action execution. Registration access failures are described in [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Porting notes**

- Dispatch uses the supplied attribute name without a local allowlist.

**Evidence** [gstr_1.py L201–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L201-L232) `perform_gstr1_action`; [gstr_1_export.py L2240–2253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2240-L2253) `get_gstr_1_json`

---

<a id="i-gstr1-181"></a>

### I-GSTR1-181 · Poll a filing action through the form API

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.check_action_status` · applies to GSTR-1 · India-specific · confidence high

Check company registration access and GST Return Log write permission. Load the period log and invoke the method made from the process prefix, action and GSTR1 suffix separated by underscores. Substitute an empty mapping for a false result, then add or overwrite month selection, year and company GSTIN. OTP handling wraps the call.

**Conditions**

- The supplied action must resolve to a processing method.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Refused when**

- Missing write permission stops polling with an access error. The registration guard can also reject access.

**Evidence** [gstr_1.py L235–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L235-L259) `check_action_status`

---

<a id="i-gstr1-182"></a>

### I-GSTR1-182 · Protect an acknowledged return from unfiling

`validation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.mark_as_unfiled` · applies to GSTR-1 · India-specific · confidence high

Require log write permission, parse filters and check company registration access. Lock the named log for update. Reject any truthy acknowledgement, even with force. Only when force converts to true run the pending-action guard in forced mode to ignore unfinished requests.

**Conditions**

- An unacknowledged log is required. Without force the pending-action check is skipped.

**Refused when**

- Absent log write permission denies unfiling.
- The registration check rejects unlinked or inaccessible companies.
- An acknowledgement blocks reversal because the portal filing is treated as final.

**Evidence** [gstr_1.py L262–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L262-L277) `mark_as_unfiled`

**Tests cited** `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`, `TestGstinPermission.test_gstr_1_filing_marks_check_the_gstin_company`

---

<a id="i-gstr1-183"></a>

### I-GSTR1-183 · Undo a provisional filing and restore its cutoff

`state` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.mark_as_unfiled` · applies to GSTR-1 · India-specific · confidence high

For a previously Filed log remove the filed attachment and set latest to zero. Set Not Filed regardless of prior status. Lock the GSTIN row for update. Only if its cutoff equals this period’s final day, find earlier Filed GSTR1 periods for the same registration and set the cutoff to the latest such month end, or null if none remain.

**Conditions**

- [I-GSTR1-182](/kb/rules/i-gstr1-2/#i-gstr1-182) must pass. Missing cutoffs and dates that do not match are unchanged.

**Steps**

1. For a previously filed return invalidate the filed copy and latest flag.
2. Record the nonfiled status and lock the registration.
3. Only for an exact cutoff match compute and store the preceding filed month end or clear the cutoff.

**Refused when**

- The initial write permission and registration checks reject unauthorised changes.
- If a period conversion is required, a missing or incorrectly sized period is refused with a month-year format warning.

**Evidence** [gstr_1.py L263–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L263-L270) `mark_as_unfiled`; [gstr_1.py L274–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L274-L305) `mark_as_unfiled`; [__init__.py L1491–1493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1491-L1493) `period_sort_key`; [gst_return_log.py L116–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L116-L130) `GSTReturnLog.remove_json_for`; [__init__.py L1482–1488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1482-L1488) `period_to_date`

**Tests cited** `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`, `TestGstinPermission.test_gstr_1_filing_marks_check_the_gstin_company`

---

<a id="i-gstr1-184"></a>

### I-GSTR1-184 · Suggest reverse-charge journal amounts

`calculation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.get_journal_entries` · applies to GSTR-1, Journal Entry · India-specific · confidence medium

Require Journal Entry creation rights and a nonempty list of configured Sales Reverse Charge account values. Group taxes of submitted reverse-charge sales invoices in the inclusive date window by account head when GST tax type is nonempty. Return grouped account-currency amounts and the period end or nothing if no rows. The query does not constrain company, GSTIN or account membership.

**Conditions**

- No create permission or empty account list returns nothing. `is_reverse_charge` and `docstatus` must both equal 1.

**Settings**

- GST Settings `gst_accounts` supplies the first company and account-type match. Without a match, disabling `enable_reverse_charge_in_sales` returns an empty mapping. Enabling it also returns an empty mapping here because the caller sets `throw` to false.

**Refused when**

- Missing company prevents account lookup and asks for a company.

**Edge cases**

- The account list can be nonempty even if every configured value is blank.

**Porting notes**

- The sign test surrounds the aggregate and reads an ungrouped amount. Mixed signs are database dependent and strict grouping may fail.
- The proposal supplies no separate balancing account. The submitted journal must still pass [I-GSTR1-248](/kb/rules/i-gstr1-3/#i-gstr1-248).

**Open questions**

- What result should a strict database return for mixed signs in an account group?

**Formula**

When the tested tax amount is positive debit the sum of tax amounts. When negative credit the sum of negated tax amounts. Otherwise the respective result is null.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Grouped sales tax account on the positive branch. | Grouped sales tax account on the negative branch. | Suggested signed group sum or its negation in account currency, effective only on journal submission. | Cancellation of the submitted journal exchanges debit and credit as described in I-GSTR1-250. |

**Evidence** [gstr_1.py L308–350](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L308-L350) `get_journal_entries`; [__init__.py L785–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L809) `get_gst_accounts_by_type`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L1171–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1219) `JournalEntry.build_gl_map`; [journal_entry.py L309–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L334) `JournalEntry.on_cancel`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`; [gstr_1.js L604–625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L604-L625) `<module>`

---

<a id="i-gstr1-185"></a>

### I-GSTR1-185 · Suggest output and rounding accounts

`defaulting` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.get_gst_and_round_off_accounts` · applies to GSTR-1, Journal Entry · India-specific · confidence high

Compute the period end and try to obtain the company’s Output GST accounts. Select the first Round Off account for that company and return it with integrated, central, state and both cess accounts and the end date.

**Conditions**

- Missing Journal Entry create access, an output lookup exception, empty output configuration or no rounding account all return nothing.

**Porting notes**

- There is no explicit ordering for the first rounding account.

**Evidence** [gstr_1.py L353–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L353-L403) `get_gst_and_round_off_accounts`

---

<a id="i-gstr1-186"></a>

### I-GSTR1-186 · Save and optionally submit an adjustment journal

`posting` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.make_journal_entry` · applies to GSTR-1, Journal Entry · India-specific · confidence high

After GST Return Log registration access and Journal Entry create checks, parse string accounts and values as JSON. Create a Journal Entry with supplied company, registration, posting date and account rows. Always describe a reverse-charge output liability reduction for the selected period in its remark. Save, submit only for `auto_submit` equal to 1 and return its name.

**Conditions**

- No create permission returns nothing. Other auto-submit values leave the journal saved as draft.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Steps**

1. Parse any string arguments and construct the journal with the proposed lines.
2. Save the document before checking the automatic submission choice.
3. Submit when requested and return the journal name.

**Refused when**

- The registration guard rejects an unlinked or inaccessible company.

**Porting notes**

- Submission and cancellation accounting belong to Journal Entry. The method accepts supplied lines without recalculating them.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Accounts on submitted debit lines. | Accounts on submitted credit lines. | Caller-provided account-currency amounts after journal validation. Saving alone produces no posting. | Cancellation of the submitted journal exchanges debit and credit as described in I-GSTR1-250. |

**Evidence** [gstr_1.py L406–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L406-L440) `make_journal_entry`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L1171–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1219) `JournalEntry.build_gl_map`; [journal_entry.py L309–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L334) `JournalEntry.on_cancel`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [gstr_1.js L661–711](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L661-L711) `<module>`

---

<a id="i-gstr1-187"></a>

### I-GSTR1-187 · Measure net output GST in the general ledger

`calculation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.get_net_gst_liability` · applies to GSTR-1 · India-specific · confidence high

Check registration access for GST Return Log and permission for GSTR-1. Group GL rows by configured Output account for the exact company and registration over the inclusive date window. Return integrated, central and state balances separately and combine ad valorem and non-ad valorem cess. There is no explicit cancellation filter.

**Conditions**

- Only matching accounts, registration, company and posting dates contribute. Missing balances default to zero.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Refused when**

- Missing return permission or registration access denies the query.
- The output account lookup requires a company and requests one if missing.
- When there is no matching Output account row, the method reports missing company GST configuration.

**Formula**

Account balance = sum of credits minus sum of debits. Total cess = sum of the two cess balances.

**Evidence** [gstr_1.py L446–493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L446-L493) `get_net_gst_liability`; [__init__.py L785–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L815) `get_gst_accounts_by_type`

---

<a id="i-gstr1-188"></a>

### I-GSTR1-188 · Read the saved filing preference

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.get_filing_preference_from_log` · applies to GSTR-1 · India-specific · confidence high

After GST Return Log registration access and GSTR-1 permission checks, resolve the period and read its log preference directly. Return null if absent or false, without creating a log or fetching from the portal.

**Conditions**

- Only a truthy stored preference is returned.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Refused when**

- Missing registration or return permission prevents the lookup.

**Evidence** [gstr_1.py L516–529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L516-L529) `get_filing_preference_from_log`

---

<a id="i-gstr1-189"></a>

### I-GSTR1-189 · Filter download sections and resolve sheet names

`report` · trigger `called-by:GovExcel.generate` · applies to GSTR-1 · India-specific · confidence high

Absent or empty section filters retain the entire mapping. Otherwise keep only matching data keys in data order. For spreadsheets expand HSN into both buyer-specific keys when bifurcated, otherwise retain the legacy key. Other section names pass through. Resolve only known keys to sheet names. For exact sheet names see [I-GSTR1-271](/kb/rules/i-gstr1-3/#i-gstr1-271).

**Conditions**

- Unknown keys survive the expansion step but produce no mapped sheet.

**Evidence** [gstr_1_export.py L57–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L57-L68) `_get_selected_sections`; [gstr_1_export.py L71–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L71-L77) `_get_excel_sheet_names`; [gstr_1_export.py L2161–2168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2161-L2168) `_filter_data_by_sections`; [gstr1.py L219–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L259) `<module>`; [gstr1.py L345–360](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L345-L360) `<module>`

**Tests cited** `TestGSTR1Export.test_returns_all_sections_when_section_is_none`, `TestGSTR1Export.test_returns_matching_section`, `TestGSTR1Export.test_returns_multiple_matching_sections`, `TestGSTR1Export.test_returns_empty_for_unknown_section`, `TestGSTR1Export.test_non_hsn_section_returns_single_key`, `TestGSTR1Export.test_hsn_pre_bifurcation_returns_single_hsn_key`

---

<a id="i-gstr1-190"></a>

### I-GSTR1-190 · Name government and internal exports

`naming` · trigger `called-by:GovExcel.generate` · applies to GSTR-1 · India-specific · confidence high

Join GSTR-1, export kind, GSTIN and period with hyphens. Government filenames use Gov and append a single selected key or the multi-section suffix for multiple selections. With no selection leave the base name unchanged.

**Conditions**

- Suffix selection uses the original selected list length.

**Evidence** [gstr_1_export.py L2171–2177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2171-L2177) `_get_gov_filename`; [gstr_1_export.py L2311–2312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2311-L2312) `get_file_name`

**Tests cited** `TestGSTR1Export.test_filename_no_sections`, `TestGSTR1Export.test_filename_no_sections_explicit_none`, `TestGSTR1Export.test_filename_single_section`, `TestGSTR1Export.test_filename_multiple_sections`

---

<a id="i-gstr1-191"></a>

### I-GSTR1-191 · Store download preferences per user

`state` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.set_section_preference` · applies to GSTR-1 · India-specific · confidence high

Check export permission on GSTR-1. Parse a string selection as JSON and serialise the resulting section list into the user default `gstr1_download_sections`, using an empty list for a false selection.

**Conditions**

- String input is parsed even when empty.

**Refused when**

- Missing export permission denies preference changes.

**Evidence** [gstr_1_export.py L2180–2186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2180-L2186) `set_section_preference`; [gstr_1_export.py L44–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L44-L45) `<module>`; [gstr_1.js L2654–2668](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2654-L2668) `<module>`

---

<a id="i-gstr1-192"></a>

### I-GSTR1-192 · Choose a government spreadsheet source and template

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.download_filed_as_excel` · applies to GSTR-1 · India-specific · confidence high

Check registration access for GST Return Log and GSTR-1 export permission. Parse nonempty section strings as JSON. Load filed data when the attachment pointer exists, otherwise books, independently of status. Select template V2.1 from May 1 of 2025 inclusive by the first day of the log period, otherwise V2.0. Process all rows before applying the optional expanded selection and filename.

**Conditions**

- An empty section string means no filter. Template selection follows the log period.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Steps**

1. Authorise the registration and export.
2. Parse the selection and resolve the detail attachment.
3. Choose the template using the log period.
4. Prepare the rows before restricting sections and naming the file.

**Refused when**

- An inaccessible registration or missing export permission prevents download.

**Evidence** [gstr_1_export.py L2189–2197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2189-L2197) `download_filed_as_excel`; [gstr_1_export.py L163–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L163-L195) `GovExcel.generate`; [gstr_1_export.py L158–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L158-L161) `<module>`; [__init__.py L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L23-L23) `<module>`

**Tests cited** `TestGSTR1Export.test_v20_b2b_keeps_only_b2b_and_master`, `TestGSTR1Export.test_v20_hsn_keeps_single_hsn_sheet`, `TestGSTR1Export.test_v21_hsn_keeps_both_bifurcated_sheets`, `TestGSTR1Export.test_v21_supeco_keeps_eco_sheet`, `TestGSTR1Export.test_multi_section_keeps_all_selected_sheets`, `TestGSTR1Export.test_multi_section_with_hsn_bifurcation`

**Audit** round 1: faithful

---

<a id="i-gstr1-193"></a>

### I-GSTR1-193 · Expand tax items for spreadsheets

`report` · trigger `called-by:GovExcel.generate` · applies to GSTR-1 · India-specific · confidence high

Group subtypes under government categories. For registered invoices, large consumer invoices, exports and both note sections emit one row per item, overlaying its fields on the header. Other categories keep their rows. When government transformations are active parse document and shipping dates in year-month-day order and scale the differential by 100.

**Conditions**

- Only truthy values are transformed. An empty item list yields no spreadsheet rows.

**Formula**

Displayed differential before cell formatting = original nonzero differential multiplied by 100.

**Evidence** [gstr_1_export.py L84–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L84-L104) `DataProcessor.process_data`; [gstr_1_export.py L106–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L106-L114) `DataProcessor.apply_transformations`; [gstr_1_export.py L116–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L116-L136) `DataProcessor.flatten_invoice_items_to_rows`; [gstr_1_export.py L48–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L48-L54) `<module>`; [gstr_1_export.py L152–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L152-L156) `<module>`

**Tests cited** `TestGSTR1BooksData.test_gov_excel_process_data_keeps_supecom_rows`

---

<a id="i-gstr1-194"></a>

### I-GSTR1-194 · Prepare government amounts and serial counts

`report` · trigger `called-by:GovExcel.generate` · applies to GSTR-1 · India-specific · confidence high

Overlay aggregated groups on detail before processing and remove missing-books placeholders. Remove excluded document ranges and add drafts to cancellation counts for retained ranges. In both note categories and adjusted advances take absolute values of all numeric columns except when the document type is D.

**Conditions**

- The exclusion test checks the start of the nature string. Missing draft count defaults to zero. Other categories keep their signs.

**Formula**

Reported cancellations = recorded cancellations plus draft count.

**Evidence** [gstr_1_export.py L197–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L197-L226) `GovExcel.process_data`; [gstr_1_export.py L266–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L266-L275) `GovExcel.process_doc_issue_data`

**Tests cited** `TestGSTR1BooksData.test_gov_excel_process_data_keeps_supecom_rows`

---

<a id="i-gstr1-195"></a>

### I-GSTR1-195 · Route HSN rows to workbook sections

`report` · trigger `called-by:GovExcel.process_data` · applies to GSTR-1 · India-specific · confidence high

Remove the combined HSN list and reinsert its rows under legacy, registered or consumer sheet keys according to each document type. Leave the workbook without that section for an absent or empty list. Skip unknown types.

**Conditions**

- Only the three mapped HSN subtypes are retained.

**Evidence** [gstr_1_export.py L277–297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L277-L297) `GovExcel.process_hsn_data`; [gstr1.py L236–240](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L236-L240) `<module>`

**Tests cited** `TestGSTR1Export.test_v20_hsn_keeps_single_hsn_sheet`, `TestGSTR1Export.test_v21_hsn_keeps_both_bifurcated_sheets`

---

<a id="i-gstr1-196"></a>

### I-GSTR1-196 · Populate the government template

`report` · trigger `called-by:GovExcel.generate` · applies to GSTR-1 · India-specific · confidence high

Remove the default Sheet if present. With a loaded template and nonempty mapped selection, delete all sheets except the chosen sheets and master. Insert category rows at row 5 on existing template sheets. Otherwise create the mapped or category-named sheet without totals and with height 15. Export using the supplied filename or government default.

**Conditions**

- Sheet pruning requires both a loaded workbook and a truthy sheet list. Headers are selected by lowercased category.

**Edge cases**

- A wholly unknown selection can filter out all data without pruning the template.

**Evidence** [gstr_1_export.py L228–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L228-L257) `GovExcel.build_excel`; [gstr_1_export.py L259–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L259-L264) `GovExcel._filter_selected_section_sheets`; [gstr_1_export.py L299–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L299-L300) `GovExcel.get_category_headers`; [gstr1.py L243–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L243-L259) `<module>`

**Tests cited** `TestGSTR1Export.test_v20_b2b_keeps_only_b2b_and_master`, `TestGSTR1Export.test_v20_hsn_keeps_single_hsn_sheet`, `TestGSTR1Export.test_v21_hsn_keeps_both_bifurcated_sheets`, `TestGSTR1Export.test_v21_supeco_keeps_eco_sheet`, `TestGSTR1Export.test_multi_section_keeps_all_selected_sheets`, `TestGSTR1Export.test_multi_section_with_hsn_bifurcation`

---

<a id="i-gstr1-197"></a>

### I-GSTR1-197 · Render government sales and operator columns

`report` · trigger `called-by:GovExcel.build_excel` · applies to GSTR-1 · India-specific · confidence high

Registered sales include buyer details, invoice, place, reverse charge and invoice type. Large consumer sales omit buyer and reverse charge. Both and the other consumer sheet show rate, taxable and cess with a deliberately empty operator column. Operator rows separately show supply nature, operator registration and name, net taxable value and all four taxes.

**Conditions**

- A false differential renders blank. Invoice dates are day, abbreviated month and two-digit year separated by hyphens.

**Evidence** [gstr_1_export.py L302–373](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L302-L373) `GovExcel.get_b2b_headers`; [gstr_1_export.py L375–426](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L375-L426) `GovExcel.get_b2cl_headers`; [gstr_1_export.py L428–466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L428-L466) `GovExcel.get_b2cs_headers`; [gstr_1_export.py L468–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L468-L509) `GovExcel.get_supeco_headers`

**Tests cited** `TestGSTR1BooksData.test_gov_excel_process_data_keeps_supecom_rows`, `TestGSTR1BooksData.test_supecom_excel_headers_include_operator_name`

---

<a id="i-gstr1-198"></a>

### I-GSTR1-198 · Format note and shipping columns

`report` · trigger `called-by:GovExcel.build_excel` · applies to GSTR-1 · India-specific · confidence high

Registered notes display the first character of transaction type and show buyer details and reverse charge. Unregistered notes keep the full transaction type and blank the place only for EXPWP or EXPWOP. Exports include port, shipping bill number and date. Document and shipping dates use day, abbreviated month and two-digit year separated by hyphens.

**Conditions**

- False dates and note differentials render blank. Each sheet uses item taxable value and item cess.

**Evidence** [gstr_1_export.py L511–582](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L511-L582) `GovExcel.get_cdnr_headers`; [gstr_1_export.py L584–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L584-L643) `GovExcel.get_cdnur_headers`; [gstr_1_export.py L585–587](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L585-L587) `GovExcel.get_cdnur_headers.ignore_if_export`; [gstr_1_export.py L645–700](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L645-L700) `GovExcel.get_exp_headers`

---

<a id="i-gstr1-199"></a>

### I-GSTR1-199 · Display government supporting schedules

`report` · trigger `called-by:GovExcel.build_excel` · applies to GSTR-1 · India-specific · confidence high

Both advance sheets show place, differential, rate, gross amount from taxable value and cess. Nil supplies display type and three treatment amounts. Legacy and split HSN sheets share code, description, unit, quantity, gross, rate, taxable and all tax columns. The documents sheet shows nature, serial endpoints, total and cancelled counts.

**Conditions**

- False advance differentials are blank.

**Evidence** [gstr_1_export.py L702–733](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L702-L733) `GovExcel.get_at_headers`; [gstr_1_export.py L735–764](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L735-L764) `GovExcel.get_txpd_headers`; [gstr_1_export.py L766–788](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L766-L788) `GovExcel.get_nil_headers`; [gstr_1_export.py L790–845](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L790-L845) `GovExcel.get_hsn_headers`; [gstr_1_export.py L847–848](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L847-L848) `GovExcel.get_hsn_b2b_headers`; [gstr_1_export.py L850–851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L850-L851) `GovExcel.get_hsn_b2c_headers`; [gstr_1_export.py L853–880](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L853-L880) `GovExcel.get_doc_issue_headers`

---

<a id="i-gstr1-200"></a>

### I-GSTR1-200 · Load a books workbook

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.download_books_as_excel` · applies to GSTR-1 · India-specific · confidence high

Require registration access to GST Return Log and GSTR-1 export permission. Load books for the selected registration and period, expand items and remove missing-books placeholders. For other consumer rows copy taxable value and all four document tax totals to corresponding item fields, defaulting missing fields to zero.

**Conditions**

- Only the other consumer category needs this field copy.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Refused when**

- The registration guard or missing export permission prevents downloading the books.

**Evidence** [gstr_1_export.py L2200–2206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2200-L2206) `download_books_as_excel`; [gstr_1_export.py L889–897](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L889-L897) `BooksExcel.__init__`; [gstr_1_export.py L899–924](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L899-L924) `BooksExcel.process_data`

---

<a id="i-gstr1-201"></a>

### I-GSTR1-201 · Compose the books workbook

`report` · trigger `called-by:download_books_as_excel` · applies to GSTR-1 · India-specific · confidence high

Always create an invoices sheet from registered, export, large consumer, both note and other consumer rows in data iteration order. Retain transaction, document, customer, shipping, reverse charge, upload, location, rate, item amounts and face value. Then add populated nil, HSN, receipts, adjustments and document sheets in that order without totals. There is no separate operator sheet.

**Conditions**

- Only nonempty auxiliary categories produce sheets. Documents show drafts separately.

**Evidence** [gstr_1_export.py L926–939](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L926-L939) `BooksExcel.export_data`; [gstr_1_export.py L941–954](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L941-L954) `BooksExcel.create_other_sheets`; [gstr_1_export.py L956–973](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L956-L973) `BooksExcel.get_document_data`; [gstr_1_export.py L975–1067](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L975-L1067) `BooksExcel.get_document_headers`; [gstr_1_export.py L1069–1095](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1069-L1095) `BooksExcel.get_at_headers`; [gstr_1_export.py L1097–1123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1097-L1123) `BooksExcel.get_txp_headers`; [gstr_1_export.py L1125–1165](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1125-L1165) `BooksExcel.get_hsn_headers`; [gstr_1_export.py L1167–1201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1167-L1201) `BooksExcel.get_doc_issue_headers`; [gstr_1_export.py L1203–1230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1203-L1230) `BooksExcel.get_amount_headers`; [gstr_1_export.py L1232–1282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1232-L1282) `BooksExcel.get_nil_exempt_headers`

**Audit** round 1: incomplete

---

<a id="i-gstr1-202"></a>

### I-GSTR1-202 · Export the reconciliation overview

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.download_reconcile_as_excel` · applies to GSTR-1 · India-specific · confidence high

Require registration access for GST Return Log and GSTR-1 export permission. Read both reconciliation files for the period and regroup details by government category. Create the overview first without totals, retaining description, taxable value and all four tax amounts. Then request category sheets and export with the Reconcile name.

**Conditions**

- Omit only summary rows with indentation equal to 1.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Refused when**

- Inaccessible registration or missing export rights prevent the export.

**Evidence** [gstr_1_export.py L2209–2215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2209-L2215) `download_reconcile_as_excel`; [gstr_1_export.py L1294–1304](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1294-L1304) `ReconcileExcel.__init__`; [gstr_1_export.py L1306–1334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1306-L1334) `ReconcileExcel.export_data`; [gstr_1_export.py L1336–1369](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1336-L1369) `ReconcileExcel.get_reconcile_summary_headers`; [gstr_1_export.py L1371–1378](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1371-L1378) `ReconcileExcel.get_reconcile_summary_data`

---

<a id="i-gstr1-203"></a>

### I-GSTR1-203 · Select reconciliation detail sheets

`report` · trigger `called-by:download_reconcile_as_excel` · applies to GSTR-1 · India-specific · confidence high

Process registered invoices, exports, large consumer, other consumer, nil, registered and unregistered notes, receipts, adjustments, HSN and issued documents in order. Convert each row, select category-specific columns and use specialised grouped headings if defined. Each sheet separates books and government values and omits automatic totals.

**Conditions**

- Empty categories are skipped. Operator sales have no detail sheet.

**Evidence** [gstr_1_export.py L1319–1334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1319-L1334) `ReconcileExcel.export_data`; [gstr_1_export.py L1380–1400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1380-L1400) `ReconcileExcel.create_sheet`; [gstr_1_export.py L1402–1410](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1402-L1410) `ReconcileExcel.get_data`; [gstr_1_export.py L1412–1424](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1412-L1424) `ReconcileExcel.get_merge_headers`; [gstr_1_export.py L1426–1427](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1426-L1427) `ReconcileExcel.get_merge_headers_for_exp`; [gstr_1_export.py L1429–1441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1429-L1441) `ReconcileExcel.get_merge_headers_for_b2cs`; [gstr_1_export.py L1443–1455](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1443-L1455) `ReconcileExcel.get_merge_headers_for_nil`; [gstr_1_export.py L1457–1469](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1457-L1469) `ReconcileExcel.get_merge_headers_for_doc_issue`; [gstr_1_export.py L1471–1483](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1471-L1483) `ReconcileExcel.get_merge_headers_for_hsn`; [gstr_1_export.py L1485–1486](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1485-L1486) `ReconcileExcel.get_merge_headers_for_at`; [gstr_1_export.py L1488–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1488-L1489) `ReconcileExcel.get_merge_headers_for_txpd`

---

<a id="i-gstr1-204"></a>

### I-GSTR1-204 · Compute spreadsheet discrepancies

`calculation` · trigger `called-by:ReconcileExcel.create_sheet` · applies to GSTR-1 · India-specific · confidence high

Remove nested books and portal objects and flatten each into its own prefixed fields. Parse a populated document date or use an empty string. Compute the taxable difference and combined tax difference without additional rounding, substituting zero for false values.

**Conditions**

- Missing source objects default to empty mappings.

**Formula**

`taxable_value_difference` = books taxable value minus portal taxable value. `tax_difference` = sum of books minus portal differences for integrated, central, state and cess.

**Evidence** [gstr_1_export.py L1995–2007](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1995-L2007) `ReconcileExcel.get_row_dict`; [gstr_1_export.py L2009–2024](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2009-L2024) `ReconcileExcel.update_differences`

**Tests cited** `TestGSTReturnLog.test_a_blank_portal_amount_reconciles_and_exports`

**Audit** round 1: faithful

---

<a id="i-gstr1-205"></a>

### I-GSTR1-205 · Pair comparable invoice columns

`report` · trigger `called-by:ReconcileExcel.create_sheet` · applies to GSTR-1 · India-specific · confidence high

Use opposite-side comparison keys for each value, grouping books before government. The common layout pairs place and reverse charge followed by taxable, integrated, central, state and cess values. Large consumer and unregistered notes pair place and the integrated-only amount layout. Exports use that shorter layout with shipping identifiers, and other consumer rows show place and rate plus full amounts.

**Conditions**

- `only_igst` removes central and state columns while retaining taxable, integrated and cess. `for_books` selects the field prefix and the opposite comparison prefix.

**Evidence** [gstr_1_export.py L2062–2125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2062-L2125) `ReconcileExcel.get_amount_field_columns`; [gstr_1_export.py L2081–2100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2081-L2100) `ReconcileExcel.get_amount_field_columns.get_cgst_sgst_columns`; [gstr_1_export.py L2127–2158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2127-L2158) `ReconcileExcel.get_tax_details_columns`; [gstr_1_export.py L2054–2060](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2054-L2060) `ReconcileExcel.get_common_compare_columns`; [gstr_1_export.py L1491–1523](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1491-L1523) `ReconcileExcel.get_b2b_headers`; [gstr_1_export.py L1525–1575](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1525-L1575) `ReconcileExcel.get_b2cl_headers`; [gstr_1_export.py L1577–1619](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1577-L1619) `ReconcileExcel.get_exp_headers`; [gstr_1_export.py L1621–1640](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1621-L1640) `ReconcileExcel.get_b2cs_headers`; [gstr_1_export.py L1733–1765](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1733-L1765) `ReconcileExcel.get_cdnr_headers`; [gstr_1_export.py L1767–1822](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1767-L1822) `ReconcileExcel.get_cdnur_headers`

---

<a id="i-gstr1-206"></a>

### I-GSTR1-206 · Pair special reconciliation columns

`report` · trigger `called-by:ReconcileExcel.create_sheet` · applies to GSTR-1 · India-specific · confidence high

Nil comparisons pair each treatment and taxable value. Document ranges pair both endpoints, total and cancellations. HSN pairs quantity and amounts beside code, description, unit and rate. Both advance sheets show place and paired amounts. These layouts include match status, with the two monetary differences omitted on document ranges.

**Conditions**

- Each layout applies only to the corresponding reconciliation category.

**Evidence** [gstr_1_export.py L1642–1731](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1642-L1731) `ReconcileExcel.get_nil_headers`; [gstr_1_export.py L1824–1929](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1824-L1929) `ReconcileExcel.get_doc_issue_headers`; [gstr_1_export.py L1931–1978](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1931-L1978) `ReconcileExcel.get_hsn_headers`; [gstr_1_export.py L1980–1990](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1980-L1990) `ReconcileExcel.get_at_headers`; [gstr_1_export.py L1992–1993](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1992-L1993) `ReconcileExcel.get_txpd_headers`; [gstr_1_export.py L2028–2052](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2028-L2052) `ReconcileExcel.get_tax_difference_columns`

---

<a id="i-gstr1-207"></a>

### I-GSTR1-207 · Authorise JSON and select its baseline

`permission` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

Check company registration access against GST Return Log and export permission on GSTR-1. Parse a nonempty section string as JSON. With portal access disabled always include uploaded rows and never request deletions. Load raw books from the period log and overlay the removed aggregate mapping before filtering.

**Conditions**

- Both `include_uploaded` and `delete_missing` default false when the API is enabled. An empty section string means all sections.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-2/#i-gstr1-121).

**Settings**

- GST Settings `is_gstr1_api_enabled` determines whether caller upload and deletion choices can apply.

**Refused when**

- An inaccessible registration or absent export permission denies JSON generation.

**Evidence** [gstr_1_export.py L2218–2241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2218-L2241) `get_gstr_1_json`

---

<a id="i-gstr1-208"></a>

### I-GSTR1-208 · Bypass the unreachable legacy HSN check

`validation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

Skip upload-status processing for nil, split and legacy HSN, issued documents, quarterly side lists and rounding differences. The subsequent legacy HSN validation tests a subtype already skipped, so this path cannot actually enforce presence of HSN codes.

**Conditions**

- The skipped set already contains the legacy HSN subtype.

**Refused when**

- The unreachable branch would reject an empty HSN code and request codes on every invoice. No input reaching this loop can activate it.

**Porting notes**

- Preserve the distinction between declared validation and reachable behaviour.

**Evidence** [gstr_1_export.py L2243–2266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2243-L2266) `get_gstr_1_json`; [gstr1.py L362–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L362-L365) `<module>`

---

<a id="i-gstr1-209"></a>

### I-GSTR1-209 · Choose uploaded and missing records

`state` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

Ignore string metadata. For each remaining key inspect the first row of a list or the row itself. Leave rows with no status unchanged. Remove an Uploaded key unless inclusion was requested. For Missing in Books set the first row’s flag to D when deletion is requested, otherwise discard the key. Remove collected keys only after iteration.

**Conditions**

- Only sections eligible under [I-GSTR1-208](/kb/rules/i-gstr1-2/#i-gstr1-208) enter this step. Other statuses remain in the payload.

**Steps**

1. Inspect the first record associated with each eligible key.
2. Collect the keys to exclude and mark retained deletion requests.
3. Delete collected keys after traversal.

**Evidence** [gstr_1_export.py L2268–2291](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2268-L2291) `get_gstr_1_json`; [gstr_1_export.py L2224–2226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2224-L2226) `get_gstr_1_json`; [gstr_1_export.py L2243–2253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2243-L2253) `get_gstr_1_json`

**Tests cited** `TestFlag.test_survives_to_the_portal_when_the_export_sets_it`, `TestFlag.test_absent_when_not_set`

**Audit** round 1: incomplete

---

<a id="i-gstr1-210"></a>

### I-GSTR1-210 · Return the cleaned JSON envelope

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

Normalise the remaining data, translate it to portal format and recursively remove blank dictionary values as in [I-GSTR1-057](/kb/rules/i-gstr1-1/#i-gstr1-057). Apply any requested section filter to this converted result. Return the government filename with JSON extension and an object holding GSTIN, period under `fp` and the surviving sections.

**Conditions**

- The identity fields remain even for a filter matching nothing.

**Evidence** [gstr_1_export.py L2293–2308](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2293-L2308) `get_gstr_1_json`; [steps.py L114–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L114-L122) `strip_empty`; [steps.py L125–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L125-L126) `is_blank`; [gstr_1_export.py L2171–2177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2171-L2177) `_get_gov_filename`

**Tests cited** `TestGSTR1Export.test_returns_all_sections_when_section_is_none`, `TestGSTR1Export.test_returns_matching_section`, `TestGSTR1Export.test_returns_multiple_matching_sections`, `TestGSTR1Export.test_returns_empty_for_unknown_section`, `TestGSTR1Export.test_filename_no_sections`, `TestGSTR1Export.test_filename_no_sections_explicit_none`

---

<a id="i-gstr1-211"></a>

### I-GSTR1-211 · Initialise the workspace and browser API switch

`defaulting` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Load the return assets, construct the tab manager and set the user’s default Company. Trigger company selection and period defaults and make preference read-only when the browser API check passes. Mark setup complete. On refresh disable ordinary saving, offer preference refresh when enabled, rebuild actions and clear the indicator without data. With data fill a missing preference from the response.

**Conditions**

- The browser checks the general API switch, a settings secret or boot configuration flag, production mode and the return switch. It does not check registration credentials here.

**Settings**

- GST Settings `enable_api` and `enable_gstr_1_api` must be true, `sandbox_mode` false and `api_secret` or boot `ic_api_enabled_from_conf` truthy.

**Evidence** [gstr_1.js L107–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L107-L122) `<module>`; [gstr_1.js L224–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L224-L243) `<module>`; [gstr_1.js L2670–2672](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2670-L2672) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-gstr1-212"></a>

### I-GSTR1-212 · Populate the registration selector

`defaulting` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

On company change clear existing results. For a selected company fetch distinct GSTINs on linked addresses excluding ISD. Prepend the company default only if present, absent from the results and not itself ISD. The registration selector omits the all-registration option. Select the first option, then clear results and refresh preference on registration change.

**Conditions**

- No company stops after clearing results. The server checks access to the Company document.
- The caller excludes ISD registrations and does not request an All option.

**Refused when**

- Missing Company permission blocks the registration lookup.

**Porting notes**

- The address query supplies no explicit order and an empty result leaves no first option.

**Evidence** [gstr_1.js L195–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L195-L206) `<module>`; [set_gstin_options.js L3–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/set_gstin_options.js#L3-L16) `<module>`; [utils.js L144–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L144-L148) `<module>`; [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `get_gstin_list`

**Audit** round 1: incomplete

---

<a id="i-gstr1-213"></a>

### I-GSTR1-213 · Default and restrict the period

`defaulting` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Using the framework’s current date, offer years in descending order from the user’s current year through 2017. Initialise year from the previous month. On setup and year change offer January through the current month in the current year, July through December in 2017 and all months otherwise. Select the penultimate available current-year month when possible, otherwise the last option.

**Conditions**

- An empty year defaults to the current year. Current year takes precedence over the 2017 rule. January as the sole current-year option selects January.

**Evidence** [gstr_1.js L217–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L217-L220) `<module>`; [gstr_1.js L2691–2725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2691-L2725) `<module>`; [gstr_1.js L2791–2794](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2791-L2794) `<module>`; [utils.js L604–616](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L604-L616) `<module>`; [utils.js L636–642](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L636-L642) `<module>`; [utils.js L36–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L36-L49) `<module>`

---

<a id="i-gstr1-214"></a>

### I-GSTR1-214 · Clear stale selections and reload preference

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Changes to company, registration, month, year or preference remove the balance display, clear populated controller data and status, clear the form’s GST data and refresh. Registration and month changes read the log preference with Monthly fallback. Year changes rebuild month options. A nil checkbox change just rerenders actions.

**Conditions**

- Read the stored preference only with a populated month, year and GSTIN.

**Evidence** [gstr_1.js L195–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L195-L222) `<module>`; [gstr_1.js L2678–2689](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2678-L2689) `<module>`; [gstr_1.js L2727–2739](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2727-L2739) `<module>`; [gstr_1.js L2691–2725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2691-L2725) `<module>`

---

<a id="i-gstr1-215"></a>

### I-GSTR1-215 · Refresh filing frequency from the portal

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

On refresh attach a control to the disabled preference display. When clicked, convert the month name to its one-based number padded to two digits, append the year and request updated preference for the GSTIN. If unchanged alert and stop. Otherwise advise regeneration and set the returned preference.

**Conditions**

- Requires browser API access and an existing disabled preference wrapper.

**Evidence** [gstr_1.js L224–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L224-L229) `<module>`; [gstr_1.js L2758–2789](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2758-L2789) `<module>`

---

<a id="i-gstr1-216"></a>

### I-GSTR1-216 · React to staleness and failure broadcasts

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

For a stale event convert its period to month name and year and compare all three selectors. When matched show a regeneration warning and make generation primary. Display missing-credential messages and generation failures with their supplied registration, period and error without this filter.

**Conditions**

- Ignore mismatched stale events and suppress repeated warnings while an orange form message exists.

**Refused when**

- Generation failure reports the failing GSTIN, period and underlying error.
- Missing credentials display the supplied registration warning.

**Evidence** [gstr_1.js L125–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L125-L161) `<module>`; [utils.js L78–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L78-L90) `<module>`

**Audit** round 1: faithful

---

<a id="i-gstr1-217"></a>

### I-GSTR1-217 · Reload a completed generation

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Ignore preparation events for another GSTIN, month or year. Show a log link for a truthy error reference and request books only when the reference is neither null nor undefined. Align preference with the event, call generation, store the returned data and trigger loading. With a status, copy the nil flag, refresh the form and then update controller status and tabs.

**Conditions**

- The data loader returns immediately without a response status.

**Refused when**

- A preparation error directs the user to its error log and falls back to books.

**Evidence** [gstr_1.js L163–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L163-L192) `<module>`; [gstr_1.js L245–256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L245-L256) `<module>`

---

<a id="i-gstr1-218"></a>

### I-GSTR1-218 · Rebuild return tabs from the snapshots

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Reset to summary and clear filters. When filed data is missing deep-copy books, overlay its aggregates and reuse books summary for the filing preview. Assign zero-based indices within reconciliation arrays, refresh balances and reevaluate nil availability. Hide absent tabs. Ready to File hides books, unfiled and reconciliation and activates the filing tab. Display Filed in green and other statuses in orange.

**Conditions**

- Books starts active. A missing status clears the indicator. The generic readiness pass does not explicitly hide an existing errors tab.

**Evidence** [gstr_1.js L259–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L259-L356) `<module>`; [gstr_1.js L370–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L370-L382) `<module>`

---

<a id="i-gstr1-219"></a>

### I-GSTR1-219 · Choose the primary filing action

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

With existing data stop action setup for Filed or disabled API access, otherwise add Reset. Default the primary action to Generate, changing it to Upload for Not Filed, proceed for Uploaded and filing for Ready to File. With loaded data a changed nil flag first selects Reset, but Not Filed then overrides it with proceed for nil or Upload otherwise. Ready to File also offers a return to upload.

**Conditions**

- The early return requires controller data. Nil comparisons require form data.

**Evidence** [gstr_1.js L384–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L384-L429) `<module>`

---

<a id="i-gstr1-220"></a>

### I-GSTR1-220 · Show the nil-return choice

`validation` · trigger `client` · applies to GSTR-1 · India-specific · confidence medium

Expose the nil checkbox only when no books summary row has a count greater than zero, status differs from Filed and the filing frequency qualifies. Monthly qualifies. Quarterly uses the remainder of the selected value itself on division by three. Otherwise hide the field.

**Conditions**

- Without data or browser API access leave visibility untouched. A missing summary has no positive record.

**Edge cases**

- Month names in the normal selector do not convert to numbers for this remainder check.

**Open questions**

- Should the quarterly check convert the month label to its numeric index?

**Evidence** [gstr_1.js L541–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L541-L553) `<module>`; [gstr_1.js L2691–2725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2691-L2725) `<module>`; [utils.js L36–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L36-L49) `<module>`

---

<a id="i-gstr1-221"></a>

### I-GSTR1-221 · Offer category-specific detail filters

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

For registered sales and registered notes offer buyer GSTIN, reverse charge and place. Both export subtypes offer port. Consumer sales, advances and unregistered notes offer place. Nil and issued documents offer type, legacy HSN offers code and unit, and operator sections offer operator GSTIN.

**Conditions**

- Only exact listed categories receive these fields. Split HSN subtypes receive no special filters here.

**Evidence** [gstr_1.js L448–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L448-L539) `<module>`

---

<a id="i-gstr1-222"></a>

### I-GSTR1-222 · Apply detail filters and hide placeholders

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Only render a detail category with a column definition. Require every filter to match, replacing false operands with empty strings and using loose equality, inequality, ordering, membership, presence or their supported inverses. Case-insensitive pattern matching uses suffix for a leading percent only, prefix for a trailing percent only, otherwise containment after stripping the outer markers. Books additionally exclude missing-books placeholders.

**Conditions**

- No data yields an empty list. Without filters retain all rows before the books exclusion.

**Evidence** [gstr_1.js L1397–1400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1397-L1400) `<module>`; [return_tabs.js L244–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/return_tabs.js#L244-L289) `<module>`; [filter_group.js L3–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/filter_group.js#L3-L21) `<module>`; [filter_group.js L129–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/filter_group.js#L129-L142) `<module>`

---

<a id="i-gstr1-223"></a>

### I-GSTR1-223 · Calculate displayed liability totals

`calculation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

In summary view label the column at index 1 as liability. For each other column add the row value for record count and taxable amount when the taxable contribution flag is set. Otherwise add the value if the tax flag is set. Use zero for false values and do no extra rounding.

**Conditions**

- Outside summary or without a summary collection there is no calculated total.

**Formula**

Column total = sum of the values passing the ordered contribution tests, starting at zero.

**Evidence** [gstr_1.js L808–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L808-L834) `<module>`; [gstr_1.js L851–908](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L851-L908) `<module>`

---

<a id="i-gstr1-224"></a>

### I-GSTR1-224 · Refresh ledger balances

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Request net output liability for company, GSTIN, month selection, year and filing preference. Replace the old balance display with currency-formatted integrated, central, state and cess credit-minus-debit balances, substituting zero for each false component.

**Conditions**

- The display expects a response mapping. Missing individual amounts become zero.

**Evidence** [gstr_1.js L555–597](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L555-L597) `<module>`; [gstr_1.js L2741–2756](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2741-L2756) `<module>`

---

<a id="i-gstr1-225"></a>

### I-GSTR1-225 · Sequence suggested adjustments

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Offer a rounding journal first and wait until it closes or is skipped before requesting the reverse-charge suggestion. Each path requires browser Journal Entry permission and a server response. Rounding additionally requires a first residual row with at least one truthy amount. Resolve without showing a dialog if no account lines result.

**Conditions**

- Missing permission, no usable residuals or missing suggestion data skip the corresponding dialog. Reverse-charge lookup passes company, month, year and preference.

**Evidence** [gstr_1.js L599–625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L599-L625) `<module>`; [gstr_1.js L634–659](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L634-L659) `<module>`; [gstr_1.js L661–711](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L661-L711) `<module>`

---

<a id="i-gstr1-226"></a>

### I-GSTR1-226 · Balance rounding losses in account currency

`posting` · trigger `client` · applies to GSTR-1, Journal Entry · India-specific · confidence high

Read the first books rounding row. Route integrated, central and state residuals to their own accounts and combined cess to the first available of regular then non-ad valorem cess. Skip false values and missing accounts and ignore taxable value. Debit positive differences and credit absolute negative differences. If their signed sum is nonzero add a balancing round-off line on the opposite side.

**Conditions**

- No tax rows means no dialog. A strictly zero signed sum needs no balancing row.

**Steps**

1. Read the residual row and identify available output accounts.
2. Create tax lines from the signed differences and add their signed amounts.
3. Offset any remaining net amount on the rounding account.

**Edge cases**

- The taxable residual alone cannot produce a tax line.

**Formula**

Round-off debit = magnitude of a negative included sum. Round-off credit = positive included sum. No extra rounding is performed.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Output tax account for a positive residual, or round-off for a negative net. | Output tax account for a negative residual, or round-off for a positive net. | Absolute included tax residual per account and absolute signed net for balancing, in account currency on submission. | Cancellation of the submitted journal exchanges debit and credit as described in I-GSTR1-250. |

**Evidence** [gstr_1.js L627–632](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L627-L632) `<module>`; [gstr_1.js L661–711](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L661-L711) `<module>`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L1171–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1219) `JournalEntry.build_gl_map`; [journal_entry.py L309–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L334) `JournalEntry.on_cancel`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`; [gstr_1_books_map.py L379–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L379-L394) `BooksDataMapper.update_rounding_difference`; [gstr_1_books_map.py L68–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L68-L74) `<module>`; [gstr1.py L61–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L61-L66) `<module>`

**Tests cited** `TestRoundingDifferenceReport.test_reported_under_the_invoice_total_names`, `TestRoundingDifferenceReport.test_no_query_column_names_leak_through`, `TestRoundingDifferenceReport.test_every_amount_is_reported_even_when_it_did_not_move`, `TestRoundingDifferenceReport.test_the_residual_is_carried_through`, `TestRoundingDifferenceReport.test_float_dust_is_not_a_residual`, `TestRoundingDifferenceReport.test_an_amount_with_no_invoice_total_still_reports`

**Audit** round 1: incomplete

---

<a id="i-gstr1-227"></a>

### I-GSTR1-227 · Confirm suggested journal creation

`defaulting` · trigger `client` · applies to GSTR-1, Journal Entry · India-specific · confidence high

Show the supplied accounts with currency-formatted debit and credit. Require a posting date defaulted from the suggestion, show read-only remarks and enable automatic submission by default. On creation send the unchanged proposed rows, dialog values and form identifiers to the journal API. Navigate to the returned journal in a new tab and close the dialog.

**Conditions**

- Only the create action sends the proposal. The date field is mandatory.

**Evidence** [gstr_1.js L713–794](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L713-L794) `<module>`; [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`

**Audit** round 1: incomplete

---

<a id="i-gstr1-228"></a>

### I-GSTR1-228 · Show books detail and rounding losses

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Show the extra rounding row only when a residual is truthy and omit row selectors and document count from it. Offer Excel download by registration and period and clear results before recomputing. Omit upload status when Filed. Other consumer detail adds rate and omits buyer GSTIN and reverse charge. Advance receipts link to Payment Entry while adjustments link to Sales Invoice.

**Conditions**

- The rounding row requires a residual object with a nonzero entry. All HSN variants share the same detail view.

**Evidence** [gstr_1.js L1336–1438](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1336-L1438) `<module>`; [gstr_1.js L1440–1551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1440-L1551) `<module>`

---

<a id="i-gstr1-229"></a>

### I-GSTR1-229 · Offer draft and filed return actions

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Always offer government Excel on the filing tab and JSON only before Filed. When browser API access is enabled offer filed synchronisation and manual undo for a filed return without acknowledgement, or manual marking for a nonfiled return. Filed synchronisation remains available with acknowledgement. The unfiled tab offers only its own sync when enabled. Clear results before synchronising.

**Conditions**

- The empty filing view distinguishes an intended nil return from a completed nil filing using the nil flag and Filed status.

**Edge cases**

- An empty filing view with `is_nil` set distinguishes a completed nil return from a proposed nil filing. Otherwise the default empty result message applies.

**Evidence** [gstr_1.js L1554–1610](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1554-L1610) `<module>`; [gstr_1.js L1906–1926](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1906-L1926) `<module>`; [gstr_1.js L1673–1676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1673-L1676) `<module>`

**Audit** round 1: incomplete

---

<a id="i-gstr1-230"></a>

### I-GSTR1-230 · Share saved section choices between downloads

`defaulting` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Offer registered, large consumer, exports, other consumer, nil, both note categories, receipts, adjustments, HSN, issued documents and operators in that order. Precheck the saved subset or all when unset or malformed. A selection count equal to the options count means unrestricted. Save the actual list or all options for unrestricted downloads as JSON both locally and through the preference endpoint.

**Conditions**

- An empty array remains an explicit empty selection for validation.

**Settings**

- The user default `gstr1_download_sections` supplies both dialogs.

**Evidence** [gstr_1.js L1611–1637](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1611-L1637) `<module>`; [gstr_1.js L2636–2668](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2636-L2668) `<module>`; [utils.js L582–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L582-L591) `<module>`

---

<a id="i-gstr1-231"></a>

### I-GSTR1-231 · Submit an Excel section selection

`validation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Read the selected sections and stop if none are checked. Persist the choice and POST registration, month selection and year to the government Excel method, encoding a subset as JSON and omitting the section argument for all. Close the dialog.

**Conditions**

- An unrestricted selection is accepted.

**Refused when**

- An explicit empty list blocks download and requests at least one section.

**Evidence** [gstr_1.js L1641–1671](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1641-L1671) `<module>`

**Audit** round 1: faithful

---

<a id="i-gstr1-232"></a>

### I-GSTR1-232 · Choose JSON upload and deletion defaults

`validation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

With API access show two checkboxes, defaulting inclusion of matching uploaded invoices off and removal of portal-only invoices on. Warn about overwriting electronic invoices and deleting missing records. Without API access force inclusion on and deletion off. Persist a valid section choice, request JSON and download the named response with two-space indentation.

**Conditions**

- The browser API test controls both options. A subset or unrestricted selection is required.

**Refused when**

- An empty selection blocks JSON download and asks for at least one section.

**Evidence** [gstr_1.js L1678–1749](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1678-L1749) `<module>`

---

<a id="i-gstr1-233"></a>

### I-GSTR1-233 · Confirm manual filing and reversal

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Clear the view and ask to mark filed without force initially. A negative listing result prompts for a forced retry, with regeneration on refusal or request failure. On a response load any supplied data and invoke journal suggestions if the load trigger returns truthy. Manual undo prompts first, while the return-to-upload action enters the pending-action guard directly. Send filters and a force flag true for a null or undefined action marker, then clear and regenerate.

**Conditions**

- No response ends manual marking. Rejecting the undo confirmation or declining a pending-action override leaves the return alone.

**Edge cases**

- The return-to-upload force test uses loose equality to undefined, so a cleared null marker also sends force.

**Evidence** [gstr_1.js L1751–1778](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1751-L1778) `<module>`; [gstr_1.js L2424–2443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2424-L2443) `<module>`

---

<a id="i-gstr1-234"></a>

### I-GSTR1-234 · Inspect differences interactively

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Label comparison against filed or unfiled data according to status and expose Excel download. Open a row by its category and assigned index using the filing tab’s labels. Omit customer name, document number and type, match status and description. Format taxable, tax and face values as currency. Highlight strictly unequal government keys except description.

**Conditions**

- Highlighting requires both sides to have keys. Books-only keys are never scanned.

**Evidence** [gstr_1.js L1928–1983](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1928-L1983) `<module>`; [gstr_1.js L433–444](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L433-L444) `<module>`; [gstr_1.js L2054–2124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2054-L2124) `<module>`

---

<a id="i-gstr1-235"></a>

### I-GSTR1-235 · Display upload failures

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Use the returned error report as both summary and data, without footer totals, creation time or actions. Show category, error code and message, invoice link, buyer registration and place so users can correct and resubmit.

**Conditions**

- This tab uses `error_report` from the upload result.

**Evidence** [gstr_1.js L1985–2052](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1985-L2052) `<module>`

---

<a id="i-gstr1-236"></a>

### I-GSTR1-236 · Prepare electronic filing details

`defaulting` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Before opening the filing dialog check for an ongoing request. Show read-only registration and period. Require PAN and prefill the last used PAN or ten characters starting at zero-based position two of the GSTIN. Initially keep OTP and unchecked acknowledgement read-only. Fetch the amendment breakdown and display current-period and amendment rows separately in currency for all four taxes, without a total row.

**Conditions**

- A blocking pending request stops opening. The breakdown remains hidden without a message or generated table.

**Evidence** [gstr_1.js L2132–2188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2132-L2188) `<module>`; [gstr_1.js L2208–2245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2208-L2245) `<module>`; [gstr_1.js L2247–2283](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2247-L2283) `<module>`

**Audit** round 1: faithful

---

<a id="i-gstr1-237"></a>

### I-GSTR1-237 · Validate PAN before requesting verification

`validation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

The PAN field is mandatory. For a supplied PAN the validator trims and uppercases a copy, checks length ten and requires five ASCII letters, four digits and a final letter. The caller uses the original field value for the R1 verification request. After the awaited call enable OTP and acknowledgement and mark both required.

**Conditions**

- The standalone validator skips an absent PAN. Only completion of the request advances the dialog.

**Refused when**

- Length other than 10 stops the request with the required length.
- A malformed PAN is rejected with a format warning.

**Evidence** [gstr_1.js L2167–2206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2167-L2206) `<module>`; [utils.js L401–415](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L401-L415) `<module>`; [regex_constants.js L22–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L22-L22) `<module>`; [gst_api_handler.js L80–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gst_api_handler.js#L80-L89) `<module>`

---

<a id="i-gstr1-238"></a>

### I-GSTR1-238 · Send or resend the verification code

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

After code issuance switch the main action to filing. Submit the PAN captured at code request time and the current trimmed OTP through the filing dispatcher. Immediately reenable actions after initiating the call. The secondary action requests another R1 code with that captured PAN and GSTIN.

**Conditions**

- The updated actions are installed with the PAN used to obtain the code.

**Evidence** [gstr_1.js L2285–2299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2285-L2299) `<module>`; [gstr_1.js L2445–2458](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2445-L2458) `<module>`

---

<a id="i-gstr1-239"></a>

### I-GSTR1-239 · Handle filing responses in the browser

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

RET13506 leaves the dialog open and marks the code invalid or expired. For all other responses hide the dialog. RET09001 restores Upload, orange Not Filed status and a request to regenerate the summary. A truthy acknowledgement independently requests verification through generation, loads the response and starts journal suggestions.

**Conditions**

- The invalid-code branch returns before any other handling.

**Refused when**

- An invalid or expired code needs reentry.
- A missing current summary prevents filing and prompts regeneration.

**Evidence** [gstr_1.js L2301–2330](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2301-L2330) `<module>`

---

<a id="i-gstr1-240"></a>

### I-GSTR1-240 · Load data and resume interrupted requests

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Snapshot month, year and registration in the action controller. Generate through the taxpayer wrapper. On a login challenge or invalid login code require a trimmed code, permit resend once per prompt, authenticate repeatedly until neither challenge returns and retry the original request. With generation data update the form and immediately poll each returned pending request starting at retry zero.

**Conditions**

- A response without a message does not update the form. No pending actions means no polling.

**Steps**

1. Capture the active selection and attempt generation.
2. Resolve any login challenge, allowing another prompt on an invalid code.
3. Retry the interrupted request after authentication.
4. Resume pending actions from the returned data.

**Refused when**

- An invalid login code triggers another authentication prompt before retrying the request.

**Evidence** [gstr_1.js L2333–2358](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2333-L2358) `<module>`; [gst_api_handler.js L4–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gst_api_handler.js#L4-L78) `<module>`; [gst_api_handler.js L92–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gst_api_handler.js#L92-L109) `<module>`

---
