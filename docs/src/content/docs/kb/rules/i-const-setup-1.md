---
title: "I-CONST-SETUP: rules 001 to 120"
description: "Rule catalogue for GST constants, custom fields, setup and shared utilities, part 1 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 5 for [GST constants, custom fields, setup and shared utilities](/kb/india-gst/i-const-setup/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-const-setup-001"></a>

### I-CONST-SETUP-001 · State from jurisdiction code

`defaulting` · trigger `called-by:get_place_of_supply, Turnover Record validation and upsert, and print templates (jinja method)` · applies to GST transactions · India-specific · confidence high

Convert the input to text and zero-fill it on the left to width two. Return the first matching state by code in [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002), or no value if none matches. The domestic state subset removes only Other Countries.

**Evidence** [__init__.py L69–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L76) `get_state`; [__init__.py L101–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L142) `<module>`

---

<a id="i-const-setup-002"></a>

### I-CONST-SETUP-002 · Place of supply choices

`data-model` · trigger `called-by:get_place_of_supply_options (custom field definitions at import time; validate_place_of_supply)` · applies to GST transactions · India-specific · confidence high

Form each option as code, hyphen and state. With `as_list` true return this order, otherwise return the options sorted as strings and separated by newlines. The ordered choices are 35-Andaman and Nicobar Islands, 37-Andhra Pradesh, 12-Arunachal Pradesh, 18-Assam, 10-Bihar, 04-Chandigarh, 22-Chhattisgarh, 26-Dadra and Nagar Haveli and Daman and Diu, 07-Delhi, 30-Goa, 24-Gujarat, 06-Haryana, 02-Himachal Pradesh, 01-Jammu and Kashmir, 20-Jharkhand, 29-Karnataka, 32-Kerala, 38-Ladakh, 31-Lakshadweep Islands, 23-Madhya Pradesh, 27-Maharashtra, 14-Manipur, 17-Meghalaya, 15-Mizoram, 13-Nagaland, 21-Odisha, 96-Other Countries, 97-Other Territory, 34-Puducherry, 03-Punjab, 08-Rajasthan, 11-Sikkim, 33-Tamil Nadu, 36-Telangana, 16-Tripura, 09-Uttar Pradesh, 05-Uttarakhand, 19-West Bengal. The newline form supplies the choices of the `place_of_supply` custom fields. The place of supply check of a transaction requests the list form and treats a value outside it as invalid.

**Conditions**

- The list flag defaults to false.

**Evidence** [__init__.py L1065–1074](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1065-L1074) `get_place_of_supply_options`; [__init__.py L101–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L142) `<module>`; [custom_fields.py L144–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L144-L150) `<module>`; [transaction.py L578–583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L578-L583) `validate_place_of_supply`

---

<a id="i-const-setup-003"></a>

### I-CONST-SETUP-003 · Authorized document loading

`permission` · trigger `called-by:e-Invoice and e-Waybill actions, e-Waybill Log printing and refresh, GSTR 3B report loading, Stock Entry and Asset Movement onload` · applies to GST transactions · confidence high

Load the named record of the supplied type, check the requested permission (read by default), then run its load hook and return the record.

**Conditions**

- The record must pass the permission check before its hook runs.

**Refused when**

- A denied permission stops loading with the framework access error.

**Edge cases**

- Callers ask for the permission that matches the action, for example submit for generation, cancel for cancellation, print for viewing a log and write when attaching a print.

**Evidence** [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `load_doc`; [e_invoice.py L145–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L145-L145) `<module>`; [e_waybill.py L783–783](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L783-L783) `<module>`; [e_waybill.py L896–896](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L896-L896) `<module>`; [e_waybill_log.py L25–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L25-L26) `<module>`

---

<a id="i-const-setup-004"></a>

### I-CONST-SETUP-004 · Change detection

`state` · trigger `called-by:Sales Invoice and transaction after-submit validations and e-Invoice status update after submit` · applies to GST transactions · confidence high

Keep proposed field names in input order only where metadata defines the field and the document reports a changed value. Ignore unknown or unchanged fields.

**Conditions**

- The single-field predicate tests existence before asking about changes.

**Edge cases**

- A document with no before-save copy, such as a new one, reports every defined field as changed. Date, datetime and duration values are converted to the earlier type before comparison.

**Evidence** [__init__.py L88–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L88-L89) `has_changed`; [__init__.py L92–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L92-L93) `get_changed_fields`; [document.py L954–973](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L954-L973) `Document.has_value_changed`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-005"></a>

### I-CONST-SETUP-005 · Merge transient form information

`state` · trigger `called-by:log_e_invoice and log_and_process_e_waybill` · applies to GST transactions · confidence high

Create and attach a fresh onload map if missing or empty. Assign the supplied value directly at a missing or false key, otherwise update the existing mapping in place with incoming entries.

**Conditions**

- Only truthy existing entries are merged.

**Evidence** [__init__.py L96–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L96-L106) `update_onload`

---

<a id="i-const-setup-006"></a>

### I-CONST-SETUP-006 · When portal work should wait

`automation` · trigger `called-by:run_after_response_or_enqueue, e-Invoice generation and e-Waybill generation (portal_is_busy), and reply-routing helpers (is_response_pending)` · applies to GST transactions · India-specific · confidence high

A response is pending only inside a request before the `in_after_response` flag is set. Only then report busy if the shared slow flag is set or an outstanding web call qualifies under [I-CONST-SETUP-008](/kb/rules/i-const-setup-1/#i-const-setup-008). Workers without a request and post-response processing report free.

**Conditions**

- Check the outstanding calls only if the pending response has no slow flag.

**Evidence** [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `is_response_pending`; [__init__.py L114–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L114-L119) `portal_is_busy`; [__init__.py L1341–1344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1341-L1344) `is_portal_slow`; [__init__.py L1379–1389](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1379-L1389) `has_slow_inflight_call`; [__init__.py L1280–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1280-L1299) `<module>`

**Tests cited** `TestPortalBusy.test_healthy_portal_is_not_busy`, `TestPortalBusy.test_slow_portal_is_busy`, `TestPortalBusy.test_slow_inflight_call_is_busy`, `TestPortalBusy.test_worker_is_never_busy`, `TestPortalBusy.test_not_busy_once_the_response_is_out`

---

<a id="i-const-setup-007"></a>

### I-CONST-SETUP-007 · Track a web call

`state` · trigger `called-by:_make_request (every portal API call)` · applies to GST transactions · India-specific · confidence high

When tracking is enabled by default and a request exists, add a generated 10-character member to the site-prefixed `gst_inflight` sorted set using epoch seconds as score. Always attempt removal on exit, including exceptional exits. Suppress Redis errors independently on entry and exit. The portal request code wraps each HTTP call and passes the API class flag `FAIL_FAST_IF_SERVER_DOWN` as the enabling choice. Sandbox mode is not considered here.

**Conditions**

- Disabled tracking or no request leaves the call untracked.

**Evidence** [__init__.py L1361–1376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1361-L1376) `track_inflight`; [__init__.py L1355–1357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1355-L1357) `get_inflight_key`; [__init__.py L1293–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1293-L1299) `<module>`; [base.py L186–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L186-L194) `BaseAPI._make_request`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-008"></a>

### I-CONST-SETUP-008 · Slow live call window

`calculation` · trigger `called-by:portal_is_busy` · applies to GST transactions · India-specific · confidence high

In the site set remove scores from zero through current epoch seconds minus 60 inclusive. Count remaining scores from zero through now minus 5 inclusive using the same instant. Return true for a positive count and false on Redis failure or zero count.

**Conditions**

- Only the current site’s set of in-flight calls is examined; sandbox operation makes no difference.

**Edge cases**

- An entry left behind by a killed worker is removed by this check once it is 60 seconds old.

**Formula**

5 seconds ≤ elapsed time &lt; 60 seconds.

**Evidence** [__init__.py L1379–1389](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1379-L1389) `has_slow_inflight_call`; [__init__.py L1355–1357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1355-L1357) `get_inflight_key`; [__init__.py L1293–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1293-L1299) `<module>`; [__init__.py L113–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L113-L119) `portal_is_busy`

---

<a id="i-const-setup-009"></a>

### I-CONST-SETUP-009 · Shared slowness flag

`state` · trigger `called-by:portal_is_busy (read); _make_request (mark)` · applies to GST transactions · India-specific · confidence high

Marking slow writes true under `gst_portal_slow` for 600 seconds across sites and portals. Clearing deletes this key. Read it as a boolean with expiration and without a local cache.

**Conditions**

- The flag reroutes work while set.

**Edge cases**

- No caller of the clearing function `clear_portal_slow` was found in the application, so the flag ends by expiry.

**Evidence** [__init__.py L1341–1344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1341-L1344) `is_portal_slow`; [__init__.py L1347–1348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1347-L1348) `mark_portal_slow`; [__init__.py L1351–1352](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1351-L1352) `clear_portal_slow`; [__init__.py L1288–1292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1288-L1292) `<module>`; [__init__.py L113–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L113-L119) `portal_is_busy`; [base.py L196–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L196-L198) `BaseAPI._make_request`

**Tests cited** `TestPortalBusy.test_slow_portal_is_busy`

---

<a id="i-const-setup-010"></a>

### I-CONST-SETUP-010 · Outages by portal

`state` · trigger `called-by:check_server_status, generate_e_invoice and generate_e_waybill (read); _make_request (mark); retry_e_invoice_e_waybill_generation (clear)` · applies to GST transactions · India-specific · confidence high

Append a colon and the API name to `gst_server_down`. Marking writes shared true for 60 seconds and clearing removes the keys of all supplied names. Read the expiring shared value directly as a boolean each time except that sandbox outside tests always reports up. The general request gate reads the flag only for API classes with `FAIL_FAST_IF_SERVER_DOWN`; e-Invoice and e-Waybill generation read it directly, for the API name they are about to use.

**Conditions**

- Bypass reads only when `sandbox_mode` is on and `in_test` is false.

**Settings**

- GST Settings `sandbox_mode` suppresses outage reads outside tests.

**Evidence** [__init__.py L1319–1328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1319-L1328) `is_server_down`; [__init__.py L1331–1334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1331-L1334) `mark_server_down`; [__init__.py L1337–1338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1337-L1338) `clear_server_down`; [__init__.py L1314–1316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1314-L1316) `get_server_down_key`; [__init__.py L1280–1287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1280-L1287) `<module>`; [base.py L309–313](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L309-L313) `BaseAPI.check_server_status`; [e_invoice.py L171–173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L171-L173) `generate_e_invoice`; [e_waybill.py L203–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L203-L204) `_generate_e_waybill`

---

<a id="i-const-setup-011"></a>

### I-CONST-SETUP-011 · Reject an unavailable portal

`validation` · trigger `called-by:check_server_status, generate_e_invoice, generate_e_waybill` · applies to GST transactions · India-specific · confidence high

A caller invoking this refusal always raises GSPServerError with a server outage heading and advises waiting before trying again. Inside e-Invoice and e-Waybill generation this refusal is caught at once by the handler for server errors, so the user does not receive a failed request: the outcome is that of [I-CONST-SETUP-018](/kb/rules/i-const-setup-1/#i-const-setup-018) and [I-CONST-SETUP-019](/kb/rules/i-const-setup-1/#i-const-setup-019).

**Refused when**

- The portal is unavailable or responding slowly and the user must retry later.

**Evidence** [__init__.py L1306–1311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1306-L1311) `throw_server_down`; [__init__.py L1302–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1302-L1303) `server_down_message`; [e_invoice.py L171–173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L171-L173) `generate_e_invoice`; [e_invoice.py L225–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L225-L227) `generate_e_invoice`; [e_waybill.py L282–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L282-L284) `_generate_e_waybill`

---

<a id="i-const-setup-012"></a>

### I-CONST-SETUP-012 · Submit a portal job

`automation` · trigger `called-by:run_after_response_or_enqueue, and generate_e_invoice or _generate_e_waybill when the portal is busy` · applies to GST transactions · India-specific · confidence high

Enqueue `run_or_report_failure` after transaction commit with the action, reference type and name, failure text and extra arguments. Use the gst queue if listed in queue timeouts, otherwise short. Only AJAX callers get an immediate background-work alert.

**Conditions**

- The local `is_ajax` flag defaults to false and controls the alert alone.

**Evidence** [__init__.py L122–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L122-L140) `enqueue_portal_action`; [__init__.py L1392–1394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1392-L1394) `gst_queue`

**Tests cited** `TestPortalRouting.test_dedicated_queue_when_the_bench_has_one`, `TestPortalRouting.test_desk_user_is_told_it_was_queued`, `TestPortalRouting.test_no_queued_message_outside_the_desk`

---

<a id="i-const-setup-013"></a>

### I-CONST-SETUP-013 · Route deferred portal actions

`automation` · trigger `called-by:Sales Invoice on_submit, auto e-Invoice generation, e-Waybill/e-Invoice cancellation, e-Waybill logging and before_cancel` · applies to GST transactions · India-specific · confidence high

Non-AJAX calls and busy portal requests take the queue path of [I-CONST-SETUP-012](/kb/rules/i-const-setup-1/#i-const-setup-012). For other AJAX calls register a commit callback to schedule `run_or_report_failure` after the response, passing reference identity and action arguments. Set `in_after_response` during execution and reset to false even on failure.

**Conditions**

- Missing `is_ajax` counts as false. A rollback before commit prevents dispatch.
- Without a request or under framework tests the response scheduler calls back immediately at commit.

**Steps**

1. Check the request channel and portal load.
2. For the queued path dispatch under [I-CONST-SETUP-012](/kb/rules/i-const-setup-1/#i-const-setup-012) and stop.
3. For the remaining calls register the response action at commit and bracket its execution with the response flag.

**Edge cases**

- Without a request or under framework tests the response scheduler calls back immediately at commit.

**Evidence** [__init__.py L143–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L143-L163) `run_after_response_or_enqueue`; [__init__.py L153–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L153-L161) `run_after_response_or_enqueue.run`; [utils.py L220–239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L220-L239) `<module>`

**Tests cited** `TestPortalRouting.test_desk_healthy_runs_after_response`, `TestPortalRouting.test_desk_slow_portal_goes_to_queue`, `TestPortalRouting.test_desk_slow_inflight_call_goes_to_queue`, `TestPortalRouting.test_outside_desk_goes_to_queue`, `TestEWaybill.test_portal_cancel_is_deferred_to_after_commit`, `TestEWaybill.test_portal_cancel_is_enqueued_outside_the_desk`

---

<a id="i-const-setup-014"></a>

### I-CONST-SETUP-014 · Complete or report an action

`automation` · trigger `background job from enqueue_portal_action, after-response callback, or bulk e-Invoice and e-Waybill generation` · applies to GST transactions · India-specific · confidence high

Call the action with the supplied keyword arguments. Catch exceptions, log the traceback and failure title against the reference, reload that document and issue a red alert through [I-CONST-SETUP-015](/kb/rules/i-const-setup-1/#i-const-setup-015). Always call the commit helper, which commits unless `in_test` is true.

**Conditions**

- Only a failed action generates the error and alert.

**Porting notes**

- No rollback is requested by this wrapper. Partial writes can be committed.

**Evidence** [__init__.py L166–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L186) `run_or_report_failure`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `commit`

---

<a id="i-const-setup-015"></a>

### I-CONST-SETUP-015 · Route user feedback

`automation` · trigger `called-by:run_or_report_failure, handle_server_errors and the e-Invoice and e-Waybill portal actions` · applies to GST transactions · India-specific · confidence high

Outside bulk generation send the message with optional title, indicator and alert (off by default), enabling realtime delivery only without a pending response. Without a document stop here. Otherwise even in bulk, send the document through [I-CONST-SETUP-016](/kb/rules/i-const-setup-1/#i-const-setup-016) when a request still awaits a response and [I-CONST-SETUP-017](/kb/rules/i-const-setup-1/#i-const-setup-017) otherwise.

**Conditions**

- A request with `in_after_response` set is no longer pending. Bulk mode suppresses individual messages.

**Evidence** [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `notify_user`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `is_response_pending`

---

<a id="i-const-setup-016"></a>

### I-CONST-SETUP-016 · Include updated records in the reply

`permission` · trigger `called-by:notify_user, e-Waybill Log print and refresh, and e-Waybill actions that reply with the document` · applies to GST transactions · India-specific · confidence high

Only for a pending request whose response does not already include the record, apply field read permissions, append it and populate document information in that order. Otherwise leave the response alone.

**Conditions**

- The request must exist and `in_after_response` must be false.

**Evidence** [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `send_updated_doc`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `is_response_pending`

---

<a id="i-const-setup-017"></a>

### I-CONST-SETUP-017 · Refresh an open form

`automation` · trigger `called-by:notify_user and _rollback_and_set_status` · applies to GST transactions · India-specific · confidence high

Outside bulk generation run the load hook if onload data is false or absent, apply field read permissions and collect document information. Publish `ic_doc_sync` after commit to the session user with the record dictionary and response metadata. Always call the record update notifier, including in bulk.

**Conditions**

- Only `in_bulk_generation` suppresses the targeted synchronization.

**Evidence** [__init__.py L206–221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L206-L221) `publish_doc_update`

---

<a id="i-const-setup-018"></a>

### I-CONST-SETUP-018 · Decide whether generation can retry

`state` · trigger `called-by:handle_server_errors` · applies to GST transactions · India-specific · confidence high

Remove only the last message if it signals an exception. Allow automatic retries for any e-Invoice or any Sales Invoice when retry is enabled and either sandbox is off or tests are running. In that case persist `is_retry_einv_ewb_generation_pending` as 1 without changing the modification timestamp and announce retries every 5 minutes. Otherwise leave the pending flag alone and advise a later manual attempt. The handler is reached for `GSPServerError` and for its subclasses, so a gateway timeout (`GatewayTimeoutError`) and an account limit error (`GSPLimitExceededError`) follow the same path. Generation then returns without raising, even when the caller asked for errors to be thrown.

**Conditions**

- The retry gate combines document scope, `enable_retry_einv_ewb_generation` and the `sandbox_mode` exception for `in_test`.

**Settings**

- GST Settings `enable_retry_einv_ewb_generation` enables retry subject to `sandbox_mode`.

**Evidence** [__init__.py L1397–1417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1397-L1417) `handle_server_errors`; [__init__.py L1302–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1302-L1303) `server_down_message`; [e_invoice.py L225–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L225-L227) `generate_e_invoice`; [e_waybill.py L282–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L282-L284) `_generate_e_waybill`; [exceptions.py L9–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/exceptions.py#L9-L17) `GSPLimitExceededError`

**Tests cited** `TestServerErrorFeedback.test_sales_invoice_gets_status_and_retry_message`, `TestServerErrorFeedback.test_other_doctypes_are_told_too`, `TestServerErrorFeedback.test_retry_disabled_fails_the_document`

---

<a id="i-const-setup-019"></a>

### I-CONST-SETUP-019 · Persist outage status

`state` · trigger `called-by:handle_server_errors` · applies to GST transactions · India-specific · confidence high

Choose `einvoice_status` for an e-Invoice and `e_waybill_status` otherwise. Only if the field exists write Auto-Retry for eligible attempts under [I-CONST-SETUP-018](/kb/rules/i-const-setup-1/#i-const-setup-018) or Failed for others and save a version. In either case invoke user notification with the document and a yellow indicator. Exact gateway timeout and provider server exception types select corresponding headings, other types have no mapped heading. The message is shown to the user unless a bulk generation is running (`in_bulk_generation`), and is sent in real time only when no response is still pending. The updated document is then pushed to the user.

**Conditions**

- Eligibility requires an e-Invoice or Sales Invoice, enabled retry and either tests or non-sandbox operation. Metadata gates only the write.

**Settings**

- GST Settings `enable_retry_einv_ewb_generation` and `sandbox_mode` gate eligibility.

**Edge cases**

- An account limit error has no mapped title, because the title is chosen by the exact exception type.

**Evidence** [__init__.py L1401–1428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1401-L1428) `handle_server_errors`; [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `notify_user`

**Tests cited** `TestServerErrorFeedback.test_sales_invoice_gets_status_and_retry_message`, `TestServerErrorFeedback.test_other_doctypes_are_told_too`, `TestServerErrorFeedback.test_retry_disabled_fails_the_document`

---

<a id="i-const-setup-020"></a>

### I-CONST-SETUP-020 · Party registrations

`permission` · trigger `api:india_compliance.gst_india.utils.get_gstin_list; also journal entry validation, reconciliation tool, GST balance report and GSTIN pickers` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

Check permission against the named party, defaulting the type to Company. Fetch distinct nonempty GSTINs from addresses linked by type and name without an explicit order or limit. When `exclude_isd` is true discard addresses categorized Input Service Distributor. Prepend the party master GSTIN only if present, absent from the results and not itself excluded by the same category rule.

**Conditions**

- Exclusion defaults off. Existing matches keep their position.

**Refused when**

- A failed party permission check denies the lookup.

**Evidence** [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `get_gstin_list`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-021"></a>

### I-CONST-SETUP-021 · Resolve a registration to a party

`permission` · trigger `api:india_compliance.gst_india.utils.get_party_for_gstin` · applies to Supplier, Company, Customer · India-specific · confidence high

Cache per request and require type read permission, defaulting to Supplier. Return nothing for empty input. Prefer a direct party GSTIN match, otherwise join Address names to Dynamic Link parents, matching registration and linked type, and return the first linked name or nothing.

**Conditions**

- The fallback limits results to one without explicit ordering or parent type filtering.

**Refused when**

- Missing read access to the requested type prevents resolution.

**Evidence** [__init__.py L272–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L272-L296) `get_party_for_gstin`

---

<a id="i-const-setup-022"></a>

### I-CONST-SETUP-022 · Company scope

`permission` · trigger `called-by:validate_company_gstin_access, validate_gstin_permission, reconciliation detail copy and GST balance report` · applies to GST transactions · India-specific · confidence high

Allow an empty company immediately. Otherwise construct a local unsaved record for that company and test the requested permission on its type. Defaults are read, GST Inward Supply and throwing on denial. With throw disabled return the boolean even for denial.

**Conditions**

- Only a supplied company is checked.

**Refused when**

- A failed check with throw enabled denies access and identifies the company.

**Evidence** [__init__.py L299–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L312) `validate_company_access`

**Tests cited** `TestGstinPermission.test_restricted_user_scoped_to_own_company`, `TestGstinPermission.test_applicable_for_scopes_check_to_its_doctype`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-023"></a>

### I-CONST-SETUP-023 · Registration access

`permission` · trigger `called-by:validate_gstin_permission, GSTR-1 mark filed or unfiled, and reconciliation file GSTIN check` · applies to GST transactions · India-specific · confidence high

Skip blank input and All. Resolve other values against Company by [I-CONST-SETUP-021](/kb/rules/i-const-setup-1/#i-const-setup-021), then require read access by [I-CONST-SETUP-022](/kb/rules/i-const-setup-1/#i-const-setup-022) for the supplied type or GST Inward Supply by default.

**Conditions**

- A specific registration must resolve before checking access.

**Refused when**

- An unlinked GSTIN stops the request as an invalid company registration.
- Missing Company read permission or denied company scope prevents access.

**Evidence** [__init__.py L315–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L315-L327) `validate_company_gstin_access`

**Tests cited** `TestGstinPermission.test_restricted_user_scoped_to_own_company`, `TestGstinPermission.test_applicable_for_scopes_check_to_its_doctype`

---

<a id="i-const-setup-024"></a>

### I-CONST-SETUP-024 · Select the protected parameter

`permission` · trigger `decorator applied to whitelisted GSTR-1, IMS, return export, reconciliation, return download, ITC period and GSTIN lookups` · applies to GST transactions · India-specific · confidence high

Support direct decoration or a deferred decorator with a document type override. Inspect the signature once and prefer `company_gstin` to gstin. Default a false type override to GST Inward Supply.

**Conditions**

- A decorated method must explicitly declare a supported parameter.

**Refused when**

- If neither parameter exists, reject decoration with a value error identifying the method and required parameter choices.

**Evidence** [__init__.py L330–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L330-L348) `validate_gstin_permission`

**Tests cited** `TestGstinPermission.test_decorator_requires_gstin_parameter`, `TestGstinPermission.test_decorator_honours_doctype_override`

---

<a id="i-const-setup-025"></a>

### I-CONST-SETUP-025 · Authorize a protected call

`permission` · trigger `on each call of a method decorated with validate_gstin_permission` · applies to GST transactions · India-specific · confidence high

Partially bind positional and named arguments without filling defaults. Both checks run against the decorator's document type (`resolved_doctype`), which is GST Inward Supply unless the decorator was given a `doctype` override ([I-CONST-SETUP-024](/kb/rules/i-const-setup-1/#i-const-setup-024)). For All, take `company` from the arguments or the bound instance, then enforce [I-CONST-SETUP-022](/kb/rules/i-const-setup-1/#i-const-setup-022) for that company with that document type and the default read permission. For other values apply [I-CONST-SETUP-023](/kb/rules/i-const-setup-1/#i-const-setup-023), including its blank bypass, passing the same document type. Only then return the original method result with arguments unchanged.

**Conditions**

- All requires a truthy company even for bound methods.

**Refused when**

- All without a company fails with a permission error explaining the required scope.
- A specific unlinked registration or denied access fails the corresponding scope check.

**Evidence** [__init__.py L351–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L351-L366) `validate_gstin_permission.wrapper`; [__init__.py L348–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L348-L348) `validate_gstin_permission`

**Tests cited** `TestGstinPermission.test_decorator_gates_the_method`, `TestGstinPermission.test_all_sentinel_validates_company_argument`, `TestGstinPermission.test_all_sentinel_resolves_company_from_bound_method`, `TestGstinPermission.test_all_sentinel_fails_closed_without_company`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-const-setup-026"></a>

### I-CONST-SETUP-026 · Preferred party contact

`permission` · trigger `api:india_compliance.gst_india.utils.get_party_contact_details` · applies to Contact, Supplier · India-specific · confidence high

Require type read permission even before checking party, defaulting to Supplier. For a supplied party find one Contact linked by type and name with primary or billing flag set. Order by primary descending then billing descending. Check that contact’s permission and return name, full name, email, mobile, phone, designation and department under the contact-prefixed person, display, email, mobile, phone, designation and department keys. Missing party or match yields nothing.

**Conditions**

- Only primary or billing contacts qualify.

**Refused when**

- Denied party type or individual contact permission blocks the details.

**Evidence** [__init__.py L372–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L372-L376) `get_party_contact_details`; [__init__.py L15–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L15-L19) `<module>`; [party.py L1196–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1196-L1221) `<module>`; [contact.py L394–406](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/contact/contact.py#L394-L406) `<module>`

---

<a id="i-const-setup-027"></a>

### I-CONST-SETUP-027 · Normalize a registration

`validation` · trigger `called-by:party and address validate, supplier and transporter checks, turnover record, e-document address data, GSTIN lookup, setup wizard and party forms` · applies to GST transactions · India-specific · confidence high

Return nothing for false input. Otherwise uppercase then trim, require 15 characters and apply [I-CONST-SETUP-028](/kb/rules/i-const-setup-1/#i-const-setup-028) unless `is_transporter_id` is true. Use the supplied label or GSTIN in diagnostics.

**Conditions**

- The transporter flag defaults off and skips only the check digit.

**Refused when**

- Wrong normalized length stops processing and reports the expected size and supplied value.

**Evidence** [__init__.py L379–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L379-L406) `validate_gstin`

---

<a id="i-const-setup-028"></a>

### I-CONST-SETUP-028 · Registration check character

`calculation` · trigger `called-by:validate_gstin and the GSTIN record check-digit test` · applies to GST transactions · India-specific · confidence high

Use the ordered alphabet of decimal digits then uppercase English letters and let its size be M. For all characters except the last, moving left to right, multiply the zero-based alphabet position by alternating factors one and two starting with one. For each product add its floor quotient and nonnegative remainder on division by M to a running total initially zero. Require the last character at the computed index.

**Conditions**

- The input needs a last character. An unknown character contributes position minus one before multiplication.

**Steps**

1. Separate the final check character.
2. Accumulate the quotient and remainder contributions using alternating factors.
3. Compare the final character to the alphabet entry at the expected index.

**Refused when**

- A mismatched check character rejects the labeled identifier and prompts correction.

**Edge cases**

- The input needs a last character. An unknown character contributes position minus one before multiplication.

**Formula**

Expected index = (M − (total mod M)) mod M.

**Evidence** [__init__.py L558–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L558-L577) `validate_gstin_check_digit`

---

<a id="i-const-setup-029"></a>

### I-CONST-SETUP-029 · Collector registration gate

`validation` · trigger `called-by:validate_gstin` · applies to GST transactions · India-specific · confidence high

After the optional check digit test, require the Tax Collector format of [I-CONST-SETUP-030](/kb/rules/i-const-setup-1/#i-const-setup-030) only when `is_tcs_gstin` is true. Return the normalized registration if all requested checks pass.

**Conditions**

- The collector check also applies to transporter input when selected.
- The collector and transporter flags both default to false.

**Refused when**

- A collector mismatch rejects the e-commerce operator registration for incorrect structure.

**Evidence** [__init__.py L405–414](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L405-L414) `validate_gstin`; [__init__.py L1461–1462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1461-L1462) `<module>`; [__init__.py L379–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L379-L385) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-030"></a>

### I-CONST-SETUP-030 · Registration grammars

`data-model` · trigger `module constants used by validate_gst_category, guess_gst_category and validate_gstin` · applies to GST transactions · India-specific · confidence high

Read digits as ASCII decimal, letters as uppercase English and mixed characters as either. Registered Regular, Registered Composition, SEZ, Deemed Export and Input Service Distributor accept two digits, five letters, four digits, one letter, a nonzero mixed character, one of Z, nonzero digits, A, B or D through J, then a mixed character. They also accept the government form of two digits, four letters, five digits, letter, digit, Z and digit. Tax Collector uses the first form with C replacing its penultimate choice. Tax Deductor uses two digits, four letters, mixed character, four digits, letter, nonzero mixed character, D and mixed character. Overseas and UIN use [I-CONST-SETUP-031](/kb/rules/i-const-setup-1/#i-const-setup-031). The separate `GSTIN_FORMAT` pattern uses the first form with Z only and lacks end anchors.

**Evidence** [__init__.py L1449–1476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1449-L1476) `<module>`; [__init__.py L457–458](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L457-L458) `is_oidar_gstin`

---

<a id="i-const-setup-031"></a>

### I-CONST-SETUP-031 · International identifiers

`validation` · trigger `module constants used by category checks, guess_gst_category and OIDAR sales validation` · applies to GST transactions · India-specific · confidence high

Require four digits, three uppercase English letters and five digits followed by NR for nonresident, OS for OIDAR or UN or ON for UIN holders, then one uppercase English letter or digit. OIDAR additionally requires the first two digits to both be nine. Overseas accepts either nonresident or OIDAR. The OIDAR predicate matches only the latter.

**Conditions**

- The patterns anchor both ends and use ASCII classes.

**Evidence** [__init__.py L1455–1460](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1455-L1460) `<module>`; [__init__.py L457–458](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L457-L458) `is_oidar_gstin`

**Tests cited** `TestUtils.test_is_oidar_gstin`

---

<a id="i-const-setup-032"></a>

### I-CONST-SETUP-032 · Category without registration

`validation` · trigger `called-by:address and party validate, transaction validate, after-submit address sync and custom transaction validation` · applies to GST transactions · India-specific · confidence high

If the registration is false, allow only Unregistered and Overseas and end the check. A supplied identifier goes to [I-CONST-SETUP-033](/kb/rules/i-const-setup-1/#i-const-setup-033).

**Conditions**

- No GSTIN is available.

**Refused when**

- Any other category without registration is rejected with both permissible choices.

**Evidence** [__init__.py L417–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L417-L433) `validate_gst_category`

---

<a id="i-const-setup-033"></a>

### I-CONST-SETUP-033 · Category with registration

`validation` · trigger `called-by:address and party validate, transaction validate, after-submit address sync and custom transaction validation` · applies to GST transactions · India-specific · confidence high

Reject Unregistered for a supplied GSTIN. Otherwise match the category grammar in [I-CONST-SETUP-030](/kb/rules/i-const-setup-1/#i-const-setup-030) and [I-CONST-SETUP-031](/kb/rules/i-const-setup-1/#i-const-setup-031) against the value as passed. A category absent from the map lacks a matcher and can fail at runtime.

**Conditions**

- The caller supplies a GSTIN.

**Refused when**

- Unregistered conflicts with an existing identifier.
- Failure to match the selected category prompts correction of the registration or category.

**Evidence** [__init__.py L435–450](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L435-L450) `validate_gst_category`; [__init__.py L1466–1476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1466-L1476) `<module>`

---

<a id="i-const-setup-034"></a>

### I-CONST-SETUP-034 · Extract PAN

`calculation` · trigger `called-by:party validate_pan and Address on_update propagation` · applies to GST transactions · India-specific · confidence high

Take the substring after the first two characters up to but excluding zero-based index 12. Return it only when it matches five uppercase English letters, four ASCII digits and one uppercase English letter. Otherwise return an empty string without inspecting the remaining registration characters.

**Conditions**

- The substring itself must match the whole PAN pattern.

**Formula**

PAN candidate = characters three through twelve inclusive. 

**Evidence** [__init__.py L453–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L453-L454) `is_valid_pan`; [__init__.py L461–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L461-L462) `get_pan_from_gstin`; [__init__.py L1478–1478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1478-L1478) `<module>`

**Tests cited** `TestUtils.test_get_pan_from_gstin`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-035"></a>

### I-CONST-SETUP-035 · Postal code syntax

`validation` · trigger `called-by:Address validate and e-document missing-address-field check` · applies to Address · India-specific · confidence high

Skip addresses outside India and false postal codes. Otherwise require six ASCII digits starting with a nonzero digit before any state check. Unmapped states need no further validation.

**Conditions**

- The country must equal India and pincode must be present.

**Refused when**

- An invalid code triggers a linked address error explaining length and leading digit.

**Evidence** [__init__.py L465–485](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L465-L485) `validate_pincode`; [__init__.py L1479–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1479-L1479) `<module>`

---

<a id="i-const-setup-036"></a>

### I-CONST-SETUP-036 · Postal prefix by state

`validation` · trigger `called-by:Address validate and e-document missing-address-field check` · applies to Address · India-specific · confidence high

For a mapped Indian address passing [I-CONST-SETUP-035](/kb/rules/i-const-setup-1/#i-const-setup-035) take the first three digits as an integer. Accept any inclusive interval listed for that state, treating a single pair as one interval. Jammu and Kashmir accepts 180–194. Himachal Pradesh accepts 171–177. Punjab accepts 140–160. Chandigarh accepts 140 or 160. Uttarakhand accepts 244–263. Haryana accepts 121–136. Delhi accepts 110. Rajasthan accepts 301–345. Uttar Pradesh accepts 201–285. Bihar accepts 800–855. Sikkim accepts 737. Arunachal Pradesh accepts 790–792. Nagaland accepts 797–798. Manipur accepts 795. Mizoram accepts 796. Tripura accepts 799. Meghalaya accepts 793–794. Assam accepts 781–788. West Bengal accepts 700–743. Jharkhand accepts 813–835. Odisha accepts 751–770. Chhattisgarh accepts 490–497. Madhya Pradesh accepts 450–488. Gujarat accepts 360–396. Dadra and Nagar Haveli and Daman and Diu accepts 362 or 396. Maharashtra accepts 400–445. Karnataka accepts 560–591. Goa accepts 403. Lakshadweep Islands accepts 682. Kerala accepts 670–695. Tamil Nadu accepts 600–643. Puducherry accepts 533 or 605 or 607 or 609 or 673. Andaman and Nicobar Islands accepts 744. Andhra Pradesh accepts 500–535. Telangana accepts 500–509 or 518 or 533. Ladakh accepts 180 or 181 or 184 or 190–191 or 194.

**Conditions**

- Skip states with no mapping.

**Refused when**

- No matching interval rejects the code, identifies state and code and points to e-Invoice master codes. Omit the address link when unsaved.

**Evidence** [__init__.py L484–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L484-L510) `validate_pincode`; [__init__.py L201–239](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L201-L239) `<module>`; [__init__.py L1527–1527](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1527-L1527) `<module>`

**Tests cited** `TestUtils.test_validate_pincode`

---

<a id="i-const-setup-037"></a>

### I-CONST-SETUP-037 · Infer status without registration

`defaulting` · trigger `called-by:party and address category selection, setup wizard, quick entry and party forms` · applies to GST transactions · India-specific · confidence high

With no registration choose Overseas if the supplied country differs from India, or if country is missing and the existing category is Overseas. Otherwise choose Unregistered.

**Conditions**

- This fallback requires a false GSTIN.

**Evidence** [__init__.py L513–521](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L513-L521) `guess_gst_category`

---

<a id="i-const-setup-038"></a>

### I-CONST-SETUP-038 · Infer status from registration

`defaulting` · trigger `called-by:party and address category selection, setup wizard, quick entry and party forms` · applies to GST transactions · India-specific · confidence high

With a GSTIN use [I-CONST-SETUP-030](/kb/rules/i-const-setup-1/#i-const-setup-030) in order, returning Tax Deductor then Tax Collector on first match. For registered matches preserve Registered Regular, Registered Composition, SEZ, Deemed Export or Input Service Distributor and replace other choices by Registered Regular. Next try UIN Holders, then OIDAR and Overseas, returning Overseas for either of the last two. Default unmatched values to Registered Regular.

**Conditions**

- Country does not override a present registration.

**Evidence** [__init__.py L523–551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L523-L551) `guess_gst_category`; [__init__.py L1466–1476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1466-L1476) `<module>`

**Tests cited** `TestUtils.test_guess_gst_category_for_oidar`

---

<a id="i-const-setup-039"></a>

### I-CONST-SETUP-039 · Foreign and overseas scope

`calculation` · trigger `called-by:transaction export and overseas checks, e-Invoice supply type and the transaction form` · applies to GST transactions · India-specific · confidence high

A foreign transaction needs both Overseas category and place 96-Other Countries. SEZ always counts as overseas. For Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice and Payment Entry other categories count as overseas only under the foreign test. Elsewhere Overseas category alone suffices.

**Conditions**

- Document variants read the type where needed, `gst_category` and `place_of_supply`.

**Formula**

Overseas = SEZ or (Overseas category and (outside the listed types or foreign place)).

**Evidence** [__init__.py L584–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L584-L591) `is_overseas_transaction`; [__init__.py L608–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L608-L609) `is_foreign_transaction`; [__init__.py L580–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L581) `is_overseas_doc`; [__init__.py L604–605](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L605) `is_foreign_doc`; [__init__.py L1488–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1489) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

---

<a id="i-const-setup-040"></a>

### I-CONST-SETUP-040 · Ship-to rollout

`validation` · trigger `called-by:e-Invoice and e-Waybill party address data builders` · applies to GST transactions · India-specific · confidence high

Use supplied settings or cached GST Settings. In sandbox enable the distinct ship-to GSTIN requirement for e-Invoice and e-Waybill immediately. Otherwise enable it when the current Asia/Kolkata date reaches or exceeds 2099-12-31 and leave it off earlier.

**Conditions**

- Production uses current Indian time, independent of posting date.

**Settings**

- GST Settings `sandbox_mode` bypasses the date gate.

**Porting notes**

- The production date is a deliberate placeholder: the requirement is on hold with no revised date, so only sandbox mode turns it on.

**Evidence** [__init__.py L594–601](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L594-L601) `is_ship_to_gstin_applicable`; [__init__.py L6–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L11) `<module>`; [__init__.py L943–953](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L943-L953) `as_ist`; [__init__.py L8–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L8-L11) `<module>`

**Tests cited** `TestUtils.test_is_ship_to_gstin_applicable_rolls_over_in_ist`

---

<a id="i-const-setup-041"></a>

### I-CONST-SETUP-041 · Import classification

`calculation` · trigger `called-by:are_goods_supplied` · applies to GST transactions · India-specific · confidence high

Goods exist when any item has a nonempty `gst_hsn_code` outside prefix 99 and qty unequal to zero, including negative quantities. Goods with Overseas or SEZ category are goods imports. Without such goods only Overseas is a service import, including empty item lists. For the transaction predicate additionally require Material Request, Supplier Quotation, Purchase Order, Purchase Receipt or Purchase Invoice. The goods test is also used by the e-Waybill applicability check of a Sales Invoice, where a document without goods is never applicable.

**Conditions**

- The standalone goods and service tests do not require a purchase type.

**Edge cases**

- A line whose `qty` is empty counts as a quantity unequal to zero.

**Formula**

Import transaction = listed purchase type and (goods import or service import).

**Evidence** [__init__.py L1077–1082](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1077-L1082) `are_goods_supplied`; [__init__.py L612–613](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L612-L613) `is_import_of_goods`; [__init__.py L616–625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L616-L625) `is_import_of_services`; [__init__.py L628–629](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L628-L629) `is_import_transaction`; [__init__.py L91–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L92) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [get_item_details.py L42–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L42-L48) `<module>`; [sales_invoice.py L168–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L168-L180) `is_e_waybill_applicable`

---

<a id="i-const-setup-042"></a>

### I-CONST-SETUP-042 · Available code lengths

`calculation` · trigger `called-by:GST HSN Code validation, transaction HSN validation and get_hsn_code_list` · applies to GST transactions · India-specific · confidence high

Read cached GST Settings and return `validate_hsn_code` alongside the ascending subset of lengths 4, 6 and 8 at least as large as `min_hsn_digits`. Convert the minimum directly to integer, retry through floating point truncation toward zero and use zero for missing or unconvertible values.

**Conditions**

- Compute the length list even if validation is disabled.

**Settings**

- GST Settings `min_hsn_digits` narrows the choices.

**Formula**

Allowed lengths = configured candidates ≥ integer minimum.

**Evidence** [__init__.py L632–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L632-L643) `get_hsn_settings`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `<module>`

---

<a id="i-const-setup-043"></a>

### I-CONST-SETUP-043 · Public HSN search

`integration` · trigger `api:india_compliance.gst_india.utils.get_hsn_code_list, from the item HSN field query` · applies to GST HSN Code · India-specific · confidence high

Without a permission check select GST HSN Code names as both value and label with description, ascending by name. Apply [I-CONST-SETUP-042](/kb/rules/i-const-setup-1/#i-const-setup-042) lengths only when validation is enabled and the list is nonempty. For truthy txt use SQL pattern matching against name prefix or description substring. Apply an integer limit defaulting to 20 with the conversion of [I-CONST-SETUP-042](/kb/rules/i-const-setup-1/#i-const-setup-042) and return dictionaries.

**Conditions**

- An empty allowed set removes the length filter. Blank search leaves all qualifying rows.

**Settings**

- GST Settings `validate_hsn_code` gates length filtering.

**Evidence** [__init__.py L647–665](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L647-L665) `get_hsn_code_list`; [data.py L1183–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1183-L1192) `<module>`

---

<a id="i-const-setup-044"></a>

### I-CONST-SETUP-044 · Sales destination

`defaulting` · trigger `called-by:transaction before_validate and validate, GST detail lookup, source state code and custom transaction validation` · applies to GST transactions · India-specific · confidence high

For Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice and Payment Entry, use [I-CONST-SETUP-045](/kb/rules/i-const-setup-1/#i-const-setup-045) for Overseas. Otherwise begin with `customer_address`. Only outside Payment Entry with Shipping Address basis and `shipping_address_name` use that address and its stored GSTIN. Prefer this registration to `billing_address_gstin`. Without either, use the selected address’s `gst_state_number` and `gst_state` joined by a hyphen if both exist. Otherwise derive from customer registration or failing that `company_gstin` by [I-CONST-SETUP-046](/kb/rules/i-const-setup-1/#i-const-setup-046).

**Conditions**

- Use the selected address state only without a customer GSTIN.

**Steps**

1. Check the overseas branch first.
2. Choose the address and determine whether its registration overrides billing.
3. Try the address state when the customer registration is missing, then use the registration fallback.

**Settings**

- Accounts Settings `determine_address_tax_category_from` selects the shipping branch.

**Evidence** [__init__.py L668–709](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L668-L709) `get_place_of_supply`; [__init__.py L729–735](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L729-L735) `get_place_of_supply`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

---

<a id="i-const-setup-045"></a>

### I-CONST-SETUP-045 · Overseas destination

`defaulting` · trigger `called-by:get_place_of_supply` · applies to GST transactions · India-specific · confidence high

Default to 96-Other Countries. Only if `shipping_address_name` exists fetch its country, `gst_state_number` and `gst_state`. For India with a state number return that number followed by a hyphen and the state, without separately requiring a state name.

**Conditions**

- No shipping address, a foreign country or missing number leaves the default unchanged.

**Evidence** [__init__.py L738–760](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L738-L760) `get_overseas_place_of_supply`

---

<a id="i-const-setup-046"></a>

### I-CONST-SETUP-046 · Movement and purchase destination

`defaulting` · trigger `called-by:get_place_of_supply, including subcontracting stock entry mapping` · applies to GST transactions · India-specific · confidence high

For Stock Entry and Asset Movement without `bill_to_gstin`, prefer the `bill_to_address` state number and state joined by a hyphen when the address and both values exist. Otherwise take `bill_to_gstin` then `bill_from_gstin`. For remaining types outside [I-CONST-SETUP-044](/kb/rules/i-const-setup-1/#i-const-setup-044) including purchases and subcontracting orders and receipts take `company_gstin` then `supplier_gstin`. For any registration-based path join its first two characters to the state resolved by [I-CONST-SETUP-001](/kb/rules/i-const-setup-1/#i-const-setup-001) with a hyphen. Missing registration or unknown state yields nothing.

**Conditions**

- Only the first truthy registration is tried.

**Evidence** [__init__.py L711–735](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L711-L735) `get_place_of_supply`; [__init__.py L1490–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1490-L1496) `<module>`; [__init__.py L69–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L76) `get_state`

---

<a id="i-const-setup-047"></a>

### I-CONST-SETUP-047 · Company accounts by role

`validation` · trigger `called-by:GSTR-1, GSTR-3B, Bill of Entry, ISD, item tax template, subcontracting and transaction account lookups` · applies to GST Account · India-specific · confidence high

Require company even for nonthrowing calls. In cached GST Settings return the first `gst_accounts` row matching both company and `account_type` as a map of `cgst_account`, `sgst_account`, `igst_account`, `cess_account` and `cess_non_advol_account`, retaining blanks. If absent return an empty map for Sales Reverse Charge with sales reverse charge disabled or whenever throw is false.

**Conditions**

- The throw argument defaults true. Role suppression applies only after the search.

**Settings**

- GST Settings `enable_reverse_charge_in_sales` controls the missing sales reverse charge exception.

**Refused when**

- A missing company prompts company selection.
- Other absent matches with throw enabled raise a missing-record error identifying company, role and settings.

**Evidence** [__init__.py L785–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L815) `get_gst_accounts_by_type`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`

---

<a id="i-const-setup-048"></a>

### I-CONST-SETUP-048 · Account list by component

`validation` · trigger `no caller inside the India Compliance app` · applies to GST Account · India-specific · confidence high

Require company, lowercase the supplied component and append the suffix _account. Accept only the five field names in [I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047). Append each populated value from the company’s cached settings rows in order, retaining duplicates and ignoring role. Return an empty list if company rows exist but none supplies a value, or if none exists and throw is off.

**Conditions**

- The throw argument defaults true and affects only missing configuration.

**Refused when**

- Missing company prompts selection.
- An unsupported component fails as invalid tax type.
- Without company rows and with throwing enabled report unavailable accounts for the company and component.

**Edge cases**

- Nothing in this app calls this lookup; it remains available to extensions.

**Evidence** [__init__.py L818–856](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L818-L856) `get_gst_accounts_by_tax_type`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`

---

<a id="i-const-setup-049"></a>

### I-CONST-SETUP-049 · Escape query account names

`integration` · trigger `called-by:GSTR-1 data query (get_escaped_name only)` · applies to GST transactions · India-specific · confidence high

Fetch the company role map under [I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047) passing through throw, default true. Replace every percent sign in each name by two percent signs and return the modified map. A false name becomes null and other names remain unchanged.

**Conditions**

- Lookup must succeed before escaping.

**Refused when**

- The company and role errors of [I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047) propagate.

**Edge cases**

- The map-escaping wrapper has no caller in this app; the GSTR-1 query calls the single-name escape directly.

**Evidence** [__init__.py L763–769](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L763-L769) `get_escaped_gst_accounts`; [__init__.py L772–782](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L772-L782) `get_escaped_name`

---

<a id="i-const-setup-050"></a>

### I-CONST-SETUP-050 · Template tax accounts

`integration` · trigger `called-by:get_gst_account_by_item_tax_template` · applies to Item Tax Template · India-specific · confidence high

Cache by request the list of `tax_type` values from all Item Tax Template Detail rows whose parent is the requested template. No additional filter, explicit sort or limit applies.

**Evidence** [__init__.py L859–865](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L859-L865) `get_gst_account_by_item_tax_template`

---

<a id="i-const-setup-051"></a>

### I-CONST-SETUP-051 · Account to tax component index

`data-model` · trigger `called-by:journal entry, transaction and ISD tax type tagging and post-install patches` · applies to GST Account · India-specific · confidence high

Walk all companies’ cached `gst_accounts` in row order and the fields in [I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047) order. Skip empty accounts. Remove the final eight characters of each field name and append _rcm when `account_type` ends in Reverse Charge or _refund when it ends in Refund. Store this component under the account name, replacing earlier matches.

**Conditions**

- Missing roles add no suffix.

**Evidence** [__init__.py L868–894](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L868-L894) `get_gst_account_gst_tax_type_map`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`

---

<a id="i-const-setup-052"></a>

### I-CONST-SETUP-052 · All configured account names

`integration` · trigger `api:india_compliance.gst_india.utils.get_all_gst_accounts; also round-off, payment reversal, GL entry, tax validation and GST balance report` · applies to GST Account · India-specific · confidence high

Require company but perform no permission check. Scan cached GST Settings rows for that company and append populated accounts in [I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047) field order per row, keeping duplicates. No matches yield an empty list.

**Conditions**

- Company is mandatory.

**Refused when**

- Missing company blocks lookup and prompts selection.

**Evidence** [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `get_all_gst_accounts`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`

---

<a id="i-const-setup-053"></a>

### I-CONST-SETUP-053 · Indian timestamp to site time

`calculation` · trigger `called-by:parse_datetime` · applies to GST transactions · India-specific · confidence high

Return nothing for false input. Parse using the date parser with `day_first` false by default. On an Asia/Kolkata site remove timezone metadata directly. Else localize the parsed wall time in Asia/Kolkata, convert to the site zone and strip zone metadata.

**Conditions**

- The throw flag defaults true and governs parsing alone.

**Refused when**

- Parsing exceptions propagate unchanged unless throw is false, which returns nothing. An already aware timestamp can fail localization outside that catch.

**Formula**

Site time = Indian wall time shifted by the site offset minus the Indian offset at that instant.

**Evidence** [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `parse_datetime`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`

---

<a id="i-const-setup-054"></a>

### I-CONST-SETUP-054 · Site timestamp to Indian time

`calculation` · trigger `called-by:as_ist` · applies to GST transactions · India-specific · confidence high

Use current site time for null, retain datetimes and time deltas, combine dates with midnight and try ISO then general parsing for strings. A flagged invalid date returns null from the parser. Return the parsed object directly on an Asia/Kolkata site. Otherwise localize as site time, shift to Asia/Kolkata and remove zone metadata.

**Conditions**

- Other zones require a naive datetime. Lists and tuples go to the datetime constructor as a single argument.

**Edge cases**

- On a site outside Asia/Kolkata, a string judged invalid yields no datetime and the zone conversion that follows then fails.

**Formula**

Indian time = site wall time plus Indian offset minus site offset at that instant.

**Evidence** [__init__.py L943–953](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L943-L953) `as_ist`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [data.py L151–185](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L185) `<module>`

---

<a id="i-const-setup-055"></a>

### I-CONST-SETUP-055 · Join display alternatives

`defaulting` · trigger `called-by:join_list_with_custom_separators` · applies to GST transactions · confidence high

Return nothing for empty input or anything other than a list or tuple. Stringify a single member directly. Otherwise join stringified members with comma and space by default, using a space on each side of or for the final separator. Both separators can be overridden. Preserve strings, substitute empty text for null, decode bytes as UTF-8 and use normal string conversion for other values.

**Conditions**

- The last separator is used only with multiple elements.

**Edge cases**

- The last separator is used only with multiple elements.

**Evidence** [__init__.py L960–970](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L960-L970) `join_list_with_custom_separators`; [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `<module>`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `<module>`

---

<a id="i-const-setup-056"></a>

### I-CONST-SETUP-056 · Preserve tax abbreviations

`defaulting` · trigger `called-by:titlecase` · applies to GST transactions · India-specific · confidence medium

During title casing uppercase the candidate for comparison unless the `all_caps` flag is set. In that mode return words ending in IDC unchanged. Preserve SEZ, GST, CGST, SGST, IGST, CESS and HSN in uppercase. Otherwise supply no override to the title library.

**Conditions**

- The callback defaults to ordinary case handling.

**Open questions**

- Which other words does the external title library transform?

**Evidence** [__init__.py L973–974](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L973-L974) `titlecase`; [__init__.py L977–989](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L977-L989) `get_titlecase_version`; [__init__.py L13–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L13-L13) `<module>`

---

<a id="i-const-setup-057"></a>

### I-CONST-SETUP-057 · Service availability

`validation` · trigger `called-by:is_api_enabled` · applies to GST transactions · India-specific · confidence high

Use supplied settings or cached `enable_api` and `api_secret` for the basic check. Require `enable_api` and a truthy secret, preferring the settings secret to site `ic_api_secret`. The basic expression can return the secret itself. Production additionally requires `sandbox_mode` off and loads the cached document if needed. Party autofill requires production and `autofill_party_info` on the cached document.

**Conditions**

- A site secret alone cannot override disabled API access.

**Settings**

- GST Settings `enable_api` gates calls, `api_secret` takes priority, `sandbox_mode` excludes production and `autofill_party_info` enables automatic party details.

**Evidence** [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `is_api_enabled`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `can_enable_api`; [__init__.py L992–996](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L992-L996) `is_production_api_enabled`; [__init__.py L1011–1013](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1011-L1013) `is_autofill_party_info_enabled`

---

<a id="i-const-setup-058"></a>

### I-CONST-SETUP-058 · Map an ERP unit

`defaulting` · trigger `called-by:get_gst_uom, get_full_gst_uom (e-Waybill and e-Invoice data, GSTR-1, GSTR-3B and ITC-04 exports)` · applies to GST UOM Map · India-specific · confidence high

Use supplied or cached GST Settings and the first `gst_uom_map` row whose uom exactly equals the input. Return its `gst_uom` before the opening parenthesis with surrounding spaces trimmed. Otherwise uppercase the input and prefer a known key, then the first matching description, then OTH. The full representation joins the result and its description with a hyphen, rendering an unknown mapped description as None.

**Conditions**

- No uppercasing precedes the row match.

**Settings**

- GST Settings `gst_uom_map` overrides the vocabulary in [I-CONST-SETUP-059](/kb/rules/i-const-setup-1/#i-const-setup-059).

**Edge cases**

- A missing unit that matches no mapping row fails at the uppercasing step; there is no default for it.

**Evidence** [__init__.py L1025–1037](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1025-L1037) `get_gst_uom`; [__init__.py L1020–1022](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1020-L1022) `get_full_gst_uom`; [__init__.py L153–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L153-L199) `<module>`

---

<a id="i-const-setup-059"></a>

### I-CONST-SETUP-059 · Government unit vocabulary

`data-model` · trigger `called-by:metadata initialization` · applies to GST UOM Map · India-specific · confidence high

The following codes identify the corresponding unit descriptions in lookup order. BAG means BAGS. BAL means BALE. BDL means BUNDLES. BKL means BUCKLES. BOU means BILLION OF UNITS. BOX means BOX. BTL means BOTTLES. BUN means BUNCHES. CAN means CANS. CBM means CUBIC METERS. CCM means CUBIC CENTIMETERS. CMS means CENTIMETERS. CTN means CARTONS. DOZ means DOZENS. DRM means DRUMS. GGK means GREAT GROSS. GMS means GRAMMES. GRS means GROSS. GYD means GROSS YARDS. KGS means KILOGRAMS. KLR means KILOLITRE. KME means KILOMETRE. LTR means LITRES. MLT means MILILITRE. MTR means METERS. MTS means METRIC TON. NOS means NUMBERS. OTH means OTHERS. PAC means PACKS. PCS means PIECES. PRS means PAIRS. QTL means QUINTAL. ROL means ROLLS. SET means SETS. SQF means SQUARE FEET. SQM means SQUARE METERS. SQY means SQUARE YARDS. TBS means TABLETS. TGM means TEN GROSS. THD means THOUSANDS. TON means TONNES. TUB means TUBES. UGS means US GALLONS. UNT means UNITS. YDS means YARDS.

**Evidence** [__init__.py L153–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L153-L199) `<module>`

---

<a id="i-const-setup-060"></a>

### I-CONST-SETUP-060 · Government unit exchange

`integration` · trigger `called-by:uom_to_gov` · applies to GST transactions · India-specific · confidence high

For outbound input containing a hyphen with a supplied HSN beginning 99 return NA. In all other outbound and all inbound cases uppercase the unit and return only the prefix before the first hyphen if present. Without a hyphen expand a known code using [I-CONST-SETUP-059](/kb/rules/i-const-setup-1/#i-const-setup-059) with a hyphen between code and description, or return OTH-OTHERS.

**Conditions**

- A plain code on a service still follows expansion.

**Evidence** [__init__.py L1045–1050](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1045-L1050) `uom_to_gov`; [__init__.py L1040–1042](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1040-L1042) `uom_from_gov`; [__init__.py L1053–1062](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1053-L1062) `_uom`; [__init__.py L153–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L153-L199) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`

---

<a id="i-const-setup-061"></a>

### I-CONST-SETUP-061 · Foreign country code

`validation` · trigger `called-by:get_validated_country_code (e-Invoice save checks and portal address data)` · applies to Country · India-specific · confidence high

India returns no code. For every other country read code on Country and return its uppercase form only if its length is exactly two. There is no trimming or alphabet test. On saving a transaction for e-Invoice the check runs for foreign documents and for reverse charge self invoices of category Overseas, using the country of the party address.

**Conditions**

- The country must differ from India for either check.

**Refused when**

- Missing code prompts configuration using the country link and e-Invoice master list.
- Wrong uppercase length rejects the supplied code and requests a two-letter code with the same references.

**Edge cases**

- An empty or unknown country has no code and therefore raises the missing code refusal.

**Evidence** [__init__.py L1085–1116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1085-L1116) `get_validated_country_code`; [__init__.py L1527–1527](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1527-L1527) `<module>`; [e_invoice.py L662–667](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L662-L667) `validate_fields_and_set_status_for_e_invoice`

---

<a id="i-const-setup-062"></a>

### I-CONST-SETUP-062 · Standard date ranges take priority

`calculation` · trigger `called-by:get_timespan_date_range (Purchase Reconciliation Tool, Audit Trail report)` · applies to GST transactions · confidence high

Return a recognized framework range before company lookup. Yesterday, today and tomorrow repeat that date at both ends. Last 7, 14, 30 or 90 days span the date that many days ago through today. Next 7, 14 or 30 days run from today to the offset date. Last, this and next week, month, quarter or year give full calendar periods with the configured week start, default Sunday. Last or next 6 months give the two complete quarters directly before or after this quarter.

**Conditions**

- Only recognized spans short-circuit the GST extensions.

**Settings**

- System Settings determines the first weekday.

**Edge cases**

- The span names are matched exactly in lower case; the reconciliation tool lowercases its period choice before calling.

**Formula**

Relative endpoints = today and today shifted by the requested days, in chronological order.

**Evidence** [__init__.py L1119–1123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1119-L1123) `get_timespan_date_range`; [data.py L910–1006](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L910-L1006) `<module>`; [data.py L518–540](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L518-L540) `<module>`; [purchase_reconciliation_tool.py L283–285](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L283-L285) `PurchaseReconciliationTool.get_date_range`

---

<a id="i-const-setup-063"></a>

### I-CONST-SETUP-063 · Fiscal ranges

`calculation` · trigger `called-by:get_timespan_date_range` · applies to GST transactions · India-specific · confidence high

After standard ranges fail, use the supplied company or user default. For this fiscal year use today and for last fiscal year use today shifted back a year. Find the first enabled fiscal year containing that date inclusively, in cached company order. With a company include its explicit years before global years and exclude other assignments, otherwise include all, with descending start within priority. Return start and end. For this fiscal year to last month use today’s fiscal start and end at the preceding month’s last day unless the start exceeds today shifted back one month, then repeat the start.

**Conditions**

- Only the three fiscal spans perform this lookup.

**Refused when**

- No active year containing the date raises a fiscal year error with date and available company context.

**Formula**

Full interval = fiscal start through fiscal end. Partial interval ends at start when the comparison fails to reach that start.

**Evidence** [__init__.py L1125–1145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1125-L1145) `get_timespan_date_range`; [utils.py L66–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L170) `<module>`

**Tests cited** `TestUtils.test_timespan_date_range`

---

<a id="i-const-setup-064"></a>

### I-CONST-SETUP-064 · Quarter through previous month

`calculation` · trigger `called-by:get_timespan_date_range` · applies to GST transactions · India-specific · confidence high

For this quarter to last month use the first day of the current calendar quarter through the last day of the previous month. When the latter precedes the start repeat the start. Unrecognized remaining spans return nothing.

**Conditions**

- Standard and fiscal spans take priority.

**Formula**

Start month = 3 × floor((current month − 1) / 3) + 1.

**Evidence** [__init__.py L1147–1157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1147-L1157) `get_timespan_date_range`; [data.py L499–507](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L499-L507) `<module>`

**Tests cited** `TestUtils.test_timespan_date_range`

---

<a id="i-const-setup-065"></a>

### I-CONST-SETUP-065 · Merge nested return data

`calculation` · trigger `called-by:merge_dicts` · applies to GST transactions · confidence high

Mutate and return the first map over the union of keys. Keep left-only values and deep-copy right-only values. For shared keys recurse for paired maps, concatenate paired lists left first and add pairs of integers or floating values, including booleans. Otherwise preserve an old value against incoming null and deep-copy any other replacement.

**Conditions**

- Only matching container types or numeric pairs combine.

**Formula**

Combined number = left + right without rounding.

**Evidence** [__init__.py L1160–1161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1160-L1161) `merge_dicts`; [__init__.py L1192–1212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1192-L1212) `merge_dicts`

---

<a id="i-const-setup-066"></a>

### I-CONST-SETUP-066 · Read an archived response

`integration` · trigger `called-by:tar_gz_bytes_to_data` · applies to GST transactions · confidence high

Open the byte buffer as a gzip tar archive and scan names in archive order. Skip names without a lowercase .json ending and entries without an extractable stream. Read the first qualifying stream completely as UTF-8 text and return it without parsing.

**Conditions**

- The first successful read ends scanning.

**Refused when**

- If none qualifies the result variable is unset and return fails. Archive and decoding failures also propagate.

**Evidence** [__init__.py L1215–1232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1215-L1232) `tar_gz_bytes_to_data`

---

<a id="i-const-setup-067"></a>

### I-CONST-SETUP-067 · Dismiss template reminder

`state` · trigger `api:india_compliance.gst_india.utils.disable_item_tax_template_notification` · applies to GST transactions · India-specific · confidence high

On POST clear the current user’s `needs_item_tax_template_notification` default. This method does not change a site-wide setting.

**Conditions**

- The endpoint accepts POST only.

**Evidence** [__init__.py L1235–1237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1235-L1237) `disable_item_tax_template_notification`

---

<a id="i-const-setup-068"></a>

### I-CONST-SETUP-068 · Dismiss category reminder

`state` · trigger `api:india_compliance.gst_india.utils.disable_new_gst_category_notification` · applies to GST transactions · India-specific · confidence high

On POST clear the current user’s `needs_new_gst_category_notification` default. Other users’ defaults are untouched.

**Conditions**

- The endpoint accepts POST only.

**Evidence** [__init__.py L1240–1242](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1240-L1242) `disable_new_gst_category_notification`

---

<a id="i-const-setup-069"></a>

### I-CONST-SETUP-069 · GST transaction number

`validation` · trigger `called-by:validate (Sales Invoice, Purchase Invoice, ISD Distribution Invoice, custom transactions), validate_fields_and_set_status_for_e_invoice, validate_transaction; report data of GSTR-1` · applies to GST transactions · India-specific · confidence high

Read the requested field, default name, replacing false values with empty text. Accept at most 16 characters starting with a Unicode word character other than underscore, followed by ASCII letters, digits, hyphens or forward slashes only. The end anchor also permits a final newline. Return silently for valid input. Otherwise combine length then character findings with an HTML break, using a transaction name label for name or the metadata label for another field. A Sales Invoice is refused on validation. A Purchase Invoice only warns, and only when `is_reverse_charge` is set and `supplier_gstin` is empty. An ISD Distribution Invoice and the other custom transaction documents only warn. For a reverse charge self invoice the e-Invoice save checks refuse.

**Conditions**

- Throw defaults on. Disabling it prints the findings without stopping.

**Refused when**

- Throwing rejects an overlong number with the maximum length and a malformed or empty number with the permitted start and character set, reporting both when applicable.

**Edge cases**

- The GSTR-1 document summary uses the same validity test to list a document as excluded for an invalid number.

**Evidence** [__init__.py L1250–1277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1250-L1277) `validate_invoice_number`; [__init__.py L1245–1247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1245-L1247) `is_valid_invoice_number`; [__init__.py L1481–1483](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1481-L1483) `<module>`; [sales_invoice.py L61–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L61-L68) `validate`; [purchase_invoice.py L87–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L87-L88) `validate`; [isd_distribution_invoice.py L36–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L36-L39) `ISDDistributionInvoice.validate`; [custom_transaction_controller.py L135–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L135-L135) `CustomEwaybillController.validate`; [e_invoice.py L645–647](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L645-L647) `validate_fields_and_set_status_for_e_invoice`; [gstr_1_data.py L965–966](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L965-L966) `GSTR1DocumentIssuedSummary.seperate_data_by_nature_of_document`

**Tests cited** `TestEWaybill.test_invalid_doc_no_stops_before_the_portal`, `TestEWaybill.test_purchase_invoice_doc_no_is_the_bill_no`, `TestEWaybill.test_unregistered_purchase_without_bill_no_checks_the_name`

---

<a id="i-const-setup-070"></a>

### I-CONST-SETUP-070 · Month and quarter labels

`calculation` · trigger `called-by:get_period` · applies to GST transactions · India-specific · confidence high

Map full English month names January through December to calendar numbers and repeat the number as both endpoints. Accept Jan - Mar, Apr - Jun, Jul - Sep and Oct - Dec as inclusive quarter pairs. Without a truthy year return the pair or null for unknown labels. With a year use only the ending month, padded to two digits, followed by the year text. Unknown labels then fail indexing.

**Conditions**

- The month-only list omits the four quarter keys.

**Formula**

Period = padded end month concatenated with year.

**Evidence** [__init__.py L1455–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1455-L1464) `get_period`; [__init__.py L1431–1449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1431-L1449) `get_month_or_quarter_dict`; [__init__.py L1452–1452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1452-L1452) `<module>`

---

<a id="i-const-setup-071"></a>

### I-CONST-SETUP-071 · Inclusive month sequence

`calculation` · trigger `called-by:get_periods_between_dates` · applies to GST transactions · India-specific · confidence high

Convert both inputs to dates and swap reversed bounds. Starting at the first day of the earlier month, emit each month through the later month in ascending MMYYYY form. Partial and equal months count fully.

**Conditions**

- Reversal affects ordering of inputs only.

**Formula**

Count = 12 × year difference + ending month − starting month + 1.

**Evidence** [__init__.py L1467–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1467-L1479) `get_periods_between_dates`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `<module>`

**Tests cited** `TestITCClaim.test_get_periods_between_date`, `TestITCClaim.test_get_periods_between_date_reversed`, `TestITCClaim.test_get_periods_between_date_same_month`

---

<a id="i-const-setup-072"></a>

### I-CONST-SETUP-072 · Period dates and ordering

`calculation` · trigger `called-by:period_to_date` · applies to GST transactions · India-specific · confidence high

Require a nonempty six-character period for date conversion. Parse two leading month digits and remaining year as integers, form day one, then return month end only for last. Independently, chronological sorting moves the first two characters to the end without validation.

**Conditions**

- The default day is first. Numeric and date validity are left to conversion.

**Refused when**

- Missing or wrong-length period is refused with MMYYYY guidance. Invalid integer or date conversion can also fail.

**Formula**

Sort key = year text followed by month text.

**Evidence** [__init__.py L1482–1488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1482-L1488) `period_to_date`; [__init__.py L1491–1493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1491-L1493) `period_sort_key`

**Tests cited** `TestITCClaim.test_period_to_date`, `TestITCClaim.test_period_to_date_invalid`, `TestITCClaim.test_period_sort_key`

---

<a id="i-const-setup-073"></a>

### I-CONST-SETUP-073 · Dashboard links

`defaulting` · trigger `called-by:update_dashboard_with_gst_logs` · applies to GST transactions · India-specific · confidence high

Always merge the reference fields for e-Waybill Log and e-Invoice Log (`reference_name`), Integration Request (`reference_docname`) and GST Inward Supply (`link_name`). Bind both reference fields dynamically to the given type and `reference_doctype`. Only with API availability per [I-CONST-SETUP-057](/kb/rules/i-const-setup-1/#i-const-setup-057) insert the supplied log types as GST Logs at zero-based position two, appending if shorter. Return the same data.

**Conditions**

- API availability controls only section insertion.

**Evidence** [__init__.py L1496–1525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1496-L1525) `update_dashboard_with_gst_logs`

---

<a id="i-const-setup-074"></a>

### I-CONST-SETUP-074 · Movement direction and lines

`defaulting` · trigger `called-by:get_items` · applies to GST transactions · India-specific · confidence high

Use assets for Asset Movement and items otherwise, falling back to an empty list. Asset Movement is inward only for Receipt purpose. All other types use the truth value of `is_return`.

**Conditions**

- Asset Movement ignores return flags.

**Evidence** [__init__.py L1532–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1532-L1534) `get_items`; [__init__.py L1528–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1529) `get_items_fieldname`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `is_inward_transaction`

---

<a id="i-const-setup-075"></a>

### I-CONST-SETUP-075 · Self movement

`validation` · trigger `called-by:is_same_gstin_allowed` · applies to Stock Entry, Asset Movement · India-specific · confidence high

Permit identical registration numbers for all Asset Movement records and for outward Stock Entry only. Outward here means Material Transfer or Material Issue without `is_return`. Other purposes and other types fail the predicate.

**Conditions**

- Stock returns never qualify.

**Evidence** [__init__.py L1558–1564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1558-L1564) `is_same_gstin_allowed`; [__init__.py L1537–1543](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1537-L1543) `is_outward_stock_entry`

---

<a id="i-const-setup-076"></a>

### I-CONST-SETUP-076 · Alert reference

`state` · trigger `called-by:create_notification (GST Return Export completion, queued GSTR download status)` · applies to Notification Log · India-specific · confidence high

If a `request_id` finds an Integration Request, replace both reference type and name by that record. Otherwise retain the supplied reference, falling back to its type for a blank name. Insert an Alert Notification Log for the session user ignoring permissions with the supplied subject, body as `email_content` and optional link. The return export raises it only when the build took longer than `BELL_AFTER`, with a download link. The GSTR download status is queued on the long queue with the portal request identifier.

**Conditions**

- Only a successful identifier lookup overrides the requested reference.

**Evidence** [__init__.py L1567–1585](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1567-L1585) `create_notification`; [gst_return_export.py L253–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L253-L260) `generate_file`; [gstr_utils.py L204–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L204-L210) `publish_action_status_notification`

---

<a id="i-const-setup-077"></a>

### I-CONST-SETUP-077 · Large write scope

`automation` · trigger `decorator (no use found)` · applies to GST transactions · confidence high

Save the local database `auto_commit_on_many_writes` value, enable it with 1 and return the wrapped call’s result. Restore the saved value in a finalizer even if the call fails. No use of this decorator was found anywhere in the application, so no behaviour currently depends on it.

**Porting notes**

- Large operations may cross transaction boundaries.

**Evidence** [__init__.py L1588–1600](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1588-L1600) `enable_autocommit`; [__init__.py L1590–1598](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1590-L1598) `enable_autocommit.wrapper`

---

<a id="i-const-setup-078"></a>

### I-CONST-SETUP-078 · Filing address precedence

`validation` · trigger `called-by:get_company_gstin_number` · applies to Address, Company · India-specific · confidence high

When given an address, query Address by name with Company link type and supplied company as link name. Use the first returned GSTIN even if another was supplied explicitly. Never fall through to another registration after an address failure. The only caller found, the HSN-wise summary of outward supplies, passes no address, so it always takes the path of [I-CONST-SETUP-079](/kb/rules/i-const-setup-1/#i-const-setup-079).

**Conditions**

- Address is truthy.

**Refused when**

- No matching linked address rejects the company and address pairing.
- An empty first registration requires the user to populate that address.

**Evidence** [__init__.py L1603–1621](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1603-L1621) `get_company_gstin_number`; [hsn_wise_summary_of_outward_supplies.py L37–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L37-L39) `validate_filters`

---

<a id="i-const-setup-079"></a>

### I-CONST-SETUP-079 · Explicit filing registration

`validation` · trigger `called-by:get_company_gstin_number` · applies to Company · India-specific · confidence high

Without an address require a supplied GSTIN in the company list from [I-CONST-SETUP-020](/kb/rules/i-const-setup-1/#i-const-setup-020). Return it unchanged on success, with no automatic selection. Building that list first requires the user to have permission on the Company record. The list holds the distinct registrations of the addresses linked to the company, preceded by the company record’s own `gstin` when it is set and not already among them; ISD registrations are not excluded here.

**Conditions**

- Only test membership for a truthy registration.

**Refused when**

- A registration that is not in the company’s list is rejected as not belonging to the company.
- A call with neither an address nor a registration is refused and asks the user to select a company registration.
- A user without permission on the Company record is refused by the list helper.

**Evidence** [__init__.py L1623–1631](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1623-L1631) `get_company_gstin_number`; [__init__.py L236–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L236-L269) `get_gstin_list`

---

<a id="i-const-setup-080"></a>

### I-CONST-SETUP-080 · Page access

`permission` · trigger `called-by:has_permission_of_page` · applies to Page · confidence high

Load the named Page and collect Has Role entries by parent name plus custom page roles. Allow an empty combined list or any overlap with the user’s roles. On denial return false by default. For custom roles take the role rows of one Custom Role matching the page, or none on a miss. The account page declares System Manager. The methods of the India Compliance account page call it with the throw flag before reading or writing the API secret and the sign-in session.

**Conditions**

- The optional throw flag changes denial handling.

**Settings**

- The page’s role list is extended by the matching Custom Role.

**Refused when**

- With throw enabled a denied user receives a permission error naming the page.

**Evidence** [__init__.py L1634–1645](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1634-L1645) `has_permission_of_page`; [page.py L225–240](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/page/page.py#L225-L240) `<module>`; [custom_role.py L34–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/custom_role/custom_role.py#L34-L41) `<module>`; [india_compliance_account.json L10–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/india_compliance_account.json#L10-L18) `<module>`; [__init__.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L17-L19) `get_api_secret`; [__init__.py L51–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L51-L61) `get_auth_session`

---

<a id="i-const-setup-081"></a>

### I-CONST-SETUP-081 · Duplicate warning

`permission` · trigger `api:india_compliance.gst_india.utils.check_duplicate_party` · applies to Customer, Supplier, Company · India-specific · confidence high

Skip false values and types outside Customer, Supplier and Company. Require type permission then uppercase and trim. Search pan by [I-CONST-SETUP-082](/kb/rules/i-const-setup-1/#i-const-setup-082) or gstin by [I-CONST-SETUP-083](/kb/rules/i-const-setup-1/#i-const-setup-083) and ignore other fields. Only for matches display an orange advisory listing linked records and linked addresses where applicable. This warning does not block saving.

**Conditions**

- Type permission precedes field dispatch.

**Refused when**

- A type permission failure prevents duplicate lookup.

**Edge cases**

- The permission test is on the party type as a whole; the matching records are not filtered by the user’s record permissions for the address route.
- A party argument that names the record being edited keeps that record out of the matches. The browser forms decide when to call ([I-CONST-SETUP-459](/kb/rules/i-const-setup-4/#i-const-setup-459), [I-CONST-SETUP-461](/kb/rules/i-const-setup-4/#i-const-setup-461)).

**Evidence** [__init__.py L1649–1692](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1649-L1692) `check_duplicate_party`; [__init__.py L31–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L31-L31) `<module>`

---

<a id="i-const-setup-082"></a>

### I-CONST-SETUP-082 · PAN matches

`validation` · trigger `called-by:_get_duplicate_pan_party` · applies to GST transactions · India-specific · confidence high

Fetch all parties of the selected type with equal PAN. Exclude the supplied party name only when truthy. No explicit ordering, limit or address lookup applies.

**Conditions**

- The duplicate checker selects this path for PAN.

**Evidence** [__init__.py L1695–1700](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1695-L1700) `_get_duplicate_pan_party`

---

<a id="i-const-setup-083"></a>

### I-CONST-SETUP-083 · Registration matches

`validation` · trigger `called-by:_get_duplicate_gstin_party` · applies to GST transactions · India-specific · confidence high

Combine direct party GSTIN hits with addresses having the same GSTIN joined by name to Dynamic Link parent and filtered by linked type. Exclude a supplied current name on both sides. Order by `via_address` ascending with direct hits first, then retain the first row per name with a boolean origin and address name or null.

**Conditions**

- No further ordering breaks ties among multiple addresses.

**Edge cases**

- The two queries are combined without removing duplicates before the per-party filter, and neither applies record permissions.

**Evidence** [__init__.py L1703–1752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1703-L1752) `_get_duplicate_gstin_party`

---

<a id="i-const-setup-084"></a>

### I-CONST-SETUP-084 · Recover a failed generation

`state` · trigger `called-by:generate_e_invoice and generate_e_waybill error handlers` · applies to GST transactions · India-specific · confidence high

Outside tests roll back before checking metadata. If the chosen `einvoice_status` or `e_waybill_status` field is absent stop there. Otherwise persist the supplied status, requesting update notification only while a request exists outside after-response processing. Save a version and commit outside tests. Generation sets the status Not Applicable when the portal rules say the document is not applicable, and Failed for a validation or missing-mandatory error and for any other unexpected error; the unexpected error is raised again afterwards.

**Conditions**

- Tests skip rollback and commit but still perform available field writes.

**Evidence** [__init__.py L1763–1775](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1763-L1775) `_rollback_and_set_status`; [__init__.py L1755–1756](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1755-L1756) `rollback_and_set_einvoice_status`; [__init__.py L1759–1760](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1759-L1760) `rollback_and_set_ewaybill_status`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `commit`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `is_response_pending`; [e_invoice.py L237–268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L237-L268) `generate_e_invoice`; [e_waybill.py L294–325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L294-L325) `_generate_e_waybill`

---

<a id="i-const-setup-085"></a>

### I-CONST-SETUP-085 · Recognize tax components

`validation` · trigger `called-by:has_gst_taxes` · applies to GST transactions · India-specific · confidence high

A document has GST taxes when any tax row’s `gst_tax_type` is cgst, sgst, igst, cess or `cess_non_advol` or any of these with _rcm or _refund appended. Empty or unrelated taxes return false.

**Conditions**

- Only the configured component vocabulary counts.

**Evidence** [__init__.py L1778–1779](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1778-L1779) `has_gst_taxes`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`

---

<a id="i-const-setup-086"></a>

### I-CONST-SETUP-086 · Record an API exchange

`integration` · trigger `called-by:enqueue_integration_request` · applies to Integration Request · India-specific · confidence high

The queue wrapper forwards all arguments to `create_integration_request`. Insert an Integration Request for India Compliance API with request identifier, URL, reference type and reference name in `reference_docname`. Serialize headers, input, output and error under [I-CONST-SETUP-087](/kb/rules/i-const-setup-1/#i-const-setup-087). Set Failed for a truthy original error, otherwise Completed. Ignore permissions and link checks. The portal request code queues this write after every call, successful or not. The job is queued without waiting for the caller’s transaction to commit (`enqueue_after_commit` is off by default).

**Conditions**

- All exchange fields are optional.

**Evidence** [api.py L4–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/api.py#L4-L8) `enqueue_integration_request`; [api.py L11–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/api.py#L11-L40) `create_integration_request`; [api.py L47–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/api.py#L47-L54) `pretty_json`; [base.py L238–250](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L238-L250) `BaseAPI._make_request`; [background_jobs.py L124–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L124-L132) `enqueue`

---

<a id="i-const-setup-087"></a>

### I-CONST-SETUP-087 · Exchange text representation

`defaulting` · trigger `called-by:pretty_json` · applies to Integration Request · confidence high

Store empty text for every false input including numeric zero and empty containers. Keep nonempty strings intact. Serialize other inputs using framework JSON with four-space indentation.

**Conditions**

- False values take precedence over type checks.

**Evidence** [api.py L47–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/api.py#L47-L54) `pretty_json`

---

<a id="i-const-setup-088"></a>

### I-CONST-SETUP-088 · Attach exchange to action

`state` · trigger `called-by:create_integration_request` · applies to GSTR Action · India-specific · confidence high

Only when `update_gstr_action` is enabled after insertion, set `integration_request` to the inserted name on GSTR Action records filtered by `request_id`. Otherwise leave actions unchanged. The flag is put into the default log values by the taxpayer return API for some of its requests.

**Conditions**

- The flag must be truthy. No separate identifier presence check occurs.

**Evidence** [api.py L39–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/api.py#L39-L40) `create_integration_request`; [api.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/api.py#L43-L44) `link_integration_request`; [taxpayer_base.py L397–402](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L397-L402) `TaxpayerBaseAPI.post`

---

<a id="i-const-setup-089"></a>

### I-CONST-SETUP-089 · Group a printed reference

`defaulting` · trigger `called-by:add_spacing` · applies to GST print formats · confidence high

Convert the input to a string and join successive interval-sized slices with single spaces. Keep a shorter final slice. A zero interval is invalid and a negative interval selects no chunks.

**Conditions**

- The interval is used as both width and step.

**Refused when**

- A zero step fails the range operation.

**Evidence** [jinja.py L50–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L50-L57) `add_spacing`

---

<a id="i-const-setup-090"></a>

### I-CONST-SETUP-090 · Decode supply categories

`defaulting` · trigger `called-by:get_supply_type` · applies to GST print formats · India-specific · confidence high

Directly map I to Inward and O to Outward. For sub-supply convert to integer and look up the first matching label. In order starting at 1 through 12 these are Supply, Import, Export, Job Work, For Own Use, Job Work Returns, Sales Return, Others, SKD/CKD, Line Sales, Recipient Not Known and Exhibition or Fairs. Return nothing for an unknown numeric subtype.

**Conditions**

- Only sub-supply uses integer conversion.

**Refused when**

- Unknown direction fails direct lookup and nonnumeric subtype can fail conversion.

**Evidence** [jinja.py L60–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L60-L61) `get_supply_type`; [jinja.py L64–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L64-L69) `get_sub_supply_type`; [e_waybill.py L93–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L93-L112) `<module>`

---

<a id="i-const-setup-091"></a>

### I-CONST-SETUP-091 · Decode movement

`defaulting` · trigger `called-by:get_transport_mode` · applies to GST print formats · India-specific · confidence high

Convert codes to integers. Modes one through five mean Road, Rail, Air, Ship and In Transit respectively, with no result for other integers. Transport types one through four mean regular, differing ship-to, differing dispatch-from and both differences, respectively. Types two and four identify separate shipping destinations.

**Conditions**

- Type lookup requires a known integer.

**Refused when**

- Invalid numeric conversion or an unknown transport type raises a lookup or conversion failure.

**Evidence** [jinja.py L72–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L72-L77) `get_transport_mode`; [jinja.py L80–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L80-L81) `get_transport_type`; [e_waybill.py L114–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L114-L123) `<module>`

---

<a id="i-const-setup-092"></a>

### I-CONST-SETUP-092 · Decode document type

`defaulting` · trigger `called-by:get_e_waybill_document_type` · applies to GST print formats · India-specific · confidence high

Return the first label matching the supplied short code exactly. INV means Tax Invoice, BIL Bill of Supply, BOE Bill of Entry, CHL Delivery Challan and OTH Others. Unmatched codes have no result.

**Evidence** [jinja.py L84–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L84-L87) `get_e_waybill_document_type`; [e_waybill.py L85–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L85-L91) `<module>`

---

<a id="i-const-setup-093"></a>

### I-CONST-SETUP-093 · Print QR payload

`integration` · trigger `called-by:get_e_waybill_qr_code` · applies to GST print formats · India-specific · confidence high

Join the waybill number as text, GSTIN and Indian timestamp from [I-CONST-SETUP-054](/kb/rules/i-const-setup-1/#i-const-setup-054) with forward slashes. Use two-digit day and month and four-digit year with hyphens, a space and zero-padded twenty-four-hour time through seconds with colons. Encode this or arbitrary supplied QR text as base64 PNG with scale five by default and a one-module margin.

**Edge cases**

- Print templates call the general QR routine with a scale of 2 for payment codes; the e-Waybill code keeps the default scale.

**Evidence** [jinja.py L90–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L90-L99) `get_e_waybill_qr_code`; [jinja.py L102–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L102-L103) `get_qr_code`; [upi_qr_code.html L1–1](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/web_template/upi_qr_code/upi_qr_code.html#L1-L1) `<module>`

---

<a id="i-const-setup-094"></a>

### I-CONST-SETUP-094 · Print barcode

`integration` · trigger `called-by:get_ewaybill_barcode` · applies to GST print formats · India-specific · confidence high

Encode the text form of the waybill with Code128 and an image writer. Use module width 0.5, height 16.0, text distance 6 and font size 12. Return base64 text of the image buffer and close the stream.

**Evidence** [jinja.py L106–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L106-L120) `get_ewaybill_barcode`; [jinja.py L8–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L8-L9) `<module>`

---

<a id="i-const-setup-095"></a>

### I-CONST-SETUP-095 · Invoice item columns

`report` · trigger `called-by:get_non_zero_fields` · applies to GST print formats · India-specific · confidence high

Treat a mapping as one row. Include mapped fields unequal to numeric zero anywhere, counting missing keys as zero but explicit nulls and strings as unequal to zero. Add mandatory fields and retain only mapped keys in original order. For items use SlNo, PrdDesc, HsnCd, Qty, Unit, UnitPrice, Discount, AssAmt, GstRt, CesRt and TotItemVal for serial, product, HSN, quantity, unit, rate, discount, taxable amount, tax rate, cess rate and total. Always show GstRt.

**Conditions**

- Even empty input retains required mapped fields.

**Evidence** [jinja.py L123–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L123-L136) `get_non_zero_fields`; [jinja.py L139–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L139-L144) `get_fields_to_display`; [jinja.py L147–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L147-L148) `get_e_invoice_item_fields`; [jinja.py L23–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L23-L35) `<module>`

---

<a id="i-const-setup-096"></a>

### I-CONST-SETUP-096 · Invoice total columns

`report` · trigger `called-by:get_e_invoice_amount_fields` · applies to GST print formats · India-specific · confidence high

Apply [I-CONST-SETUP-095](/kb/rules/i-const-setup-1/#i-const-setup-095) to AssVal, CgstVal, SgstVal, IgstVal, CesVal, Discount, OthChrg, RndOffAmt and TotInvVal in that order for taxable value, central, state, integrated and cess taxes, discount, other charges, rounding and total. Force IgstVal for interstate and both CgstVal and SgstVal otherwise using [I-CONST-SETUP-097](/kb/rules/i-const-setup-1/#i-const-setup-097).

**Conditions**

- Nonmandatory nonzero fields remain visible.

**Evidence** [jinja.py L151–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L151-L158) `get_e_invoice_amount_fields`; [jinja.py L37–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L37-L47) `<module>`

---

<a id="i-const-setup-097"></a>

### I-CONST-SETUP-097 · Interstate test for printing

`calculation` · trigger `called-by:GSTBreakup.__init__` · applies to GST print formats · India-specific · confidence high

For Stock Entry and Asset Movement take the bill-from category on inward movement under [I-CONST-SETUP-074](/kb/rules/i-const-setup-1/#i-const-setup-074) and bill-to otherwise. Else use `gst_category`. SEZ always qualifies, otherwise a missing `place_of_supply` makes the supply not interstate. For Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice and Payment Entry use the company GSTIN prefix as source. For the movement types use the bill-from address state number if its category is Unregistered and address present, otherwise bill-from then bill-to registration prefix. For other types use 96 for Overseas, supplier address state number if Unregistered with address, else supplier then company registration prefix.

**Conditions**

- All prefixes are the first two characters. The source comparison runs only for non-SEZ with a place.

**Edge cases**

- A state number read from an Address is compared whole, without taking two characters. A needed registration number that is missing makes the source lookup fail.

**Formula**

Interstate = SEZ or (place present and place prefix differs from source).

**Evidence** [jinja.py L189–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L189-L201) `GSTBreakup.__init__`; [transaction.py L628–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L676) `<module>`; [__init__.py L1496–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1496-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `is_inward_transaction`

---

<a id="i-const-setup-098"></a>

### I-CONST-SETUP-098 · Breakup tax columns

`report` · trigger `called-by:GSTBreakup.__init__` · applies to GST print formats · India-specific · confidence high

Start with IGST for interstate under [I-CONST-SETUP-097](/kb/rules/i-const-setup-1/#i-const-setup-097) and CGST then SGST otherwise. Append both CESS and CESS Non Advol when any line from [I-CONST-SETUP-074](/kb/rules/i-const-setup-1/#i-const-setup-074) has either cess amount unequal to zero. Missing attributes default to zero. Derive rate and amount fields by lowercasing headings, replacing spaces with underscores and adding _rate or _amount.

**Conditions**

- Empty lines or all zero cess leave both cess columns out.

**Edge cases**

- A cess amount that exists but is empty counts as unequal to zero, so it adds both cess columns.

**Evidence** [jinja.py L189–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L189-L201) `GSTBreakup.__init__`; [jinja.py L204–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L204-L205) `GSTBreakup._items`; [jinja.py L222–228](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L222-L228) `GSTBreakup.has_non_zero_cess`; [jinja.py L187–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L187-L187) `<module>`

---

<a id="i-const-setup-099"></a>

### I-CONST-SETUP-099 · Group printed lines

`report` · trigger `called-by:GSTBreakup.is_hsn_wise_breakup_needed` · applies to GST print formats · India-specific · confidence high

Only when metadata for the document type followed by a space and Item has `gst_hsn_code` and cached `hsn_wise_tax_breakup` is enabled, key groups by HSN and first rate unequal to zero among `cgst_rate`, `sgst_rate` and `igst_rate`, default zero. Display the code under HSN/SAC. Otherwise group under Item by `item_code` falling back to `item_name`. Initialize each new taxable amount to zero and reuse existing groups.

**Conditions**

- Both metadata and setting are required for HSN grouping.

**Settings**

- GST Settings `hsn_wise_tax_breakup` selects code and rate grouping.

**Edge cases**

- An empty rate counts as unequal to zero, so it can be chosen as the group’s rate.
- The row type name is built by appending Item to the document type. Stock Entry rows are of type Stock Entry Detail, so that name does not describe them.

**Open questions**

- What happens when a Stock Entry is passed to the breakup: the lookup of a type named Stock Entry Item was not run.

**Evidence** [jinja.py L244–251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L244-L251) `GSTBreakup.is_hsn_wise_breakup_needed`; [jinja.py L230–242](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L230-L242) `GSTBreakup.get_default_item_tax_row`; [stock_entry.json L390–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L390-L393) `<module>`

---

<a id="i-const-setup-100"></a>

### I-CONST-SETUP-100 · Accumulate a GST breakup

`calculation` · trigger `called-by:get_gst_breakup` · applies to GST print formats · India-specific · confidence high

Start a fresh ordered collection per call. For each line use [I-CONST-SETUP-099](/kb/rules/i-const-setup-1/#i-const-setup-099) and add `taxable_value` rounded at taxes child `tax_amount` precision. For each selected tax under [I-CONST-SETUP-098](/kb/rules/i-const-setup-1/#i-const-setup-098) store `tax_rate` and `tax_amount` in a nested entry. Retain only the first line’s floating rate without precision rounding and sum individually rounded line amounts at that same precision. Missing tax fields default to zero. Return groups in first-seen order without final rounding, currency conversion or sign reversal. The bundled breakup template calls this; the transaction forms show it through a virtual field, whose conditions and display formatting are described by the I-TXN package ([I-TXN-124](/kb/rules/i-txn-2/#i-txn-124), [I-TXN-268](/kb/rules/i-txn-3/#i-txn-268)).

**Conditions**

- Empty line lists yield an empty result.

**Steps**

1. Start an empty collection and find or create each group in traversal order.
2. Add each rounded taxable amount, initialize any new tax component and accumulate its rounded amount.
3. Emit the accumulated groups in insertion order.

**Edge cases**

- Empty line lists yield an empty result.

**Formula**

Group taxable or component amount = sum of separately rounded signed line values using [I-CONST-SETUP-101](/kb/rules/i-const-setup-1/#i-const-setup-101) and [I-CONST-SETUP-102](/kb/rules/i-const-setup-1/#i-const-setup-102).

**Evidence** [jinja.py L161–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L161-L162) `get_gst_breakup`; [jinja.py L207–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L207-L220) `GSTBreakup.get`; [jinja.py L189–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L189-L201) `GSTBreakup.__init__`; [gst_breakup.html L1–2](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/templates/gst_breakup.html#L1-L2) `<module>`

---

<a id="i-const-setup-101"></a>

### I-CONST-SETUP-101 · Breakup precision

`calculation` · trigger `called-by:GSTBreakup.__init__` · applies to GST print formats · India-specific · confidence high

Cache precision by child table and field. Resolve `tax_amount` on the type selected by taxes metadata. Currency, Float and Percent use truthy explicit precision converted to integer first. Currency otherwise uses configured currency precision if non-null, then number-format decimals, preferring an available currency-specific format when enabled. Other numeric fields use integer `float_precision` or three. Unsupported or missing fields have null precision.

**Conditions**

- A null precision bypasses rounding.

**Settings**

- System Settings `use_number_format_from_currency` permits currency format overrides.

**Formula**

Decimal places = first applicable precision in the stated priority.

**Evidence** [jinja.py L189–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L189-L201) `GSTBreakup.__init__`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `<module>`; [meta.py L940–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L967) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-102"></a>

### I-CONST-SETUP-102 · Round each breakup input

`calculation` · trigger `called-by:GSTBreakup.get` · applies to GST print formats · India-specific · confidence high

Treat null as zero, remove commas from strings and parse a float. With precision use the system rounding method, default legacy banker’s. For legacy rounding multiply by the scale and round to eight decimals, then round to the nearest integer using even ties at zero precision and ties toward positive infinity otherwise, and divide by scale. Modern banker’s rounds the absolute scaled value to 12 decimals, returns zero for zero and uses even ties if the fractional part differs from half by less than epsilon and epsilon is below half, otherwise nearest integer with even ties, then restores sign and divides by scale. Commercial rounding keeps zero, shifts one floating spacing away from zero and rounds at the target precision, except that finite values with spacing at least a quarter step use exact binary-value decimal quantization with half ties away from zero. Other conversion or rounding exceptions yield zero.

**Conditions**

- No rounding occurs without supplied precision.

**Settings**

- System Settings `rounding_method` chooses legacy, modern banker’s or commercial.

**Refused when**

- An unknown rounding method propagates an invalid-method error.

**Formula**

Scale = 10 to the integer precision. Step = reciprocal scale. Modern epsilon = 2 raised to (base-two logarithm of the rounded absolute scaled value minus 52).

**Evidence** [jinja.py L207–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L207-L220) `GSTBreakup.get`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `<module>`; [data.py L1242–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1337) `<module>`

---

<a id="i-const-setup-103"></a>

### I-CONST-SETUP-103 · Company print labels

`data-model` · trigger `called-by:metadata initialization` · applies to Company Print Options · India-specific · confidence high

The editable child grid pairs optional autocomplete `print_label` with optional data `print_value`. Both appear in the list and the label is indexed and available for quick entry. Renaming is allowed. There is no independent permission list, submission or naming expression.

**Evidence** [company_print_options.json L1–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/company_print_options/company_print_options.json#L1-L41) `<module>`; [company_print_options.py L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/company_print_options/company_print_options.py#L1-L9) `<module>`

---

<a id="i-const-setup-104"></a>

### I-CONST-SETUP-104 · Company GST accounts

`data-model` · trigger `called-by:metadata initialization` · applies to GST Account · India-specific · confidence high

Require a Company link and `account_type` selected from Input, Output, Purchase Reverse Charge, Sales Reverse Charge and Output Refund. Require Account links `cgst_account`, `sgst_account` (also UTGST) and `igst_account`, with optional `cess_account` and quantity-based `cess_non_advol_account` links. The editable child grid supports quick entry and change tracking without standalone permissions, custom naming or submission.

**Evidence** [gst_account.json L1–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_account/gst_account.json#L1-L88) `<module>`; [gst_account.py L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_account/gst_account.py#L1-L9) `<module>`

---

<a id="i-const-setup-105"></a>

### I-CONST-SETUP-105 · Unit mapping rows

`data-model` · trigger `called-by:metadata initialization` · applies to GST UOM Map · India-specific · confidence high

Require a unique link to UOM and a mandatory autocomplete `gst_uom`. Offer a leading blank then the vocabulary of [I-CONST-SETUP-059](/kb/rules/i-const-setup-1/#i-const-setup-059) in order, each code followed by a space and title-cased description in parentheses, preserving US and lowercasing of in Billion of Units. The editable child grid has no independent permissions, custom naming or submission.

**Evidence** [gst_uom_map.json L1–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_uom_map/gst_uom_map.json#L1-L42) `<module>`; [gst_uom_map.py L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_uom_map/gst_uom_map.py#L1-L9) `<module>`

---

<a id="i-const-setup-106"></a>

### I-CONST-SETUP-106 · Import history record

`data-model` · trigger `called-by:metadata initialization` · applies to GSTR Import Log · India-specific · confidence high

The ordinary non-submittable log uses gstin as title and has no explicit naming rule or required fields. Store gstin, `return_type`, classification and `return_period` as data, `last_updated_on` as datetime, `data_not_found` and `dont_redownload` as checks initially off, plus hidden `request_id` data and `request_time` datetime. Sort newest creation first. The form adds no active handlers.

**Evidence** [gstr_import_log.json L1–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.json#L1-L111) `<module>`; [gstr_import_log.py L9–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L9-L10) `<module>`; [gstr_import_log.js L4–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.js#L4-L7) `<module>`

---

<a id="i-const-setup-107"></a>

### I-CONST-SETUP-107 · Import log rights

`permission` · trigger `called-by:metadata initialization` · applies to GSTR Import Log · India-specific · confidence high

System Manager can create, delete, email, export, print, read, report, share and write. Accounts Manager and Accounts User receive read, report and export only. No other permission rows are declared.

**Evidence** [gstr_import_log.json L1–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.json#L1-L111) `<module>`; [gstr_import_log.py L9–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L9-L10) `<module>`

---

<a id="i-const-setup-108"></a>

### I-CONST-SETUP-108 · Indian tax rows

`data-model` · trigger `called-by:metadata initialization` · applies to India Compliance Taxes and Charges · India-specific · confidence high

Use a hash-named, change-tracked editable child with no own roles or submission. Require `charge_type` with blank, Actual, On Net Total (default) and On Item Quantity choices and require `account_head` linked to Account. For Actual lock the floating rate and allow editing `tax_amount`, otherwise invert the locks. Both `tax_amount` and read-only `base_total` use company default currency. Keep `gst_tax_type` read-only data and `item_wise_tax_rates` hidden code. Layout breaks are `col_break1`, `section_break_10` and `column_break_pipk`.

**Conditions**

- The choice Actual alone reverses the rate and amount locks.

**Evidence** [india_compliance_taxes_and_charges.json L1–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/india_compliance_taxes_and_charges/india_compliance_taxes_and_charges.json#L1-L118) `<module>`; [india_compliance_taxes_and_charges.py L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/india_compliance_taxes_and_charges/india_compliance_taxes_and_charges.py#L1-L9) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-109"></a>

### I-CONST-SETUP-109 · Local movement threshold

`data-model` · trigger `called-by:metadata initialization` · applies to State-wise e-Waybill Threshold · India-specific · confidence high

Require autocomplete state and default `intrastate_applicable` on. The currency `intrastate_threshold` is mandatory while enabled and read-only otherwise. The renameable editable child has no independent permissions, custom name or submission. Grid pages hold 50 rows with a search threshold of 20.

**Conditions**

- Applicability alone controls threshold editing.

**Evidence** [state_wise_e_waybill_threshold.json L1–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/state_wise_e_waybill_threshold/state_wise_e_waybill_threshold.json#L1-L52) `<module>`; [state_wise_e_waybill_threshold.py L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/state_wise_e_waybill_threshold/state_wise_e_waybill_threshold.py#L1-L9) `<module>`

---

<a id="i-const-setup-110"></a>

### I-CONST-SETUP-110 · Company start date

`data-model` · trigger `called-by:metadata initialization` · applies to e-Invoice Applicable Company · India-specific · confidence high

Require a Company link and `applicable_from` date defaulting to today in the editable child list. Permit renaming without any explicit naming expression, submission or independent permissions.

**Evidence** [e_invoice_applicable_company.json L1–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_applicable_company/e_invoice_applicable_company.json#L1-L42) `<module>`; [e_invoice_applicable_company.py L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_applicable_company/e_invoice_applicable_company.py#L1-L9) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-111"></a>

### I-CONST-SETUP-111 · Find the download record

`state` · trigger `called-by:GSTR-2A, GSTR-2B, IMS and GSTR-1 downloads and queued-request resolution (create_import_log); index added on schema update` · applies to GSTR Import Log · India-specific · confidence high

On schema update index gstin, `return_type` and `return_period` together. Find a log matching these three inputs, adding classification only when truthy. Load one match or construct a new log with those filters. Omitting classification can reuse a classified row without clearing it.

**Conditions**

- The lookup has no explicit tie order.

**Steps**

1. Construct filters including only a populated classification.
2. Look up a name and load that record on a match.
3. Otherwise initialize a new log with the filters.

**Edge cases**

- The lookup has no explicit tie order.

**Porting notes**

- The index is not declared unique. Concurrent creators can race.

**Evidence** [gstr_import_log.py L13–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L13-L36) `create_import_log`; [gstr_import_log.py L62–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L62-L63) `on_doctype_update`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-112"></a>

### I-CONST-SETUP-112 · Record a download attempt

`state` · trigger `called-by:GSTR-2A, GSTR-2B, IMS and GSTR-1 downloads and queued-request resolution (create_import_log)` · applies to GSTR Import Log · India-specific · confidence high

For a truthy `retry_after_mins` set `request_time` to now shifted by that many minutes, including negative values. Zero or missing delay leaves any old time intact. Always replace `request_id` (default null), `data_not_found` and `dont_redownload` (default false) and stamp `last_updated_on` with current time. Save ignoring permissions and request scheduler restart only for a truthy request identifier.

**Conditions**

- The log must save before attempting restart.

**Steps**

1. Apply any requested time offset.
2. Replace the request and download flags and stamp the update time.
3. Save the record before conditionally activating the scheduler.

**Edge cases**

- A zero delay does not erase a previous `request_time`.

**Formula**

Request time when provided = current time + signed delay in minutes.

**Evidence** [gstr_import_log.py L38–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L38-L47) `create_import_log`; [gstr_import_log.py L13–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L13-L22) `create_import_log`

---

<a id="i-const-setup-113"></a>

### I-CONST-SETUP-113 · Control queued return downloads

`automation` · trigger `called-by:create_import_log and the download_queued_request scheduler` · applies to Scheduled Job Type, GSTR Import Log · India-specific · confidence high

Find a Scheduled Job Type by the full method `india_compliance.gst_india.utils.gstr_utils.download_queued_request` and set stopped to the supplied value only if found. [I-CONST-SETUP-112](/kb/rules/i-const-setup-1/#i-const-setup-112) supplies false to activate the five-minute job. No job is created on a miss. The request dispatcher of [I-CONST-SETUP-547](/kb/rules/i-const-setup-5/#i-const-setup-547) supplies true, stopping the job, when no log still holds a request identifier.

**Conditions**

- A matching job is necessary for a write.

**Evidence** [gstr_import_log.py L50–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L50-L59) `toggle_scheduled_jobs`; [hooks.py L504–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L509) `<module>`; [gstr_utils.py L100–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L100-L116) `<module>`

---

<a id="i-const-setup-114"></a>

### I-CONST-SETUP-114 · Read account secret

`permission` · trigger `api:india_compliance.gst_india.page.india_compliance_account.get_api_secret` · applies to GST Settings · India-specific · confidence high

Require india-compliance-account page permission under [I-CONST-SETUP-080](/kb/rules/i-const-setup-1/#i-const-setup-080) with denial throwing. Return the decrypted GST Settings `api_secret` with missing-password exceptions disabled. Read at most one encrypted password matching document type, name and field. Use those three identifiers joined by periods as the decryption key context. A missing or empty password or decryption validation failure yields null.

**Conditions**

- Permission precedes credential access.

**Refused when**

- Page denial prevents access to the secret.

**Evidence** [__init__.py L17–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L17-L25) `get_api_secret`; [__init__.py L13–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L13-L13) `<module>`; [password.py L23–43](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/password.py#L23-L43) `<module>`

---

<a id="i-const-setup-115"></a>

### I-CONST-SETUP-115 · Replace or remove account credentials

`state` · trigger `api:india_compliance.gst_india.page.india_compliance_account.set_api_secret` · applies to GST Settings · India-specific · confidence high

Require throwing page access for india-compliance-account. For a false secret remove the encrypted GST Settings `api_secret` and set the singleton field null, then stop. Otherwise store the encrypted value and write a visible mask of asterisks with random length from 8 through 16 inclusive, then run [I-CONST-SETUP-116](/kb/rules/i-const-setup-1/#i-const-setup-116).

**Conditions**

- Only nonempty secrets invoke the login actions.

**Refused when**

- Page denial prevents either credential change.

**Evidence** [__init__.py L29–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L29-L37) `set_api_secret`; [__init__.py L45–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L45-L47) `logout`; [__init__.py L13–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L13-L13) `<module>`

---

<a id="i-const-setup-116"></a>

### I-CONST-SETUP-116 · After account login

`state` · trigger `called-by:set_api_secret, GST Settings validate with a changed API secret, and api disable_api_promo` · applies to GST Settings · India-specific · confidence high

Clear global `ic_auth_session` and then set global `ic_api_promo_dismissed` to 1. These are site global writes shared by users. Saving GST Settings with a changed, non-empty `api_secret` runs the same two writes during validation. A separate whitelisted call sets only the promotion flag, and only for a user with write permission on GST Settings; others get no change and no error.

**Conditions**

- The secret setter invokes this on its successful nonempty path.

**Evidence** [__init__.py L40–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L40-L42) `post_login`; [__init__.py L72–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L72-L73) `_set_auth_session`; [__init__.py L76–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L76-L77) `_disable_api_promo`; [gst_settings.py L129–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L129-L131) `<module>`; [gst_settings.py L466–469](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L466-L469) `<module>`

---

<a id="i-const-setup-117"></a>

### I-CONST-SETUP-117 · Retrieve authentication state

`permission` · trigger `api:india_compliance.gst_india.page.india_compliance_account.get_auth_session` · applies to GST Settings · India-specific · confidence high

Require throwing india-compliance-account page access and read global `ic_auth_session`. Return a false value unchanged or decode nonempty JSON and return the decoded object.

**Conditions**

- Only truthy stored values are parsed.

**Refused when**

- Page denial prevents the read. Malformed stored JSON propagates a parsing error.

**Evidence** [__init__.py L51–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L51-L55) `get_auth_session`; [__init__.py L13–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L13-L13) `<module>`

---

<a id="i-const-setup-118"></a>

### I-CONST-SETUP-118 · Store authentication state

`state` · trigger `api:india_compliance.gst_india.page.india_compliance_account.set_auth_session` · applies to GST Settings · India-specific · confidence high

Require throwing india-compliance-account page access. Clear global `ic_auth_session` to null for missing or false input. Store a truthy string verbatim without JSON validation, or serialize other truthy values as JSON before storing.

**Conditions**

- Permission precedes clearing as well as writing.

**Refused when**

- Page denial blocks storage.

**Evidence** [__init__.py L59–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L59-L69) `set_auth_session`; [__init__.py L72–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L72-L73) `_set_auth_session`; [__init__.py L13–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L13-L13) `<module>`

---

<a id="i-const-setup-119"></a>

### I-CONST-SETUP-119 · Open account page

`integration` · trigger `client` · applies to India Compliance Account · India-specific · confidence high

On page load await the account JavaScript and stylesheet bundles, then instantiate IndiaComplianceAccountPage with the wrapper and page name india-compliance-account.

**Evidence** [india_compliance_account.js L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/india_compliance_account.js#L1-L8) `<module>`

---

<a id="i-const-setup-120"></a>

### I-CONST-SETUP-120 · Install GST

`automation` · trigger `after_install` · applies to GST Settings · India-specific · confidence high

The app install hook runs GST setup after audit and income tax setup. Create fields, dimensions, property setters including defaults, India address and purchase reconciliation templates in order. Then apply GST, accounts and print defaults, seed HSN and add variant settings. The app subsequently handles account page configuration and runs post-install patches only if an Indian company exists, resetting the patch flag even on failure. Account setup inserts a Custom Role for the account page only if site configuration supplies `ic_api_secret` and no Custom Role exists for that page.

**Conditions**

- GST setup itself does not require an existing Indian company.

**Steps**

1. Create custom fields, accounting dimensions and metadata overrides.
2. Create address and email templates where missing.
3. Apply GST, accounts and printing defaults in that sequence.
4. Seed HSN codes before updating variant inheritance.

**Refused when**

- Installation exceptions prompt reinstall or issue reporting and propagate.

**Evidence** [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `after_install`; [install.py L58–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L58-L97) `<module>`; [hooks.py L29–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L29-L34) `<module>`; [install.py L100–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L100-L108) `<module>`

---
