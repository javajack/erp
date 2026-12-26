---
title: "I-GSTR1: rules 122 to 241"
description: "Rule catalogue for GSTR-1: data, sections, books mapping, filing and logs, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [GSTR-1: data, sections, books mapping, filing and logs](/kb/india-gst/i-gstr1/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr1-122"></a>

### I-GSTR1-122 · Request a login code

`integration` · trigger `api:india_compliance.gst_india.utils.gstr_utils.request_otp` · applies to GST Credential, GSTR-1 · India-specific · confidence high

After the company check in [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121), `request_otp` builds the taxpayer client, which requires API access to be enabled, sandbox mode to be off and a Returns credential for the GSTIN. It posts an authentication request with the action OTPREQUEST, the application key and the username. When the portal answers with status code 1, the endpoint returns that response marked `otp_requested` with the GSTIN, so that the browser can ask the user for the code. Only a different status that actually comes back to the method yields no value; errors raised by response handling propagate instead.

**Conditions**

- The OTP wrapper also returns an invalid-code response when signalled.

**Settings**

- GST Settings `sandbox_mode` blocks the request; the general API switch and a Returns credential row are required.

**Refused when**

- Disabled API access refuses the client with an instruction to enable it in GST Settings.
- Sandbox mode refuses Returns API access.
- A GSTIN without a Returns credential is refused with a request to set the credentials in GST Settings.
- The requested-code signal is caught and returned as a response for user input.
- An invalid-code signal returns its error response.
- Other failures propagate with their original explanation.

**Evidence** [gstr_utils.py L38–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L38-L42) `request_otp`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [taxpayer_base.py L130–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L130-L145) `TaxpayerAuthenticate.request_otp`; [base.py L66–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L66-L83) `BaseAPI.__init__`; [base.py L89–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L89-L105) `BaseAPI.fetch_credentials`; [taxpayer_base.py L338–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L338-L353) `TaxpayerBaseAPI.setup`

**Tests cited** `TestGstinPermission.test_otp_endpoints_check_only_the_gstin_company`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-123"></a>

### I-GSTR1-123 · Authenticate a supplied login code

`integration` · trigger `api:india_compliance.gst_india.utils.gstr_utils.authenticate_otp` · applies to GST Credential, GSTR-1 · India-specific · confidence high

After the check in [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121), `authenticate_otp` posts the supplied code with the username and application key (action AUTHTOKEN). When the post returns, it caches an authenticated marker for the registration for 15 minutes, and the endpoint then runs response processing on the returned response a second time, so a token in it can be persisted twice ([I-GSTR1-255](/kb/rules/i-gstr1-3/#i-gstr1-255)). When the code is empty and the call runs outside a background job, the stored auth token for this registration, username and Returns service is cleared, the current public IP is saved as session IP, the GST Settings cache is cleared and a new code is requested.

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

After the registration and GSTR-1 write checks in [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121), `generate_evc_otp` sends an EVCOTP request with the supplied PAN and form type to the taxpayer authentication endpoint and returns the service response. The request goes through the common taxpayer request: if no usable auth token exists, a login code is requested first and the electronic-verification request is not sent in that call. A portal reply classed as an authorisation failure likewise restarts the login.

**Conditions**

- The GST Return Log permission decorator and GSTR-1 write check must both pass.

**Refused when**

- Missing write permission refuses the verification request.
- A login code request interrupts processing and returns its response.
- An invalid code returns its error response.
- Other failures retain their original exception.

**Evidence** [gstr_utils.py L55–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L55-L60) `generate_evc_otp`; [taxpayer_base.py L212–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L212-L217) `TaxpayerAuthenticate.initiate_otp_for_evc`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [taxpayer_base.py L355–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L355-L391) `TaxpayerBaseAPI._request`

---

<a id="i-gstr1-125"></a>

### I-GSTR1-125 · Renew expiring Returns logins

`automation` · trigger `scheduler:*/10 * * * *` · applies to GST Credential, GSTR-1 · India-specific · confidence high

Every ten minutes the application renews Returns logins that are close to expiry. It does nothing when the API is not enabled, when sandbox mode is on, or, unless the keep-logged-in setting is on, when the current hour is below 8 or at least 20. It reads the current time once and selects the distinct GSTINs of `GST Credential` rows with service `Returns`, a set token and `session_expiry` at or after now and strictly before now plus 60 minutes. For each GSTIN one client is built and renewal attempted; only a reply classified `authorization_failed` clears the token ([I-GSTR1-254](/kb/rules/i-gstr1-3/#i-gstr1-254)). A raised exception is logged under the GSTIN and the loop continues, and each GSTIN's changes are committed whether or not its attempt failed.

**Conditions**

- The API is enabled when `enable_api` is on and either the GST Settings `api_secret` or the site `ic_api_secret` is present.
- The hour must be at least 8 and below 20 to renew, unless `keep_gst_login_till_api_access_ends` is on.

**Steps**

1. Check API availability and sandbox mode.
2. Check the hour window or the setting.
3. Select the distinct GSTINs inside the expiry window.
4. For each, build the client, renew and clear the token on authorisation failure.
5. Log any exception and commit outside tests.

**Settings**

- GST Settings `enable_api`, `api_secret` or site `ic_api_secret`, and `sandbox_mode` control whether anything runs.
- GST Settings `keep_gst_login_till_api_access_ends` allows renewal at any hour. It is switched on when automatic reconciliation is enabled and is on in the values applied by application setup.

**Edge cases**

- A returned error other than authorisation failure is not logged by this loop and clears nothing.
- The client uses the first Returns credential matching the GSTIN in GST Settings, which can differ from the row that qualified the GSTIN.
- A renewal that keeps failing without clearing the token is tried again, as a new paid call, on each run while the expiry is still in the window.

**Porting notes**

- A failed attempt is not rolled back before the commit.

**Evidence** [gstr_utils.py L63–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L63-L97) `auto_refresh_authtoken`; [gstr_utils.py L26–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L26-L26) `<module>`; [hooks.py L510–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L510-L512) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `is_api_enabled`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `can_enable_api`; [taxpayer_base.py L192–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L192-L210) `TaxpayerAuthenticate.refresh_auth_token`; [base.py L89–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L89-L105) `BaseAPI.fetch_credentials`; [gst_settings.py L137–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L137-L139) `GSTSettings.update_dependant_fields`; [__init__.py L242–242](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L242-L242) `set_default_gst_settings`

---

<a id="i-gstr1-126"></a>

### I-GSTR1-126 · Schedule outstanding token downloads

`automation` · trigger `scheduler:*/5 * * * *` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

Every five minutes the application reads all `GSTR Import Log` rows that have a `request_id`. If there are none, the scheduled job is marked stopped, when its job record exists, and nothing else happens. Otherwise one worker is queued on the long queue for each row, with a job identifier containing the log name. A row whose job is still queued or running is not queued again; a finished or failed job is replaced.

**Conditions**

- Only a set `request_id` is required. `request_time` is read but not compared with the current time, so the portal's estimated wait is not honoured.

**Edge cases**

- The stopped job is switched on again when an import log is saved with a request token.
- Rows of every return type are included, not only GSTR-1.

**Evidence** [gstr_utils.py L100–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L100-L125) `download_queued_request`; [hooks.py L504–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L509) `<module>`; [gstr_import_log.py L50–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L50-L59) `toggle_scheduled_jobs`; [background_jobs.py L167–177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L167-L177) `enqueue`; [gstr_import_log.py L46–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L46-L47) `create_import_log`

---

<a id="i-gstr1-127"></a>

### I-GSTR1-127 · Download queued files by return type

`integration` · trigger `called-by:download_queued_request` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

The worker picks the client by the log's return type: the general Returns client for `GSTR2a`, `GSTR2b`, `GSTR1` and `Unfiled GSTR1`, and the IMS client for `IMS`. It asks for the files of the log's return period using the stored request token. The Returns client passes a `queued` or `no_docs_found` reply back unchanged and fetches the files for any other reply ([I-GSTR1-309](/kb/rules/i-gstr1-3/#i-gstr1-309)). The declared `GSTR3B` type has no entry and fails.

**Conditions**

- The worker expects a supported import-log type and request identifier.

**Refused when**

- Any exception while building the client or downloading, including an unsupported type, disabled API, sandbox mode, missing credentials or a login that needs an OTP, requests deletion of the import log and re-raises (see [I-GSTR1-311](/kb/rules/i-gstr1-3/#i-gstr1-311)).

**Porting notes**

- The classification stored on the log is not sent with the request.

**Evidence** [gstr_utils.py L128–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L128-L161) `_download_queued_request`; [gstr_utils.py L29–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L29-L35) `<module>`; [taxpayer_returns.py L36–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L36-L37) `ReturnsAPI.download_files`; [taxpayer_base.py L489–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L489-L501) `TaxpayerBaseAPI.get_files`

---

<a id="i-gstr1-128"></a>

### I-GSTR1-128 · Complete or retain a queued request

`state` · trigger `called-by:_download_queued_request` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

The reply's `error_type` decides what happens to the import log. For `no_docs_found`, a `GSTR2a` log first has its classification's stored data cleared, then the log with the same GSTIN, type, period and classification is updated to data not found with no request token. For `queued` nothing changes and the row is polled again. Any other error type deletes the log. Without an error type the request token is cleared first and the response is handed, with GSTIN and period, to the saver for the return type; GSTR-1 files are saved as described in [I-GSTR1-119](/kb/rules/i-gstr1-1/#i-gstr1-119).

**Conditions**

- The response’s `error_type` determines which branch runs. Only a response without an error reaches a saver.

**Edge cases**

- A file reply with any error type other than `queued` or `no_docs_found` is passed to file fetching first ([I-GSTR1-127](/kb/rules/i-gstr1-2/#i-gstr1-127)), so the deleting branch is reached only if the fetched result carries an error type.

**Porting notes**

- If the saver raises, the job's rollback restores the request token and the download is retried ([I-GSTR1-311](/kb/rules/i-gstr1-3/#i-gstr1-311)).

**Evidence** [gstr_utils.py L163–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L163-L182) `_download_queued_request`; [gstr_utils.py L136–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L136-L150) `_download_queued_request`; [gstr_import_log.py L13–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L13-L47) `create_import_log`; [taxpayer_base.py L498–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L498-L501) `TaxpayerBaseAPI.get_files`

---

<a id="i-gstr1-129"></a>

### I-GSTR1-129 · Notify the current user of action results

`automation` · trigger `called-by:publish_action_status_notification` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

The current user is notified of the result of a portal action. Status `P` reads as success, `PE` as partial success and `ER` as error, and the same text, naming return type, action, GSTIN and period, is used as subject and body. A background job on the long queue inserts an alert Notification Log for the session user, ignoring permissions, linked to the `GSTR-1` screen or the IMS screen. If a request identifier is given and an Integration Request has it, the alert links to that record instead.

**Conditions**

- GSTR-1 upload and reset and IMS save or reset call this only once the portal status is no longer IP; upload and IMS pass a request identifier only for `ER`.
- The pre-filing check calls it only when the portal summary differs from the books.

**Edge cases**

- An unknown or missing status code gives an alert with empty subject and body. This happens when the pre-filing comparison runs straight after a nil or already-ready proceed-to-file request, where no status code exists.
- A return type other than `GSTR-1` or `IMS` fails because no target screen is set.

**Evidence** [gstr_utils.py L185–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L185-L210) `publish_action_status_notification`; [__init__.py L1567–1585](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1567-L1585) `create_notification`; [generate_gstr_1.py L861–870](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L861-L870) `FileGSTR1.process_reset_gstr1`; [generate_gstr_1.py L914–923](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L914-L923) `FileGSTR1.process_upload_gstr1`; [generate_gstr_1.py L949–957](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L949-L957) `FileGSTR1.proceed_to_file_gstr1`; [generate_gstr_1.py L998–1019](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L998-L1019) `FileGSTR1.fetch_and_compare_summary`; [gst_invoice_management_system.py L521–530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L521-L530) `process_save_or_reset_ims`

---

<a id="i-gstr1-130"></a>

### I-GSTR1-130 · Choose and assemble the local overview

`report` · trigger `called-by:GenerateGSTR1.summarize_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Without a portal overview, `get_overall_summary` visits the categories in this order: registered (regular, reverse charge, SEZ with payment, SEZ without payment, deemed export), large consumer, exports (with and without payment), other consumer, nil or exempt, registered notes, unregistered notes, advances received, advances adjusted, documents issued, HSN (business and consumer), and operator supplies (collection and payment). Each category becomes a depth-zero row whose record count and five amounts are the sums of the subtype rows present, followed by those rows; a category with no subtype row is removed and a zero count is shown blank. For periods starting before 2025-05-01 HSN uses the single legacy subtype. The quarterly inclusion and exclusion rows are appended when present, and every numeric value in every row, flags and counts included, is rounded to two decimals. The portal overview is used instead only when the caller indicates filing and the data holds a truthy `summary`.

**Conditions**

- Missing subtype keys are skipped. An existing empty subtype can still produce a parent.

**Steps**

1. Choose the portal overview when applicable.
2. For the local overview enumerate the date-appropriate subtypes and accumulate parents.
3. Remove empty parents and append any quarterly lists.
4. Round the numeric output.

**Porting notes**

- Category rows carry no contribution flags; only subtype and quarterly rows do ([I-GSTR1-281](/kb/rules/i-gstr1-3/#i-gstr1-281)).

**Formula**

Each parent amount equals the sum of its matching subtype amounts. The parent count sums subtype counts with a false count contributing zero.

**Evidence** [generate_gstr_1.py L51–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L51-L60) `SummarizeGSTR1.get_summarized_data`; [generate_gstr_1.py L62–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L62-L124) `SummarizeGSTR1.get_overall_summary`; [generate_gstr_1.py L43–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L43-L49) `<module>`; [__init__.py L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L23-L23) `<module>`; [gstr1.py L298–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L320) `<module>`; [gstr1.py L362–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L362-L365) `<module>`; [gstr1.py L298–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L320) `<module>`; [__init__.py L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L23-L23) `<module>`

**Tests cited** `TestSummary.test_overview_indents_subcategories_under_their_category`, `TestSummary.test_a_summary_without_subsections_falls_back_to_our_own`, `TestGSTR1BooksData.test_supecom_summary_counts_rows`

---

<a id="i-gstr1-131"></a>

### I-GSTR1-131 · Compute local subtype totals and record counts

`calculation` · trigger `called-by:SummarizeGSTR1.get_summarized_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Create an indented row for each enumerated subtype present. Skip upload placeholders missing in books. Add taxable value and all four taxes, treating false amounts as zero. Collect distinct truthy document numbers, otherwise count HSN and operator rows individually and delegate document ranges to [I-GSTR1-132](/kb/rules/i-gstr1-2/#i-gstr1-132). Remove the distinct set after counting. The contribution flags of each row are those of [I-GSTR1-281](/kb/rules/i-gstr1-3/#i-gstr1-281).

**Conditions**

- An absent subtype contributes no row. A nonempty distinct set overrides any count already accumulated.

**Edge cases**

- Rows without a document number outside documents issued, HSN and operator subtypes add to the amounts but not to the record count.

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

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-133"></a>

### I-GSTR1-133 · Sum quarterly side lists

`calculation` · trigger `called-by:SummarizeGSTR1.get_summarized_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

For each present quarterly list initialise a top-level row with a human-readable key, zero count and both contribution flags enabled. Skip HSN, documents and collection-operator rows entirely. Take only taxable value for registered reverse charge and operator payment, and all five fields otherwise. The ordinary distinct-count cleanup precedes this pass.

**Conditions**

- Only present quarterly keys participate. Each row’s original `sub_category` controls exclusions.

**Edge cases**

- The quarterly rows are created after the distinct-number cleanup, so they keep an empty `unique_records` collection, and their record count stays zero.
- Rows marked Missing in Books are not skipped in these lists.

**Formula**

Each allowed field accumulates the row amount or zero, without changing count.

**Evidence** [generate_gstr_1.py L177–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L177-L206) `SummarizeGSTR1.get_subcategory_summary`; [generate_gstr_1.py L208–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L208-L232) `SummarizeGSTR1.default_subcategory_summary`; [generate_gstr_1.py L43–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L43-L49) `<module>`; [gstr1.py L362–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L362-L379) `<module>`

**Audit** round 1 (before the re-read): faithful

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

Before comparing, `comparable_books_values` leaves a books row without `draft_count` unchanged. A books row with a draft count is copied, the draft count is removed from the copy and added to `cancelled_count` (absent or false values counted as zero), because drafts are filed as cancelled. The differences are then computed as books minus portal over the numeric fields of the template, adjusted books row and portal row, except tax rate and document value, rounded to two decimals ([I-GSTR1-138](/kb/rules/i-gstr1-2/#i-gstr1-138)). The stored books side of an exception keeps the original row with its draft count.

**Conditions**

- Only books with the draft count key are altered for comparison.

**Edge cases**

- A draft count copied into the comparison template from the books row stays a compared key, but both sides lack it after adjustment, so it compares as zero.

**Formula**

Comparable cancellations = (cancelled_count or 0) + (draft_count or 0).

**Evidence** [generate_gstr_1.py L462–471](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L462-L471) `ReconcileGSTR1.comparable_books_values`; [generate_gstr_1.py L416–428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L416-L428) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L426–428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L426-L428) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L453–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L453-L454) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L474–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L474-L494) `ReconcileGSTR1.get_empty_row`; [generate_gstr_1.py L505–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L505-L505) `AggregateInvoices`; [gstr1.py L82–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L82-L88) `<module>`

**Tests cited** `TestGSTReturnLog.test_a_document_range_holding_a_draft_reconciles`, `TestGSTReturnLog.test_a_genuinely_extra_cancellation_is_still_reported`, `TestGSTReturnLog.test_a_document_range_holding_a_draft_reconciles`, `TestGSTReturnLog.test_a_genuinely_extra_cancellation_is_still_reported`

**Audit** round 1 (before the re-read): incomplete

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

**Edge cases**

- Buyer registration, place of supply and shipping fields are compared only when the field is a key of the comparison template (built from the portal row when there is one), so a field the portal row lacks is not compared.

**Formula**

Difference = books minus portal, replacing false values with zero and rounding to 2 decimals.

**Evidence** [generate_gstr_1.py L406–447](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L406-L447) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L505–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L505-L505) `<module>`; [exports.py L28–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L28-L28) `<module>`

**Tests cited** `TestGSTReturnLog.test_reconcile_compares_amounts_the_portal_sent_as_null`, `TestGSTReturnLog.test_a_document_range_holding_a_draft_reconciles`, `TestGSTReturnLog.test_a_genuinely_extra_cancellation_is_still_reported`, `TestGSTReturnLog.test_a_blank_portal_amount_reconciles_and_exports`, `TestGSTR1BooksData.test_portal_copy_of_books_reconciles`, `TestGSTReturnLog.test_reconcile_compares_amounts_the_portal_sent_as_null`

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

**Edge cases**

- A placeholder for a portal-only entry zeroes the numbers except tax rate and document value and keeps the other fields of the portal row, such as its document number.
- Saving books and reconciliation also removes their two summary attachments, so they are recalculated.

**Evidence** [generate_gstr_1.py L284–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L284-L289) `ReconcileGSTR1.get_reconcile_gstr1_data`; [generate_gstr_1.py L308–359](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L308-L359) `ReconcileGSTR1.get_reconcile_gstr1_data`; [generate_gstr_1.py L474–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L474-L494) `ReconcileGSTR1.get_empty_row`; [gst_return_log.py L75–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L75-L81) `GSTReturnLog.update_json_for`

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

`defaulting` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence medium

Leave an existing log preference alone. Otherwise obtain the request-cached financial-year preference response for the GSTIN, update yearly logs and use the first matching quarter. Financial quarters begin in April, July, October and January in that order. Code Q means Quarterly and all other matched values mean Monthly. No match yields null.

**Conditions**

- Lookup requires the registration permission check and GST Return Log access. The OTP decorator handles login prompts.

**Refused when**

- Missing log access denies the preference lookup.
- A month outside 1 through 12 raises an invalid month error.

**Edge cases**

- The helper is wrapped by the one-time-code handler: when a portal login is required it returns the login response instead of raising, and that response is what gets assigned as the log's preference in memory.

**Open questions**

- Whether a later check prevents the login response from being used as a preference was not established; the code shows none in this method.

**Evidence** [generate_gstr_1.py L672–680](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L672-L680) `GenerateGSTR1.set_filing_preference`; [gstin_info.py L422–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L422-L433) `get_and_update_filing_preference`; [gstin_info.py L436–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L436-L441) `fetch_filing_preference`; [gstin_info.py L493–499](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L493-L499) `get_filing_preference`; [gstin_info.py L538–548](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L538-L548) `get_financial_quarter`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`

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

`get_gov_gstr1_data` reads the filed attachment when the log status is Filed and the unfiled one otherwise, reuses it when the decoded content is nonempty, and downloads otherwise. If retrieval raises a validation error, books alone are built with status Not Filed and without a callback, the log status Failed is committed, the error is logged against GSTR-1 and then any callback receives the filters and the error-log name. The page callback (`on_generate`) then overwrites the status with Generated, marks the log as latest and notifies the current user with the filters and error log. On a normal result books are obtained even if portal work is queued, and the method then returns without comparison or callback.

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

- On the page path the committed Failed status is replaced by Generated and latest, so a failed download is not visible on the log afterwards.
- Errors other than validation errors are not caught here; the page's background wrapper marks the log Failed, publishes a failure event and re-raises.

**Evidence** [generate_gstr_1.py L695–709](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L695-L709) `GenerateGSTR1.get_gov_gstr1_data`; [generate_gstr_1.py L637–654](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L637-L654) `GenerateGSTR1.generate_gstr1_data`; [gstr_1.py L184–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L184-L198) `GSTR1.on_generate`; [gstr_1.py L171–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L171-L182) `GSTR1._generate_gstr1`; [generate_gstr_1.py L682–692](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L682-L692) `GenerateGSTR1.generate_only_books_data`

**Tests cited** `TestGSTReturnLog.test_portal_system_failure_stops_gstr1_download`, `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-146"></a>

### I-GSTR1-146 · Cache or rebuild books

`state` · trigger `called-by:GenerateGSTR1.generate_gstr1_data, GenerateGSTR1.generate_only_books_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Reuse readable nonempty books when latest and linked, even if aggregates are requested. Otherwise compute dates using the log preference, seed the new filters with dates and preference and overlay caller fields last. Prepare books, attach aggregates only on request and store the snapshot with reconciliation reset.

**Conditions**

- The cache requires `is_latest_data`, the books pointer and truthy decoded data. The `aggregate` flag defaults off.

**Edge cases**

- The date window is computed from the log's filing preference even when the caller's filters carry a different one.

**Evidence** [generate_gstr_1.py L711–746](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L711-L746) `GenerateGSTR1.get_books_gstr1_data`

**Tests cited** `TestGSTR1.test_recompute_replaces_stored_books`, `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-147"></a>

### I-GSTR1-147 · Finish a synchronous comparison

`automation` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

After obtaining books and an immediate government result, reconcile them. For nonfiled periods add the aggregated groups and save books again. Assemble status and normalised discrepancy, government and book data, summarise and invoke the optional callback with the filters.

**Conditions**

- Queued work exits before comparison. Filed results skip the aggregate update.
- Besides the page's background job, generation is also run, without a callback, for the two earlier months of a quarter while computing the closing month's books, when those logs have no filed data.

**Evidence** [generate_gstr_1.py L651–670](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L651-L670) `GenerateGSTR1.generate_gstr1_data`; [gstr_1_books_map.py L631–650](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L631-L650) `GSTR1BooksData.get_already_filed_docs`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-148"></a>

### I-GSTR1-148 · Flatten keyed subtypes in place

`data-model` · trigger `called-by:GenerateGSTR1.generate_gstr1_data, generate_only_books_data, GSTReturnLog.load_data, get_gstr_1_json` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Recurse into `aggregate_data`. Leave lists, tuples and strings as they are. For each remaining mapping, concatenate its values if the first value is a list or tuple, otherwise replace it with a list of its values in encounter order. Empty mappings become empty lists.

**Conditions**

- Only the first value determines flattening, so each mapping is expected to be homogeneous.

**Evidence** [generate_gstr_1.py L789–812](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L789-L812) `GenerateGSTR1.normalize_data`; [gst_return_log.py L55–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L55-L60) `GSTReturnLog.load_data`; [gstr_1_export.py L2293–2293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2293-L2293) `get_gstr_1_json`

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

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-151"></a>

### I-GSTR1-151 · Enforce one unfinished action

`validation` · trigger `called-by:FileGSTR1 reset, upload, proceed_to_file and file methods, GSTR1 mark_as_unfiled (forced only) and Invoice Management System actions` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Inspect every child request without status. Without force stop at the first and identify the request in progress. With force set each unfinished child to Ignored in the database and continue. Case-insensitive true and 1 convert to true, false and 0 to false, and other inputs retain their ordinary truth value.

**Conditions**

- Rows already carrying status never block or change.

**Refused when**

- An unfinished action without force prevents a new request and asks the user to wait for that action to complete.

**Evidence** [generate_gstr_1.py L1086–1100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1086-L1100) `verify_request_in_progress`; [data.py L1218–1239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1218-L1239) `sbool`; [gstr_1.py L274–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L274-L276) `mark_as_unfiled`; [gst_invoice_management_system.py L446–446](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L446-L446) `<module>`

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

**Edge cases**

- An unknown status code stores an empty status, so the action still counts as unfinished; the notification then has no subject.
- Writing the empty unfiled data also removes the unfiled summary and the reconciliation.

**Evidence** [generate_gstr_1.py L847–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L847-L874) `FileGSTR1.process_reset_gstr1`; [__init__.py L79–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L79-L84) `<module>`; [taxpayer_returns.py L39–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L39-L46) `ReturnsAPI.get_return_status`; [gstr_utils.py L188–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L188-L197) `publish_action_status_notification`; [gst_return_log.py L75–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L75-L81) `GSTReturnLog.update_json_for`

---

<a id="i-gstr1-155"></a>

### I-GSTR1-155 · Require a recognised upload section

`validation` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

An empty payload returns immediately. Otherwise enforce [I-GSTR1-151](/kb/rules/i-gstr1-2/#i-gstr1-151) and check for at least one recognised portal key including the summary key. Key presence suffices even when its value is empty.

**Conditions**

- The pending-request test precedes the key test on nonempty payloads.
- On the page upload path the payload is the JSON export built with deletion of portal-only records requested.

**Refused when**

- A nonempty payload lacking any recognised section produces a red notice that nothing can be uploaded and ends processing.

**Evidence** [generate_gstr_1.py L876–885](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L876-L885) `FileGSTR1.upload_gstr1`; [gstr1.py L219–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L233) `<module>`; [gstr_1.py L219–230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L219-L230) `perform_gstr1_action`

**Audit** round 3 (after the re-read): faithful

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

**Edge cases**

- An unknown status code stores an empty status, so the action stays unfinished.

**Evidence** [generate_gstr_1.py L899–924](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L899-L924) `FileGSTR1.process_upload_gstr1`; [__init__.py L79–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L79-L84) `<module>`

---

<a id="i-gstr1-158"></a>

### I-GSTR1-158 · Apply partial and full upload outcomes

`state` · trigger `called-by:check_action_status` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

For PE replace the response’s error report with rejected canonical rows and store the response as upload error. For P mark Uploaded, copy books and books summary to unfiled detail and summary, and write empty reconciliation detail and summary. Return the response without these changes for other statuses.

**Conditions**

- Only P changes filing status here. Only PE persists a new error report.

**Edge cases**

- The books copy taken as unfiled data includes whatever upload flags and aggregate block it holds at that moment.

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

**Edge cases**

- The portal's nil flag overwrites the choice stored earlier, even when the summary then reports an error.
- On an error nothing is returned; on the immediate path the action was already recorded as Processed, so later polling finds no pending action.

**Evidence** [generate_gstr_1.py L982–998](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L982-L998) `FileGSTR1.fetch_and_compare_summary`; [generate_gstr_1.py L949–957](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L949-L957) `FileGSTR1.proceed_to_file_gstr1`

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

**Edge cases**

- On the immediate path there is no status response, so a mismatch notification is queued without a status code and has no subject.

**Evidence** [generate_gstr_1.py L998–1021](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L998-L1021) `FileGSTR1.fetch_and_compare_summary`; [generate_gstr_1.py L983–984](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L983-L984) `FileGSTR1.fetch_and_compare_summary`; [generate_gstr_1.py L957–957](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L957-L957) `FileGSTR1.proceed_to_file_gstr1`; [gstr_utils.py L188–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L188-L197) `publish_action_status_notification`

**Tests cited** `TestRETSUM.test_matching_nil_summary`, `TestRETSUM.test_differing_nil_summary`

**Audit** round 3 (after the re-read): faithful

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

**Edge cases**

- If no GSTIN record exists, the PAN write has nothing to update; the cutoff step then creates the record without the PAN.

**Evidence** [generate_gstr_1.py L1035–1054](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1035-L1054) `FileGSTR1.file_gstr1`; [gstr_action.py L12–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L12-L29) `set_gstr_actions`; [gstin.py L57–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L57-L73) `update_gstr_1_filed_upto`

---

<a id="i-gstr1-166"></a>

### I-GSTR1-166 · Separate amendment and ordinary liability

`calculation` · trigger `called-by:perform_gstr1_action` · applies to GST Return Log, GSTR-1 · India-specific · confidence high

Convert the stored authenticated summary to the portal overview. Retain the net amendment row separately or an empty object if absent. For each other row with either contribution flag set, add any of the four tax components present to zero-initialised totals. Return both groups.

**Conditions**

- A row qualifying for taxable value alone also contributes its taxes here. Rows with neither flag are skipped.

**Edge cases**

- The amendment row is returned with its original sign, unlike in the reconciliation overview ([I-GSTR1-150](/kb/rules/i-gstr1-2/#i-gstr1-150)).

**Formula**

Ordinary liability per tax = sum of the eligible row values for that component without extra rounding.

**Evidence** [generate_gstr_1.py L1056–1083](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1056-L1083) `FileGSTR1.get_amendment_data`

---

<a id="i-gstr1-167"></a>

### I-GSTR1-167 · Define the return workspace

`data-model` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

GSTR-1 is a single record used as a workspace, with a hidden toolbar and no submission, naming or tree behaviour. Company (link to Company, shown in list view), company GSTIN (autocomplete), year (autocomplete) and month or quarter (a select with no stored options) are mandatory. Filing preference is an optional select of blank, Monthly or Quarterly. The File Nil GSTR-1 checkbox (`file_nil_gstr1`) defaults to off and is hidden. Three HTML panels depend on the loaded data: a prompt to generate when there is none, a no-data notice when the data object has no keys, and the return tabs when it has keys.

**Conditions**

- The panels depend on the presence and key count of `__gst_data`. No field declares a conditional mandatory or read-only expression.

**Evidence** [gstr_1.json L23–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.json#L23-L104) `<module>`; [gstr_1.json L105–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.json#L105-L113) `<module>`; [gstr_1.js L245–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L245-L255) `<module>`

---

<a id="i-gstr1-168"></a>

### I-GSTR1-168 · Assign workspace permissions

`permission` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

System Manager, Accounts Manager, Accounts User and Auditor each receive create, read, write and export access to the singleton. This definition grants no delete or submission rights.

**Conditions**

- The grants apply to the listed GSTR-1 roles.

**Evidence** [gstr_1.json L114–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.json#L114-L143) `<module>`; [gstr_1.js L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L6-L6) `<module>`

---

<a id="i-gstr1-169"></a>

### I-GSTR1-169 · Resolve periods and book date windows

`calculation` · trigger `called-by:get_gstr_1_from_and_to_date` · applies to GSTR-1 · India-specific · confidence high

A period identifier uses the two-digit final month of the selected month or quarter followed by year. Without year the period helper returns start and end months. The books window instead indexes a calendar month name. Start on its first day and end on its last day, extending the start back two months only for a quarterly closing month.

**Conditions**

- Quarterly extension requires `filing_preference` equal to Quarterly and month divisible by 3. Other choices keep a single month.

**Edge cases**

- The date-window function expects a month name even though the period helper accepts quarter labels, so a quarter label is not found in the month list and fails.
- Any preference other than Quarterly, including an empty one, gives a single-month window.

**Porting notes**

- The same window is used by the reverse-charge suggestion, the suggested rounding entry date, the net liability query and books computation.

**Formula**

Start month = selected month minus 2 for a quarterly close, otherwise selected month. End month always equals selected month.

**Evidence** [gstr_1.py L499–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L499-L513) `get_gstr_1_from_and_to_date`; [__init__.py L1431–1452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1431-L1452) `get_month_or_quarter_dict`; [__init__.py L1455–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1455-L1464) `get_period`

---

<a id="i-gstr1-170"></a>

### I-GSTR1-170 · Recompute from books

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.recompute_books` · applies to GSTR-1 · India-specific · confidence high

The document method asks generation to recompute books. Once generation reaches the removal step it deletes the linked books snapshot and its dependent summary before checking for reusable data. A call through the form requires only read access to the GSTR-1 document, not write access.

**Conditions**

- The request sets `recompute_books` to true. The normal generation busy check still applies.

**Evidence** [gstr_1.py L41–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L41-L45) `GSTR1.recompute_books`; [gstr_1.py L127–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L127-L129) `GSTR1.generate_gstr1`; [handler.py L323–331](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L323-L331) `run_doc_method`

**Tests cited** `TestGSTR1.test_recompute_replaces_stored_books`

---

<a id="i-gstr1-171"></a>

### I-GSTR1-171 · Synchronise a selected government snapshot

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.sync_with_gstn` · applies to GSTR-1 · India-specific · confidence high

Pass the requested target into generation and force books recomputation. On reaching invalidation, remove a truthy target first, then remove books. An empty target still requests books recomputation. The target is not checked against a list, so any populated log field it names is detached; removing filed also removes unfiled, and each non-summary removal takes its summary with it.

**Conditions**

- The `sync_for` argument controls target removal.
- A call through the form requires only read access to the GSTR-1 document.

**Evidence** [gstr_1.py L48–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L48-L52) `GSTR1.sync_with_gstn`; [gstr_1.py L124–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L124-L129) `GSTR1.generate_gstr1`; [gst_return_log.py L116–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L116-L130) `GSTReturnLog.remove_json_for`; [handler.py L323–331](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L323-L331) `run_doc_method`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-172"></a>

### I-GSTR1-172 · Mark a return filed manually

`state` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.mark_as_filed` · applies to GSTR-1 · India-specific · confidence high

Check registration access against GST Return Log with read permission only, resolve the period and query the public status even when forced. When the portal does not list a Filed return, return a false listing indicator unless forced. Otherwise mark the log Filed, raise the filed-through date of the registration to the period end and request generation. The filed-through date is never lowered, and a missing GSTIN record is created to hold it. No acknowledgement is supplied by this method.

**Conditions**

- Force defaults off. The company lookup skips an empty or All registration.
- The status is Not Filed when the portal list has no GSTR1 entry for the period. A failing portal lookup raises even with force.
- When the form receives the false indicator it asks for confirmation and repeats the call with `force` true; after success it offers the suggested journal entries.

**Refused when**

- An unlinked registration is refused as having no associated company.
- The company access check refuses users without read access to the log for that company.

**Edge cases**

- An empty public response makes the refresh helper return nothing, which the status helper then tries to iterate and fails (read from code, not run).

**Evidence** [gstr_1.py L55–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L55-L71) `GSTR1.mark_as_filed`; [__init__.py L315–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L315-L327) `validate_company_gstin_access`; [__init__.py L299–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L312) `validate_company_access`; [gstin_info.py L343–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L343-L351) `get_gstr_1_return_status`; [gstin.py L57–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L57-L73) `update_gstr_1_filed_upto`; [gstin_info.py L354–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L354-L376) `update_gstr_returns_info`; [gstr_1.js L1751–1771](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1751-L1771) `<module>`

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

**Edge cases**

- Queued is not one of the select options of `generation_status`; the download writes it with a direct field update.

**Porting notes**

- This is a read then a later update, without an explicit row lock.

**Evidence** [gstr_1.py L75–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L75-L100) `GSTR1.generate_gstr1`; [gst_return_log.json L96–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L96-L103) `<module>`; [gstr_1_download.py L95–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L95-L96) `download_gstr1_json_data`; [gst_return_log.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L43-L44) `GSTReturnLog.update_status`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-174"></a>

### I-GSTR1-174 · Backfill a manual filing acknowledgement

`automation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.GSTR1.generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

On an existing Filed log without an acknowledgement, refresh public returns information for the period’s financial year if the general API is enabled outside sandbox. Request nonthrowing lookup so failures are logged and the last message cleared. A response schedules log processing after commit.

**Conditions**

- All three checks must hold. The public helper exits in tests and skips queueing on an empty response.
- The refresh helper is cached for the duration of a request.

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

**Edge cases**

- Because the form preference is defaulted first and a changed value is written to the log, the separate empty-preference check cannot normally add anything.
- The preference write and attachment removals happen before the login check, so they are not undone by returning a login request.

**Evidence** [gstr_1.py L112–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L112-L129) `GSTR1.generate_gstr1`; [gstr_1.py L143–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L143-L144) `GSTR1.generate_gstr1`; [taxpayer_base.py L39–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L39-L43) `otp_handler`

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

**Audit** round 3 (after the re-read): faithful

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

**Porting notes**

- The job is queued without waiting for the request to commit and the In Progress write is not committed first, so a fast worker can start before the status is visible.

**Evidence** [gstr_1.py L143–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L143-L155) `GSTR1.generate_gstr1`; [gstr_1.py L73–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L73-L81) `GSTR1.generate_gstr1`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-178"></a>

### I-GSTR1-178 · Commit worker failure and signal the user

`state` · trigger `called-by:GSTR1.generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

Pass company, company GSTIN, month selection, year and preference to the log generator with the completion callback. On any escaping exception commit Failed, send `gstr1_generation_failed` with filters and error text to the current user, then propagate that exception. The open form shows a failure message with the registration, month, year and error text.

**Conditions**

- Failure handling requires an uncaught worker exception.

**Refused when**

- An escaping exception terminates generation and the user receives its error text.

**Porting notes**

- Committing the Failed status also commits any partial writes the job made before the error.

**Evidence** [gstr_1.py L157–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L157-L182) `GSTR1._generate_gstr1`; [gstr_1.js L153–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L153-L161) `<module>`

---

<a id="i-gstr1-179"></a>

### I-GSTR1-179 · Publish prepared data

`state` · trigger `called-by:GSTR1._generate_gstr1` · applies to GSTR-1 · India-specific · confidence high

Use the form itself if no filters were supplied. When the form holds a log, set generation to Generated and latest to 1. Always send `gstr1_data_prepared` with filters and any error log to the session user. A form showing the same registration, month and year reloads by calling generation again, asking only for books data when an error log was sent, after showing a download failure message and copying the preference from the filters.

**Conditions**

- The state update requires a truthy attached log. An error-log argument does not prevent completion.
- A form showing another `company_gstin`, `month_or_quarter` or `year` ignores the event.

**Evidence** [gstr_1.py L184–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L184-L198) `GSTR1.on_generate`; [gstr_1.js L163–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L163-L192) `<module>`

**Tests cited** `TestGSTR1.test_recompute_replaces_stored_books`, `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-180"></a>

### I-GSTR1-180 · Dispatch a filing action

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.perform_gstr1_action` · applies to GSTR-1 · India-specific · confidence high

A filing action first passes the registration access check on GST Return Log, runs under one-time-code (OTP) handling and needs write permission on GST Return Log. The server loads the existing log named for the ending month and year of the selection and the company GSTIN, and removes the framework's command argument. For `upload_gstr1` it replaces the caller's `json_data` with the data member of the result of the JSON builder, asked to delete portal-only records and, by default, to include neither already uploaded records nor a section filter. The builder also requires export permission on GSTR-1 and reads the stored books. In the sections it filters, it leaves out rows already `Uploaded` and flags `Missing in Books` rows with D; rows without an `upload_status` are kept ([I-GSTR1-208](/kb/rules/i-gstr1-2/#i-gstr1-208), [I-GSTR1-209](/kb/rules/i-gstr1-2/#i-gstr1-209)). The log method named by the action is then called with the remaining arguments and its result is returned directly. A login request or an invalid code comes back as the response instead.

**Conditions**

- Upload alone rebuilds data. The command argument must exist.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121).
- Arguments of actions other than upload are passed through unchanged.

**Steps**

1. Validate access and open the existing log.
2. Discard the framework command parameter.
3. For uploads replace caller data with the server payload.
4. Invoke the chosen method with the remaining arguments.

**Settings**

- When the GSTR-1 API is not enabled for the registration (`is_gstr1_api_enabled`), the builder includes uploaded rows and drops `Missing in Books` rows without flagging them for deletion.

**Refused when**

- Insufficient write permission on the log: the action is refused.
- For uploads, missing export permission on GSTR-1: the payload build is refused.
- Registration access failures are described in [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121).
- No log exists for the selected period and GSTIN: loading it fails and none is created.

**Edge cases**

- When the GSTR-1 API is disabled for the GSTIN, the JSON method overrides the upload choices ([I-GSTR1-209](/kb/rules/i-gstr1-2/#i-gstr1-209)).
- The builder assumes a stored books file for the period; when none can be read the upload fails with a programming error rather than a user message.

**Porting notes**

- Dispatch uses the supplied attribute name without a local allowlist.
- Payload construction is described in [I-GSTR1-207](/kb/rules/i-gstr1-2/#i-gstr1-207).

**Evidence** [gstr_1.py L201–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L201-L232) `perform_gstr1_action`; [gstr_1_export.py L2224–2235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2224-L2235) `get_gstr_1_json`; [gstr_1_export.py L2222–2241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2222-L2241) `get_gstr_1_json`; [gstr_1_export.py L2277–2291](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2277-L2291) `get_gstr_1_json`; [__init__.py L1455–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1455-L1464) `get_period`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [gstr_1_export.py L2240–2253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2240-L2253) `get_gstr_1_json`

---

<a id="i-gstr1-181"></a>

### I-GSTR1-181 · Poll a filing action through the form API

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.check_action_status` · applies to GSTR-1 · India-specific · confidence high

`check_action_status` checks company registration access and GST Return Log write permission, loads the log named GSTR1-period-GSTIN and calls the log method whose name is built as `process_`, the supplied action, then `_gstr1`. A false result is replaced by an empty mapping, and month or quarter, year and company GSTIN are then added to the result (overwriting same-named keys). The one-time-code handler wraps the call, so a login challenge is returned as a response. A login request or invalid code is returned as it is, without the three added fields. The browser page stops polling when the result has no `status_cd`, and announces an outcome only while the path is still the `gstr-1` page and the registration, month or quarter and year on the form equal those in the result.

**Conditions**

- The supplied action must resolve to a processing method.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121).

**Refused when**

- Missing write permission stops polling with an access error. The registration guard can also reject access.
- Loading the period log fails when no log named from GSTR1, the period and the GSTIN exists; none is created.

**Evidence** [gstr_1.py L235–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L235-L259) `check_action_status`; [gstr_1.py L238–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L238-L259) `check_action_status`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [__init__.py L1455–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1455-L1464) `get_period`; [gstr_1.js L2469–2469](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2469-L2469) `<module>`; [gstr_1.js L2566–2575](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2566-L2575) `<module>`

---

<a id="i-gstr1-182"></a>

### I-GSTR1-182 · Protect an acknowledged return from unfiling

`validation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.mark_as_unfiled` · applies to GSTR-1 · India-specific · confidence high

`mark_as_unfiled` requires GST Return Log write permission, parses the filters, checks company registration access and loads the period's log locked for update. A log with any acknowledgement number is refused, even when forced. When `force` is true, every row of the log's action table that has no status yet is set to Ignored; when it is false the pending-request check is not run at all. The browser sends `force` as true whenever it makes this call ([I-GSTR1-233](/kb/rules/i-gstr1-2/#i-gstr1-233)). The status and cutoff changes that follow are in [I-GSTR1-183](/kb/rules/i-gstr1-2/#i-gstr1-183).

**Conditions**

- An unacknowledged log is required. Without force the pending-action check is skipped.

**Refused when**

- Absent log write permission denies unfiling.
- The registration check rejects unlinked or inaccessible companies.
- An acknowledgement blocks reversal because the portal filing is treated as final.

**Edge cases**

- Rows of the action table that already have a status are left unchanged.

**Evidence** [gstr_1.py L262–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L262-L277) `mark_as_unfiled`; [generate_gstr_1.py L1086–1100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L1086-L1100) `verify_request_in_progress`

**Tests cited** `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`, `TestGstinPermission.test_gstr_1_filing_marks_check_the_gstin_company`

---

<a id="i-gstr1-183"></a>

### I-GSTR1-183 · Undo a provisional filing and restore its cutoff

`state` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.mark_as_unfiled` · applies to GSTR-1 · India-specific · confidence high

For a previously Filed log remove the filed attachment, which also removes the unfiled attachment and both summaries, and set latest to zero. Set Not Filed regardless of prior status. Lock the GSTIN row for update. Only if its cutoff equals this period’s final day, find earlier Filed GSTR1 periods for the same registration and set the cutoff to the latest such month end, or null if none remain.

**Conditions**

- [I-GSTR1-182](/kb/rules/i-gstr1-2/#i-gstr1-182) must pass. Missing cutoffs and dates that do not match are unchanged.

**Steps**

1. For a previously filed return invalidate the filed copy and latest flag.
2. Record the nonfiled status and lock the registration.
3. Only for an exact cutoff match compute and store the preceding filed month end or clear the cutoff.

**Refused when**

- The initial write permission and registration checks reject unauthorised changes.
- If a period conversion is required, a missing or incorrectly sized period is refused with a month-year format warning.
- A log that carries an `acknowledgement_number` is refused because the portal filing is final, as [I-GSTR1-182](/kb/rules/i-gstr1-2/#i-gstr1-182) describes.

**Edge cases**

- The form sends `force` as true when no action has been performed on it (`__action_performed` unset).

**Evidence** [gstr_1.py L263–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L263-L272) `mark_as_unfiled`; [gstr_1.py L274–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L274-L305) `mark_as_unfiled`; [__init__.py L1491–1493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1491-L1493) `period_sort_key`; [gst_return_log.py L116–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L116-L130) `GSTReturnLog.remove_json_for`; [__init__.py L1482–1488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1482-L1488) `period_to_date`; [gstr_1.js L2424–2443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2424-L2443) `<module>`

**Tests cited** `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`, `TestGstinPermission.test_gstr_1_filing_marks_check_the_gstin_company`

---

<a id="i-gstr1-184"></a>

### I-GSTR1-184 · Suggest reverse-charge journal amounts

`calculation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.get_journal_entries` · applies to GSTR-1, Journal Entry · India-specific · confidence medium

Require Journal Entry creation rights, resolve the date window, then require a nonempty list of configured Sales Reverse Charge account values. The window is the selected month, or the whole quarter for a Quarterly preference in a month divisible by 3. Join invoices to tax rows by parent name only and group taxes of submitted reverse-charge sales invoices, dated by the calendar date of posting, by account head when GST tax type is nonempty. Return the sums of `tax_amount` as account-currency debit or credit values with the period end, or nothing if no rows. The query does not constrain company, GSTIN or account membership.

**Conditions**

- No create permission or empty account list returns nothing. `is_reverse_charge` and `docstatus` must both equal 1.
- The month argument must be a month name. The account values are only tested for being listed, not used as a filter.

**Settings**

- GST Settings `gst_accounts` supplies the first company and account-type match. Without a match, disabling `enable_reverse_charge_in_sales` returns an empty mapping. Enabling it also returns an empty mapping here because the caller sets `throw` to false.

**Refused when**

- Missing company prevents account lookup and asks for a company.

**Edge cases**

- The account list can be nonempty even if every configured value is blank.
- The summed field is `tax_amount`, a transaction-currency figure that is not the base or after-discount amount, yet it is placed in account-currency columns.
- The join applies no parent-type condition to the tax rows.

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

**Evidence** [gstr_1.py L308–350](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L308-L350) `get_journal_entries`; [__init__.py L785–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L809) `get_gst_accounts_by_type`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L1171–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1219) `JournalEntry.build_gl_map`; [journal_entry.py L309–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L334) `JournalEntry.on_cancel`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`; [gstr_1.js L604–625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L604-L625) `<module>`; [gstr_1.py L499–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L499-L513) `get_gstr_1_from_and_to_date`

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
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121).

**Steps**

1. Parse any string arguments and construct the journal with the proposed lines.
2. Save the document before checking the automatic submission choice.
3. Submit when requested and return the journal name.

**Refused when**

- The registration guard rejects an unlinked or inaccessible company.

**Edge cases**

- The server always stores the reverse-charge remark, including when the journal is the rounding-difference proposal whose dialog showed a different rounding remark.

**Porting notes**

- Submission and cancellation accounting belong to Journal Entry. The method accepts supplied lines without recalculating them.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Accounts on submitted debit lines. | Accounts on submitted credit lines. | Caller-provided account-currency amounts after journal validation. Saving alone produces no posting. | Cancellation of the submitted journal exchanges debit and credit as described in I-GSTR1-250. |

**Evidence** [gstr_1.py L406–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L406-L440) `make_journal_entry`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L1171–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1219) `JournalEntry.build_gl_map`; [journal_entry.py L309–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L334) `JournalEntry.on_cancel`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [gstr_1.js L661–711](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L661-L711) `<module>`; [gstr_1.js L709–710](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L709-L710) `<module>`

---

<a id="i-gstr1-187"></a>

### I-GSTR1-187 · Measure net output GST in the general ledger

`calculation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1.get_net_gst_liability` · applies to GSTR-1 · India-specific · confidence high

Check registration access for GST Return Log and permission for GSTR-1. Group GL rows by configured Output account for the exact company and registration over the inclusive date window. Return integrated, central and state balances separately and combine ad valorem and non-ad valorem cess. There is no explicit cancellation filter.

**Conditions**

- Only matching accounts, registration, company and posting dates contribute. Missing balances default to zero.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121).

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
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121).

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

### I-GSTR1-190 · Name the government and internal export files

`naming` · trigger `called-by:GovExcel.generate, get_gstr_1_json, BooksExcel.export_data, ReconcileExcel.export_data` · applies to GSTR-1 · India-specific · confidence high

Every GSTR-1 export file name joins the fixed text GSTR-1, the export kind, the company GSTIN and the period with hyphens. The kind is Gov for the government spreadsheet and JSON, Books for the books workbook and Reconcile for the reconciliation workbook. A government file name gets a suffix only when a section selection is supplied: with exactly one selected entry the suffix is that entry as the caller sent it, and with more than one it is `multi-section`. An absent or empty selection leaves the name without a suffix.

**Conditions**

- The suffix depends on the length of the original selection list, not on how many sheets or keys it expands to.

**Edge cases**

- A single selection of `hsn` keeps `hsn` in the name even though the spreadsheet may split it into two sheets.
- The period is the two-digit month followed by the year; for a quarter label the closing month of the quarter is used.

**Porting notes**

- The workbook helper delivers the file to the browser as an `xlsx` binary; the JSON method appends its own extension.

**Evidence** [gstr_1_export.py L2171–2177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2171-L2177) `_get_gov_filename`; [gstr_1_export.py L2311–2312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2311-L2312) `get_file_name`; [gstr_1_export.py L257–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L257-L257) `GovExcel.build_excel`; [gstr_1_export.py L939–939](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L939-L939) `BooksExcel.export_data`; [gstr_1_export.py L1334–1334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1334-L1334) `ReconcileExcel.export_data`; [gstr_1_export.py L2307–2307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2307-L2307) `get_gstr_1_json`; [__init__.py L1455–1462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1455-L1462) `get_period`; [exporter.py L93–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L93-L100) `ExcelExporter.export`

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

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-192"></a>

### I-GSTR1-192 · Choose a government spreadsheet source and template

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.download_filed_as_excel` · applies to GSTR-1 · India-specific · confidence high

Check registration access for GST Return Log and GSTR-1 export permission. Parse nonempty section strings as JSON. Load filed data when the attachment pointer exists, otherwise books, independently of status. Select template V2.1 from May 1 of 2025 inclusive by the first day of the log period, otherwise V2.0. Process all rows before applying the optional expanded selection and filename. The source is the filed copy whenever the log has a filed attachment, the data is normalised on loading, and aggregated groups replace the same detail keys. The form offers this download with a section list that is all selected unless a saved choice exists, and refuses an empty choice.

**Conditions**

- An empty section string means no filter. Template selection follows the log period.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121).

**Steps**

1. Authorise the registration and export.
2. Parse the selection and resolve the detail attachment.
3. Choose the template using the log period.
4. Prepare the rows before restricting sections and naming the file.

**Refused when**

- An inaccessible registration or missing export permission prevents download.

**Edge cases**

- If the chosen attachment cannot be read, loading returns no entry for it and the lookup fails instead of falling back to another source.

**Evidence** [gstr_1_export.py L2189–2197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2189-L2197) `download_filed_as_excel`; [gstr_1_export.py L163–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L163-L195) `GovExcel.generate`; [gstr_1_export.py L158–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L158-L161) `<module>`; [__init__.py L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L23-L23) `<module>`; [gst_return_log.py L47–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L47-L72) `GSTReturnLog.load_data`; [gstr_1_export.py L197–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L197-L199) `GovExcel.process_data`; [gstr_1.js L1611–1668](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1611-L1668) `<module>`

**Tests cited** `TestGSTR1Export.test_v20_b2b_keeps_only_b2b_and_master`, `TestGSTR1Export.test_v20_hsn_keeps_single_hsn_sheet`, `TestGSTR1Export.test_v21_hsn_keeps_both_bifurcated_sheets`, `TestGSTR1Export.test_v21_supeco_keeps_eco_sheet`, `TestGSTR1Export.test_multi_section_keeps_all_selected_sheets`, `TestGSTR1Export.test_multi_section_with_hsn_bifurcation`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-193"></a>

### I-GSTR1-193 · Expand tax items for spreadsheets

`report` · trigger `called-by:GovExcel.generate` · applies to GSTR-1 · India-specific · confidence high

Group subtypes under government categories. For registered invoices, large consumer invoices, exports and both note sections emit one row per item, overlaying item fields on the header so an item value wins over a header value of the same name. Other categories keep their rows. The government workbook alone applies transformations: parse document and shipping dates in year-month-day order and scale the differential by 100.

**Conditions**

- Only truthy values are transformed.

**Edge cases**

- A row in an itemised category that has no `items` entry makes the expansion fail.
- An empty item list yields no rows for that document.

**Formula**

Displayed differential before cell formatting = original nonzero differential multiplied by 100.

**Evidence** [gstr_1_export.py L84–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L84-L104) `DataProcessor.process_data`; [gstr_1_export.py L106–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L106-L114) `DataProcessor.apply_transformations`; [gstr_1_export.py L116–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L116-L136) `DataProcessor.flatten_invoice_items_to_rows`; [gstr_1_export.py L48–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L48-L54) `<module>`; [gstr_1_export.py L152–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L152-L156) `<module>`

**Tests cited** `TestGSTR1BooksData.test_gov_excel_process_data_keeps_supecom_rows`

---

<a id="i-gstr1-194"></a>

### I-GSTR1-194 · Prepare government amounts and serial counts

`report` · trigger `called-by:GovExcel.generate` · applies to GSTR-1 · India-specific · confidence high

Overlay aggregated groups on detail before processing, replacing same-named groups, and remove missing-books placeholders from every category. Remove excluded document ranges and add drafts to cancellation counts for retained ranges. In both note categories and adjusted advances replace every integer or decimal field of a row with its absolute value unless its document type is D.

**Conditions**

- The exclusion test checks the start of the nature string. Missing draft count defaults to zero. Other categories keep their signs.

**Edge cases**

- The exemption reads `document_type`, not the note type. Books note rows put the invoice type there, so credit and debit note rows are both turned positive.
- A document range without a document type fails the exclusion test.

**Formula**

Reported cancellations = recorded cancellations plus draft count.

**Evidence** [gstr_1_export.py L197–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L197-L226) `GovExcel.process_data`; [gstr_1_export.py L266–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L266-L275) `GovExcel.process_doc_issue_data`; [gstr_1_books_map.py L98–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L98-L108) `BooksDataMapper.process_data_for_invoice_no_key`; [gstr1.py L56–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L56-L56) `<module>`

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

Remove the default Sheet if present. With a loaded template and nonempty mapped selection, delete all sheets except the chosen sheets and master. On existing template sheets write category values by header position from row 5 and column 1, applying only the header transform and writing empty text for a missing value, without number formats or widths. Otherwise create the mapped or category-named sheet without totals and with height 15. Export using the supplied filename or government default.

**Conditions**

- Sheet pruning requires both a loaded workbook and a truthy sheet list. Headers are selected by lowercased category.

**Edge cases**

- A wholly unknown selection can filter out all data without pruning the template.
- Without a selection, template sheets whose category has no data stay in the workbook.
- Because template cells are filled by position, the header order is the column contract.

**Evidence** [gstr_1_export.py L228–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L228-L257) `GovExcel.build_excel`; [gstr_1_export.py L259–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L259-L264) `GovExcel._filter_selected_section_sheets`; [gstr_1_export.py L299–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L299-L300) `GovExcel.get_category_headers`; [gstr1.py L243–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L243-L259) `<module>`; [exporter.py L185–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L185-L204) `Worksheet.insert_data`

**Tests cited** `TestGSTR1Export.test_v20_b2b_keeps_only_b2b_and_master`, `TestGSTR1Export.test_v20_hsn_keeps_single_hsn_sheet`, `TestGSTR1Export.test_v21_hsn_keeps_both_bifurcated_sheets`, `TestGSTR1Export.test_v21_supeco_keeps_eco_sheet`, `TestGSTR1Export.test_multi_section_keeps_all_selected_sheets`, `TestGSTR1Export.test_multi_section_with_hsn_bifurcation`

---

<a id="i-gstr1-197"></a>

### I-GSTR1-197 · Render government sales and operator columns

`report` · trigger `called-by:GovExcel.build_excel` · applies to GSTR-1 · India-specific · confidence high

Columns are written in order. Registered sales: customer GSTIN, customer name, invoice number, invoice date, invoice value, place of supply, reverse charge, differential percentage, invoice type, operator GSTIN, rate, taxable value, cess. Large consumer sales: number, date, value, place, differential, rate, taxable, cess, operator GSTIN. Other consumer sales: type, place, differential, rate, document-level taxable value and cess, operator GSTIN; in all three the operator column is deliberately left empty. Operator supply rows: nature, operator GSTIN, operator name, net value, integrated, central, state tax and cess.

**Conditions**

- A false differential renders blank. Invoice dates are day, abbreviated month and two-digit year separated by hyphens.

**Evidence** [gstr_1_export.py L302–373](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L302-L373) `GovExcel.get_b2b_headers`; [gstr_1_export.py L375–426](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L375-L426) `GovExcel.get_b2cl_headers`; [gstr_1_export.py L428–466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L428-L466) `GovExcel.get_b2cs_headers`; [gstr_1_export.py L468–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L468-L509) `GovExcel.get_supeco_headers`

**Tests cited** `TestGSTR1BooksData.test_gov_excel_process_data_keeps_supecom_rows`, `TestGSTR1BooksData.test_supecom_excel_headers_include_operator_name`

---

<a id="i-gstr1-198"></a>

### I-GSTR1-198 · Format note and shipping columns

`report` · trigger `called-by:GovExcel.build_excel` · applies to GSTR-1 · India-specific · confidence high

Columns are written in order. Registered notes: customer GSTIN, name, note number, note date, note type as the first character of transaction type, place, reverse charge, note supply type, note value, differential, rate, item taxable value, item cess. Unregistered notes: type, number, date, full note type, place (blank for EXPWP or EXPWOP), value, differential, rate, taxable, cess. Exports: export type, invoice number, date, value, port code, shipping bill number, shipping bill date, rate, taxable, cess, with no place or differential. Dates use day, abbreviated month and two-digit year separated by hyphens.

**Conditions**

- False dates and note differentials render blank. Each sheet uses item taxable value and item cess.

**Edge cases**

- A registered note row without a transaction type fails when its first character is taken.

**Evidence** [gstr_1_export.py L511–582](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L511-L582) `GovExcel.get_cdnr_headers`; [gstr_1_export.py L584–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L584-L643) `GovExcel.get_cdnur_headers`; [gstr_1_export.py L585–587](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L585-L587) `GovExcel.get_cdnur_headers.ignore_if_export`; [gstr_1_export.py L645–700](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L645-L700) `GovExcel.get_exp_headers`

---

<a id="i-gstr1-199"></a>

### I-GSTR1-199 · Display government supporting schedules

`report` · trigger `called-by:GovExcel.build_excel` · applies to GSTR-1 · India-specific · confidence high

Columns are written in order. Received and adjusted advances: place, differential, rate, gross advance from the taxable value, cess. Nil supplies: description from the document type, nil rated, exempted and non-GST amounts. Legacy and split HSN sheets: code, description, unit, quantity, total value, rate, taxable value, integrated, central, state tax, cess. Documents: nature, serial from, serial to, total number, cancelled.

**Conditions**

- False advance differentials are blank.

**Evidence** [gstr_1_export.py L702–733](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L702-L733) `GovExcel.get_at_headers`; [gstr_1_export.py L735–764](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L735-L764) `GovExcel.get_txpd_headers`; [gstr_1_export.py L766–788](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L766-L788) `GovExcel.get_nil_headers`; [gstr_1_export.py L790–845](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L790-L845) `GovExcel.get_hsn_headers`; [gstr_1_export.py L847–848](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L847-L848) `GovExcel.get_hsn_b2b_headers`; [gstr_1_export.py L850–851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L850-L851) `GovExcel.get_hsn_b2c_headers`; [gstr_1_export.py L853–880](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L853-L880) `GovExcel.get_doc_issue_headers`

---

<a id="i-gstr1-200"></a>

### I-GSTR1-200 · Load a books workbook

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.download_books_as_excel` · applies to GSTR-1 · India-specific · confidence high

Require registration access to GST Return Log and GSTR-1 export permission. Load the existing period log’s books, which are normalised on loading, expand items of itemised categories without any value transformation and remove missing-books placeholders. For other consumer rows copy taxable value and all four document tax totals to corresponding item fields, defaulting missing fields to zero. Aggregated groups stored under `aggregate_data` are not merged, unlike the government workbook, so the books workbook works from the detail rows.

**Conditions**

- Only the other consumer category needs this field copy.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121).

**Refused when**

- The registration guard or missing export permission prevents downloading the books.

**Edge cases**

- A missing log or an unreadable books attachment stops the download with a failure; nothing is generated here.

**Evidence** [gstr_1_export.py L2200–2206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2200-L2206) `download_books_as_excel`; [gstr_1_export.py L889–897](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L889-L897) `BooksExcel.__init__`; [gstr_1_export.py L899–924](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L899-L924) `BooksExcel.process_data`; [gst_return_log.py L47–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L47-L62) `GSTReturnLog.load_data`; [gstr_1_export.py L84–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L84-L104) `DataProcessor.process_data`; [gstr_1_export.py L197–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L197-L199) `GovExcel.process_data`; [gstr_1_json_map.py L46–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L46-L61) `get_category_wise_data`

---

<a id="i-gstr1-201"></a>

### I-GSTR1-201 · Compose the books workbook and its invoices sheet

`report` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.download_books_as_excel; client` · applies to GSTR-1 · India-specific · confidence high

The books workbook is new (the library's default sheet is removed) and always starts with a sheet named invoices, even when there are no rows. It holds the rows of the `b2b`, `b2cl`, `exp`, `b2cs`, `cdnr` and `cdnur` categories, appended category by category in the order the category data holds them; no other category goes on it. Its columns are, in order: transaction type, document date, document number, customer GSTIN, customer name, document type, shipping bill number, shipping bill date, port code, reverse charge, upload status, place of supply, tax rate, taxable value, IGST, CGST, SGST, CESS and document value. Tax rate, taxable value and the tax columns are read from the per-item field names. No totals row is added.

**Conditions**

- The rows are those prepared by the books loader ([I-GSTR1-200](/kb/rules/i-gstr1-2/#i-gstr1-200)).

**Steps**

1. Remove the default sheet.
2. Write the invoices sheet with a data row height of 15.
3. Add the other sheets ([I-GSTR1-289](/kb/rules/i-gstr1-3/#i-gstr1-289)).
4. Send the file under the Books name ([I-GSTR1-190](/kb/rules/i-gstr1-2/#i-gstr1-190)).

**Edge cases**

- Where an invoice has several tax-rate lines, its header values, including the document value, repeat on each line, so adding up the document value column counts such an invoice more than once.
- Rate is shown with two decimals and amounts in thousands-separated two-decimal form; the document value column has no number format on this sheet.
- A column whose field a row does not carry is left blank.

**Evidence** [gstr_1_export.py L926–939](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L926-L939) `BooksExcel.export_data`; [gstr_1_export.py L956–973](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L956-L973) `BooksExcel.get_document_data`; [gstr_1_export.py L975–1067](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L975-L1067) `BooksExcel.get_document_headers`; [gstr_1_export.py L884–887](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L884-L887) `BooksExcel`; [gstr_1_json_map.py L46–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L46-L61) `get_category_wise_data`; [gstr1.py L322–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L322-L343) `<module>`; [gstr1.py L219–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L233) `JsonKey`; [exporter.py L344–383](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L344-L383) `Worksheet.parse_data`; [gstr_1.js L1403–1411](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1403-L1411) `BooksTab.download_books_as_excel`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-202"></a>

### I-GSTR1-202 · Build the reconciliation overview sheet

`report` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.download_reconcile_as_excel; client` · applies to GSTR-1 · India-specific · confidence high

The reconciliation workbook starts with a sheet named reconcile summary, written from the stored reconciliation summary. Every stored row whose indentation is not 1 is kept in stored order, which leaves the category rows and any other top-level rows and omits the sub-category rows. The columns are description, taxable value, IGST, CGST, SGST and CESS. The amounts are not books or portal totals: they add up the reconciliation rows, whose amounts are books minus portal differences. There is no totals row, and the file is then completed with the category sheets ([I-GSTR1-203](/kb/rules/i-gstr1-2/#i-gstr1-203)).

**Conditions**

- The caller passed the registration access check on GST Return Log ([I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121)).
- The caller has export permission on GSTR-1.

**Refused when**

- The registration access check fails: the download is refused.
- The user lacks export permission on GSTR-1: the download is refused.

**Edge cases**

- Matched records are not stored as reconciliation rows, so they contribute nothing to these amounts.
- For a return with amendment liability stored, the closing amendment row is a top-level row and therefore appears.

**Evidence** [gstr_1_export.py L2209–2215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2209-L2215) `download_reconcile_as_excel`; [gstr_1_export.py L1306–1318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1306-L1318) `ReconcileExcel.export_data`; [gstr_1_export.py L1332–1334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1332-L1334) `ReconcileExcel.export_data`; [gstr_1_export.py L1336–1369](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1336-L1369) `ReconcileExcel.get_reconcile_summary_headers`; [gstr_1_export.py L1371–1378](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1371-L1378) `ReconcileExcel.get_reconcile_summary_data`; [generate_gstr_1.py L426–428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L426-L428) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L449–451](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L449-L451) `ReconcileGSTR1.get_reconciled_row`; [generate_gstr_1.py L76–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L76-L111) `SummarizeGSTR1.get_overall_summary`; [generate_gstr_1.py L777–786](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L777-L786) `GenerateGSTR1.summarize_data`; [summary.py L218–228](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L218-L228) `to_overview`; [gstr_1.js L1941–1949](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1941-L1949) `ReconcileTab.download_reconcile_as_excel`

---

<a id="i-gstr1-203"></a>

### I-GSTR1-203 · Lay out the reconciliation category sheets

`report` · trigger `called-by:ReconcileExcel.export_data` · applies to GSTR-1 · India-specific · confidence high

Category sheets are requested in the order `b2b`, `exp`, `b2cl`, `b2cs`, nil, `cdnr`, `cdnur`, `at`, `txpd`, `hsn` and document issue, and are named `b2b,sez,de`, `exp`, `b2cl`, `b2cs`, `exemp`, `cdnr`, `cdnur`, `at`, `atadj`, `hsn` and `docs`. A category with no rows gets no sheet, and e-commerce operator supplies are never exported. Above the column titles, each sheet has a band labelled Books and one labelled GSTR-1. The band runs from place of supply to CESS for registered and large-consumer invoices and both note categories; from taxable value to CESS for exports, other consumer supplies and both advance categories; from nil-rated amount to taxable value for nil supplies; from serial from to cancelled count for documents; and from quantity to CESS for HSN. No category sheet has a totals row.

**Evidence** [gstr_1_export.py L1319–1332](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1319-L1332) `ReconcileExcel.export_data`; [gstr_1_export.py L1380–1400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1380-L1400) `ReconcileExcel.create_sheet`; [gstr_1_export.py L1402–1410](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1402-L1410) `ReconcileExcel.get_data`; [gstr_1_export.py L1412–1424](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1412-L1424) `ReconcileExcel.get_merge_headers`; [gstr_1_export.py L1426–1441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1426-L1441) `ReconcileExcel.get_merge_headers_for_b2cs`; [gstr_1_export.py L1443–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1443-L1489) `ReconcileExcel.get_merge_headers_for_nil`; [gstr1.py L243–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L243-L259) `SheetName`; [gstr1.py L219–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L233) `JsonKey`; [exporter.py L213–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L213-L238) `Worksheet.add_merged_header`

---

<a id="i-gstr1-204"></a>

### I-GSTR1-204 · Flatten a reconciliation row and compute its differences

`calculation` · trigger `called-by:ReconcileExcel.get_data` · applies to GSTR-1 · India-specific · confidence high

For each reconciliation row, the nested books object and portal object (`gov`) are removed, and each of their fields is copied onto the row with the prefix `books_` or `gstr_1_`. The document date is converted to a date when present and set to an empty string otherwise. The taxable value difference is books minus portal taxable value. The tax difference is the sum of books minus portal differences of the integrated, central, state and cess amounts. A missing or empty value counts as zero and no further rounding is applied.

**Edge cases**

- A positive difference means the books are higher.
- A record missing on one side gets the whole other side as its difference.
- Nil-rated, exempted, non-GST amounts and quantities enter neither figure.

**Formula**

taxable value difference = books taxable - portal taxable; tax difference = sum over IGST, CGST, SGST, CESS of (books - portal)

**Evidence** [gstr_1_export.py L1995–2007](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1995-L2007) `ReconcileExcel.get_row_dict`; [gstr_1_export.py L2009–2024](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2009-L2024) `ReconcileExcel.update_differences`

**Tests cited** `TestGSTReturnLog.test_a_blank_portal_amount_reconciles_and_exports`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-205"></a>

### I-GSTR1-205 · Columns of the invoice, note and consumer reconciliation sheets

`report` · trigger `called-by:ReconcileExcel.create_sheet` · applies to GSTR-1 · India-specific · confidence high

All these sheets carry match status, then the taxable value difference and the tax difference, then all books columns followed by all portal columns. Registered invoices and registered notes show document type, date, number, customer GSTIN and name first; each side then has place of supply, reverse charge, taxable value, IGST, CGST, SGST and CESS. Large-consumer invoices (document type, date, number, customer name) and unregistered notes (the same plus customer GSTIN) pair place of supply, taxable value, IGST and CESS only. Exports show document type, date, number, customer name, shipping bill number, shipping bill date and port code, and pair taxable value, IGST and CESS with no place of supply. Other consumer supplies show document type, place of supply and tax rate once, and pair taxable value and all four taxes.

**Conditions**

- The IGST-only option omits the CGST and SGST pair and keeps taxable value, IGST and CESS.

**Edge cases**

- The date number format is attached to the date column's title styling, not to its data cells.

**Evidence** [gstr_1_export.py L1491–1523](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1491-L1523) `ReconcileExcel.get_b2b_headers`; [gstr_1_export.py L1525–1575](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1525-L1575) `ReconcileExcel.get_b2cl_headers`; [gstr_1_export.py L1577–1619](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1577-L1619) `ReconcileExcel.get_exp_headers`; [gstr_1_export.py L1621–1640](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1621-L1640) `ReconcileExcel.get_b2cs_headers`; [gstr_1_export.py L1733–1765](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1733-L1765) `ReconcileExcel.get_cdnr_headers`; [gstr_1_export.py L1767–1822](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1767-L1822) `ReconcileExcel.get_cdnur_headers`; [gstr_1_export.py L2054–2060](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2054-L2060) `ReconcileExcel.get_common_compare_columns`; [gstr_1_export.py L2062–2125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2062-L2125) `ReconcileExcel.get_amount_field_columns`; [gstr_1_export.py L2081–2100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2081-L2100) `ReconcileExcel.get_amount_field_columns.get_cgst_sgst_columns`; [gstr_1_export.py L2127–2158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2127-L2158) `ReconcileExcel.get_tax_details_columns`; [gstr_1_export.py L2028–2052](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2028-L2052) `ReconcileExcel.get_tax_difference_columns`

---

<a id="i-gstr1-206"></a>

### I-GSTR1-206 · Columns of the nil, document, HSN and advance reconciliation sheets

`report` · trigger `called-by:ReconcileExcel.create_sheet` · applies to GSTR-1 · India-specific · confidence high

The nil sheet shows document type, match status and both difference columns, then for books and then for the portal the nil-rated, exempted, non-GST and taxable amounts. The documents sheet shows document type and match status, then per side serial from, serial to, total count and cancelled count; it has no difference columns, draft count or net issued column. The HSN sheet shows HSN code, description, unit, tax rate, match status and both differences, then per side quantity, taxable value, IGST, CGST, SGST and CESS. The advances received and advances adjusted sheets share one layout: place of supply, match status, both differences and the paired taxable value and four taxes.

**Edge cases**

- The advance sheets have no tax rate column, so two rows of the same place with different rates cannot be told apart by their labels.

**Evidence** [gstr_1_export.py L1642–1731](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1642-L1731) `ReconcileExcel.get_nil_headers`; [gstr_1_export.py L1824–1929](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1824-L1929) `ReconcileExcel.get_doc_issue_headers`; [gstr_1_export.py L1931–1978](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1931-L1978) `ReconcileExcel.get_hsn_headers`; [gstr_1_export.py L1980–1993](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L1980-L1993) `ReconcileExcel.get_at_headers`; [gstr_1_export.py L2102–2125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2102-L2125) `ReconcileExcel.get_amount_field_columns`

---

<a id="i-gstr1-207"></a>

### I-GSTR1-207 · Authorise JSON and select its baseline

`permission` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

Check company registration access against GST Return Log and export permission on GSTR-1. Parse a nonempty section string as JSON. When `is_gstr1_api_enabled` is false for the registration always include uploaded rows and never request deletions. Load raw books from the period log and overlay the removed aggregate mapping before filtering.

**Conditions**

- Both `include_uploaded` and `delete_missing` default false when the API is enabled. An empty section string means all sections.
- The GST Return Log registration guard must pass for this company. Its company-resolution and read checks follow [I-GSTR1-121](/kb/rules/i-gstr1-1/#i-gstr1-121).

**Settings**

- GST Settings: the GSTR-1 API counts as enabled for a registration only when the production API is enabled, `enable_gstr_1_api` is on and the registration has valid Returns credentials; otherwise the caller's upload and deletion choices are overridden.

**Refused when**

- An inaccessible registration or absent export permission denies JSON generation.

**Evidence** [gstr_1_export.py L2218–2241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2218-L2241) `get_gstr_1_json`; [gst_settings.py L441–463](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L441-L463) `GSTSettings.is_gstr1_api_enabled`

---

<a id="i-gstr1-208"></a>

### I-GSTR1-208 · Bypass the unreachable legacy HSN check

`validation` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

Skip upload-status processing for nil, split and legacy HSN, issued documents, quarterly side lists and rounding differences. The subsequent legacy HSN validation tests a subtype already skipped, so this path cannot actually enforce presence of HSN codes.

**Conditions**

- The skipped set already contains the legacy HSN subtype.

**Refused when**

- The unreachable branch would reject an empty HSN code and request codes on every invoice. No input reaching this loop can activate it.

**Edge cases**

- Because those sections are skipped, their records are sent whatever upload status they carry.

**Porting notes**

- Preserve the distinction between declared validation and reachable behaviour.

**Evidence** [gstr_1_export.py L2243–2266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2243-L2266) `get_gstr_1_json`; [gstr1.py L362–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L362-L365) `<module>`

---

<a id="i-gstr1-209"></a>

### I-GSTR1-209 · Choose uploaded and missing records

`state` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

Inclusion of uploaded records and deletion of portal-only records both default to off. When the GSTR-1 API is disabled for the GSTIN, inclusion is forced on and deletion off. For every section that is neither skipped ([I-GSTR1-208](/kb/rules/i-gstr1-2/#i-gstr1-208)) nor a text value, each key is judged by its record, or by the first record when it holds a list. A record without upload status stays. An `Uploaded` key is removed unless inclusion is on. A `Missing in Books` record gets the flag D when deletion is on, else its key is removed. Other statuses stay. Keys are removed after the traversal.

**Conditions**

- Only sections eligible under [I-GSTR1-208](/kb/rules/i-gstr1-2/#i-gstr1-208) enter this step. Other statuses remain in the payload.

**Steps**

1. Inspect the first record associated with each eligible key.
2. Collect the keys to exclude and mark retained deletion requests.
3. Delete collected keys after traversal.

**Edge cases**

- The whole key is kept or removed on the strength of its first record.
- The flag and removals apply only to the copy read for this request; the stored books are not changed.

**Evidence** [gstr_1_export.py L2224–2235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2224-L2235) `get_gstr_1_json`; [gstr_1_export.py L2240–2253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2240-L2253) `get_gstr_1_json`; [gstr_1_export.py L2268–2291](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2268-L2291) `get_gstr_1_json`

**Tests cited** `TestFlag.test_survives_to_the_portal_when_the_export_sets_it`, `TestFlag.test_absent_when_not_set`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-210"></a>

### I-GSTR1-210 · Return the cleaned JSON envelope

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_1.gstr_1_export.get_gstr_1_json` · applies to GSTR-1 · India-specific · confidence high

Normalise the remaining data, translate it to portal format and recursively remove blank dictionary values as in [I-GSTR1-057](/kb/rules/i-gstr1-1/#i-gstr1-057). Apply any requested section filter to this converted result. Return the government filename with JSON extension and an object holding GSTIN, period under `fp` and the surviving sections.

**Conditions**

- The identity fields remain even for a filter matching nothing.

**Edge cases**

- If the log has no stored books file the method fails with an unhandled error, since it reads books without generating them.
- Blank removal drops dictionary entries only; list elements are kept even when they become empty.

**Evidence** [gstr_1_export.py L2293–2308](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2293-L2308) `get_gstr_1_json`; [steps.py L114–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L114-L122) `strip_empty`; [steps.py L125–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L125-L126) `is_blank`; [gstr_1_export.py L2171–2177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2171-L2177) `_get_gov_filename`; [gstr_1_export.py L2237–2241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2237-L2241) `get_gstr_1_json`; [gst_return_log.py L64–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L64-L72) `GSTReturnLog.get_json_for`

**Tests cited** `TestGSTR1Export.test_returns_all_sections_when_section_is_none`, `TestGSTR1Export.test_returns_matching_section`, `TestGSTR1Export.test_returns_multiple_matching_sections`, `TestGSTR1Export.test_returns_empty_for_unknown_section`, `TestGSTR1Export.test_filename_no_sections`, `TestGSTR1Export.test_filename_no_sections_explicit_none`

---

<a id="i-gstr1-211"></a>

### I-GSTR1-211 · Initialise the workspace and browser API switch

`defaulting` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

On setup the GSTR-1 form loads its assets, builds the tab manager, sets company to the user's default Company, runs the company handler and fills the period defaults; filing preference is made read-only when the browser API check passes, and setup is then marked complete. On every refresh ordinary saving is disabled, the preference refresh control is added when the API check passes and the action buttons are rebuilt. Without loaded data the status indicator is cleared; with data an empty filing preference is filled from the response and the indicator is drawn.

**Conditions**

- The browser checks the general API switch, a settings secret or boot configuration flag, production mode and the return switch. It does not check registration credentials here.

**Settings**

- GST Settings `enable_api` and `enable_gstr_1_api` must be true, `sandbox_mode` false and `api_secret` or boot `ic_api_enabled_from_conf` truthy.

**Evidence** [gstr_1.js L107–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L107-L122) `<module>`; [gstr_1.js L224–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L224-L243) `<module>`; [gstr_1.js L2670–2672](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2670-L2672) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-gstr1-212"></a>

### I-GSTR1-212 · Populate the registration selector

`defaulting` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Changing the company clears the loaded results. With no company nothing more happens. Otherwise the browser asks for the distinct GSTINs set on Addresses linked to the Company, excluding Input Service Distributor (ISD) addresses; the Company's own default GSTIN is put first if it is set, not already listed and the Company is not itself ISD. There is no All option, and the first returned GSTIN is selected. A change of company GSTIN clears the results again and re-reads the saved filing preference, which happens only when month, year and GSTIN are all filled; a false response sets Monthly ([I-GSTR1-214](/kb/rules/i-gstr1-2/#i-gstr1-214)).

**Conditions**

- No company stops after clearing results. The server checks access to the Company document.
- The caller excludes ISD registrations and does not request an All option.

**Refused when**

- Missing Company permission blocks the registration lookup.

**Porting notes**

- The address query supplies no explicit order and an empty result leaves no first option.

**Evidence** [gstr_1.js L195–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L195-L206) `<module>`; [set_gstin_options.js L3–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/components/set_gstin_options.js#L3-L16) `<module>`; [utils.js L144–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L144-L148) `<module>`; [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `get_gstin_list`; [gstr_1.js L2678–2689](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2678-L2689) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-213"></a>

### I-GSTR1-213 · Default and restrict the period

`defaulting` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Using the framework’s current date, offer years in descending order from the user’s current year through 2017. Initialise year from the previous month. On setup and year change offer January through the current month in the current year, July through December in 2017 and all months otherwise. Select the penultimate available current-year month when possible, otherwise the last option.

**Conditions**

- An empty year defaults to the current year. Current year takes precedence over the 2017 rule. January as the sole current-year option selects January.
- The month or quarter selector only ever offers month names, also for quarterly filers; no quarter labels are offered.

**Evidence** [gstr_1.js L217–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L217-L220) `<module>`; [gstr_1.js L2691–2725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2691-L2725) `<module>`; [gstr_1.js L2791–2794](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2791-L2794) `<module>`; [utils.js L604–616](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L604-L616) `<module>`; [utils.js L636–642](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L636-L642) `<module>`; [utils.js L36–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L36-L49) `<module>`

---

<a id="i-gstr1-214"></a>

### I-GSTR1-214 · Clear stale selections and reload preference

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Changes to company, registration, month, year or preference remove the balance display, clear populated controller data and status, clear the form’s GST data and refresh. Registration and month changes read the log preference with Monthly fallback. Year changes rebuild month options. A nil checkbox change just rerenders actions.

**Conditions**

- Read the stored preference only with a populated month, year and GSTIN.

**Evidence** [gstr_1.js L195–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L195-L222) `<module>`; [gstr_1.js L2678–2689](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2678-L2689) `<module>`; [gstr_1.js L2727–2739](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2727-L2739) `<module>`; [gstr_1.js L2691–2725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2691-L2725) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-215"></a>

### I-GSTR1-215 · Refresh filing frequency from the portal

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

On refresh attach a control to the disabled preference display. When clicked, convert the month name to its one-based number padded to two digits, append the year and request updated preference for the GSTIN. If unchanged alert and stop. Otherwise advise regeneration and set the returned preference.

**Conditions**

- Requires browser API access and an existing disabled preference wrapper.

**Edge cases**

- Setting a different preference triggers the preference change handler, which clears the loaded return data, so the user has to generate again.

**Evidence** [gstr_1.js L224–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L224-L229) `<module>`; [gstr_1.js L2758–2789](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2758-L2789) `<module>`; [gstr_1.js L222–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L222-L222) `<module>`; [gstr_1.js L2727–2739](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2727-L2739) `<module>`

---

<a id="i-gstr1-216"></a>

### I-GSTR1-216 · React to staleness and failure broadcasts

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

For a stale-data event (`is_not_latest_gstr1_data`) the browser converts the period to month name and year and compares GSTIN, month and year with the form. On a match it shows an orange warning that the books changed after computation and makes Generate the primary action, unless an orange form message is already shown. A missing-credentials event shows the server's message as it is. A generation-failure event shows a dialog with the GSTIN, month or quarter, year and error from the event. The last two are not filtered against the current selection.

**Conditions**

- Ignore mismatched stale events and suppress repeated warnings while an orange form message exists.

**Refused when**

- A generation failure reports the failing GSTIN, period and underlying error.
- A missing-credentials event displays the supplied warning.

**Evidence** [gstr_1.js L125–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L125-L161) `<module>`; [utils.js L78–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L78-L90) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-217"></a>

### I-GSTR1-217 · Reload a completed generation

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

When a data-prepared event arrives for the selected GSTIN, month and year, the browser shows a message linking to the Error Log if `error_log` is truthy, sets the filing preference to the event's value if it differs, and calls `generate_gstr1` with `only_books_data` true when `error_log` is neither null nor undefined. It stores the returned data and runs the loader, which does nothing without a status and otherwise copies the nil flag (`is_nil`) into the File Nil checkbox, refreshes the form, sets the controller status and rebuilds the tabs.

**Conditions**

- Events for another GSTIN, month or year are ignored.

**Refused when**

- A preparation error directs the user to its error log and falls back to books.

**Evidence** [gstr_1.js L163–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L163-L192) `<module>`; [gstr_1.js L245–256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L245-L256) `<module>`

---

<a id="i-gstr1-218"></a>

### I-GSTR1-218 · Rebuild return tabs from the snapshots

`state` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Loading data switches to the summary view and clears the filters. If there is no `filed` data, a deep copy of the books data, overlaid with its `aggregate_data`, is used as the filing preview together with the books summary. Rows of each reconciliation list get a zero-based index, the ledger balances are refreshed and nil-return availability is re-evaluated. A tab whose data is absent is hidden. In status Ready to File the books, unfiled and reconcile tabs are hidden and the filing tab is activated. The filing tab is labelled Filed with a green indicator when the status is Filed, and File with an orange indicator for any other status.

**Conditions**

- Books is the initially active tab. A missing status clears the indicator. The errors tab is hidden whenever the data has no `errors` entry.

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

`validation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

The File Nil GSTR-1 checkbox is shown only when no books summary row has a record count above zero, the status is not Filed and the filing preference qualifies; otherwise it is hidden. Monthly qualifies. For Quarterly the code requires the selected month value modulo 3 to be zero, but the selector holds month names, so the test never succeeds and a quarterly filer is never offered the nil checkbox here.

**Conditions**

- Without loaded data or with the browser API check failing, the checkbox visibility is left as it was. A missing books summary counts as having no records.

**Edge cases**

- The evident intent, to allow a quarterly nil return only in the third month of a quarter, is not achieved by the browser code.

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

**Audit** round 3 (after the re-read): faithful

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

Books residuals are reported under document total field names, rounded to the currency precision or 2. The suggestion needs Journal Entry creation rights, Output accounts and a Round Off account. From the first residual row skip taxable value, false amounts and taxes without a mapped account. Route integrated, central and state residuals to their own accounts and combined cess to the first available of regular then non-ad valorem cess. Debit positive differences and credit absolute negative differences. If their signed sum is nonzero add a balancing round-off line on the opposite side.

**Conditions**

- No tax rows means no dialog. A strictly zero signed sum needs no balancing row, although a Round Off account must still exist.

**Steps**

1. Read the residual row and identify available output accounts.
2. Create tax lines from the signed differences and add their signed amounts.
3. Offset any remaining net amount on the rounding account.

**Settings**

- The `currency_precision` system default sets the residual rounding, with 2 when unset.

**Edge cases**

- The taxable residual alone cannot produce a tax line.

**Formula**

Round-off debit = magnitude of a negative included sum. Round-off credit = positive included sum. The client does no further rounding.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Output tax account for a positive residual, or round-off for a negative net. | Output tax account for a negative residual, or round-off for a positive net. | Absolute included tax residual per account and absolute signed net for balancing, in account currency on submission. | Cancellation of the submitted journal exchanges debit and credit as described in I-GSTR1-250. |

**Evidence** [gstr_1.js L627–632](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L627-L632) `<module>`; [gstr_1.js L661–711](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L661-L711) `<module>`; [journal_entry.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L219) `JournalEntry.on_submit`; [journal_entry.py L1171–1219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1171-L1219) `JournalEntry.build_gl_map`; [journal_entry.py L309–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L334) `JournalEntry.on_cancel`; [general_ledger.py L728–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L846) `make_reverse_gl_entries`; [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`; [gstr_1_books_map.py L379–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L379-L394) `BooksDataMapper.update_rounding_difference`; [gstr_1_books_map.py L68–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L68-L74) `<module>`; [gstr1.py L61–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L61-L66) `<module>`; [gstr_1.py L361–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L361-L403) `get_gst_and_round_off_accounts`

**Tests cited** `TestRoundingDifferenceReport.test_reported_under_the_invoice_total_names`, `TestRoundingDifferenceReport.test_no_query_column_names_leak_through`, `TestRoundingDifferenceReport.test_every_amount_is_reported_even_when_it_did_not_move`, `TestRoundingDifferenceReport.test_the_residual_is_carried_through`, `TestRoundingDifferenceReport.test_float_dust_is_not_a_residual`, `TestRoundingDifferenceReport.test_an_amount_with_no_invoice_total_still_reports`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-227"></a>

### I-GSTR1-227 · Confirm suggested journal creation

`defaulting` · trigger `client` · applies to GSTR-1, Journal Entry · India-specific · confidence high

Show the supplied accounts with currency-formatted debit and credit. Require a posting date defaulted from the suggestion, show read-only remarks and enable automatic submission by default. On creation send the unchanged proposed rows, dialog values and form identifiers to the journal API. The server ignores the displayed remark and always writes the sales reverse-charge wording, even for a rounding entry, saves first and submits only when `auto_submit` equals 1. Navigate to the returned journal in a new tab and close the dialog.

**Conditions**

- Only the create action sends the proposal. The date field is mandatory.

**Evidence** [gstr_1.js L713–794](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L713-L794) `<module>`; [gstr_1.py L425–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L425-L440) `make_journal_entry`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-228"></a>

### I-GSTR1-228 · Show books detail and rounding losses

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

In the books tab, a Rounding Difference total row is added to the summary when the first rounding residual has a truthy value; it leaves the document count empty. The tab always offers Download Excel (by company GSTIN, month and year) and Recompute, which clears the shown results and calls `recompute_books`. Detail columns include the upload status unless the return is Filed. The other-consumer detail shows the document columns with tax rate but without buyer GSTIN and reverse charge. Advance receipts link to Payment Entry, while advance adjustments link to Sales Invoice.

**Conditions**

- The rounding row requires a residual object with a nonzero entry. All HSN variants share the same detail view.

**Evidence** [gstr_1.js L1336–1438](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1336-L1438) `<module>`; [gstr_1.js L1440–1551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1440-L1551) `<module>`

---

<a id="i-gstr1-229"></a>

### I-GSTR1-229 · Offer draft, filed and uploaded return actions

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

The filing tab is titled as a filed summary when the status is Filed and otherwise as a draft summary. It always offers the government Excel download, and the JSON download only while the status is not Filed. Only when the browser API check passes it also offers, for a Filed return, Sync with GSTN and, if there is no acknowledgement number, Mark as Unfiled; for any other status it offers Mark as Filed. The unfiled tab is titled as invoices uploaded on the portal and offers only its own Sync with GSTN, again only with API access. Syncing first clears the shown results.

**Conditions**

- The empty filing view distinguishes an intended nil return from a completed nil filing using the nil flag and Filed status.

**Edge cases**

- An empty filing view with `is_nil` set says a Nil return was filed when the status is Filed, and that a Nil return is being filed otherwise; without `is_nil` the default no-data text applies.

**Evidence** [gstr_1.js L1554–1610](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1554-L1610) `<module>`; [gstr_1.js L1906–1926](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1906-L1926) `<module>`; [gstr_1.js L1673–1676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1673-L1676) `<module>`; [gstr_1.js L1915–1926](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1915-L1926) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-230"></a>

### I-GSTR1-230 · Share saved section choices between downloads

`defaulting` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

Offer registered, large consumer, exports, other consumer, nil, both note categories, receipts, adjustments, HSN, issued documents and operators in that order; their stored codes are `b2b`, `b2cl`, `exp`, `b2cs`, `nil`, `cdnr`, `cdnur`, `at`, `txpd`, `hsn`, `doc_issue` and `supeco`. Precheck the saved subset or all when unset or malformed. A selection count equal to the options count means unrestricted. Save the actual list or all options for unrestricted downloads as JSON both locally and through the preference endpoint.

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

**Audit** round 1 (before the re-read): faithful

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

Mark as Filed clears the view and calls `mark_as_filed` without force. If the answer says the portal does not list the return as filed (`is_listed_on_portal` is false), the user is asked whether to mark it anyway: yes repeats the call with force, no regenerates the data. A failed request also regenerates. Otherwise any returned data is stored, the loader runs and the journal suggestions start. Manual undo (Mark as Unfiled) asks for confirmation first; the Back to Upload button enters the same routine without asking. After the pending-action guard it sends the filters with `force` set when the pending-action marker equals undefined under loose comparison, then clears the view and regenerates.

**Conditions**

- No response ends manual marking. Rejecting the undo confirmation or declining a pending-action override leaves the return alone.

**Edge cases**

- The marker is either unset or null whenever this call is made (an override in the pending-action guard first clears it to null), so `force` is effectively always true and unfinished requests on the log are ignored ([I-GSTR1-182](/kb/rules/i-gstr1-2/#i-gstr1-182)).

**Evidence** [gstr_1.js L1751–1778](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1751-L1778) `<module>`; [gstr_1.js L2424–2443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2424-L2443) `<module>`; [gstr_1.js L2578–2602](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2578-L2602) `<module>`; [gstr_1.js L2620–2627](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2620-L2627) `<module>`

---

<a id="i-gstr1-234"></a>

### I-GSTR1-234 · Inspect differences interactively

`report` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

The reconcile tab is titled Books vs Filed when the status is Filed and Books vs Unfiled otherwise, with a subtitle saying only differences are listed, and offers an Excel download by GSTIN, month and year. Its eye button opens a comparison of one row, found by category and the assigned index, labelled with the filing tab's columns. Customer name, invoice number (linked to Sales Invoice), invoice type and match status appear as a header when present; the table compares Books with GSTR-1 for every other column except document number, document type, description, customer name and match status. Taxable value, the four taxes and document value are formatted as currency. A missing or zero books amount shows a dash, while a missing portal amount shows zero in currency. When both sides have keys, each portal key whose value is not strictly equal to the books value (except `description`) is highlighted.

**Conditions**

- Highlighting requires both sides to have at least one key. Keys present only in the books are never examined.

**Evidence** [gstr_1.js L1928–1983](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L1928-L1983) `<module>`; [gstr_1.js L433–444](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L433-L444) `<module>`; [gstr_1.js L2054–2124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2054-L2124) `<module>`; [gstr_1_detail_comparision.html L31–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_detail_comparision.html#L31-L83) `<module>`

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

**Audit** round 1 (before the re-read): faithful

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

**Edge cases**

- A PAN typed in lower case or with surrounding spaces passes validation but is sent as typed.
- The service response to the code request is not inspected: the OTP and acknowledgement fields are enabled once the call resolves.

**Evidence** [gstr_1.js L2167–2206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2167-L2206) `<module>`; [utils.js L401–415](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L401-L415) `<module>`; [regex_constants.js L22–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L22-L22) `<module>`; [gst_api_handler.js L80–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gst_api_handler.js#L80-L89) `<module>`

---

<a id="i-gstr1-238"></a>

### I-GSTR1-238 · Send or resend the verification code

`automation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

After a code has been requested the dialog's main button becomes File and a Resend OTP button is added. File sends the action `file` with the PAN captured at the code request and the trimmed OTP through the common action dispatcher, then immediately re-enables the action buttons. Resend requests another R1 code with that PAN and GSTIN. The dialog's mandatory check treats only null or blank values as missing, and an unticked checkbox has the value 0, so File is accepted even when the filing confirmation box is not ticked; an empty OTP is refused.

**Conditions**

- The updated actions are installed with the PAN used to obtain the code.

**Refused when**

- Pressing File with an empty mandatory PAN or OTP shows a missing-values message and sends nothing.

**Edge cases**

- The confirmation checkbox is marked mandatory but is not effectively enforced.

**Evidence** [gstr_1.js L2285–2299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2285-L2299) `<module>`; [gstr_1.js L2445–2458](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2445-L2458) `<module>`; [gstr_1.js L2168–2185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2168-L2185) `<module>`; [gstr_1.js L2197–2203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2197-L2203) `<module>`; [dialog.js L264–272](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/dialog.js#L264-L272) `<module>`; [field_group.js L146–182](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/field_group.js#L146-L182) `<module>`; [datatype.js L31–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/datatype.js#L31-L33) `<module>`; [check.js L29–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/controls/check.js#L29-L31) `<module>`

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

**Edge cases**

- Any other error code just closes the dialog: the browser shows no message of its own for it.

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

**Edge cases**

- The code prompt is a static dialog with a close button; if it is closed without submitting, the waiting request is never retried or rejected.

**Evidence** [gstr_1.js L2333–2358](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2333-L2358) `<module>`; [gst_api_handler.js L4–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gst_api_handler.js#L4-L78) `<module>`; [gst_api_handler.js L92–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/gst_api_handler.js#L92-L109) `<module>`

---

<a id="i-gstr1-241"></a>

### I-GSTR1-241 · Confirm drafts before upload

`validation` · trigger `client` · applies to GSTR-1 · India-specific · confidence high

After the pending-action check inspect issued ranges for any draft count greater than zero. If present require confirmation of draft exclusion. Otherwise upload immediately. Any nonempty server message collection on the response leads directly to the proceed action, otherwise start upload polling.

**Conditions**

- Cancellation of the confirmation or blocking pending-action check skips upload. A missing range list counts as no drafts.

**Refused when**

- A positive draft count pauses upload and warns the user that drafts will be omitted.

**Evidence** [gstr_1.js L2360–2389](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.js#L2360-L2389) `<module>`

**Audit** round 1 (before the re-read): faithful

---
