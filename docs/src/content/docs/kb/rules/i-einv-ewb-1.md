---
title: "I-EINV-EWB: rules 001 to 120"
description: "Rule catalogue for E-invoice, e-way bill, GSTIN and PAN checks and the government API clients, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [E-invoice, e-way bill, GSTIN and PAN checks and the government API clients](/kb/india-gst/i-einv-ewb/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-einv-ewb-001"></a>

### I-EINV-EWB-001 · API access

`validation` · trigger `called-by:BaseAPI.__init__` · applies to GST API clients · India-specific · confidence high

The client reads cached GST Settings before subclass setup. It requires `enable_api` and either `api_secret` or the site secret `ic_api_secret`. It prefers the decrypted settings value for x-api-key, inherits `sandbox_mode` and starts without authentication or a company registration. It initializes empty log defaults and no custom support address before invoking setup with the caller’s arguments.

**Conditions**

- The client reads cached GST Settings before subclass setup.
- It requires `enable_api` and either `api_secret` or the site secret `ic_api_secret`.
- It prefers the decrypted settings value for x-api-key, inherits `sandbox_mode` and starts without authentication or a company registration.
- If the API or its secret is missing, initialization asks the user to enable API access.

**Settings**

- GST Settings — It requires `enable_api` and either `api_secret` or the site secret `ic_api_secret`.
- GST Settings — It prefers the decrypted settings value for x-api-key, inherits `sandbox_mode` and starts without authentication or a company registration.

**Refused when**

- If the API or its secret is missing, initialization asks the user to enable API access.

**Evidence** [base.py L66–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L66-L83) `BaseAPI.__init__`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

---

<a id="i-einv-ewb-002"></a>

### I-EINV-EWB-002 · Credential selection

`defaulting` · trigger `called-by:BaseAPI.fetch_credentials` · applies to GST API clients · India-specific · confidence high

The client selects the first GST Settings row matching GSTIN and service. It takes username and company, reuses a truthy application key or generates and persists a 32-character key by client GSTIN, username and service. It then retrieves the password, required by default, decodes the session key from Base64 with an empty fallback, and copies expiry, token and IP.

**Conditions**

- The row must match both requested values. The caller can make password retrieval optional.

**Steps**

1. The client selects the first GST Settings row matching GSTIN and service.
2. It takes username and company, reuses a truthy application key or generates and persists a 32-character key by client GSTIN, username and service.
3. It then retrieves the password, required by default, decodes the session key from Base64 with an empty fallback, and copies expiry, token and IP.

**Refused when**

- If no row matches, a missing-record error identifies the GSTIN and API.
- Required password retrieval can fail after key creation.

**Evidence** [base.py L89–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L89-L105) `BaseAPI.fetch_credentials`; [base.py L107–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L107-L112) `BaseAPI._fetch_credentials`; [base.py L422–435](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L422-L435) `BaseAPI.generate_app_key`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-003"></a>

### I-EINV-EWB-003 · Application key creation

`state` · trigger `called-by:BaseAPI.generate_app_key` · applies to GST API clients · India-specific · confidence high

When asked for an application key, the client generates a 32-character hash and stores it on GST Credential by company GSTIN, username and service before returning it.

**Conditions**

- When asked for an application key, the client generates a 32-character hash and stores it on GST Credential by company GSTIN, username and service before returning it.

**Porting notes**

- Concurrent first requests can generate competing keys.

**Evidence** [base.py L422–435](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L422-L435) `BaseAPI.generate_app_key`

---

<a id="i-einv-ewb-004"></a>

### I-EINV-EWB-004 · Destination URL

`integration` · trigger `called-by:BaseAPI.get_url` · applies to GST API clients · India-specific · confidence high

When the first part begins with https, the client uses that part alone. Otherwise it strips surrounding slashes per component and joins the sandbox prefix test if enabled, the nonempty base path and supplied components against https://asp.resilient.tech.

**Conditions**

- When the first part begins with https, the client uses that part alone.
- Otherwise it strips surrounding slashes per component and joins the sandbox prefix test if enabled, the nonempty base path and supplied components against https://asp.resilient.tech.

**Edge cases**

- Otherwise it strips surrounding slashes per component and joins the sandbox prefix test if enabled, the nonempty base path and supplied components against https://asp.resilient.tech.

**Evidence** [base.py L114–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L114-L126) `BaseAPI.get_url`; [base.py L29–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L29-L30) `<module>`

---

<a id="i-einv-ewb-005"></a>

### I-EINV-EWB-005 · Request envelope

`validation` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · India-specific · confidence high

The client uppercases the verb and checks portal availability before allowing supplied headers to override defaults. It logs a header copy and query parameters. Only POST and PUT carry nonempty JSON, logged by shallow copy alone or alongside parameters as body. The log includes the client defaults and URL. Method rejection and the portal check precede the protected request, so neither triggers its final logging step.

**Conditions**

- The client uppercases the verb and checks portal availability before allowing supplied headers to override defaults.
- Only POST and PUT carry nonempty JSON, logged by shallow copy alone or alongside parameters as body.

**Refused when**

- Any verb outside GET, POST and PUT fails with the offending method.

**Evidence** [base.py L128–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L128-L129) `BaseAPI.get`; [base.py L131–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L131-L132) `BaseAPI.post`; [base.py L134–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L134-L135) `BaseAPI.put`; [base.py L137–178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L137-L178) `BaseAPI._make_request`; [base.py L180–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L180-L184) `BaseAPI._make_request`

---

<a id="i-einv-ewb-006"></a>

### I-EINV-EWB-006 · Network call

`integration` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence high

After optional authentication preparation the client times the request monotonically. Connection timeout defaults to 10 seconds with no read deadline. Only fail-fast web calls register a random ten-character member scored by wall time in the site cache during dispatch, suppressing Redis errors during registration and removal.

**Conditions**

- After optional authentication preparation the client times the request monotonically.
- Connection timeout defaults to 10 seconds with no read deadline.
- Only fail-fast web calls register a random ten-character member scored by wall time in the site cache during dispatch, suppressing Redis errors during registration and removal.

**Steps**

1. After optional authentication preparation the client times the request monotonically.
2. Connection timeout defaults to 10 seconds with no read deadline.
3. Only fail-fast web calls register a random ten-character member scored by wall time in the site cache during dispatch, suppressing Redis errors during registration and removal.

**Refused when**

- A timeout including connection timeout becomes a gateway timeout carrying the original detail.
- Other connection failures become provider server errors carrying the original detail.

**Evidence** [base.py L183–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L183-L198) `BaseAPI._make_request`; [base.py L259–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L259-L261) `BaseAPI.before_request`; [base.py L38–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L38-L42) `<module>`; [__init__.py L1355–1376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1355-L1376) `<module>`

**Tests cited** `TestRequestTimeout.test_no_read_timeout_for_downloads`, `TestRequestTimeout.test_connect_timeout_marks_server_down`, `TestRequestTimeout.test_connection_error_marks_server_down`, `TestRequestTimeout.test_inflight_counted_while_holding_a_web_worker`, `TestRequestTimeout.test_inflight_not_counted_in_a_background_worker`, `TestRequestTimeout.test_inflight_not_counted_for_apis_that_dont_fail_fast`

---

<a id="i-einv-ewb-007"></a>

### I-EINV-EWB-007 · Slow portal marker

`state` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence high

When elapsed time exceeds 5 seconds on a fail-fast client outside sandbox or in tests, the client sets a shared slow flag for 600 seconds. Other replies leave it alone. Independently, it records any x-amzn-`RequestId` on both client and log.

**Conditions**

- When elapsed time exceeds 5 seconds on a fail-fast client outside sandbox or in tests, the client sets a shared slow flag for 600 seconds.
- Independently, it records any x-amzn-`RequestId` on both client and log.

**Steps**

1. When elapsed time exceeds 5 seconds on a fail-fast client outside sandbox or in tests, the client sets a shared slow flag for 600 seconds.
2. Other replies leave it alone.
3. Independently, it records any x-amzn-`RequestId` on both client and log.

**Edge cases**

- When elapsed time exceeds 5 seconds on a fail-fast client outside sandbox or in tests, the client sets a shared slow flag for 600 seconds.

**Evidence** [base.py L197–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L197-L202) `BaseAPI._make_request`; [base.py L316–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L316-L318) `BaseAPI.tracks_portal_health`; [__init__.py L1280–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1280-L1299) `<module>`; [__init__.py L1347–1348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1347-L1348) `<module>`

**Tests cited** `TestRequestTimeout.test_slow_response_marks_portal_slow`, `TestRequestTimeout.test_fast_response_does_not_mark_portal_slow`, `TestRequestTimeout.test_slow_response_ignored_for_apis_that_dont_fail_fast`, `TestRequestTimeout.test_slow_sandbox_does_not_mark_portal_slow`

---

<a id="i-einv-ewb-008"></a>

### I-EINV-EWB-008 · Response extraction

`integration` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence medium

The client tries dictionary JSON decoding, maps special HTTP statuses and then raises remaining HTTP failures. A falsy payload falls back to raw content only for URLs containing tar.gz. It checks API errors before optional strategy processing, saves the response and recursively repeats the original request on `invalid_public_key`. Otherwise it returns result if present or the processed response.

**Conditions**

- A falsy payload falls back to raw content only for URLs containing tar.gz.
- It checks API errors before optional strategy processing, saves the response and recursively repeats the original request on `invalid_public_key`.
- Otherwise it returns result if present or the processed response.
- Missing or empty JSON outside the archive path produces a parse error showing the content.

**Steps**

1. The client tries dictionary JSON decoding, maps special HTTP statuses and then raises remaining HTTP failures.
2. A falsy payload falls back to raw content only for URLs containing tar.gz.
3. It checks API errors before optional strategy processing, saves the response and recursively repeats the original request on `invalid_public_key`.
4. Otherwise it returns result if present or the processed response.

**Refused when**

- Missing or empty JSON outside the archive path produces a parse error showing the content.

**Edge cases**

- Otherwise it returns result if present or the processed response.

**Porting notes**

- No recursion bound is visible. Raw bytes need an override before dictionary operations.
- The response processor must supply mapping behavior to the common transport layer.

**Evidence** [base.py L204–228](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L204-L228) `BaseAPI._make_request`; [base.py L263–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L263-L270) `BaseAPI.process_response`

---

<a id="i-einv-ewb-009"></a>

### I-EINV-EWB-009 · Outage propagation

`state` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence high

On request failure the client logs the exception text. Only provider server errors excluding limit exhaustion mark that portal down for 60 seconds across sites, and only for fail-fast clients outside sandbox or during tests.

**Conditions**

- On request failure the client logs the exception text.
- Only provider server errors excluding limit exhaustion mark that portal down for 60 seconds across sites, and only for fail-fast clients outside sandbox or during tests.

**Refused when**

- Every caught exception is raised again with its original detail.

**Edge cases**

- Only provider server errors excluding limit exhaustion mark that portal down for 60 seconds across sites, and only for fail-fast clients outside sandbox or during tests.

**Evidence** [base.py L230–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L230-L237) `BaseAPI._make_request`; [base.py L316–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L316-L318) `BaseAPI.tracks_portal_health`; [base.py L320–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L320-L326) `BaseAPI.is_outage`; [__init__.py L1286–1288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1286-L1288) `<module>`; [__init__.py L1331–1334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1331-L1334) `<module>`

**Tests cited** `TestRequestTimeout.test_timeout_marks_server_down`, `TestRequestTimeout.test_gateway_timeout_response_marks_server_down`, `TestRequestTimeout.test_server_down_response_marks_server_down`, `TestRequestTimeout.test_other_errors_do_not_mark_server_down`, `TestRequestTimeout.test_bad_gateway_marks_server_down`, `TestRequestTimeout.test_service_unavailable_marks_server_down`

---

<a id="i-einv-ewb-010"></a>

### I-EINV-EWB-010 · Integration audit

`automation` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence high

Even on failure the client copies a truthy processed output or records status and text for a truthy raw response. It masks the log and queues the integration record. In sandbox it alerts once and sets a request flag to suppress repetitions.

**Conditions**

- Even on failure the client copies a truthy processed output or records status and text for a truthy raw response.

**Steps**

1. Even on failure the client copies a truthy processed output or records status and text for a truthy raw response.
2. It masks the log and queues the integration record.
3. In sandbox it alerts once and sets a request flag to suppress repetitions.

**Edge cases**

- In sandbox it alerts once and sets a request flag to suppress repetitions.

**Evidence** [base.py L239–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L239-L257) `BaseAPI._make_request`

---

<a id="i-einv-ewb-011"></a>

### I-EINV-EWB-011 · Service failure

`validation` · trigger `called-by:BaseAPI.handle_error_response` · applies to GST API clients · India-specific · confidence high

The base client assumes success when the flag is absent. For strings it recognizes true and one as true, false and zero as false, ignoring case without trimming. Other strings retain their own truth value. On failure it checks provider patterns first and then gives the subclass a chance to suppress the failure. An unhandled failure uses the message or the full response with four-space indentation.

**Conditions**

- The base client assumes success when the flag is absent.
- For strings it recognizes true and one as true, false and zero as false, ignoring case without trimming.
- An unhandled failure uses the message or the full response with four-space indentation.

**Refused when**

- An unignored failure reports the provider message or the formatted response if missing.

**Evidence** [base.py L272–287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L272-L287) `BaseAPI.handle_error_response`; [data.py L1218–1239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1218-L1239) `sbool`

---

<a id="i-einv-ewb-012"></a>

### I-EINV-EWB-012 · Provider error precedence

`validation` · trigger `called-by:BaseAPI.handle_server_error` · applies to GST API clients · India-specific · confidence high

The client searches nonempty error texts by substring in pattern order. `GSPGSTDOWN`, `GSPERR300`, a connection reset or a missing route to the host take precedence over `GEN5005`. No match leaves handling to the caller.

**Conditions**

- At least one nonempty error message must contain one of the configured patterns for provider-specific classification.

**Refused when**

- A matching connectivity pattern raises the provider outage notice, while `GEN5005` raises the usage limit notice.

**Edge cases**

- `GSPGSTDOWN`, `GSPERR300`, a connection reset or a missing route to the host take precedence over `GEN5005`.

**Evidence** [base.py L289–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L289-L307) `BaseAPI.handle_server_error`

---

<a id="i-einv-ewb-013"></a>

### I-EINV-EWB-013 · Fail fast by service

`validation` · trigger `called-by:BaseAPI.check_server_status` · applies to GST API clients · India-specific · confidence high

Only fail-fast clients check the portal-specific shared down flag. The lookup bypasses local caching and ignores sandbox outside tests. With no active flag the request proceeds.

**Conditions**

- Only fail-fast clients check the portal-specific shared down flag.
- The lookup bypasses local caching and ignores sandbox outside tests.
- With no active flag the request proceeds.

**Refused when**

- An active outage stops the call and asks the user to retry later.

**Edge cases**

- The lookup bypasses local caching and ignores sandbox outside tests.

**Evidence** [base.py L309–313](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L309-L313) `BaseAPI.check_server_status`; [__init__.py L1302–1328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1302-L1328) `<module>`

**Tests cited** `TestRequestTimeout.test_request_skipped_if_server_is_down`, `TestRequestTimeout.test_request_made_by_other_portal`, `TestRequestTimeout.test_request_made_by_apis_that_dont_fail_fast`, `TestRequestTimeout.test_is_server_down_is_not_memoized`

---

<a id="i-einv-ewb-014"></a>

### I-EINV-EWB-014 · Access denial

`validation` · trigger `called-by:BaseAPI.handle_http_code` · applies to GST API clients · India-specific · confidence high

HTTP 401 and 403 with `access_denied` route to support, with 401 unconditional. The mail link uses the override or default support address, appends any company to the subject and URL-encodes the subject and error or a request for details. Without an override the support destination is api-support@indiacompliance.app.

**Conditions**

- HTTP 401 and 403 with `access_denied` route to support, with 401 unconditional.
- The mail link uses the override or default support address, appends any company to the subject and URL-encodes the subject and error or a request for details.

**Refused when**

- A provider connection denial directs the caller to support.
- HTTP 429 reports depleted API credits.
- Other HTTP 403 responses report an invalid API key.

**Evidence** [base.py L332–355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L332-L355) `BaseAPI.handle_http_code`; [base.py L364–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L364-L379) `BaseAPI.get_support_email_link`; [base.py L30–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L30-L30) `<module>`

---

<a id="i-einv-ewb-015"></a>

### I-EINV-EWB-015 · Upstream status

`validation` · trigger `called-by:BaseAPI.handle_http_code` · applies to GST API clients · India-specific · confidence high

The client classifies HTTP 502 and 503 as provider failures and 504 as a gateway timeout. Other statuses bypass these mappings.

**Conditions**

- The provider returns HTTP 502, 503 or 504.

**Refused when**

- A bad gateway or unavailable service raises a server error carrying the HTTP status.
- A gateway timeout raises the timeout exception.

**Evidence** [base.py L357–362](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L357-L362) `BaseAPI.handle_http_code`

**Tests cited** `TestRequestTimeout.test_gateway_timeout_response_marks_server_down`, `TestRequestTimeout.test_bad_gateway_marks_server_down`, `TestRequestTimeout.test_service_unavailable_marks_server_down`

---

<a id="i-einv-ewb-016"></a>

### I-EINV-EWB-016 · Request correlation

`naming` · trigger `called-by:BaseAPI.generate_request_id` · applies to GST API clients · confidence high

The client prefixes IC to a generated hash two characters shorter than the requested length and uppercases the result. Total length defaults to 12.

**Evidence** [base.py L381–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L381-L382) `BaseAPI.generate_request_id`

---

<a id="i-einv-ewb-017"></a>

### I-EINV-EWB-017 · Log redaction

`automation` · trigger `called-by:BaseAPI.mask_sensitive_info` · applies to GST API clients · confidence high

The client deep-copies the mask map and substitutes entire overridden sections. It replaces each present key with five asterisks, skipping missing targets and empty key sets. Header keys are x-api-key, auth-token, `auth_token`, `AuthToken`, password and Password. Output keys are the three token variants plus `sek`, Sek, `rek` and Rek. Top-level data and its body cover `app_key`, `AppKey`, both password forms and `auth_token`. Matching is case sensitive and does not recursively mask nested values or the lowercase unseparated waybill token.

**Conditions**

- It replaces each present key with five asterisks, skipping missing targets and empty key sets.

**Evidence** [base.py L36–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L36-L36) `<module>`; [base.py L44–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L44-L64) `<module>`; [base.py L384–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L384-L397) `BaseAPI.mask_sensitive_info`; [base.py L399–409](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L399-L409) `BaseAPI._get_sensitive_info_mapping`; [base.py L411–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L411-L412) `BaseAPI._get_sensitive_info_overrides`; [base.py L414–420](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L414-L420) `BaseAPI._mask_sensitive_info`; [e_waybill.py L37–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L37-L45) `<module>`

**Tests cited** `TestMaskSensitiveInfo.test_base_api_mask_sensitive_info_mapping`, `TestMaskSensitiveInfo.test_mask_sensitive_info_headers_only`, `TestMaskSensitiveInfo.test_mask_sensitive_info_with_request_body`, `TestMaskSensitiveInfo.test_mask_sensitive_info_comprehensive`, `TestMaskSensitiveInfo.test_mask_sensitive_info_handles_missing_data`, `TestMaskSensitiveInfo.test_mask_sensitive_info_no_false_positives`

---

<a id="i-einv-ewb-018"></a>

### I-EINV-EWB-018 · Scheduler prerequisite

`validation` · trigger `called-by:check_scheduler_status` · applies to GST API clients · India-specific · confidence high

Test runs and developer mode skip the scheduler check. Otherwise electronic invoicing and waybill clients require a running scheduler.

**Conditions**

- Test runs and developer mode skip the scheduler check.
- Otherwise electronic invoicing and waybill clients require a running scheduler.

**Refused when**

- An inactive scheduler blocks access and directs the user to administrator help and scheduler documentation.

**Edge cases**

- Otherwise electronic invoicing and waybill clients require a running scheduler.

**Evidence** [base.py L438–459](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L438-L459) `check_scheduler_status`

**Tests cited** `TestSchedulerCheck.test_api_blocked_unless_scheduler_active`

---

<a id="i-einv-ewb-019"></a>

### I-EINV-EWB-019 · Temporary service route

`integration` · trigger `called-by:change_base_path` · applies to GST API clients · confidence high

The decorator saves the instance base path, substitutes the method-specific route for the call and restores the old path even if the call fails.

**Conditions**

- The decorator saves the instance base path, substitutes the method-specific route for the call and restores the old path even if the call fails.

**Porting notes**

- Overlapping calls on a shared instance can observe a temporary route.

**Evidence** [base.py L462–478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L462-L478) `change_base_path`; [base.py L467–476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L467-L476) `change_base_path.decorator`; [base.py L468–474](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L468-L474) `change_base_path.decorator.wrapper`

---

<a id="i-einv-ewb-020"></a>

### I-EINV-EWB-020 · Session reuse

`validation` · trigger `called-by:Auth.authenticate, Auth.prepare_request, Auth.process_response, StandardAuth._is_authenticated` · applies to NIC authentication · India-specific · confidence high

The enriched strategy passes requests and responses through and considers itself authenticated. Standard authentication requires a token, session key and expiry at or after the current time. If authentication is needed, the strategy invokes the client login method when present.

**Conditions**

- Standard authentication requires a token, session key and expiry at or after the current time.
- If authentication is needed, the strategy invokes the client login method when present.
- When login is needed but there is no client, authentication reports that the client is required.

**Refused when**

- When login is needed but there is no client, authentication reports that the client is required.

**Evidence** [auth.py L29–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L29-L30) `Auth.__init__`; [auth.py L32–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L32-L40) `Auth.authenticate`; [auth.py L42–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L42-L43) `Auth.prepare_request`; [auth.py L45–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L45-L46) `Auth.process_response`; [auth.py L48–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L48-L49) `Auth._is_authenticated`; [auth.py L70–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L70-L77) `StandardAuth._is_authenticated`; [auth.py L179–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L179-L180) `<module>`

**Tests cited** `TestStandardAuth.test_is_authenticated_check`, `TestStandardAuth.test_enriched_auth_no_encryption`

---

<a id="i-einv-ewb-021"></a>

### I-EINV-EWB-021 · Standard wire encryption

`integration` · trigger `called-by:StandardAuth.prepare_request` · applies to NIC authentication · India-specific · confidence high

For nonempty JSON the strategy serializes the body. URLs ending in auth use Base64 of the serialized bytes, PEM public-key encryption with `PKCS1v15` padding and Base64 output, preferring `nic_public_key` over a static download. Other requests use session-key AES. It replaces the body with Data followed by the removed query parameters. Even without JSON it adds the token header unless the URL ends in auth. Query values overwrite a colliding Data key. With no body, query parameters stay in place.

**Conditions**

- For nonempty JSON the strategy serializes the body.
- URLs ending in auth use Base64 of the serialized bytes, PEM public-key encryption with `PKCS1v15` padding and Base64 output, preferring `nic_public_key` over a static download.
- It replaces the body with Data followed by the removed query parameters.
- Even without JSON it adds the token header unless the URL ends in auth.

**Steps**

1. For nonempty JSON the strategy serializes the body.
2. URLs ending in auth use Base64 of the serialized bytes, PEM public-key encryption with `PKCS1v15` padding and Base64 output, preferring `nic_public_key` over a static download.
3. Other requests use session-key AES.
4. It replaces the body with Data followed by the removed query parameters.
5. Even without JSON it adds the token header unless the URL ends in auth.

**Settings**

- GST Settings — URLs ending in auth use Base64 of the serialized bytes, PEM public-key encryption with `PKCS1v15` padding and Base64 output, preferring `nic_public_key` over a static download.

**Evidence** [auth.py L55–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L55-L61) `StandardAuth.prepare_request`; [auth.py L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L67-L68) `StandardAuth._is_authentication_api`; [auth.py L79–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L79-L100) `StandardAuth._encrypt_request`; [auth.py L17–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L17-L23) `encrypt_using_public_key`; [auth.py L171–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L171-L176) `StandardAuth._get_public_key`

**Tests cited** `TestStandardAuth.test_encrypt_using_public_key`, `TestStandardAuth.test_auth_request_encryption_with_public_key`, `TestStandardAuth.test_regular_request_encryption_with_session_key`, `TestStandardAuth.test_prepare_request_adds_auth_token`, `TestStandardAuth.test_prepare_request_skips_auth_token_for_auth_api`

---

<a id="i-einv-ewb-022"></a>

### I-EINV-EWB-022 · Login reply

`state` · trigger `called-by:StandardAuth.process_response` · applies to NIC authentication · India-specific · confidence high

The strategy inspects the configured data member or the whole response and skips empty data. A dictionary containing the token key selects login processing. It stores any truthy token and decrypts any supplied session key using the Base64-decoded application key, expiring it six hours from now. If either branch supplied values, even identical values, it writes the token and/or Base64 session key with expiry to the combined waybill and invoice credential by registration and username and clears cached GST Settings.

**Conditions**

- The configured data field or fallback response must be a nonempty dictionary containing the token key. Token and encrypted session key are then tested independently for truthiness.

**Steps**

1. The strategy inspects the configured data member or the whole response and skips empty data.
2. A dictionary containing the token key selects login processing.
3. It stores any truthy token and decrypts any supplied session key using the Base64-decoded application key, expiring it six hours from now.
4. If either branch supplied values, even identical values, it writes the token and/or Base64 session key with expiry to the combined waybill and invoice credential by registration and username and clears cached GST Settings.

**Evidence** [auth.py L63–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L63-L65) `StandardAuth.process_response`; [auth.py L102–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L102-L115) `StandardAuth._decrypt_response`; [auth.py L117–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L117-L147) `StandardAuth._decrypt_session_key`

**Tests cited** `TestStandardAuth.test_auth_response_decryption`, `TestStandardAuth.test_process_response_calls_decrypt`

---

<a id="i-einv-ewb-023"></a>

### I-EINV-EWB-023 · Standard reply integrity

`validation` · trigger `called-by:StandardAuth._decrypt_response_data` · applies to NIC authentication · India-specific · confidence high

The strategy decrypts any response key using the session key. For nonempty string data it removes and decrypts the field with the response key or session key. If a digest is supplied it compares against HMAC over Base64 plaintext using the decrypted response key. Only truthy decoded JSON becomes result.

**Conditions**

- For nonempty string data it removes and decrypts the field with the response key or session key.
- If a digest is supplied it compares against HMAC over Base64 plaintext using the decrypted response key.
- Only truthy decoded JSON becomes result.

**Refused when**

- An unequal digest stops processing with an integrity warning.

**Evidence** [auth.py L149–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L149-L169) `StandardAuth._decrypt_response_data`

**Tests cited** `TestStandardAuth.test_regular_response_decryption`, `TestStandardAuth.test_hmac_validation`, `TestStandardAuth.test_hmac_mismatch_error`

---

<a id="i-einv-ewb-024"></a>

### I-EINV-EWB-024 · Invoice client selection

`integration` · trigger `called-by:EInvoiceAPI.create` · applies to e-Invoice API · India-specific · confidence high

An explicit subclass constructs itself. Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access and the default is standard. Both check feature enablement then scheduler availability, prefer the document GSTIN and log its reference when supplied, otherwise use the explicit GSTIN. Fail-fast timeouts are 10 seconds to connect and 30 to read.

**Conditions**

- Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access and the default is standard.
- Both check feature enablement then scheduler availability, prefer the document GSTIN and log its reference when supplied, otherwise use the explicit GSTIN.

**Steps**

1. An explicit subclass constructs itself.
2. Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access and the default is standard.
3. Both check feature enablement then scheduler availability, prefer the document GSTIN and log its reference when supplied, otherwise use the explicit GSTIN.
4. Fail-fast timeouts are 10 seconds to connect and 30 to read.

**Settings**

- GST Settings — Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access and the default is standard.

**Refused when**

- Disabled `enable_e_invoice` blocks setup and directs the user to GST Settings.

**Edge cases**

- Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access and the default is standard.
- Both check feature enablement then scheduler availability, prefer the document GSTIN and log its reference when supplied, otherwise use the explicit GSTIN.

**Evidence** [e_invoice.py L13–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L13-L18) `<module>`; [e_invoice.py L47–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L47-L47) `<module>`; [e_invoice.py L48–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L48-L57) `EInvoiceAPI.create`; [e_invoice.py L59–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L59-L70) `EInvoiceAPI.setup`; [e_invoice.py L82–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L82-L86) `EInvoiceAPI.validate_enable_api`

**Tests cited** `TestRequestTimeout.test_timeout_sent_with_request`

---

<a id="i-einv-ewb-025"></a>

### I-EINV-EWB-025 · Enriched invoice credentials

`defaulting` · trigger `called-by:EnrichedEInvoiceAPI.setup` · applies to e-Invoice API · India-specific · confidence high

The enriched client uses ei/api and the fixed test account for 02AMBPG7773M002 in sandbox. Otherwise it loads the combined service credentials. It sets enriched authentication and sends `gstin`, `user_name`, password and `requestid` headers.

**Conditions**

- The enriched client uses ei/api and the fixed test account for 02AMBPG7773M002 in sandbox.
- Otherwise it loads the combined service credentials.

**Steps**

1. The enriched client uses ei/api and the fixed test account for 02AMBPG7773M002 in sandbox.
2. Otherwise it loads the combined service credentials.
3. It sets enriched authentication and sends `gstin`, `user_name`, password and `requestid` headers.

**Settings**

- GST Settings — Otherwise it loads the combined service credentials.

**Edge cases**

- The enriched client uses ei/api and the fixed test account for 02AMBPG7773M002 in sandbox.
- Otherwise it loads the combined service credentials.

**Evidence** [e_invoice.py L152–166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L152-L166) `EnrichedEInvoiceAPI.setup`; [e_invoice.py L72–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L72-L80) `EInvoiceAPI.set_default_headers`

---

<a id="i-einv-ewb-026"></a>

### I-EINV-EWB-026 · Standard invoice login

`integration` · trigger `called-by:StandardEInvoiceAPI.setup` · applies to e-Invoice API · India-specific · confidence high

The standard/ei/api client requires company GSTIN even under `bypass_auth`. Unless bypassed it loads combined credentials, Base64-encodes the application key, sets default headers and starts standard authentication. Login posts `UserName`, Password, `AppKey` and false `ForceRefreshAccessToken` to auth. It uses `AuthToken`, Data, Sek, Rek and Hmac as wire keys.

**Conditions**

- The standard/ei/api client requires company GSTIN even under `bypass_auth`.
- Unless bypassed it loads combined credentials, Base64-encodes the application key, sets default headers and starts standard authentication.
- Missing company registration prevents invoice access.

**Steps**

1. The standard/ei/api client requires company GSTIN even under `bypass_auth`.
2. Unless bypassed it loads combined credentials, Base64-encodes the application key, sets default headers and starts standard authentication.
3. Login posts `UserName`, Password, `AppKey` and false `ForceRefreshAccessToken` to auth.
4. It uses `AuthToken`, Data, Sek, Rek and Hmac as wire keys.

**Settings**

- GST Settings — Unless bypassed it loads combined credentials, Base64-encodes the application key, sets default headers and starts standard authentication.

**Refused when**

- Missing company registration prevents invoice access.

**Edge cases**

- Unless bypassed it loads combined credentials, Base64-encodes the application key, sets default headers and starts standard authentication.

**Evidence** [e_invoice.py L179–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L179-L193) `StandardEInvoiceAPI.setup`; [e_invoice.py L206–214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L206-L214) `StandardEInvoiceAPI.authenticate`; [e_invoice.py L37–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L37-L45) `<module>`; [e_invoice.py L72–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L72-L80) `EInvoiceAPI.set_default_headers`

**Tests cited** `TestEInvoiceAuth.test_full_einvoice_cycle_with_auth`

---

<a id="i-einv-ewb-027"></a>

### I-EINV-EWB-027 · Invoice token retry

`integration` · trigger `called-by:StandardEInvoiceAPI._make_request` · applies to e-Invoice API · India-specific · confidence high

Only error 1005 clears the token and invokes authentication again. The client repeats the original base request once and returns its response without another token check here.

**Conditions**

- Only error 1005 clears the token and invokes authentication again.
- The client repeats the original base request once and returns its response without another token check here.

**Edge cases**

- The client repeats the original base request once and returns its response without another token check here.

**Evidence** [e_invoice.py L195–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L195-L204) `StandardEInvoiceAPI._make_request`

---

<a id="i-einv-ewb-028"></a>

### I-EINV-EWB-028 · Recoverable invoice replies

`validation` · trigger `called-by:EInvoiceAPI.is_ignored_error` · applies to e-Invoice API · India-specific · confidence high

Enriched access matches a trimmed message prefix and retains the message. Standard access checks only the first error detail and combines its code and message. Codes 1005, 2150, 2283, 9999, 4002, 2148, 3028, 3029 and 3001 become `error_code` and `error_message` for caller handling. Other errors remain unhandled.

**Conditions**

- Standard access checks only the first error detail and combines its code and message.
- Codes 1005, 2150, 2283, 9999, 4002, 2148, 3028, 3029 and 3001 become `error_code` and `error_message` for caller handling.

**Evidence** [e_invoice.py L20–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L20-L35) `<module>`; [e_invoice.py L88–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L88-L97) `EInvoiceAPI.is_ignored_error`; [e_invoice.py L242–256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L242-L256) `StandardEInvoiceAPI.is_ignored_error`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_cancelled_shipping_gstin_enriched`, `TestEInvoice.test_generate_e_invoice_with_cancelled_shipping_gstin_standard`

---

<a id="i-einv-ewb-029"></a>

### I-EINV-EWB-029 · Standard invoice failures

`validation` · trigger `called-by:StandardEInvoiceAPI.handle_error_response` · applies to e-Invoice API · India-specific · confidence high

Only numeric zero Status denotes failure. The client formats each detail as code and message and checks server errors before allowing ignored codes.

**Conditions**

- Only numeric zero Status denotes failure.
- The client formats each detail as code and message and checks server errors before allowing ignored codes.

**Refused when**

- A remaining error reports invoice failure with all details separated by breaks or the formatted response when none exist.

**Edge cases**

- Only numeric zero Status denotes failure.

**Evidence** [e_invoice.py L216–240](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L216-L240) `StandardEInvoiceAPI.handle_error_response`

---

<a id="i-einv-ewb-030"></a>

### I-EINV-EWB-030 · Invoice operations

`integration` · trigger `called-by:EInvoiceAPI.get_e_invoice_by_irn, EInvoiceAPI.get_e_waybill_by_irn, EInvoiceAPI.get_gstin_info, EInvoiceAPI.sync_gstin_info, EInvoiceAPI.generate_irn, EInvoiceAPI.generate_e_waybill, EInvoiceAPI.cancel_irn, EInvoiceAPI.cancel_e_waybill` · applies to e-Invoice API · India-specific · confidence high

The client queries invoice/`irn` and `ewaybill`/`irn` by `irn` and master/`gstin` or master/syncgstin by `gstin`. It posts creation to invoice or `ewaybill` and cancellation to invoice/cancel or `ewayapi` respectively. Invoice creation normalizes duplicates before distance processing, while waybill creation goes straight to distance processing.

**Conditions**

- Invoice creation normalizes duplicates before distance processing, while waybill creation goes straight to distance processing.

**Steps**

1. The client queries invoice/`irn` and `ewaybill`/`irn` by `irn` and master/`gstin` or master/syncgstin by `gstin`.
2. It posts creation to invoice or `ewaybill` and cancellation to invoice/cancel or `ewayapi` respectively.
3. Invoice creation normalizes duplicates before distance processing, while waybill creation goes straight to distance processing.

**Evidence** [e_invoice.py L99–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L99-L100) `EInvoiceAPI.get_e_invoice_by_irn`; [e_invoice.py L102–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L102-L103) `EInvoiceAPI.get_e_waybill_by_irn`; [e_invoice.py L105–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L105-L112) `EInvoiceAPI.generate_irn`; [e_invoice.py L114–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L114-L116) `EInvoiceAPI.handle_duplicate_irn_response`; [e_invoice.py L118–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L118-L119) `EInvoiceAPI.cancel_irn`; [e_invoice.py L121–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L121-L124) `EInvoiceAPI.generate_e_waybill`; [e_invoice.py L126–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L126-L127) `EInvoiceAPI.cancel_e_waybill`; [e_invoice.py L142–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L142-L143) `EInvoiceAPI.get_gstin_info`; [e_invoice.py L145–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L145-L146) `EInvoiceAPI.sync_gstin_info`

---

<a id="i-einv-ewb-031"></a>

### I-EINV-EWB-031 · Duplicate invoice selection

`integration` · trigger `called-by:EnrichedEInvoiceAPI.handle_duplicate_irn_response` · applies to e-Invoice API · India-specific · confidence high

For an enriched result list the client picks the first `DUPIRN` information entry or the first element. Standard access applies that choice to `InfoDtls` only when it is a list and Irn is absent or empty. Otherwise the result is unchanged.

**Conditions**

- For an enriched result list the client picks the first `DUPIRN` information entry or the first element.
- Standard access applies that choice to `InfoDtls` only when it is a list and Irn is absent or empty.
- Otherwise the result is unchanged.

**Steps**

1. For an enriched result list the client picks the first `DUPIRN` information entry or the first element.
2. Standard access applies that choice to `InfoDtls` only when it is a list and Irn is absent or empty.
3. Otherwise the result is unchanged.

**Edge cases**

- Standard access applies that choice to `InfoDtls` only when it is a list and Irn is absent or empty.
- Otherwise the result is unchanged.

**Porting notes**

- An empty eligible list has no fallback element.
- The two clients use different response shapes. A present IRN takes priority over standard information details.

**Evidence** [e_invoice.py L171–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L171-L176) `EnrichedEInvoiceAPI.handle_duplicate_irn_response`; [e_invoice.py L261–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L261-L267) `StandardEInvoiceAPI.handle_duplicate_irn_response`

**Tests cited** `TestEInvoice.test_handle_duplicate_irn_response_enriched_api`, `TestEInvoice.test_handle_duplicate_irn_response_standard_api`

---

<a id="i-einv-ewb-032"></a>

### I-EINV-EWB-032 · Invoice portal distance

`defaulting` · trigger `called-by:EInvoiceAPI.update_distance` · applies to e-Invoice API · India-specific · confidence high

The client takes the first `EWBPPD` alert in enriched info or standard `InfoDtls`. If its Desc contains digits it assigns the first digit run as integer distance. Missing information or a failed match leaves distance unchanged.

**Conditions**

- If its Desc contains digits it assigns the first digit run as integer distance.
- Missing information or a failed match leaves distance unchanged.

**Steps**

1. The client takes the first `EWBPPD` alert in enriched info or standard `InfoDtls`.
2. If its Desc contains digits it assigns the first digit run as integer distance.
3. Missing information or a failed match leaves distance unchanged.

**Edge cases**

- Missing information or a failed match leaves distance unchanged.

**Evidence** [e_invoice.py L129–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L129-L140) `EInvoiceAPI.update_distance`; [e_invoice.py L168–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L168-L169) `EnrichedEInvoiceAPI.get_response_info`; [e_invoice.py L258–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L258-L259) `StandardEInvoiceAPI.get_response_info`; [__init__.py L1486–1486](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1486-L1486) `<module>`

---

<a id="i-einv-ewb-033"></a>

### I-EINV-EWB-033 · Waybill client selection

`integration` · trigger `called-by:EWaybillAPI.create` · applies to e-Waybill API · India-specific · confidence high

An explicit subclass wins. Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access, with standard as default. Both check enablement then scheduler availability and use document registration and log references when given, otherwise the explicit GSTIN. Fail-fast timeouts are 10 seconds to connect and 30 to read.

**Conditions**

- Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access, with standard as default.
- Both check enablement then scheduler availability and use document registration and log references when given, otherwise the explicit GSTIN.

**Steps**

1. An explicit subclass wins.
2. Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access, with standard as default.
3. Both check enablement then scheduler availability and use document registration and log references when given, otherwise the explicit GSTIN.
4. Fail-fast timeouts are 10 seconds to connect and 30 to read.

**Settings**

- GST Settings — Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access, with standard as default.

**Refused when**

- Disabled `enable_e_waybill` prevents setup and prompts the user to enable the feature.

**Edge cases**

- Otherwise `sandbox_mode` or `use_fallback_for_nic` selects enriched access, with standard as default.
- Both check enablement then scheduler availability and use document registration and log references when given, otherwise the explicit GSTIN.

**Evidence** [e_waybill.py L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L18-L23) `<module>`; [e_waybill.py L47–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L47-L47) `<module>`; [e_waybill.py L48–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L48-L57) `EWaybillAPI.create`; [e_waybill.py L59–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L59-L70) `EWaybillAPI.setup`; [e_waybill.py L82–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L82-L86) `EWaybillAPI.validate_enable_api`

---

<a id="i-einv-ewb-034"></a>

### I-EINV-EWB-034 · Enriched waybill credentials

`defaulting` · trigger `called-by:EnrichedEWaybillAPI.setup` · applies to e-Waybill API · India-specific · confidence high

The ewb/`ewayapi` client uses the fixed 05AAACG2115R1ZN test identity in sandbox and combined credentials otherwise. It installs enriched authentication and sends `gstin`, username, password and `requestid`.

**Conditions**

- The ewb/`ewayapi` client uses the fixed 05AAACG2115R1ZN test identity in sandbox and combined credentials otherwise.

**Settings**

- GST Settings — The ewb/`ewayapi` client uses the fixed 05AAACG2115R1ZN test identity in sandbox and combined credentials otherwise.

**Edge cases**

- The ewb/`ewayapi` client uses the fixed 05AAACG2115R1ZN test identity in sandbox and combined credentials otherwise.

**Evidence** [e_waybill.py L139–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L139-L154) `EnrichedEWaybillAPI.setup`; [e_waybill.py L72–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L72-L80) `EWaybillAPI.set_default_headers`

---

<a id="i-einv-ewb-035"></a>

### I-EINV-EWB-035 · Standard waybill login

`integration` · trigger `called-by:StandardEWaybillAPI.setup` · applies to e-Waybill API · India-specific · confidence high

The standard/ewb/ewayapi client requires company registration even when authentication is bypassed. Unless `bypass_auth` is set, it loads combined credentials, sets GSTIN, username, password and request identifier headers and authenticates. Login posts action ACCESSTOKEN with username, password and `app_key` to auth under standard/ewb. Wire keys are authtoken, data, sek, rek and hmac.

**Conditions**

- The standard/ewb/ewayapi client requires company registration even when authentication is bypassed.
- Unless `bypass_auth` is set, it loads combined credentials, sets GSTIN, username, password and request identifier headers and authenticates.
- Login posts action ACCESSTOKEN with username, password and `app_key` to auth under standard/ewb.

**Refused when**

- Missing company GSTIN blocks standard waybill access.

**Evidence** [e_waybill.py L161–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L161-L175) `StandardEWaybillAPI.setup`; [e_waybill.py L191–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L191-L200) `StandardEWaybillAPI.authenticate`; [e_waybill.py L37–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L37-L45) `<module>`; [e_waybill.py L72–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L72-L80) `EWaybillAPI.set_default_headers`

**Tests cited** `TestEWaybillAuth.test_ewaybill_with_auth`

---

<a id="i-einv-ewb-036"></a>

### I-EINV-EWB-036 · Waybill token retry

`integration` · trigger `called-by:StandardEWaybillAPI._make_request` · applies to e-Waybill API · India-specific · confidence high

Lists and tuples return directly. For other replies only error 238 clears the token, authenticates again and repeats the base request once.

**Conditions**

- For other replies only error 238 clears the token, authenticates again and repeats the base request once.

**Evidence** [e_waybill.py L177–189](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L177-L189) `StandardEWaybillAPI._make_request`

---

<a id="i-einv-ewb-037"></a>

### I-EINV-EWB-037 · Waybill queries

`integration` · trigger `called-by:EWaybillAPI.get_transporter_details, EWaybillAPI.get_e_waybill, EWaybillAPI.get_e_waybills_by_date` · applies to e-Waybill API · India-specific · confidence high

The waybill client performs independent GET requests. Transporter lookup passes `trn_no` to `GetTransporterDetails` under ewb/Master for enriched access or standard/ewb/master for standard access. Number lookup sends `ewbNo` to getewaybill in sandbox or GetEwayBill otherwise. Date lookup sends date to GetEwayBillsByDate and returns an empty list only for string error code 418, otherwise returning the reply.

**Conditions**

- Transporter lookup passes `trn_no` to `GetTransporterDetails` under ewb/Master for enriched access or standard/ewb/master for standard access.
- Number lookup sends `ewbNo` to getewaybill in sandbox or GetEwayBill otherwise.
- Date lookup sends date to GetEwayBillsByDate and returns an empty list only for string error code 418, otherwise returning the reply.

**Steps**

1. The waybill client performs independent GET requests.
2. Transporter lookup passes `trn_no` to `GetTransporterDetails` under ewb/Master for enriched access or standard/ewb/master for standard access.
3. Number lookup sends `ewbNo` to getewaybill in sandbox or GetEwayBill otherwise.
4. Date lookup sends date to GetEwayBillsByDate and returns an empty list only for string error code 418, otherwise returning the reply.

**Settings**

- GST Settings sandbox mode selects the lowercase number endpoint.

**Evidence** [e_waybill.py L91–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L91-L92) `EWaybillAPI.get_transporter_details`; [e_waybill.py L156–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L156-L158) `EnrichedEWaybillAPI.get_transporter_details`; [e_waybill.py L202–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L202-L204) `StandardEWaybillAPI.get_transporter_details`; [e_waybill.py L105–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L105-L107) `EWaybillAPI.get_e_waybill`; [e_waybill.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L109-L111) `EWaybillAPI.get_e_waybills_by_date`

**Tests cited** `TestEWaybillLookup.test_empty_day_is_an_empty_list`, `TestEWaybillLookup.test_empty_day_on_standard_api`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-038"></a>

### I-EINV-EWB-038 · Waybill action codes

`integration` · trigger `called-by:EWaybillAPI.post, EWaybillAPI.generate_e_waybill, EWaybillAPI.cancel_e_waybill, EWaybillAPI.update_vehicle_info, EWaybillAPI.update_transporter, EWaybillAPI.extend_validity` · applies to e-Waybill API · India-specific · confidence high

The client posts JSON with an action parameter. Generation uses `GENEWAYBILL` and updates distance, cancellation uses `CANEWB`, vehicle change uses `VEHEWB`, transporter change uses `UPDATETRANSPORTER` and extension uses `EXTENDVALIDITY`.

**Conditions**

- The client posts JSON with an action parameter.

**Evidence** [e_waybill.py L88–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L88-L89) `EWaybillAPI.post`; [e_waybill.py L113–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L113-L116) `EWaybillAPI.generate_e_waybill`; [e_waybill.py L118–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L118-L119) `EWaybillAPI.cancel_e_waybill`; [e_waybill.py L121–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L121-L122) `EWaybillAPI.update_vehicle_info`; [e_waybill.py L124–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L124-L125) `EWaybillAPI.update_transporter`; [e_waybill.py L127–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L127-L128) `EWaybillAPI.extend_validity`

---

<a id="i-einv-ewb-039"></a>

### I-EINV-EWB-039 · Direct portal distance

`defaulting` · trigger `called-by:EWaybillAPI.update_distance` · applies to e-Waybill API · India-specific · confidence high

Only an alert containing Distance and a digit run changes the result. The client converts the first run to integer distance.

**Conditions**

- Only an alert containing Distance and a digit run changes the result.

**Evidence** [e_waybill.py L130–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L130-L136) `EWaybillAPI.update_distance`; [__init__.py L1486–1486](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1486-L1486) `<module>`

---

<a id="i-einv-ewb-040"></a>

### I-EINV-EWB-040 · Recoverable waybill replies

`validation` · trigger `called-by:EWaybillAPI.is_ignored_error` · applies to e-Waybill API · India-specific · confidence high

Enriched access matches configured substrings for token failure, ownership or cancellation conflict, duplicate document, missing transporter and no records in that order, mapping to 238, 312, 604, 328 and 418. Standard access takes the first trimmed returned code in that set. Both retain the code and either the received enriched message or the configured standard description. No match leaves the failure active.

**Conditions**

- Enriched access matches configured substrings for token failure, ownership or cancellation conflict, duplicate document, missing transporter and no records in that order, mapping to 238, 312, 604, 328 and 418.

**Edge cases**

- Enriched access matches configured substrings for token failure, ownership or cancellation conflict, duplicate document, missing transporter and no records in that order, mapping to 238, 312, 604, 328 and 418.

**Evidence** [e_waybill.py L25–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L25-L35) `<module>`; [e_waybill.py L94–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L94-L103) `EWaybillAPI.is_ignored_error`; [e_waybill.py L206–218](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L206-L218) `StandardEWaybillAPI.is_ignored_error`

---

<a id="i-einv-ewb-041"></a>

### I-EINV-EWB-041 · Standard waybill failures

`validation` · trigger `called-by:StandardEWaybillAPI.handle_error_response` · applies to e-Waybill API · India-specific · confidence medium

Only numeric zero status triggers Base64 decoding and JSON parsing, replacing the error field. The client splits nonempty `errorCodes` at commas, checks server patterns before ignored codes and trims each remaining code. Each pair starts with an HTML break and uses its static explanation or the code itself. Although a four-space JSON fallback exists, missing codes yield a null collection which the base provider check attempts to iterate first.

**Conditions**

- Only numeric zero status triggers Base64 decoding and JSON parsing, replacing the error field.
- The client splits nonempty `errorCodes` at commas, checks server patterns before ignored codes and trims each remaining code.
- Each pair starts with an HTML break and uses its static explanation or the code itself.

**Refused when**

- An unignored set of codes reports waybill failure with code descriptions.
- Missing or empty codes can cause an iteration error before the fallback message.

**Porting notes**

- The standard path can pass a null code collection into the server error iterator.

**Evidence** [e_waybill.py L220–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L220-L249) `StandardEWaybillAPI.handle_error_response`; [e_waybill.py L251–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L251-L257) `StandardEWaybillAPI._extract_error_codes`; [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [base.py L289–298](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L289-L298) `<module>`; [base.py L299–302](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L299-L302) `BaseAPI.handle_server_error`

---

<a id="i-einv-ewb-042"></a>

### I-EINV-EWB-042 · Public lookup

`integration` · trigger `called-by:PublicAPI.setup, PublicAPI.get_gstin_info, PublicAPI.get_returns_info` · applies to GSTIN · India-specific · confidence high

The commonapi client logs an optional document reference and adds a `requestid`. Search uses TP with the stored GSTIN and returns tracking uses `RETTRACK` with GSTIN and financial year. The sandbox branch substituting fixed trade and legal names cannot normally run. The search stores its input on the client and issues a GET to search. Tracking issues a separate GET to returns with action, GSTIN and financial year.

**Conditions**

- Search uses TP with the stored GSTIN and returns tracking uses `RETTRACK` with GSTIN and financial year.

**Refused when**

- Sandbox setup refuses party autofill.

**Edge cases**

- Search uses TP with the stored GSTIN and returns tracking uses `RETTRACK` with GSTIN and financial year.
- The sandbox branch substituting fixed trade and legal names cannot normally run.

**Evidence** [public.py L9–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L9-L16) `<module>`; [public.py L17–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L17-L27) `PublicAPI.setup`; [public.py L29–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L29-L40) `PublicAPI.get_gstin_info`; [public.py L42–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L42-L43) `PublicAPI.get_returns_info`

---

<a id="i-einv-ewb-043"></a>

### I-EINV-EWB-043 · Public no-data outcomes

`state` · trigger `called-by:PublicAPI.is_ignored_error` · applies to GSTIN · India-specific · confidence high

The client trims `errorCode` and suppresses `RET13510` and `FO8000`, retaining the code. Only `FO8000` also marks the registration Invalid and restores the queried GSTIN. Other codes follow ordinary failure handling. That restoration assumes a prior search populated the client GSTIN.

**Conditions**

- Only `FO8000` also marks the registration Invalid and restores the queried GSTIN.

**Steps**

1. The client trims `errorCode` and suppresses `RET13510` and `FO8000`, retaining the code.
2. Only `FO8000` also marks the registration Invalid and restores the queried GSTIN.
3. Other codes follow ordinary failure handling.

**Evidence** [public.py L12–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L12-L15) `<module>`; [public.py L45–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L45-L60) `PublicAPI.is_ignored_error`; [public.py L29–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L29-L31) `PublicAPI.get_gstin_info`

**Tests cited** `TestGstinInvalidInfo.test_invalid_gstin`

---

<a id="i-einv-ewb-044"></a>

### I-EINV-EWB-044 · OTP exception boundary

`integration` · trigger `called-by:otp_handler` · applies to GST Credential · confidence high

The wrapper returns the attached service response for a requested or invalid OTP so the caller can continue the challenge.

**Conditions**

- The wrapper returns the attached service response for a requested or invalid OTP so the caller can continue the challenge.

**Refused when**

- All other exceptions propagate with the original failure.

**Edge cases**

- The wrapper returns the attached service response for a requested or invalid OTP so the caller can continue the challenge.

**Evidence** [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [taxpayer_base.py L35–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L35-L46) `otp_handler.wrapper`

---

<a id="i-einv-ewb-045"></a>

### I-EINV-EWB-045 · GSTN certificate replacement

`state` · trigger `called-by:StaticResourcesAPI.get_gstn_public_certificate` · applies to GST Credential · India-specific · confidence high

The static client retrieves `gstn_public_certificate` and persists the message in settings only on change, returning the new value.

**Conditions**

- The static client retrieves `gstn_public_certificate` and persists the message in settings only on change, returning the new value.

**Settings**

- GST Settings — The static client retrieves `gstn_public_certificate` and persists the message in settings only on change, returning the new value.

**Refused when**

- An unchanged certificate raises the supplied error or reports that the stored certificate is current.

**Evidence** [taxpayer_base.py L51–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L51-L62) `StaticResourcesAPI.get_gstn_public_certificate`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-046"></a>

### I-EINV-EWB-046 · NIC key replacement

`state` · trigger `called-by:StaticResourcesAPI.get_nic_public_key` · applies to GST Credential · India-specific · confidence high

The static client retrieves `nic_public_key` and saves the message in settings before returning it if different.

**Conditions**

- The static client retrieves `nic_public_key` and saves the message in settings before returning it if different.

**Settings**

- GST Settings — The static client retrieves `nic_public_key` and saves the message in settings before returning it if different.

**Refused when**

- An unchanged key raises the supplied error or reports that the key is current.

**Evidence** [taxpayer_base.py L64–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L64-L72) `StaticResourcesAPI.get_nic_public_key`

---

<a id="i-einv-ewb-047"></a>

### I-EINV-EWB-047 · Multipart result assembly

`integration` · trigger `called-by:FilesAPI.get_all` · applies to GST Credential · India-specific · confidence high

The file client decodes the Base64 key once and reads each URL in order with its hash under standard/gstn_/files, using absolute HTTPS endpoints directly. Each result replaces a still-empty accumulator. For matching keys it recursively merges dictionaries, concatenates lists, adds numeric pairs, ignores incoming nulls and otherwise replaces by deep copy. New keys are deep-copied and an empty list yields an empty mapping.

**Conditions**

- The file client decodes the Base64 key once and reads each URL in order with its hash under standard/gstn_/files, using absolute HTTPS endpoints directly.
- For matching keys it recursively merges dictionaries, concatenates lists, adds numeric pairs, ignores incoming nulls and otherwise replaces by deep copy.

**Evidence** [taxpayer_base.py L75–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L75-L92) `FilesAPI.get_all`; [__init__.py L1192–1212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1192-L1212) `<module>`; [base.py L114–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L114-L126) `BaseAPI.get_url`; [base.py L29–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L29-L30) `<module>`

---

<a id="i-einv-ewb-048"></a>

### I-EINV-EWB-048 · Download verification

`validation` · trigger `called-by:FilesAPI.process_response` · applies to GST Credential · India-specific · confidence high

The client compares the raw archive `sha256` digest in hexadecimal with the supplied hash before reading the first extractable .json member as UTF-8. It AES-decrypts that text, Base64-decodes the result and parses JSON into framework mappings.

**Conditions**

- The client compares the raw archive `sha256` digest in hexadecimal with the supplied hash before reading the first extractable .json member as UTF-8.

**Refused when**

- A digest mismatch stops the download and identifies the possibly damaged file by URL.

**Porting notes**

- No default result is assigned for an archive lacking a readable JSON member.

**Evidence** [taxpayer_base.py L94–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L94-L105) `FilesAPI.process_response`; [taxpayer_base.py L107–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L107-L109) `FilesAPI.decrypt_data`; [__init__.py L1215–1232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1215-L1232) `<module>`; [cryptography.py L46–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L46-L47) `hash_sha256`

---

<a id="i-einv-ewb-049"></a>

### I-EINV-EWB-049 · Request login challenge

`integration` · trigger `called-by:TaxpayerAuthenticate.request_otp` · applies to GST Credential · India-specific · confidence high

The client posts `OTPREQUEST` with application key and username to authenticate. Only `status_cd` equal to 1 produces an `otp_requested` response tagged with company GSTIN. Otherwise this method returns nothing.

**Conditions**

- The client posts `OTPREQUEST` with application key and username to authenticate.
- Only `status_cd` equal to 1 produces an `otp_requested` response tagged with company GSTIN.
- Otherwise this method returns nothing.

**Steps**

1. The client posts `OTPREQUEST` with application key and username to authenticate.
2. Only `status_cd` equal to 1 produces an `otp_requested` response tagged with company GSTIN.
3. Otherwise this method returns nothing.

**Refused when**

- Successful challenge dispatch interrupts the operation with a request for the OTP and carries the tagged reply.

**Edge cases**

- Otherwise this method returns nothing.

**Evidence** [taxpayer_base.py L130–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L130-L145) `TaxpayerAuthenticate.request_otp`

---

<a id="i-einv-ewb-050"></a>

### I-EINV-EWB-050 · Begin a fresh login

`state` · trigger `called-by:TaxpayerAuthenticate.autheticate_with_otp` · applies to GST Credential · India-specific · confidence high

With no OTP a background job registers a token reset after completion. Interactive login obtains the public IP from get-public-ip without the service prefix, clears the Returns token and records the IP by GSTIN and username, clears cached settings, updates the client and ip-usr header and requests an OTP.

**Conditions**

- With no OTP a background job registers a token reset after completion.
- Interactive login obtains the public IP from get-public-ip without the service prefix, clears the Returns token and records the IP by GSTIN and username, clears cached settings, updates the client and ip-usr header and requests an OTP.
- If no IP is returned the caller is told public IP retrieval failed.

**Refused when**

- A job without an OTP stops with an invalid authentication token.
- If no IP is returned the caller is told public IP retrieval failed.

**Edge cases**

- Interactive login obtains the public IP from get-public-ip without the service prefix, clears the Returns token and records the IP by GSTIN and username, clears cached settings, updates the client and ip-usr header and requests an OTP.

**Evidence** [taxpayer_base.py L147–172](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L147-L172) `TaxpayerAuthenticate.autheticate_with_otp`; [taxpayer_base.py L314–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L314-L326) `TaxpayerAuthenticate.get_public_ip`

**Tests cited** `TestStandardAuth.test_ip_usr_header_included_when_session_ip_set`, `TestStandardAuth.test_returns_api_ip_fetch_with_auth_token`, `TestStandardAuth.test_authenticate_with_otp_includes_ip_usr_header`

---

<a id="i-einv-ewb-051"></a>

### I-EINV-EWB-051 · Submit OTP or request filing verification

`integration` · trigger `called-by:TaxpayerAuthenticate.autheticate_with_otp, TaxpayerAuthenticate.initiate_otp_for_evc` · applies to GST Credential · India-specific · confidence high

With an OTP the client posts `AUTHTOKEN`, application key, username and OTP to authenticate, then caches authentication for that GSTIN for 15 minutes and returns the reply. A filing challenge instead uses GET with `EVCOTP`, PAN and `form_type`.

**Conditions**

- With an OTP the client posts `AUTHTOKEN`, application key, username and OTP to authenticate, then caches authentication for that GSTIN for 15 minutes and returns the reply.
- A filing challenge instead uses GET with `EVCOTP`, PAN and `form_type`.

**Edge cases**

- With an OTP the client posts `AUTHTOKEN`, application key, username and OTP to authenticate, then caches authentication for that GSTIN for 15 minutes and returns the reply.
- A filing challenge instead uses GET with `EVCOTP`, PAN and `form_type`.

**Evidence** [taxpayer_base.py L174–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L174-L190) `TaxpayerAuthenticate.autheticate_with_otp`; [taxpayer_base.py L212–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L212-L217) `TaxpayerAuthenticate.initiate_otp_for_evc`

---

<a id="i-einv-ewb-052"></a>

### I-EINV-EWB-052 · Renew live token

`integration` · trigger `called-by:TaxpayerAuthenticate.refresh_auth_token` · applies to GST Credential · India-specific · confidence high

No token, missing expiry or expiry at or before now prevents renewal. Otherwise the client sets its renewal flag, posts `REFRESHTOKEN` with application key, username and token to authenticate, and clears the flag even on failure.

**Conditions**

- No token, missing expiry or expiry at or before now prevents renewal.
- Otherwise the client sets its renewal flag, posts `REFRESHTOKEN` with application key, username and token to authenticate, and clears the flag even on failure.

**Edge cases**

- No token, missing expiry or expiry at or before now prevents renewal.
- Otherwise the client sets its renewal flag, posts `REFRESHTOKEN` with application key, username and token to authenticate, and clears the flag even on failure.

**Porting notes**

- Authentication state is shared by registration across requests.

**Evidence** [taxpayer_base.py L192–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L192-L210) `TaxpayerAuthenticate.refresh_auth_token`; [taxpayer_base.py L282–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L282-L292) `TaxpayerAuthenticate.get_auth_token`

**Tests cited** `TestReturnsLogin.test_login_stays_active_through_the_day`, `TestReturnsLogin.test_failed_renew_asks_for_otp`

---

<a id="i-einv-ewb-053"></a>

### I-EINV-EWB-053 · Returns session lifetime

`calculation` · trigger `called-by:TaxpayerAuthenticate.decrypt_response` · applies to GST Credential · India-specific · confidence high

When the taxpayer response has a truthy authentication token, the login processor copies it to the client. Independently it adds at most 360 minutes to now for a truthy expiry, trying integer conversion then truncating a numeric conversion and falling back to zero, with no lower bound. It decrypts a truthy session key with the application key and prepares it in Base64. Any populated fields, even repeated values, update the Returns credential by GSTIN and username and invalidate cached GST Settings. It returns the response.

**Conditions**

- The caller routes only replies containing a truthy token here. Falsy expiry or session key leaves that field alone.

**Formula**

Session expiry is now plus the smaller of integer expiry and 360 minutes.

**Evidence** [taxpayer_base.py L219–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L219-L252) `TaxpayerAuthenticate.decrypt_response`; [taxpayer_base.py L28–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L28-L30) `<module>`; [taxpayer_base.py L413–417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L413-L417) `TaxpayerBaseAPI.decrypt_response`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestReturnsLogin.test_login_stays_active_through_the_day`

---

<a id="i-einv-ewb-054"></a>

### I-EINV-EWB-054 · Protect login fields

`integration` · trigger `called-by:TaxpayerAuthenticate.encrypt_request` · applies to GST Credential · India-specific · confidence high

The client skips empty JSON. A supplied application key field receives session-key encryption during `REFRESHTOKEN` and certificate encryption otherwise. It uses the saved GSTN certificate or downloads a missing one and downloads again if validity ends before now. A supplied OTP receives application-key encryption. Both substitutions require truthy field values. Certificate encryption rechecks expiration as in [I-EINV-EWB-079](/kb/rules/i-einv-ewb-1/#i-einv-ewb-079).

**Conditions**

- The client skips empty JSON.
- A supplied application key field receives session-key encryption during `REFRESHTOKEN` and certificate encryption otherwise.
- It uses the saved GSTN certificate or downloads a missing one and downloads again if validity ends before now.

**Steps**

1. The client skips empty JSON.
2. A supplied application key field receives session-key encryption during `REFRESHTOKEN` and certificate encryption otherwise.
3. It uses the saved GSTN certificate or downloads a missing one and downloads again if validity ends before now.
4. A supplied OTP receives application-key encryption.

**Edge cases**

- The client skips empty JSON.
- A supplied application key field receives session-key encryption during `REFRESHTOKEN` and certificate encryption otherwise.
- It uses the saved GSTN certificate or downloads a missing one and downloads again if validity ends before now.

**Evidence** [taxpayer_base.py L254–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L254-L266) `TaxpayerAuthenticate.encrypt_request`; [taxpayer_base.py L268–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L268-L280) `TaxpayerAuthenticate.get_public_certificate`

---

<a id="i-einv-ewb-055"></a>

### I-EINV-EWB-055 · Conditional token reset

`state` · trigger `called-by:TaxpayerAuthenticate.reset_auth_token` · applies to GST Credential · India-specific · confidence high

A background request lacking the required OTP registers a reset after the job. The renewal worker resets directly when a returned reply indicates authorization failure. Reset clears token and IP only on Returns credentials matching client GSTIN, username and current token. It always clears cached GST Settings and commits outside tests even if a newer token prevented the write.

**Conditions**

- A background request lacking the required OTP registers a reset after the job.
- The renewal worker resets directly when a returned reply indicates authorization failure.
- Reset clears token and IP only on Returns credentials matching client GSTIN, username and current token.
- It always clears cached GST Settings and commits outside tests even if a newer token prevented the write.

**Steps**

1. A background request lacking the required OTP registers a reset after the job.
2. The renewal worker resets directly when a returned reply indicates authorization failure.
3. Reset clears token and IP only on Returns credentials matching client GSTIN, username and current token.
4. It always clears cached GST Settings and commits outside tests even if a newer token prevented the write.

**Refused when**

- A job needing an OTP registers cleanup and raises an invalid-token error.

**Porting notes**

- Authentication state is shared by registration across requests.

**Evidence** [taxpayer_base.py L294–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L294-L312) `TaxpayerAuthenticate.reset_auth_token`; [taxpayer_base.py L147–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L147-L152) `TaxpayerAuthenticate.autheticate_with_otp`; [gstr_utils.py L85–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L85-L91) `<module>`

**Tests cited** `TestReturnsLogin.test_failed_renew_keeps_a_new_login`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-056"></a>

### I-EINV-EWB-056 · Returns headers

`integration` · trigger `called-by:TaxpayerBaseAPI.setup` · applies to GST Credential · India-specific · confidence high

The standard/gstn_ service loads Returns credentials without requiring a password. Headers include registration, its first two characters as state-cd, username, a 32-character transaction identifier and saved session IP.

**Conditions**

- The standard/gstn_ service loads Returns credentials without requiring a password.

**Settings**

- GST Settings — The standard/gstn_ service loads Returns credentials without requiring a password.

**Refused when**

- Sandbox mode prevents Returns access.

**Edge cases**

- The standard/gstn_ service loads Returns credentials without requiring a password.

**Evidence** [taxpayer_base.py L329–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L329-L353) `TaxpayerBaseAPI.setup`

**Tests cited** `TestStandardAuth.test_ip_usr_header_included_when_session_ip_set`

---

<a id="i-einv-ewb-057"></a>

### I-EINV-EWB-057 · Authenticated request routing

`integration` · trigger `called-by:TaxpayerBaseAPI._request` · applies to GST Credential · India-specific · confidence medium

The taxpayer client reads a token only with a strictly future expiry. Without one or with a supplied OTP it initiates authentication, returning challenge or invalid-code replies directly if returned. It sends the previously read token, even if null, plus a truthy type in both role and type headers and a truthy period in the period header. Caller parameters override action and the default GET registration. POST and PUT enable GSTR Action linkage on the instance for subsequent logging as well. Authorization failure starts a fresh OTP flow without replay.

**Conditions**

- The taxpayer client reads a token only with a strictly future expiry.
- Without one or with a supplied OTP it initiates authentication, returning challenge or invalid-code replies directly if returned.
- It sends the previously read token, even if null, plus a truthy type in both role and type headers and a truthy period in the period header.
- POST and PUT enable GSTR Action linkage on the instance for subsequent logging as well.
- Authorization failure starts a fresh OTP flow without replay.

**Porting notes**

- The local token variable is not refreshed after successful OTP submission.
- Authentication state is shared by registration across requests.

**Open questions**

- After OTP success, does the caller issue another request to pick up the new token before a protected operation?

**Evidence** [taxpayer_base.py L355–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L355-L391) `TaxpayerBaseAPI._request`; [taxpayer_base.py L393–395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L393-L395) `TaxpayerBaseAPI.get`; [taxpayer_base.py L397–399](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L397-L399) `TaxpayerBaseAPI.post`; [taxpayer_base.py L401–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L401-L403) `TaxpayerBaseAPI.put`; [taxpayer_base.py L282–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L282-L292) `TaxpayerAuthenticate.get_auth_token`

---

<a id="i-einv-ewb-058"></a>

### I-EINV-EWB-058 · Decrypt taxpayer replies

`validation` · trigger `called-by:TaxpayerBaseAPI.decrypt_response` · applies to GST Credential · India-specific · confidence high

After error checks, replies with an authentication token use login processing. Otherwise the client decrypts any response key with the session key and uses it to decrypt and remove nonempty data. It verifies any HMAC against those decrypted bytes before Base64 decoding and JSON parsing into result.

**Conditions**

- After error checks, replies with an authentication token use login processing.
- Otherwise the client decrypts any response key with the session key and uses it to decrypt and remove nonempty data.
- It verifies any HMAC against those decrypted bytes before Base64 decoding and JSON parsing into result.

**Refused when**

- A mismatched digest stops processing with an integrity failure.

**Edge cases**

- Otherwise the client decrypts any response key with the session key and uses it to decrypt and remove nonempty data.

**Porting notes**

- The returns decryption path passes the response key into decryption even if that key is absent.

**Evidence** [taxpayer_base.py L405–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L405-L406) `TaxpayerBaseAPI.before_request`; [taxpayer_base.py L408–411](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L408-L411) `TaxpayerBaseAPI.process_response`; [taxpayer_base.py L413–432](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L413-L432) `TaxpayerBaseAPI.decrypt_response`

---

<a id="i-einv-ewb-059"></a>

### I-EINV-EWB-059 · Sign returns data

`integration` · trigger `called-by:TaxpayerBaseAPI.encrypt_request` · applies to GST Credential · India-specific · confidence high

After login-field protection, the client serializes truthy data to JSON, Base64-encodes it and encrypts the encoded text with the session key. EVC writes sign using the encoded `sid` as HMAC key. Other submissions write `hmac` using the session key. Both digest the Base64 bytes before encryption.

**Conditions**

- After login-field protection, the client serializes truthy data to JSON, Base64-encodes it and encrypts the encoded text with the session key.
- Both digest the Base64 bytes before encryption.

**Steps**

1. After login-field protection, the client serializes truthy data to JSON, Base64-encodes it and encrypts the encoded text with the session key.
2. EVC writes sign using the encoded `sid` as HMAC key.
3. Other submissions write `hmac` using the session key.
4. Both digest the Base64 bytes before encryption.

**Evidence** [taxpayer_base.py L434–449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L434-L449) `TaxpayerBaseAPI.encrypt_request`

---

<a id="i-einv-ewb-060"></a>

### I-EINV-EWB-060 · Taxpayer rejection

`validation` · trigger `called-by:TaxpayerBaseAPI.handle_error_response` · applies to GST Credential · India-specific · confidence high

Only numeric zero `status_cd` invokes ignored-error classification. A resulting `invalid_public_key` triggers a static certificate refresh with an invalid-key diagnostic.

**Conditions**

- Only numeric zero `status_cd` invokes ignored-error classification.
- A resulting `invalid_public_key` triggers a static certificate refresh with an invalid-key diagnostic.

**Refused when**

- Unclassified failures display the nested error message or the entire formatted response.

**Edge cases**

- Only numeric zero `status_cd` invokes ignored-error classification.

**Evidence** [taxpayer_base.py L451–466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L451-L466) `TaxpayerBaseAPI.handle_error_response`

---

<a id="i-einv-ewb-061"></a>

### I-EINV-EWB-061 · Taxpayer error mapping

`integration` · trigger `called-by:TaxpayerBaseAPI.is_ignored_error` · applies to GST Credential · India-specific · confidence high

The client annotates known errors with registration and type. `RETOTPREQUEST` and `EVCREQUEST` request a challenge, `AUTH4033` means invalid OTP, and `AUTH158`, `AUTH4038`, `OTP0011` and RT-`R1R3BAV`-1007 mean authorization failed. `TEC4002` means invalid public key except during renewal when it means authorization failed. `RET13506`, `RET00003` and `RET09001` carry expired or wrong code, filing readiness and missing summary outcomes respectively. Unknown codes remain unhandled.

**Conditions**

- The client annotates known errors with registration and type.
- `TEC4002` means invalid public key except during renewal when it means authorization failed.
- `RET13506`, `RET00003` and `RET09001` carry expired or wrong code, filing readiness and missing summary outcomes respectively.

**Steps**

1. The client annotates known errors with registration and type.
2. `RETOTPREQUEST` and `EVCREQUEST` request a challenge, `AUTH4033` means invalid OTP, and `AUTH158`, `AUTH4038`, `OTP0011` and RT-`R1R3BAV`-1007 mean authorization failed.
3. `TEC4002` means invalid public key except during renewal when it means authorization failed.
4. `RET13506`, `RET00003` and `RET09001` carry expired or wrong code, filing readiness and missing summary outcomes respectively.
5. Unknown codes remain unhandled.

**Refused when**

- A challenge raises the OTP request with its reply.
- An invalid code raises the invalid OTP response.

**Edge cases**

- `RET13506`, `RET00003` and `RET09001` carry expired or wrong code, filing readiness and missing summary outcomes respectively.

**Evidence** [taxpayer_base.py L116–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L116-L128) `<module>`; [taxpayer_base.py L332–336](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L332-L336) `<module>`; [taxpayer_base.py L468–487](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L468-L487) `TaxpayerBaseAPI.is_ignored_error`

**Tests cited** `TestReturnsLogin.test_failed_renew_asks_for_otp`

---

<a id="i-einv-ewb-062"></a>

### I-EINV-EWB-062 · Retrieve taxpayer files

`integration` · trigger `called-by:TaxpayerBaseAPI.get_files` · applies to GST Credential · India-specific · confidence high

An optional OTP goes to a separate authentication step. The file-detail GET to the chosen endpoint includes action, GSTIN, period and token, also sending the period header when populated. The client returns queued and `no_docs_found` results unchanged. It passes any other returned reply to the complete file loader in [I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047). A supplied OTP travels with application key and username to authentication. The file request itself has no OTP parameter. The wrapper can return challenge or invalid-code data or restart authentication on authorization failure under [I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057).

**Conditions**

- The file-detail GET to the chosen endpoint includes action, GSTIN, period and token, also sending the period header when populated.
- Only queued and no-document results bypass file loading when the request wrapper returns a response.

**Steps**

1. An optional OTP goes to a separate authentication step.
2. The file-detail GET to the chosen endpoint includes action, GSTIN, period and token, also sending the period header when populated.
3. The client returns queued and `no_docs_found` results unchanged.
4. It passes any other returned reply to the complete file loader in [I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047).
5. A supplied OTP travels with application key and username to authentication.
6. The file request itself has no OTP parameter.
7. The wrapper can return challenge or invalid-code data or restart authentication on authorization failure under [I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057).

**Evidence** [taxpayer_base.py L489–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L489-L501) `TaxpayerBaseAPI.get_files`; [taxpayer_base.py L366–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L366-L391) `TaxpayerBaseAPI._request`; [taxpayer_base.py L393–395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L393-L395) `TaxpayerBaseAPI.get`; [taxpayer_base.py L174–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L174-L182) `TaxpayerAuthenticate.autheticate_with_otp`

**Audit** round 1: inaccurate, then corrected

---

<a id="i-einv-ewb-063"></a>

### I-EINV-EWB-063 · Probe login

`validation` · trigger `called-by:TaxpayerBaseAPI.validate_auth_token, TaxpayerBaseAPI.fetch_filing_preference` · applies to GST Credential · India-specific · confidence high

A cached authenticated registration skips probing. Otherwise the client requests `GETPREF` for the current financial year at returns and on completion marks that registration authenticated for 15 minutes. The preference lookup returns the response member. The probe ignores its value and caches success on normal return.

**Conditions**

- A cached authenticated registration skips probing.
- Otherwise the client requests `GETPREF` for the current financial year at returns and on completion marks that registration authenticated for 15 minutes.

**Edge cases**

- A cached authenticated registration skips probing.
- Otherwise the client requests `GETPREF` for the current financial year at returns and on completion marks that registration authenticated for 15 minutes.

**Porting notes**

- Authentication state is shared by registration across requests.

**Evidence** [taxpayer_base.py L503–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L503-L522) `TaxpayerBaseAPI.validate_auth_token`; [taxpayer_base.py L524–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L524-L525) `TaxpayerBaseAPI.fetch_filing_preference`

---

<a id="i-einv-ewb-064"></a>

### I-EINV-EWB-064 · Financial year label

`calculation` · trigger `called-by:TaxpayerBaseAPI.get_fy` · applies to GST Credential · India-specific · confidence high

Before April the taxpayer client uses the preceding year as start. Otherwise it starts with the current year. It joins the full start year and the last two digits of the following year with a hyphen.

**Conditions**

- Before April the taxpayer client uses the preceding year as start.
- Otherwise it starts with the current year.
- It joins the full start year and the last two digits of the following year with a hyphen.

**Steps**

1. Before April the taxpayer client uses the preceding year as start.
2. Otherwise it starts with the current year.
3. It joins the full start year and the last two digits of the following year with a hyphen.

**Edge cases**

- Otherwise it starts with the current year.

**Formula**

Start year is current year minus one when month is below 4, otherwise current year.

**Evidence** [taxpayer_base.py L527–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L527-L535) `TaxpayerBaseAPI.get_fy`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-065"></a>

### I-EINV-EWB-065 · Taxpayer invoice scope

`validation` · trigger `called-by:EInvoiceAPI.setup` · applies to Taxpayer e-Invoice · India-specific · confidence high

A document supplies company GSTIN and audit reference in preference to a separate registration. The client then delegates to taxpayer setup. `EINV30107`, `EINV30108` and `EINV30118` indicate no documents and `EINV30109` indicates queued work.

**Conditions**

- An absent company GSTIN prevents invoice retrieval.

**Refused when**

- Sandbox access is unsupported.
- An absent company GSTIN prevents invoice retrieval.

**Evidence** [taxpayer_e_invoice.py L9–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L9-L34) `EInvoiceAPI.setup`

---

<a id="i-einv-ewb-066"></a>

### I-EINV-EWB-066 · Taxpayer invoice downloads

`integration` · trigger `called-by:EInvoiceAPI.get_irn_list, EInvoiceAPI.get_irn_details, EInvoiceAPI.download_files` · applies to Taxpayer e-Invoice · India-specific · confidence high

`IRNLIST` sends period, supply type, optional supplier and recipient as `rtnprd`, `suptyp`, `stin` and `rtin`. `IRNDTL` takes the IRN without a period. `FILEDETL` retrieves files by period and token. All use einvoice and accept an OTP. The list GET supplies the period in the query alone. Optional registrations default to null. File details follow [I-EINV-EWB-062](/kb/rules/i-einv-ewb-1/#i-einv-ewb-062).

**Conditions**

- `IRNDTL` takes the IRN without a period.

**Steps**

1. `IRNLIST` sends period, supply type, optional supplier and recipient as `rtnprd`, `suptyp`, `stin` and `rtin`.
2. `IRNDTL` takes the IRN without a period.
3. `FILEDETL` retrieves files by period and token.
4. All use einvoice and accept an OTP.

**Evidence** [taxpayer_e_invoice.py L36–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L36-L55) `EInvoiceAPI.get_irn_list`; [taxpayer_e_invoice.py L57–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L57-L65) `EInvoiceAPI.get_irn_details`; [taxpayer_e_invoice.py L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L67-L68) `EInvoiceAPI.download_files`; [taxpayer_e_invoice.py L9–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L9-L10) `<module>`

---

<a id="i-einv-ewb-067"></a>

### I-EINV-EWB-067 · Returns response categories

`integration` · trigger `called-by:ReturnsAPI.is_ignored_error` · applies to GST returns · India-specific · confidence high

`RET11416`, `RET13508`, `RET13509`, `RET13510`, `RET2B1016`, RT-3BAS1009, `RET11417` and `RETWEB_04` indicate no documents. `RET2B1023` and `GTR2B`-002 indicate missing generation, `RET2B1018` an early request and `RTN_24` queued processing. `RET11402` and `RET2B1010` mean authorization failed. `GTR2B`-001 and `RTNECO`-01 mean inapplicability and `IMS2005` means no generation needed.

**Conditions**

- `RET2B1023` and `GTR2B`-002 indicate missing generation, `RET2B1018` an early request and `RTN_24` queued processing.

**Steps**

1. `RET11416`, `RET13508`, `RET13509`, `RET13510`, `RET2B1016`, RT-3BAS1009, `RET11417` and `RETWEB_04` indicate no documents.
2. `RET2B1023` and `GTR2B`-002 indicate missing generation, `RET2B1018` an early request and `RTN_24` queued processing.
3. `RET11402` and `RET2B1010` mean authorization failed.
4. `GTR2B`-001 and `RTNECO`-01 mean inapplicability and `IMS2005` means no generation needed.

**Edge cases**

- `RET2B1023` and `GTR2B`-002 indicate missing generation, `RET2B1018` an early request and `RTN_24` queued processing.

**Evidence** [taxpayer_returns.py L12–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L12-L34) `<module>`

---

<a id="i-einv-ewb-068"></a>

### I-EINV-EWB-068 · Filing preparation

`integration` · trigger `called-by:ReturnsAPI.download_files, ReturnsAPI.get_return_status, ReturnsAPI.proceed_to_file` · applies to GST returns · India-specific · confidence high

At returns the client retrieves files by `FILEDET` or checks `RETSTATUS` with period and reference. To proceed it posts `RETNEWPTF` to returns/gstrptf with type and period, sending registration and period in data. Only nil returns add `isnil` set to Y. Status is a GET with the period and reference ID as query parameters. Status and preparation accept a separate OTP, while file retrieval passes none.

**Conditions**

- At returns the client retrieves files by `FILEDET` or checks `RETSTATUS` with period and reference.
- To proceed it posts `RETNEWPTF` to returns/gstrptf with type and period, sending registration and period in data.
- Only nil returns add `isnil` set to Y.

**Steps**

1. At returns the client retrieves files by `FILEDET` or checks `RETSTATUS` with period and reference.
2. To proceed it posts `RETNEWPTF` to returns/gstrptf with type and period, sending registration and period in data.
3. Only nil returns add `isnil` set to Y.

**Edge cases**

- At returns the client retrieves files by `FILEDET` or checks `RETSTATUS` with period and reference.
- To proceed it posts `RETNEWPTF` to returns/gstrptf with type and period, sending registration and period in data.
- Only nil returns add `isnil` set to Y.

**Evidence** [taxpayer_returns.py L36–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L36-L37) `ReturnsAPI.download_files`; [taxpayer_returns.py L39–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L39-L46) `ReturnsAPI.get_return_status`; [taxpayer_returns.py L48–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L48-L63) `ReturnsAPI.proceed_to_file`

---

<a id="i-einv-ewb-069"></a>

### I-EINV-EWB-069 · Inward return retrieval

`integration` · trigger `called-by:GSTR2bAPI.get_data, GSTR2bAPI.regenerate, GSTR2bAPI.generation_status, GSTR2aAPI.get_data` · applies to GST returns · India-specific · confidence high

GSTR-2A sends the caller action and `ret_period` to returns/gstr2a. GSTR-2B uses `GET2B` with `rtnprd` and only a truthy `file_num` at returns/gstr2b. Regeneration uses PUT `GEN2B` with `rtin` and itcprd and polling uses `GENSTS2B` with registration and `int_tran_id`. Both retrieval calls accept an OTP and set the period header. Neither regeneration nor status polling supplies that header.

**Conditions**

- GSTR-2B uses `GET2B` with `rtnprd` and only a truthy `file_num` at returns/gstr2b.
- Regeneration uses PUT `GEN2B` with `rtin` and itcprd and polling uses `GENSTS2B` with registration and `int_tran_id`.

**Steps**

1. GSTR-2A sends the caller action and `ret_period` to returns/gstr2a.
2. GSTR-2B uses `GET2B` with `rtnprd` and only a truthy `file_num` at returns/gstr2b.
3. Regeneration uses PUT `GEN2B` with `rtin` and itcprd and polling uses `GENSTS2B` with registration and `int_tran_id`.

**Edge cases**

- GSTR-2A sends the caller action and `ret_period` to returns/gstr2a.
- GSTR-2B uses `GET2B` with `rtnprd` and only a truthy `file_num` at returns/gstr2b.

**Evidence** [taxpayer_returns.py L66–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L66-L69) `<module>`; [taxpayer_returns.py L70–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L70-L81) `GSTR2bAPI.get_data`; [taxpayer_returns.py L83–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L83-L90) `GSTR2bAPI.regenerate`; [taxpayer_returns.py L92–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L92-L100) `GSTR2bAPI.generation_status`; [taxpayer_returns.py L101–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L101-L105) `<module>`; [taxpayer_returns.py L106–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L106-L113) `GSTR2aAPI.get_data`

---

<a id="i-einv-ewb-070"></a>

### I-EINV-EWB-070 · Outward filing scope

`validation` · trigger `called-by:GSTR1API.setup` · applies to GST returns · India-specific · confidence high

For GSTR-1 a supplied document overrides the explicit registration with its `gstin` and sets the audit reference. A valid selection passes to taxpayer setup.

**Conditions**

- For GSTR-1 a supplied document overrides the explicit registration with its `gstin` and sets the audit reference.

**Refused when**

- No registration stops access and requests the company GSTIN.

**Evidence** [taxpayer_returns.py L116–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L116-L130) `GSTR1API.setup`

---

<a id="i-einv-ewb-071"></a>

### I-EINV-EWB-071 · Outward return operations

`integration` · trigger `called-by:GSTR1API.get_gstr_1_data, GSTR1API.get_einvoice_data, GSTR1API.save_gstr_1_data, GSTR1API.reset_gstr_1_data, GSTR1API.file_gstr_1` · applies to GST returns · India-specific · confidence high

For the period, returns/gstr1 accepts a caller-selected read action, PUT `RETSAVE` with data or POST `RESET` with registration and period. `EINV` reads a section at returns/einvoice. Filing posts `RETFILE` with summary data, EVC and a `sid` made from PAN and OTP separated by a vertical bar. Both reads carry the period in the query and header, and the electronic invoice read uses `sec` for the section. Reads, save and reset accept a login OTP separately.

**Conditions**

- For the period, returns/gstr1 accepts a caller-selected read action, PUT `RETSAVE` with data or POST `RESET` with registration and period.
- Filing posts `RETFILE` with summary data, EVC and a `sid` made from PAN and OTP separated by a vertical bar.

**Steps**

1. For the period, returns/gstr1 accepts a caller-selected read action, PUT `RETSAVE` with data or POST `RESET` with registration and period.
2. `EINV` reads a section at returns/einvoice.
3. Filing posts `RETFILE` with summary data, EVC and a `sid` made from PAN and OTP separated by a vertical bar.

**Edge cases**

- For the period, returns/gstr1 accepts a caller-selected read action, PUT `RETSAVE` with data or POST `RESET` with registration and period.
- `EINV` reads a section at returns/einvoice.

**Evidence** [taxpayer_returns.py L132–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L132-L140) `GSTR1API.get_gstr_1_data`; [taxpayer_returns.py L142–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L142-L149) `GSTR1API.get_einvoice_data`; [taxpayer_returns.py L151–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L151-L157) `GSTR1API.save_gstr_1_data`; [taxpayer_returns.py L159–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L159-L171) `GSTR1API.reset_gstr_1_data`; [taxpayer_returns.py L173–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L173-L183) `GSTR1API.file_gstr_1`

---

<a id="i-einv-ewb-072"></a>

### I-EINV-EWB-072 · Summary return submission

`integration` · trigger `called-by:GSTR3bAPI.setup, GSTR3bAPI.get_data, GSTR3bAPI.save_gstr3b, GSTR3bAPI.submit_gstr3b, GSTR3bAPI.save_offset_liability_gstr3b, GSTR3bAPI.file_gstr_3b` · applies to GST returns · India-specific · confidence high

The returns/gstr3b client retains its period across calls. It reads `RETSUM` by registration and period, saves with PUT `RETSAVE`, submits with POST `RETSUBMIT` and offsets with PUT `RETOFFSET`. Filing posts `RETFILE` with data, EVC and `sid` formed by joining PAN and OTP with a vertical bar.

**Conditions**

- It reads `RETSUM` by registration and period, saves with PUT `RETSAVE`, submits with POST `RETSUBMIT` and offsets with PUT `RETOFFSET`.
- Filing posts `RETFILE` with data, EVC and `sid` formed by joining PAN and OTP with a vertical bar.

**Steps**

1. The returns/gstr3b client retains its period across calls.
2. It reads `RETSUM` by registration and period, saves with PUT `RETSAVE`, submits with POST `RETSUBMIT` and offsets with PUT `RETOFFSET`.
3. Filing posts `RETFILE` with data, EVC and `sid` formed by joining PAN and OTP with a vertical bar.

**Edge cases**

- The returns/gstr3b client retains its period across calls.

**Evidence** [taxpayer_returns.py L186–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L186-L188) `<module>`; [taxpayer_returns.py L189–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L189-L191) `GSTR3bAPI.setup`; [taxpayer_returns.py L193–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L193-L199) `GSTR3bAPI.get_data`; [taxpayer_returns.py L201–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L201-L209) `GSTR3bAPI.save_gstr3b`; [taxpayer_returns.py L211–219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L211-L219) `GSTR3bAPI.submit_gstr3b`; [taxpayer_returns.py L221–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L221-L229) `GSTR3bAPI.save_offset_liability_gstr3b`; [taxpayer_returns.py L231–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L231-L241) `GSTR3bAPI.file_gstr_3b`

---

<a id="i-einv-ewb-073"></a>

### I-EINV-EWB-073 · Liability and interest requests

`integration` · trigger `called-by:GSTR3bAPI.get_itc_liab_data, GSTR3bAPI.validate_3b_against_auto_calc, GSTR3bAPI.get_system_calc_interest, GSTR3bAPI.recompute_interest, GSTR3bAPI.save_past_liab, GSTR3bAPI.setup` · applies to GST returns · India-specific · confidence high

For the configured period the summary return client reads `AUTOLIAB` and `RETINT` by registration and period. It posts `VALID` with supplied data or `CMPINT` with registration under `gstn` and period under `ret_period`. It saves prior liability via PUT `RETBKP`.

**Conditions**

- For the configured period the summary return client reads `AUTOLIAB` and `RETINT` by registration and period.
- It posts `VALID` with supplied data or `CMPINT` with registration under `gstn` and period under `ret_period`.

**Steps**

1. For the configured period the summary return client reads `AUTOLIAB` and `RETINT` by registration and period.
2. It posts `VALID` with supplied data or `CMPINT` with registration under `gstn` and period under `ret_period`.
3. It saves prior liability via PUT `RETBKP`.

**Evidence** [taxpayer_returns.py L243–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L243-L249) `GSTR3bAPI.get_itc_liab_data`; [taxpayer_returns.py L251–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L251-L259) `GSTR3bAPI.validate_3b_against_auto_calc`; [taxpayer_returns.py L261–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L261-L267) `GSTR3bAPI.get_system_calc_interest`; [taxpayer_returns.py L269–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L269-L277) `GSTR3bAPI.recompute_interest`; [taxpayer_returns.py L279–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L279-L284) `GSTR3bAPI.save_past_liab`; [taxpayer_returns.py L186–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L186-L191) `GSTR3bAPI.setup`

---

<a id="i-einv-ewb-074"></a>

### I-EINV-EWB-074 · Balance requests

`integration` · trigger `called-by:GSTR3bAPI.get_itc_reversal_bal, GSTR3bAPI.get_rcm_bal, GSTR3bAPI.get_opening_bal, GSTR3bAPI.get_rcm_opening_bal, GSTR3bAPI.save_opening_bal, GSTR3bAPI.submit_rcm_opening_bal, GSTR3bAPI.setup` · applies to GST returns · India-specific · confidence high

For the configured period and GSTIN the client reads reversal and reverse-charge closing balances using `CLOSINGBAL` and `RCMCLOSINGBAL`, and opening balances using `OPENINGBAL` and `RCMOPNBAL` respectively. Opening submissions post data with `SAVEOB` or `SAVERCMOPNBAL`. The four reads put the period in a header and the GSTIN in query parameters.

**Conditions**

- For the configured period and GSTIN the client reads reversal and reverse-charge closing balances using `CLOSINGBAL` and `RCMCLOSINGBAL`, and opening balances using `OPENINGBAL` and `RCMOPNBAL` respectively.
- Opening submissions post data with `SAVEOB` or `SAVERCMOPNBAL`.

**Evidence** [taxpayer_returns.py L286–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L286-L292) `GSTR3bAPI.get_itc_reversal_bal`; [taxpayer_returns.py L294–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L294-L300) `GSTR3bAPI.get_rcm_bal`; [taxpayer_returns.py L302–308](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L302-L308) `GSTR3bAPI.get_opening_bal`; [taxpayer_returns.py L310–316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L310-L316) `GSTR3bAPI.get_rcm_opening_bal`; [taxpayer_returns.py L318–323](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L318-L323) `GSTR3bAPI.save_opening_bal`; [taxpayer_returns.py L325–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L325-L333) `GSTR3bAPI.submit_rcm_opening_bal`; [taxpayer_returns.py L186–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L186-L191) `GSTR3bAPI.setup`; [taxpayer_base.py L373–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L373-L385) `TaxpayerBaseAPI._request`

---

<a id="i-einv-ewb-075"></a>

### I-EINV-EWB-075 · IMS retrieval

`integration` · trigger `called-by:IMSAPI.get_data, IMSAPI.download_files, IMSAPI.get_files` · applies to GST returns · India-specific · confidence high

At returns/ims the client reads `GETINV` by registration and section. `FILEDET` sends registration and token with the period header. Only queued replies bypass file assembly.

**Conditions**

- `FILEDET` sends registration and token with the period header.
- Only queued replies bypass file assembly.

**Steps**

1. At returns/ims the client reads `GETINV` by registration and section.
2. `FILEDET` sends registration and token with the period header.
3. Only queued replies bypass file assembly.

**Edge cases**

- At returns/ims the client reads `GETINV` by registration and section.

**Evidence** [taxpayer_returns.py L336–339](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L336-L339) `<module>`; [taxpayer_returns.py L340–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L340-L348) `IMSAPI.get_data`; [taxpayer_returns.py L350–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L350-L351) `IMSAPI.download_files`; [taxpayer_returns.py L353–364](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L353-L364) `IMSAPI.get_files`

---

<a id="i-einv-ewb-076"></a>

### I-EINV-EWB-076 · IMS changes

`integration` · trigger `called-by:IMSAPI.save, IMSAPI.reset, IMSAPI.get_request_status` · applies to GST returns · India-specific · confidence high

The IMS client sends PUT actions `SAVE` or `RESETIMS` with recipient registration and invoice data under `rtin` and invdata, setting `reqtyp` to `SAVE` or `RESET` respectively. `REQSTS` checks the registration and internal transaction identifier.

**Conditions**

- The IMS client sends PUT actions `SAVE` or `RESETIMS` with recipient registration and invoice data under `rtin` and invdata, setting `reqtyp` to `SAVE` or `RESET` respectively.

**Evidence** [taxpayer_returns.py L366–373](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L366-L373) `IMSAPI.save`; [taxpayer_returns.py L375–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L375-L386) `IMSAPI.reset`; [taxpayer_returns.py L388–393](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L388-L393) `IMSAPI.get_request_status`; [taxpayer_returns.py L336–338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L336-L338) `<module>`

---

<a id="i-einv-ewb-077"></a>

### I-EINV-EWB-077 · Session cipher format

`integration` · trigger `called-by:aes_encrypt_data, aes_decrypt_data` · applies to GST API clients · confidence high

The utility encodes string keys as bytes. It pads encoded plaintext to a 16-byte block boundary, encrypts with AES in ECB mode and returns Base64 text. Reading reverses Base64, decryption and padding to return bytes.

**Conditions**

- It pads encoded plaintext to a 16-byte block boundary, encrypts with AES in ECB mode and returns Base64 text.

**Steps**

1. The utility encodes string keys as bytes.
2. It pads encoded plaintext to a 16-byte block boundary, encrypts with AES in ECB mode and returns Base64 text.
3. Reading reverses Base64, decryption and padding to return bytes.

**Edge cases**

- It pads encoded plaintext to a 16-byte block boundary, encrypts with AES in ECB mode and returns Base64 text.

**Evidence** [cryptography.py L15–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L15-L27) `aes_encrypt_data`; [cryptography.py L30–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L30-L38) `aes_decrypt_data`

**Tests cited** `TestStandardAuth.test_encryption_decryption_roundtrip`

---

<a id="i-einv-ewb-078"></a>

### I-EINV-EWB-078 · Digest formats

`integration` · trigger `called-by:hmac_sha256, hash_sha256` · applies to GST API clients · confidence high

The keyed helper returns the Base64 representation of a binary HMAC computed using `sha256`. The unkeyed helper returns a hexadecimal `sha256` digest.

**Edge cases**

- The keyed helper returns the Base64 representation of a binary `sha256` HMAC.
- The unkeyed helper returns a hexadecimal `sha256` digest.

**Evidence** [cryptography.py L41–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L41-L43) `hmac_sha256`; [cryptography.py L46–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L46-L47) `hash_sha256`

---

<a id="i-einv-ewb-079"></a>

### I-EINV-EWB-079 · Certificate encryption

`validation` · trigger `called-by:encrypt_using_public_key` · applies to GST API clients · confidence high

Empty input produces no ciphertext. Otherwise the utility loads a PEM X.509 certificate, exports the public key in `SubjectPublicKeyInfo` format and encrypts bytes or encoded text using RSA `PKCS1_v1_5`, returning Base64 text.

**Conditions**

- Otherwise the utility loads a PEM X.509 certificate, exports the public key in `SubjectPublicKeyInfo` format and encrypts bytes or encoded text using RSA `PKCS1_v1_5`, returning Base64 text.
- When the certificate ends strictly before the current time, encryption reports an expired certificate.

**Refused when**

- When the certificate ends strictly before the current time, encryption reports an expired certificate.

**Edge cases**

- Empty input produces no ciphertext.
- Otherwise the utility loads a PEM X.509 certificate, exports the public key in `SubjectPublicKeyInfo` format and encrypts bytes or encoded text using RSA `PKCS1_v1_5`, returning Base64 text.

**Evidence** [cryptography.py L50–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L50-L74) `encrypt_using_public_key`

---

<a id="i-einv-ewb-080"></a>

### I-EINV-EWB-080 · Print refresh

`automation` · trigger `before_print` · applies to e-Waybill Log · India-specific · confidence high

Before printing, the log skips retrieval only if data exists and `is_latest_data` is set. Otherwise it loads the referenced transaction, refreshes waybill details, requests log delivery and shows a green notice. Only during a pending web response and if the log is absent from the document list does delivery apply field read permissions, append the log and collect document information.

**Conditions**

- Before printing, the log skips retrieval only if data exists and `is_latest_data` is set.
- Otherwise it loads the referenced transaction, refreshes waybill details, requests log delivery and shows a green notice.
- Only during a pending web response and if the log is absent from the document list does delivery apply field read permissions, append the log and collect document information.

**Evidence** [e_waybill_log.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L13-L20) `eWaybillLog.before_print`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `<module>`

**Tests cited** `TestEWaybill.test_print_e_waybill`

---

<a id="i-einv-ewb-081"></a>

### I-EINV-EWB-081 · Explicit log refresh

`permission` · trigger `api:india_compliance.gst_india.doctype.e_waybill_log.e_waybill_log.fetch_latest_data` · applies to e-Waybill Log · India-specific · confidence high

The POST endpoint loads the named waybill log with read permission and the linked document with print permission, running load hooks for each. It fetches details and requests log delivery. Only during a pending web response and if the log is absent from the document list does delivery apply field read permissions, append the log and collect document information.

**Conditions**

- The POST endpoint loads the named waybill log with read permission and the linked document with print permission, running load hooks for each.
- Only during a pending web response and if the log is absent from the document list does delivery apply field read permissions, append the log and collect document information.

**Refused when**

- Missing read access to the log or print access to its reference stops retrieval with a permission failure.

**Evidence** [e_waybill_log.py L23–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L23-L28) `fetch_latest_data`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `<module>`

---

<a id="i-einv-ewb-082"></a>

### I-EINV-EWB-082 · Classification length

`validation` · trigger `validate` · applies to GST HSN Code · India-specific · confidence high

When `validate_hsn_code` is off, validation skips both checks. Otherwise the character count must be 4, 6 or 8 and at least `min_hsn_digits` converted to integer, trying numeric truncation next and defaulting to zero. An empty allowed set rejects all codes. This check does not inspect digit content.

**Conditions**

- When `validate_hsn_code` is off, validation skips both checks.
- Otherwise the character count must be 4, 6 or 8 and at least `min_hsn_digits` converted to integer, trying numeric truncation next and defaulting to zero.

**Settings**

- GST Settings controls classification validation and the minimum length.

**Refused when**

- An empty code prompts for a classification.
- A length outside the filtered set produces the permitted lengths.

**Evidence** [gst_hsn_code.py L16–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L16-L17) `GSTHSNCode.validate`; [gst_hsn_code.py L115–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L115-L133) `validate_hsn_code`; [__init__.py L632–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L632-L643) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [gst_settings.py L55–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L55-L61) `GSTSettings.validate`

**Tests cited** `TestGSTHSNCode.test_validate_hsn_when_validate_hsn_code_disabled`, `TestGSTHSNCode.test_validate_hsn_with_invalid_hsn_length`, `TestGSTHSNCode.test_validate_hsn_with_8_digit_setting`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-083"></a>

### I-EINV-EWB-083 · Authorize tax overwrite

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_hsn_code.gst_hsn_code.update_taxes_in_item_master` · applies to GST HSN Code · India-specific · confidence high

The endpoint requires Item write permission before queuing the supplied taxes and HSN on the long queue. It returns 1 upon scheduling.

**Conditions**

- The endpoint requires Item write permission before queuing the supplied taxes and HSN on the long queue.
- Missing Item write permission denies the request.

**Refused when**

- Missing Item write permission denies the request.

**Edge cases**

- It returns 1 upon scheduling.

**Evidence** [gst_hsn_code.py L20–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L20-L25) `update_taxes_in_item_master`

**Tests cited** `TestGSTHSNCode.test_update_taxes_in_item_master`

---

<a id="i-einv-ewb-084"></a>

### I-EINV-EWB-084 · Replace matching item taxes

`state` · trigger `called-by:update_item_document` · applies to GST HSN Code · India-specific · confidence high

The worker parses tax JSON and selects all readable Item names matching `gst_hsn_code` without a page limit, using the default creation-descending Item order. No matches end the job. For matches it deletes Item Tax rows by parent name alone, inserts replacements only for nonempty taxes, and stamps items and comments at one common time.

**Conditions**

- The worker parses tax JSON and selects all readable Item names matching `gst_hsn_code` without a page limit, using the default creation-descending Item order.
- For matches it deletes Item Tax rows by parent name alone, inserts replacements only for nonempty taxes, and stamps items and comments at one common time.

**Porting notes**

- Deletion uses the parent name filter alone. Bulk writes bypass ordinary per-item saves.

**Evidence** [gst_hsn_code.py L28–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L28-L43) `update_item_document`; [__init__.py L1384–1403](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1403) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [item.json L1219–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.json#L1219-L1220) `<module>`; [utils.py L114–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L132) `<module>`

**Tests cited** `TestGSTHSNCode.test_update_taxes_in_item_master`

---

<a id="i-einv-ewb-085"></a>

### I-EINV-EWB-085 · Tax row replication

`defaulting` · trigger `called-by:_bulk_insert_item_taxes` · applies to GST HSN Code · India-specific · confidence high

For each item and tax in input order the worker builds an Item Tax child under taxes with a random 10-character name, template, category and effective date. Missing lower and upper rates default to zero and a missing index defaults to the one-based position. It bulk-inserts a nonempty batch. Explicit null values for rates and index survive these defaults.

**Conditions**

- For each item and tax in input order the worker builds an Item Tax child under taxes with a random 10-character name, template, category and effective date.
- Missing lower and upper rates default to zero and a missing index defaults to the one-based position.

**Steps**

1. For each item and tax in input order the worker builds an Item Tax child under taxes with a random 10-character name, template, category and effective date.
2. Missing lower and upper rates default to zero and a missing index defaults to the one-based position.
3. It bulk-inserts a nonempty batch.

**Edge cases**

- Missing lower and upper rates default to zero and a missing index defaults to the one-based position.

**Evidence** [gst_hsn_code.py L46–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L46-L69) `_bulk_insert_item_taxes`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-086"></a>

### I-EINV-EWB-086 · Audit overwritten items

`automation` · trigger `called-by:_update_item_modified_timestamp, _add_comment_to_items` · applies to GST HSN Code · India-specific · confidence high

The worker stamps matching items with the supplied time or now and current user. For every item it bulk-creates an informational comment identifying the source classification with a random 10-character name, current user as author and owner and matching creation and modification times. Empty item lists produce no comments. The same user also fills comment email and both modification-user fields.

**Conditions**

- The worker stamps matching items with the supplied time or now and current user.
- For every item it bulk-creates an informational comment identifying the source classification with a random 10-character name, current user as author and owner and matching creation and modification times.

**Steps**

1. The worker stamps matching items with the supplied time or now and current user.
2. For every item it bulk-creates an informational comment identifying the source classification with a random 10-character name, current user as author and owner and matching creation and modification times.
3. Empty item lists produce no comments.

**Edge cases**

- Empty item lists produce no comments.

**Evidence** [gst_hsn_code.py L72–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L72-L79) `_update_item_modified_timestamp`; [gst_hsn_code.py L82–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L82-L112) `_add_comment_to_items`

---

<a id="i-einv-ewb-087"></a>

### I-EINV-EWB-087 · Settings prompts

`defaulting` · trigger `onload` · applies to GST Settings · India-specific · confidence high

On load, enabled API access with a settings or site secret exposes the global missing-category flag when truthy. The account offer appears only when both secrets and the dismissal flag are absent, independently of the enable switch.

**Conditions**

- On load, enabled API access with a settings or site secret exposes the global missing-category flag when truthy.
- The account offer appears only when both secrets and the dismissal flag are absent, independently of the enable switch.

**Settings**

- API access needs `enable_api` and either `api_secret` or site `ic_api_secret`.

**Evidence** [gst_settings.py L45–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L45-L50) `GSTSettings.onload`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

---

<a id="i-einv-ewb-088"></a>

### I-EINV-EWB-088 · Settings save order

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

Validation first applies dependent defaults. Outside installation it checks API activation, accounts, invoice dates, credentials, refresh interval and non-taxable treatment in order. Even during installation it then processes authentication, retry scheduling, invoice status updates and state uniqueness in that order.

**Conditions**

- Outside installation it checks API activation, accounts, invoice dates, credentials, refresh interval and non-taxable treatment in order.
- Even during installation it then processes authentication, retry scheduling, invoice status updates and state uniqueness in that order.

**Settings**

- GST Settings — Outside installation it checks API activation, accounts, invoice dates, credentials, refresh interval and non-taxable treatment in order.

**Evidence** [gst_settings.py L52–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L66) `GSTSettings.validate`

---

<a id="i-einv-ewb-089"></a>

### I-EINV-EWB-089 · Taxable treatment advisory

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

When invoicing is enabled and `nil_exempt_e_invoice_treatment` changes to Generate with Taxable Values, an orange advisory warns that the resulting zero-rated return data can be inconsistent. Other selections and unchanged values are silent.

**Conditions**

- Settings validation runs this check outside installation.
- When invoicing is enabled and `nil_exempt_e_invoice_treatment` changes to Generate with Taxable Values, an orange advisory warns that the resulting zero-rated return data can be inconsistent.

**Settings**

- GST Settings — When invoicing is enabled and `nil_exempt_e_invoice_treatment` changes to Generate with Taxable Values, an orange advisory warns that the resulting zero-rated return data can be inconsistent.

**Edge cases**

- When invoicing is enabled and `nil_exempt_e_invoice_treatment` changes to Generate with Taxable Values, an orange advisory warns that the resulting zero-rated return data can be inconsistent.
- Other selections and unchanged values are silent.

**Evidence** [gst_settings.py L68–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L68-L84) `GSTSettings.warn_for_nil_exempt_e_invoice_treatment`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`

---

<a id="i-einv-ewb-090"></a>

### I-EINV-EWB-090 · Reclassify after configuration changes

`automation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

A change to `enable_e_invoice`, `e_invoice_applicable_from`, `apply_e_invoice_only_for_selected_companies`, `e_invoice_from_pi_applicable_from` or the applicable company rows queues reclassification after commit on the long queue with timeout 6000. Only a purchase date change alone limits the job to Purchase Invoice. Other qualifying changes include Sales Invoice too. The child comparison treats new documents or different lengths as changed. It compares rows by position with dates converted to strings, ignoring creation, modification time and modifying user.

**Conditions**

- A change to `enable_e_invoice`, `e_invoice_applicable_from`, `apply_e_invoice_only_for_selected_companies`, `e_invoice_from_pi_applicable_from` or the applicable company rows queues reclassification after commit on the long queue with timeout 6000.
- Only a purchase date change alone limits the job to Purchase Invoice.

**Steps**

1. A change to `enable_e_invoice`, `e_invoice_applicable_from`, `apply_e_invoice_only_for_selected_companies`, `e_invoice_from_pi_applicable_from` or the applicable company rows queues reclassification after commit on the long queue with timeout 6000.
2. Only a purchase date change alone limits the job to Purchase Invoice.
3. Other qualifying changes include Sales Invoice too.

**Settings**

- GST Settings — A change to `enable_e_invoice`, `e_invoice_applicable_from`, `apply_e_invoice_only_for_selected_companies`, `e_invoice_from_pi_applicable_from` or the applicable company rows queues reclassification after commit on the long queue with timeout 6000.

**Evidence** [gst_settings.py L86–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L86-L114) `GSTSettings.update_e_invoice_status`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`; [document.py L1198–1225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1198-L1225) `<module>`

---

<a id="i-einv-ewb-091"></a>

### I-EINV-EWB-091 · Intrastate state uniqueness

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

Validation tracks every state in `e_waybill_threshold_for_intrastate` in row order, including empty values.

**Conditions**

- A state occurs more than once in the intrastate threshold rows.

**Settings**

- GST Settings — Validation tracks every state in `e_waybill_threshold_for_intrastate` in row order, including empty values.

**Refused when**

- A repeated state stops saving and identifies the row and state.

**Edge cases**

- Validation tracks every state in `e_waybill_threshold_for_intrastate` in row order, including empty values.

**Evidence** [gst_settings.py L116–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L116-L127) `GSTSettings.validate_unique_states`

---

<a id="i-einv-ewb-092"></a>

### I-EINV-EWB-092 · Secret change

`automation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

Only a changed, nonempty `api_secret` invokes `post_login` during validation to clear the global `ic_auth_session` and set `ic_api_promo_dismissed`. Clearing the secret does not invoke it.

**Conditions**

- Only a changed, nonempty `api_secret` invokes `post_login` during validation to clear the global `ic_auth_session` and set `ic_api_promo_dismissed`.

**Settings**

- GST Settings — Only a changed, nonempty `api_secret` invokes `post_login` during validation to clear the global `ic_auth_session` and set `ic_api_promo_dismissed`.

**Evidence** [gst_settings.py L129–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L129-L131) `GSTSettings.clear_api_auth_session`; [__init__.py L40–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L40-L42) `<module>`; [__init__.py L72–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L72-L77) `<module>`

---

<a id="i-einv-ewb-093"></a>

### I-EINV-EWB-093 · Coupled settings

`defaulting` · trigger `validate` · applies to GST Settings · India-specific · confidence high

Enabling `attach_e_waybill_print` forces `fetch_e_waybill_data` on. Enabling `enable_auto_reconciliation` forces `keep_gst_login_till_api_access_ends` on. Turning off either controlling switch does not undo the dependent choice.

**Conditions**

- Enabling `attach_e_waybill_print` forces `fetch_e_waybill_data` on.
- Enabling `enable_auto_reconciliation` forces `keep_gst_login_till_api_access_ends` on.

**Steps**

1. Enabling `attach_e_waybill_print` forces `fetch_e_waybill_data` on.
2. Enabling `enable_auto_reconciliation` forces `keep_gst_login_till_api_access_ends` on.
3. Turning off either controlling switch does not undo the dependent choice.

**Settings**

- GST Settings — Enabling `attach_e_waybill_print` forces `fetch_e_waybill_data` on.
- GST Settings — Enabling `enable_auto_reconciliation` forces `keep_gst_login_till_api_access_ends` on.

**Evidence** [gst_settings.py L133–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L133-L139) `GSTSettings.update_dependant_fields`

**Tests cited** `TestGSTSettings.test_auto_reconciliation_keeps_gst_login_till_api_access_ends`

---

<a id="i-einv-ewb-094"></a>

### I-EINV-EWB-094 · Purchase start date

`defaulting` · trigger `validate` · applies to GST Settings · India-specific · confidence high

With `enable_e_invoice` on and `e_invoice_from_pi_applicable_from` empty, the purchase start defaults to the later of 2026-12-15 and `e_invoice_applicable_from`, using the former if both inputs are missing. An existing purchase date survives.

**Conditions**

- With `enable_e_invoice` on and `e_invoice_from_pi_applicable_from` empty, the purchase start defaults to the later of 2026-12-15 and `e_invoice_applicable_from`, using the former if both inputs are missing.

**Settings**

- GST Settings — With `enable_e_invoice` on and `e_invoice_from_pi_applicable_from` empty, the purchase start defaults to the later of 2026-12-15 and `e_invoice_applicable_from`, using the former if both inputs are missing.

**Edge cases**

- With `enable_e_invoice` on and `e_invoice_from_pi_applicable_from` empty, the purchase start defaults to the later of 2026-12-15 and `e_invoice_applicable_from`, using the former if both inputs are missing.

**Evidence** [gst_settings.py L141–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L141-L145) `GSTSettings.update_dependant_fields`; [e_invoice.py L18–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L18-L19) `<module>`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_applicable_from_date_is_filled_when_enabled`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-095"></a>

### I-EINV-EWB-095 · Feature field deployment

`automation` · trigger `on_update` · applies to GST Settings · India-specific · confidence high

After updating settings, changed `enable_e_waybill`, `enable_e_invoice` and `enable_reverse_charge_in_sales` values set the hidden flag to the inverse of each switch for matching custom fields and clear the cache for each affected type. Changing `enable_e_waybill_from_asset_movement` to enabled invokes waybill naming setup. The update also clears bootinfo cache keys.

**Conditions**

- After updating settings, changed `enable_e_waybill`, `enable_e_invoice` and `enable_reverse_charge_in_sales` values set the hidden flag to the inverse of each switch for matching custom fields and clear the cache for each affected type.

**Steps**

1. After updating settings, changed `enable_e_waybill`, `enable_e_invoice` and `enable_reverse_charge_in_sales` values set the hidden flag to the inverse of each switch for matching custom fields and clear the cache for each affected type.
2. Changing `enable_e_waybill_from_asset_movement` to enabled invokes waybill naming setup.
3. The update also clears bootinfo cache keys.

**Settings**

- GST Settings — After updating settings, changed `enable_e_waybill`, `enable_e_invoice` and `enable_reverse_charge_in_sales` values set the hidden flag to the inverse of each switch for matching custom fields and clear the cache for each affected type.
- GST Settings — Changing `enable_e_waybill_from_asset_movement` to enabled invokes waybill naming setup.

**Evidence** [gst_settings.py L147–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L147-L150) `GSTSettings.on_update`; [gst_settings.py L254–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L254-L269) `GSTSettings.update_custom_fields`; [custom_fields.py L15–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L15-L35) `<module>`

---

<a id="i-einv-ewb-096"></a>

### I-EINV-EWB-096 · Retry job switch

`state` · trigger `validate` · applies to GST Settings · India-specific · confidence high

Only a change in `enable_retry_einv_ewb_generation` updates the scheduled generation retry job. It marks the job stopped when disabled and clears that marker when enabled.

**Conditions**

- Only a change in `enable_retry_einv_ewb_generation` updates the scheduled generation retry job.
- It marks the job stopped when disabled and clears that marker when enabled.

**Settings**

- GST Settings — Only a change in `enable_retry_einv_ewb_generation` updates the scheduled generation retry job.

**Evidence** [gst_settings.py L152–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L152-L161) `GSTSettings.update_retry_e_invoice_e_waybill_scheduled_job`

---

<a id="i-einv-ewb-097"></a>

### I-EINV-EWB-097 · Service registration choice

`defaulting` · trigger `called-by:GSTSettings.get_gstin_with_credentials` · applies to GST Settings · India-specific · confidence high

No service returns nothing, as do Returns without settings and invoice or waybill requests whose feature is disabled. The latter services share the combined credential label when enabled. The first matching service row supplies its GSTIN, with no fallback if absent.

**Conditions**

- No service returns nothing, as do Returns without settings and invoice or waybill requests whose feature is disabled.
- The latter services share the combined credential label when enabled.
- The first matching service row supplies its GSTIN, with no fallback if absent.

**Steps**

1. No service returns nothing, as do Returns without settings and invoice or waybill requests whose feature is disabled.
2. The latter services share the combined credential label when enabled.
3. The first matching service row supplies its GSTIN, with no fallback if absent.

**Edge cases**

- No service returns nothing, as do Returns without settings and invoice or waybill requests whose feature is disabled.
- The first matching service row supplies its GSTIN, with no fallback if absent.

**Evidence** [gst_settings.py L163–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L163-L181) `GSTSettings.get_gstin_with_credentials`

---

<a id="i-einv-ewb-098"></a>

### I-EINV-EWB-098 · Account uniqueness

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

The validator preloads account companies and checks all nonempty central, state, integrated, cess and non-ad-valorem cess accounts across `gst_accounts` rows. It remembers each account across fields and companies. It loads names and owners only for referenced accounts, then checks each row in the listed tax order.

**Conditions**

- Settings validation runs this check outside installation.
- The account field is populated and the same account was already seen in this validation pass.

**Settings**

- GST Settings — The validator preloads account companies and checks all nonempty central, state, integrated, cess and non-ad-valorem cess accounts across `gst_accounts` rows.

**Refused when**

- A repeated account stops validation with its row and account name.

**Evidence** [gst_settings.py L183–221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L183-L221) `GSTSettings.validate_gst_accounts`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`

**Tests cited** `TestGSTSettings.test_validate_duplicate_account`

---

<a id="i-einv-ewb-099"></a>

### I-EINV-EWB-099 · Per-company account types

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

The validator keeps a separate list of account types for every company. Different companies may use the same type. The check runs after the accounts on that row and includes blank types.

**Conditions**

- Settings validation runs this check outside installation.
- The validator keeps a separate list of account types for every company.

**Refused when**

- A repeated type within a company stops saving with the row, type and company.

**Evidence** [gst_settings.py L234–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L234-L245) `GSTSettings.validate_gst_accounts`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`; [gst_settings.py L206–213](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L206-L213) `GSTSettings.validate_gst_accounts`

**Tests cited** `TestGSTSettings.test_validate_duplicate_account_type_for_each_company`

---

<a id="i-einv-ewb-100"></a>

### I-EINV-EWB-100 · Account ownership

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

For each nonempty configured account, the validator compares its retrieved company with the row company and accumulates mismatches before reporting them together. A missing lookup supplies a null owner. Duplicate accounts or types stop validation before this aggregate error.

**Conditions**

- Settings validation runs this check outside installation.
- For each nonempty configured account, the validator compares its retrieved company with the row company and accumulates mismatches before reporting them together.

**Refused when**

- Any mismatch prevents saving and identifies each affected row, account and retrieved owner.
- A repeated account stops validation with its row and account name.
- A repeated type within a company stops saving with the row, type and company.

**Evidence** [gst_settings.py L187–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L187-L210) `GSTSettings.validate_gst_accounts`; [gst_settings.py L223–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L223-L232) `GSTSettings.validate_gst_accounts`; [gst_settings.py L247–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L247-L252) `GSTSettings.validate_gst_accounts`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`; [gst_settings.py L213–221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L213-L221) `GSTSettings.validate_gst_accounts`; [gst_settings.py L234–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L234-L245) `GSTSettings.validate_gst_accounts`

**Tests cited** `TestGSTSettings.test_validate_account_company`

---

<a id="i-einv-ewb-101"></a>

### I-EINV-EWB-101 · General invoice effective date

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

Only `enable_api` together with `enable_e_invoice` activates these checks. Company selection delegates to row validation after the general date check. A supplied general date must be on or after 2021-01-01 even in selected-company mode.

**Conditions**

- Settings validation runs this check outside installation.
- Only `enable_api` together with `enable_e_invoice` activates these checks.
- Company selection delegates to row validation after the general date check.
- A supplied general date must be on or after 2021-01-01 even in selected-company mode.
- Without selected-company mode a missing general date is reported as mandatory.

**Settings**

- GST Settings — Only `enable_api` together with `enable_e_invoice` activates these checks.

**Refused when**

- Without selected-company mode a missing general date is reported as mandatory.
- An earlier general date produces the minimum allowed date.

**Evidence** [gst_settings.py L271–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L271-L293) `GSTSettings.validate_e_invoice_applicability_date`; [gst_settings.py L41–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L41-L41) `<module>`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`

**Tests cited** `TestGSTSettings.test_validate_e_invoice_applicability_date`, `TestGSTSettings.test_validate_applicable_from_in_e_invoice`

---

<a id="i-einv-ewb-102"></a>

### I-EINV-EWB-102 · Company invoice dates

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

With API and invoicing enabled and `apply_e_invoice_only_for_selected_companies` set, the validator requires a populated table. It checks each row for a date, then the 2021-01-01 lower bound, then company uniqueness.

**Conditions**

- Settings validation runs this check outside installation.
- With API and invoicing enabled and `apply_e_invoice_only_for_selected_companies` set, the validator requires a populated table.
- It checks each row for a date, then the 2021-01-01 lower bound, then company uniqueness.
- A missing `applicable_from` reports the affected row.

**Settings**

- GST Settings — With API and invoicing enabled and `apply_e_invoice_only_for_selected_companies` set, the validator requires a populated table.

**Refused when**

- An empty selection prompts for a company.
- A missing `applicable_from` reports the affected row.
- An earlier date reports the row and earliest permitted date.
- A repeated company identifies the duplicate row and company.

**Evidence** [gst_settings.py L292–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L292-L293) `GSTSettings.validate_e_invoice_applicability_date`; [gst_settings.py L364–393](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L364-L393) `GSTSettings.validate_e_invoice_applicable_companies`; [gst_settings.py L41–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L41-L41) `<module>`; [gst_settings.py L271–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L271-L273) `GSTSettings.validate_e_invoice_applicability_date`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`

**Tests cited** `TestGSTSettings.test_validate_e_invoice_applicable_companies_without_applicable_from`, `TestGSTSettings.test_validate_company_in_e_invoice_applicable_company`, `TestGSTSettings.test_validate_e_invoice_applicable_companies_with_applicable_from`

---

<a id="i-einv-ewb-103"></a>

### I-EINV-EWB-103 · Credential requirements

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

Only enabled API access and a change to credentials, `enable_api`, `enable_e_invoice`, `enable_e_waybill` or `sandbox_mode` trigger validation. Returns rows receive a generated 32-character application key when absent or of another length. Other services require a password. The child comparison treats new documents or different lengths as changed. It compares rows by position with dates converted to strings, ignoring creation, modification time and modifying user.

**Conditions**

- Settings validation runs this check outside installation.
- Only enabled API access and a change to credentials, `enable_api`, `enable_e_invoice`, `enable_e_waybill` or `sandbox_mode` trigger validation.
- Returns rows receive a generated 32-character application key when absent or of another length.
- Other services require a password.

**Settings**

- GST Settings — Only enabled API access and a change to credentials, `enable_api`, `enable_e_invoice`, `enable_e_waybill` or `sandbox_mode` trigger validation.

**Refused when**

- A non-Returns row without a password produces a mandatory-field error identifying row and service.

**Edge cases**

- Returns rows receive a generated 32-character application key when absent or of another length.

**Evidence** [gst_settings.py L295–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L295-L317) `GSTSettings.validate_credentials`; [gst_settings.py L340–349](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L340-L349) `GSTSettings.should_validate_credentials`; [gst_settings.py L351–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L351-L353) `GSTSettings.validate_app_key`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`; [document.py L1198–1225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1198-L1225) `<module>`

**Tests cited** `TestGSTSettings.test_validate_credentials`, `TestGSTSettings.test_no_credentials_warning_on_unrelated_update`

---

<a id="i-einv-ewb-104"></a>

### I-EINV-EWB-104 · Missing service advisory

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

With enabled API access and changed credentials or API, invoice, waybill or sandbox switches, the validator warns about missing combined credentials if either feature is enabled. Sandbox, setup wizard and any existing combined service row suppress the advisory. The child comparison treats new documents or different lengths as changed. It compares rows by position with dates converted to strings, ignoring creation, modification time and modifying user.

**Conditions**

- Settings validation runs this check outside installation.
- With enabled API access and changed credentials or API, invoice, waybill or sandbox switches, the validator warns about missing combined credentials if either feature is enabled.

**Settings**

- GST Settings — With enabled API access and changed credentials or API, invoice, waybill or sandbox switches, the validator warns about missing combined credentials if either feature is enabled.

**Edge cases**

- With enabled API access and changed credentials or API, invoice, waybill or sandbox switches, the validator warns about missing combined credentials if either feature is enabled.
- Sandbox, setup wizard and any existing combined service row suppress the advisory.

**Evidence** [gst_settings.py L295–301](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L295-L301) `GSTSettings.validate_credentials`; [gst_settings.py L319–338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L319-L338) `GSTSettings.validate_credentials`; [gst_settings.py L340–349](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L340-L349) `GSTSettings.should_validate_credentials`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`; [document.py L1198–1225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1198-L1225) `<module>`

**Tests cited** `TestGSTSettings.test_validate_credentials`, `TestGSTSettings.test_no_credentials_warning_on_unrelated_update`

---

<a id="i-einv-ewb-105"></a>

### I-EINV-EWB-105 · Activation prerequisites

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

Changing `enable_api` to enabled requires `api_secret` or the site `ic_api_secret`. Changing `sandbox_mode` to enabled with `autofill_party_info` set produces a separate advisory about unavailable autofill.

**Conditions**

- Settings validation runs this check outside installation.
- Changing `enable_api` to enabled requires `api_secret` or the site `ic_api_secret`.
- Changing `sandbox_mode` to enabled with `autofill_party_info` set produces a separate advisory about unavailable autofill.

**Settings**

- GST Settings — Changing `enable_api` to enabled requires `api_secret` or the site `ic_api_secret`.
- GST Settings — Changing `sandbox_mode` to enabled with `autofill_party_info` set produces a separate advisory about unavailable autofill.

**Refused when**

- Activation without either secret directs the user to configure the compliance account.

**Evidence** [gst_settings.py L355–362](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L355-L362) `GSTSettings.validate_enable_api`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`

**Tests cited** `TestGSTSettings.test_api_key_enabled`, `TestGSTSettings.test_validate_enable_api`

---

<a id="i-einv-ewb-106"></a>

### I-EINV-EWB-106 · Minimum refresh delay

`defaulting` · trigger `validate` · applies to GST Settings · India-specific · confidence high

With `enable_api` and `validate_gstin_status` both on, `gstin_status_refresh_interval` below 15 including a missing value treated as zero is increased to 15 with a yellow alert. Otherwise it stays unchanged.

**Conditions**

- Settings validation runs this check outside installation.
- With `enable_api` and `validate_gstin_status` both on, `gstin_status_refresh_interval` below 15 including a missing value treated as zero is increased to 15 with a yellow alert.
- Otherwise it stays unchanged.

**Settings**

- GST Settings — With `enable_api` and `validate_gstin_status` both on, `gstin_status_refresh_interval` below 15 including a missing value treated as zero is increased to 15 with a yellow alert.

**Edge cases**

- With `enable_api` and `validate_gstin_status` both on, `gstin_status_refresh_interval` below 15 including a missing value treated as zero is increased to 15 with a yellow alert.
- Otherwise it stays unchanged.

**Evidence** [gst_settings.py L395–408](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L395-L408) `GSTSettings.validate_gstin_status_refresh_interval`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`

---

<a id="i-einv-ewb-107"></a>

### I-EINV-EWB-107 · Session grace interval

`validation` · trigger `called-by:GSTSettings.is_sek_valid` · applies to GST Settings · India-specific · confidence high

The first matching Returns row qualifies if expiry is strictly later than now minus the threshold, default 30 minutes. Recently expired sessions can qualify. An absent expiry or one at or before that boundary yields no value. A missing row returns false unless the caller requests an error.

**Conditions**

- The first matching Returns row qualifies if expiry is strictly later than now minus the threshold, default 30 minutes.
- An absent expiry or one at or before that boundary yields no value.
- A missing row returns false unless the caller requests an error.

**Settings**

- Only Returns credentials for the given GSTIN are considered.

**Refused when**

- With `throw` enabled a missing row identifies the registration lacking credentials.

**Evidence** [gst_settings.py L410–424](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L410-L424) `GSTSettings.is_sek_valid`

---

<a id="i-einv-ewb-108"></a>

### I-EINV-EWB-108 · Credential existence

`validation` · trigger `called-by:GSTSettings.has_valid_credentials` · applies to GST Settings · India-specific · confidence high

An exact GSTIN and service match returns true without testing password or expiry. A missing row returns false by default.

**Conditions**

- An exact GSTIN and service match returns true without testing password or expiry.
- A missing row returns false by default.

**Refused when**

- With `throw` enabled a missing row reports the unconfigured GSTIN.

**Edge cases**

- An exact GSTIN and service match returns true without testing password or expiry.
- A missing row returns false by default.

**Evidence** [gst_settings.py L426–438](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L426-L438) `GSTSettings.has_valid_credentials`

---

<a id="i-einv-ewb-109"></a>

### I-EINV-EWB-109 · Return API eligibility

`validation` · trigger `called-by:GSTSettings.is_gstr1_api_enabled` · applies to GST Settings · India-specific · confidence high

Only production API access, `enable_gstr_1_api` and matching Returns credentials permit the filing interface. Failure returns false. If only credentials fail and warnings are requested, the current user receives a realtime notice identifying the registration. The warning defaults off. The credential check tests existence alone under [I-EINV-EWB-108](/kb/rules/i-einv-ewb-1/#i-einv-ewb-108).

**Conditions**

- Only production API access, `enable_gstr_1_api` and matching Returns credentials permit the filing interface.
- If only credentials fail and warnings are requested, the current user receives a realtime notice identifying the registration.
- API access requires `enable_api` and either `api_secret` or site `ic_api_secret`.

**Settings**

- GST Settings — Only production API access, `enable_gstr_1_api` and matching Returns credentials permit the filing interface.
- GST Settings — If only credentials fail and warnings are requested, the current user receives a realtime notice identifying the registration.

**Edge cases**

- Only production API access, `enable_gstr_1_api` and matching Returns credentials permit the filing interface.
- Failure returns false.

**Evidence** [gst_settings.py L441–463](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L441-L463) `GSTSettings.is_gstr1_api_enabled`; [__init__.py L992–996](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L992-L996) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

---

<a id="i-einv-ewb-110"></a>

### I-EINV-EWB-110 · Dismiss API offer

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_settings.gst_settings.disable_api_promo` · applies to GST Settings · India-specific · confidence high

The endpoint sets the global `ic_api_promo_dismissed` flag only for callers with GST Settings write permission. Other requests do nothing.

**Conditions**

- The endpoint sets the global `ic_api_promo_dismissed` flag only for callers with GST Settings write permission.

**Evidence** [gst_settings.py L466–469](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L466-L469) `disable_api_promo`; [__init__.py L76–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L76-L77) `<module>`

---

<a id="i-einv-ewb-111"></a>

### I-EINV-EWB-111 · Launch category repair

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_settings.gst_settings.enqueue_update_gst_category` · applies to GST Settings · India-specific · confidence high

With GST Settings write access the endpoint schedules category repair on the long queue with timeout 6000 and alerts the user about background work.

**Conditions**

- With GST Settings write access the endpoint schedules category repair on the long queue with timeout 6000 and alerts the user about background work.
- Without settings write permission the endpoint refuses scheduling.

**Refused when**

- Without settings write permission the endpoint refuses scheduling.

**Evidence** [gst_settings.py L472–479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L472-L479) `enqueue_update_gst_category`

---

<a id="i-einv-ewb-112"></a>

### I-EINV-EWB-112 · Missing address categories

`automation` · trigger `called-by:update_gst_category` · applies to GST Settings · India-specific · confidence high

With API access enabled, the worker selects addresses linked by nonempty name to Customer, Supplier or Company whose `gst_category` is empty or null. It looks up each distinct GSTIN once with the first address context, groups addresses by returned category, writes each group and clears the global missing flag. Disabled access skips all work. The query requests all matches without an explicit order. The first lookup for each registration passes Address in `docname` and the address key in `name`. A failed strict lookup can interrupt processing before the global flag is cleared. The address query bypasses list permissions and uses default newest-creation-first ordering with no page limit. A missing GSTIN is still a lookup key. Empty input or the cached failure shortcut can supply no category, which is then grouped and written. The worker clears the global flag even with no addresses.

**Conditions**

- With API access enabled, the worker selects addresses linked by nonempty name to Customer, Supplier or Company whose `gst_category` is empty or null.
- It looks up each distinct GSTIN once with the first address context, groups addresses by returned category, writes each group and clears the global missing flag.
- Disabled access skips all work.
- API access requires `enable_api` and either `api_secret` or site `ic_api_secret`.
- The API gate precedes address selection. Every first lookup per registration also requires Desk access.

**Steps**

1. With API access enabled, the worker selects addresses linked by nonempty name to Customer, Supplier or Company whose `gst_category` is empty or null.
2. It looks up each distinct GSTIN once with the first address context, groups addresses by returned category, writes each group and clears the global missing flag.
3. Disabled access skips all work.

**Refused when**

- Desk access is required for the lookup.
- An uncaught strict service error stops the repair.

**Edge cases**

- With API access enabled, the worker selects addresses linked by nonempty name to Customer, Supplier or Company whose `gst_category` is empty or null.
- It looks up each distinct GSTIN once with the first address context, groups addresses by returned category, writes each group and clears the global missing flag.
- Disabled access skips all work.

**Evidence** [gst_settings.py L482–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L482-L516) `update_gst_category`; [__init__.py L31–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L31-L31) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [gstin_info.py L51–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L51-L51) `<module>`; [gstin_info.py L52–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L52-L59) `get_gstin_info`; [gstin_info.py L62–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L62-L64) `_get_gstin_info`; [gstin_info.py L81–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L81-L90) `_get_gstin_info`; [__init__.py L1402–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1429) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L358–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L358-L371) `<module>`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [utils.py L114–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L132) `<module>`; [address.json L241–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.json#L241-L242) `<module>`; [gstin_info.py L62–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L62-L76) `_get_gstin_info`; [gstin_info.py L91–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L91-L111) `_get_gstin_info`

---

<a id="i-einv-ewb-113"></a>

### I-EINV-EWB-113 · Reclassification scope

`automation` · trigger `called-by:update_e_invoice_status` · applies to GST Settings · India-specific · confidence high

The worker reads cached settings and processes both invoice types by default. Disabled invoicing demotes pending records without a date. Otherwise it processes all companies together or each Indian company in selected mode. A missing applicability date demotes pending records. With a date it promotes eligible records then demotes earlier ones, except sandbox Purchase Invoice only promotes without a cutoff. Selected-company mode first reads all Indian company names without list permission filtering, oldest creation first. This lookup precedes even the disabled-feature branch. The worker handles Sales Invoice before Purchase Invoice by default.

**Conditions**

- Disabled invoicing demotes pending records without a date.
- Otherwise it processes all companies together or each Indian company in selected mode.
- A missing applicability date demotes pending records.
- With a date it promotes eligible records then demotes earlier ones, except sandbox Purchase Invoice only promotes without a cutoff.
- Selected-company mode controls the company scan. Disabled invoicing demotes globally for each requested type. Only sandbox purchases skip date comparison once a date resolves.

**Steps**

1. The worker reads cached settings and processes both invoice types by default.
2. Disabled invoicing demotes pending records without a date.
3. Otherwise it processes all companies together or each Indian company in selected mode.
4. A missing applicability date demotes pending records.
5. With a date it promotes eligible records then demotes earlier ones, except sandbox Purchase Invoice only promotes without a cutoff.

**Edge cases**

- Otherwise it processes all companies together or each Indian company in selected mode.
- A missing applicability date demotes pending records.
- With a date it promotes eligible records then demotes earlier ones, except sandbox Purchase Invoice only promotes without a cutoff.

**Evidence** [gst_settings.py L519–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L519-L553) `update_e_invoice_status`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`; [__init__.py L1402–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1429) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L358–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L358-L371) `<module>`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [utils.py L114–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L132) `<module>`; [company.json L1170–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1170-L1171) `<module>`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_upgrade_keeps_out_of_scope_invoices_out_of_pending`

---

<a id="i-einv-ewb-114"></a>

### I-EINV-EWB-114 · Effective start by company

`defaulting` · trigger `called-by:get_e_invoice_applicability_date` · applies to GST Settings · India-specific · confidence high

The resolver uses `e_invoice_applicable_from` unless company filtering requires the first matching `applicable_from`. An unlisted company has no date. Purchase Invoice requires both the resulting date and `e_invoice_from_pi_applicable_from` and uses the later one. Missing dates do not raise here. Sales Invoice is the default. Without supplied settings the resolver reads the cache. The throwing option does not affect selection.

**Conditions**

- The resolver uses `e_invoice_applicable_from` unless company filtering requires the first matching `applicable_from`.
- Purchase Invoice requires both the resulting date and `e_invoice_from_pi_applicable_from` and uses the later one.
- Missing dates do not raise here.

**Steps**

1. The resolver uses `e_invoice_applicable_from` unless company filtering requires the first matching `applicable_from`.
2. An unlisted company has no date.
3. Purchase Invoice requires both the resulting date and `e_invoice_from_pi_applicable_from` and uses the later one.
4. Missing dates do not raise here.

**Settings**

- GST Settings — The resolver uses `e_invoice_applicable_from` unless company filtering requires the first matching `applicable_from`.
- GST Settings — Purchase Invoice requires both the resulting date and `e_invoice_from_pi_applicable_from` and uses the later one.

**Edge cases**

- Missing dates do not raise here.

**Evidence** [gst_settings.py L556–578](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L556-L578) `get_e_invoice_applicability_date`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_e_invoice_applicability_for_purchase_invoice`

---

<a id="i-einv-ewb-115"></a>

### I-EINV-EWB-115 · Promote eligible invoices

`state` · trigger `called-by:update_pending_status` · applies to GST Settings · India-specific · confidence high

Only submitted, non-opening, in-scope invoices with company GSTIN, no IRN and blank or Not Applicable status become Pending. Purchase invoices require reverse charge and no supplier GSTIN. Sales require billing GSTIN different from the company and either a billing GSTIN or 96-Other Countries. A supplied company restricts selection and a supplied posting cutoff is inclusive. Do Not Generate additionally requires a Taxable or Zero-Rated item. All other statuses survive. Null status and registration fields count as blank, while the scope flag must equal zero and the opening value must differ from Yes. The update runs directly without per-invoice saves.

**Conditions**

- Only submitted, non-opening, in-scope invoices with company GSTIN, no IRN and blank or Not Applicable status become Pending.
- Purchase invoices require reverse charge and no supplier GSTIN.
- Sales require billing GSTIN different from the company and either a billing GSTIN or 96-Other Countries.
- Do Not Generate additionally requires a Taxable or Zero-Rated item.

**Steps**

1. Only submitted, non-opening, in-scope invoices with company GSTIN, no IRN and blank or Not Applicable status become Pending.
2. Purchase invoices require reverse charge and no supplier GSTIN.
3. Sales require billing GSTIN different from the company and either a billing GSTIN or 96-Other Countries.
4. A supplied company restricts selection and a supplied posting cutoff is inclusive.
5. Do Not Generate additionally requires a Taxable or Zero-Rated item.
6. All other statuses survive.

**Edge cases**

- Do Not Generate additionally requires a Taxable or Zero-Rated item.

**Evidence** [gst_settings.py L581–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L581-L620) `update_pending_status`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_upgrade_keeps_out_of_scope_invoices_out_of_pending`

---

<a id="i-einv-ewb-116"></a>

### I-EINV-EWB-116 · Demote pending invoices

`state` · trigger `called-by:update_not_applicable_status` · applies to GST Settings · India-specific · confidence high

Only submitted Pending invoices become Not Applicable. A company filter limits the update when supplied, and a supplied date limits it to posting dates strictly earlier. No date removes the time restriction.

**Conditions**

- Only submitted Pending invoices become Not Applicable.
- A company filter limits the update when supplied, and a supplied date limits it to posting dates strictly earlier.

**Steps**

1. Only submitted Pending invoices become Not Applicable.
2. A company filter limits the update when supplied, and a supplied date limits it to posting dates strictly earlier.
3. No date removes the time restriction.

**Evidence** [gst_settings.py L623–637](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L623-L637) `update_not_applicable_status`

---

<a id="i-einv-ewb-117"></a>

### I-EINV-EWB-117 · Filed-period modification

`permission` · trigger `called-by:restrict_gstr_1_transaction_for` · applies to GST Settings · India-specific · confidence high

With `restrict_changes_after_gstr_1` off the helper marks return data stale and exits. Otherwise it returns the filing cutoff for postings through that date unless the user is Administrator or has `role_allowed_to_modify`. Later postings or a missing cutoff are unrestricted. Allowed operations mark data stale and add a return log comment for dates through the converted cutoff using the action, default submit. When no cutoff exists the final date conversion uses today.

**Conditions**

- With `restrict_changes_after_gstr_1` off the helper marks return data stale and exits.
- Otherwise it returns the filing cutoff for postings through that date unless the user is Administrator or has `role_allowed_to_modify`.
- Later postings or a missing cutoff are unrestricted.
- Allowed operations mark data stale and add a return log comment for dates through the converted cutoff using the action, default submit.
- When no cutoff exists the final date conversion uses today.
- If a cutoff is returned, the backdate validator blocks the requested action and reports the filed-through date.

**Settings**

- GST Settings — With `restrict_changes_after_gstr_1` off the helper marks return data stale and exits.
- GST Settings — Otherwise it returns the filing cutoff for postings through that date unless the user is Administrator or has `role_allowed_to_modify`.

**Refused when**

- If a cutoff is returned, the backdate validator blocks the requested action and reports the filed-through date.

**Edge cases**

- Otherwise it returns the filing cutoff for postings through that date unless the user is Administrator or has `role_allowed_to_modify`.
- Later postings or a missing cutoff are unrestricted.

**Evidence** [gst_settings.py L640–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L640-L674) `restrict_gstr_1_transaction_for`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `<module>`; [transaction.py L679–686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L679-L686) `<module>`

---

<a id="i-einv-ewb-118"></a>

### I-EINV-EWB-118 · Normalize registration

`state` · trigger `before_save` · applies to GSTIN · India-specific · confidence high

Before save the master expands `ACT`, `CNL`, `INA`, `PRO` and `SUS` to Active, Cancelled, Inactive, Provisional and Suspended respectively and preserves other status values. Only B sets `is_blocked` and other inputs including U become zero. It timestamps the check and uses registration date for a missing cancellation date on Cancelled records.

**Conditions**

- Before save the master expands `ACT`, `CNL`, `INA`, `PRO` and `SUS` to Active, Cancelled, Inactive, Provisional and Suspended respectively and preserves other status values.
- Only B sets `is_blocked` and other inputs including U become zero.
- It timestamps the check and uses registration date for a missing cancellation date on Cancelled records.

**Steps**

1. Before save the master expands `ACT`, `CNL`, `INA`, `PRO` and `SUS` to Active, Cancelled, Inactive, Provisional and Suspended respectively and preserves other status values.
2. Only B sets `is_blocked` and other inputs including U become zero.
3. It timestamps the check and uses registration date for a missing cancellation date on Cancelled records.

**Edge cases**

- Only B sets `is_blocked` and other inputs including U become zero.
- It timestamps the check and uses registration date for a missing cancellation date on Cancelled records.

**Evidence** [gstin.py L14–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L14-L32) `GSTIN.before_save`

---

<a id="i-einv-ewb-119"></a>

### I-EINV-EWB-119 · Manual registration check

`integration` · trigger `api:india_compliance.gst_india.doctype.gstin.gstin.GSTIN.update_gstin_status` · applies to GSTIN · India-specific · confidence high

The public document method refreshes the current GSTIN, passes the document as context and requests strict error handling. Imports bypass it. Otherwise strict lookup uses the public client and propagates failures.

**Refused when**

- A public service error propagates to the caller.

**Evidence** [gstin.py L34–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L34-L40) `GSTIN.update_gstin_status`; [gstin.py L76–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L76-L96) `create_or_update_gstin_status`; [gstin_info.py L226–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L226-L237) `fetch_gstin_status`; [gstin_info.py L252–254](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L252-L254) `fetch_gstin_status`

---

<a id="i-einv-ewb-120"></a>

### I-EINV-EWB-120 · Monotonic filing cutoff

`state` · trigger `called-by:get_gstr_1_filed_upto, update_gstr_1_filed_upto` · applies to GSTIN · India-specific · confidence high

Reading without a GSTIN returns nothing. Updates convert the six-character month and year to month end and lock the registration for update. A missing record is inserted Active without permission checks. Only a missing or earlier cutoff is updated directly, avoiding a fresh status timestamp on existing rows. An insertion runs the normal status stamping hook. The helper converts both month and year numerically, so a six-character value can still fail conversion.

**Conditions**

- Reading without a GSTIN returns nothing.
- Updates convert the six-character month and year to month end and lock the registration for update.
- A missing record is inserted Active without permission checks.
- Only a missing or earlier cutoff is updated directly, avoiding a fresh status timestamp on existing rows.
- A missing or incorrectly sized period produces a period format error.

**Steps**

1. Reading without a GSTIN returns nothing.
2. Updates convert the six-character month and year to month end and lock the registration for update.
3. A missing record is inserted Active without permission checks.
4. Only a missing or earlier cutoff is updated directly, avoiding a fresh status timestamp on existing rows.

**Refused when**

- A missing or incorrectly sized period produces a period format error.

**Edge cases**

- Reading without a GSTIN returns nothing.
- A missing record is inserted Active without permission checks.
- Only a missing or earlier cutoff is updated directly, avoiding a fresh status timestamp on existing rows.

**Porting notes**

- The read lock does not by itself guarantee serialization of concurrent inserts.

**Evidence** [gstin.py L50–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L50-L54) `get_gstr_1_filed_upto`; [gstin.py L57–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L57-L73) `update_gstr_1_filed_upto`; [__init__.py L1482–1488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1482-L1488) `<module>`; [gstin.py L26–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L26-L32) `GSTIN.before_save`

---
