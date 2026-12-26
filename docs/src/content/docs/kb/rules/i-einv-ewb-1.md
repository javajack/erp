---
title: "I-EINV-EWB: rules 001 to 129"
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

Every GST API client, before any service-specific setup, reads the cached GST Settings. It refuses to start unless `enable_api` is set and an API secret is available, either `api_secret` in settings or the site configuration value `ic_api_secret`. The x-api-key header takes the decrypted `api_secret` and falls back to `ic_api_secret` when the settings value is empty. The client copies `sandbox_mode`, starts with no company registration, no authentication strategy, no support address and empty log defaults, and then runs the service setup with the caller's arguments.

**Conditions**

- The check applies to every client class, including the static-file and download clients.

**Settings**

- GST Settings `enable_api` and `api_secret` (or site `ic_api_secret`) gate every client; `sandbox_mode` is copied onto the client.

**Refused when**

- When the API is not enabled or no secret exists, construction is refused and the user is asked to enable API access in GST Settings for the named service.

**Evidence** [base.py L66–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L66-L83) `BaseAPI.__init__`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

---

<a id="i-einv-ewb-002"></a>

### I-EINV-EWB-002 · Credential selection

`defaulting` · trigger `called-by:BaseAPI.fetch_credentials` · applies to GST API clients · India-specific · confidence high

To load credentials, the client takes the first GST Settings credential row whose GSTIN and service both equal the requested values, and refuses when none does. It copies the row's username and company. It reuses the row's application key, or generates and saves a new one ([I-EINV-EWB-003](/kb/rules/i-einv-ewb-1/#i-einv-ewb-003)) before reading the password. It then decrypts the password, decodes the stored session key from Base64 (empty when unset) and copies the session expiry, authentication token and session IP.

**Conditions**

- The row must match both the GSTIN and the service name.
- The password is required by default; a caller may make it optional, as the Returns client does.

**Steps**

1. Find the matching credential row.
2. Set username and company.
3. Reuse or create the application key.
4. Read the password, session key, expiry, token and IP.

**Refused when**

- No row for the GSTIN and service: a missing-record error names the GSTIN and the API.
- A required password that cannot be read fails the load, after any new key has already been saved.

**Porting notes**

- The row is read from the cached settings document, so values written directly to the database are only seen after the cache is cleared.

**Evidence** [base.py L89–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L89-L105) `BaseAPI.fetch_credentials`; [base.py L107–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L107-L112) `BaseAPI._fetch_credentials`; [base.py L422–435](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L422-L435) `BaseAPI.generate_app_key`; [taxpayer_base.py L342–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L342-L343) `TaxpayerBaseAPI.setup`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-003"></a>

### I-EINV-EWB-003 · Application key creation

`state` · trigger `called-by:BaseAPI.generate_app_key` · applies to GST API clients · India-specific · confidence high

When a credential row has no application key, the client generates a random 32-character string and writes it to GST Credential for the client's company GSTIN, the username just read and the requested service, then returns it. The write goes directly to the database and the step does not clear the cached GST Settings.

**Conditions**

- Only rows without a stored application key reach this step.

**Porting notes**

- Until the settings cache is cleared, a later client can still see an empty key and generate a different one, replacing the stored key. Concurrent first requests can also generate competing keys.

**Evidence** [base.py L422–435](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L422-L435) `BaseAPI.generate_app_key`; [base.py L102–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L102-L104) `BaseAPI.fetch_credentials`

---

<a id="i-einv-ewb-004"></a>

### I-EINV-EWB-004 · Destination URL

`integration` · trigger `called-by:BaseAPI.get_url` · applies to GST API clients · India-specific · confidence high

The destination address is built from the endpoint. When the first supplied part begins with https it is used alone, with no base path and no sandbox prefix. Otherwise the client places the service base path (if not empty) before the parts, places `test` before that in sandbox mode, strips surrounding slashes from each part, joins them with slashes and resolves the result against https://asp.resilient.tech. Because an empty endpoint is still joined, a call with no endpoint ends in a slash after the base path.

**Conditions**

- When the first part begins with https, the client uses that part alone.
- Otherwise it strips surrounding slashes per component and joins the sandbox prefix test if enabled, the nonempty base path and supplied components against https://asp.resilient.tech.

**Edge cases**

- A sandbox address is prefix, base path, endpoint in that order.

**Evidence** [base.py L114–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L114-L126) `BaseAPI.get_url`; [base.py L29–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L29-L30) `<module>`; [base.py L151–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L151-L153) `BaseAPI._make_request`

---

<a id="i-einv-ewb-005"></a>

### I-EINV-EWB-005 · Request envelope

`validation` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · India-specific · confidence high

For each call the client uppercases the verb, rejects anything other than GET, POST or PUT, and checks the portal outage flag ([I-EINV-EWB-013](/kb/rules/i-einv-ewb-1/#i-einv-ewb-013)). Headers are the client defaults overridden by the supplied headers. The audit record starts from the client's log defaults, the address, the query parameters and a copy of the headers. Only POST and PUT send a non-empty JSON body; the record keeps a shallow copy of it, alone when there are no query parameters and otherwise under `params` and `body`. Both copies are taken before the authentication or encryption step, so the record holds the unencrypted body and lacks headers added by that step, such as the token header.

**Conditions**

- A JSON body is sent only for POST and PUT and only when it is non-empty.

**Refused when**

- Any other verb is refused with the offending method.
- An active portal outage flag refuses the call before anything is sent or logged.

**Evidence** [base.py L128–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L128-L129) `BaseAPI.get`; [base.py L131–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L131-L132) `BaseAPI.post`; [base.py L134–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L134-L135) `BaseAPI.put`; [base.py L137–178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L137-L178) `BaseAPI._make_request`; [base.py L180–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L180-L184) `BaseAPI._make_request`; [auth.py L55–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L55-L61) `StandardAuth.prepare_request`

---

<a id="i-einv-ewb-006"></a>

### I-EINV-EWB-006 · Network call

`integration` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence high

After optional authentication preparation the client times the request monotonically. Connection timeout defaults to 10 seconds with no read deadline. Only fail-fast web calls register a random ten-character member scored by wall time in the site cache during dispatch, suppressing Redis errors during registration and removal. After a reply arrives, one that took longer than the slow-response threshold on a client that tracks portal health marks the portal slow ([I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007)).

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

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-007"></a>

### I-EINV-EWB-007 · Slow portal marker

`state` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence high

After a reply is received, if more than 5 seconds have passed since dispatch and the client tracks portal health (a fail-fast client that is not in sandbox mode, or running tests), it sets a slow-portal flag, shared across sites, for 600 seconds. A call that times out or fails to connect does not reach this step. Separately, a reply carrying the x-amzn-RequestId header stores that value on the client and on the audit record.

**Conditions**

- The slow flag needs a received reply, elapsed time strictly above 5 seconds and portal-health tracking.

**Edge cases**

- Fast replies leave an existing flag untouched.

**Evidence** [base.py L197–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L197-L202) `BaseAPI._make_request`; [base.py L316–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L316-L318) `BaseAPI.tracks_portal_health`; [__init__.py L1280–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1280-L1299) `<module>`; [__init__.py L1347–1348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1347-L1348) `<module>`; [base.py L187–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L187-L190) `BaseAPI._make_request`

**Tests cited** `TestRequestTimeout.test_slow_response_marks_portal_slow`, `TestRequestTimeout.test_fast_response_does_not_mark_portal_slow`, `TestRequestTimeout.test_slow_response_ignored_for_apis_that_dont_fail_fast`, `TestRequestTimeout.test_slow_sandbox_does_not_mark_portal_slow`

---

<a id="i-einv-ewb-008"></a>

### I-EINV-EWB-008 · Response extraction

`integration` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence medium

On a reply, the client tries to decode JSON into attribute dictionaries and ignores a decoding failure. It then maps the special HTTP statuses ([I-EINV-EWB-014](/kb/rules/i-einv-ewb-1/#i-einv-ewb-014) and [I-EINV-EWB-015](/kb/rules/i-einv-ewb-1/#i-einv-ewb-015)) and raises for any other error status. If the decoded payload is empty, the raw bytes are used when the address contains tar.gz and otherwise the call fails. The payload then goes through response processing, which in the base client checks service errors, applies the authentication strategy and remembers the reply on the client. If the processed reply has `error_type` equal to `invalid_public_key`, the whole request is made again with the same arguments. Otherwise the `result` member is returned when present, else the whole processed reply.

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

- Any other HTTP error status raises the HTTP library's error.
- An empty or non-JSON reply on a non-archive address raises a parsing error that shows the content.

**Edge cases**

- An empty JSON object or list counts as no payload.

**Porting notes**

- The retry has no limit on repetitions.
- The retry passes the same body object, which the Returns client may already have encrypted in place ([I-EINV-EWB-464](/kb/rules/i-einv-ewb-4/#i-einv-ewb-464)).
- The Returns and download clients replace response processing, so for them the base error check, strategy step and remembered reply differ.

**Evidence** [base.py L204–228](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L204-L228) `BaseAPI._make_request`; [base.py L263–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L263-L270) `BaseAPI.process_response`

---

<a id="i-einv-ewb-009"></a>

### I-EINV-EWB-009 · Outage propagation

`state` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence high

When anything fails during dispatch or reply handling, the client records the error text and raises the same exception again. It first marks that API's portal as down for 60 seconds, in a flag shared across sites, only when the client tracks portal health and the exception is a provider server error other than usage-limit exhaustion. Gateway timeouts are a kind of provider server error, so connection and read timeouts, HTTP 504, HTTP 502 and 503, connection failures and the recognised outage messages all mark the portal down.

**Conditions**

- On request failure the client logs the exception text.
- Only provider server errors excluding limit exhaustion mark that portal down for 60 seconds across sites, and only for fail-fast clients outside sandbox or during tests.

**Refused when**

- Every caught exception is raised again with its original detail.
- A request timeout is raised as a gateway timeout.
- HTTP 502 or 503 is raised as a provider server error.
- HTTP 504 is raised as a gateway timeout.

**Edge cases**

- Only provider server errors excluding limit exhaustion mark that portal down for 60 seconds across sites, and only for fail-fast clients outside sandbox or during tests.

**Evidence** [base.py L230–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L230-L237) `BaseAPI._make_request`; [base.py L316–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L316-L318) `BaseAPI.tracks_portal_health`; [base.py L320–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L320-L326) `BaseAPI.is_outage`; [__init__.py L1286–1288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1286-L1288) `<module>`; [__init__.py L1331–1334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1331-L1334) `<module>`; [exceptions.py L4–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/exceptions.py#L4-L16) `GatewayTimeoutError`; [base.py L289–298](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L289-L298) `BaseAPI`; [base.py L191–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L191-L192) `BaseAPI._make_request`; [base.py L357–362](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L357-L362) `BaseAPI.handle_http_code`

**Tests cited** `TestRequestTimeout.test_timeout_marks_server_down`, `TestRequestTimeout.test_gateway_timeout_response_marks_server_down`, `TestRequestTimeout.test_server_down_response_marks_server_down`, `TestRequestTimeout.test_other_errors_do_not_mark_server_down`, `TestRequestTimeout.test_bad_gateway_marks_server_down`, `TestRequestTimeout.test_service_unavailable_marks_server_down`

---

<a id="i-einv-ewb-010"></a>

### I-EINV-EWB-010 · Integration audit

`automation` · trigger `called-by:BaseAPI._make_request` · applies to GST API clients · confidence high

Whether the call succeeds or fails, a final step fills the audit record's output: a shallow copy of the latest payload (the processed one on success, the raw decoded one when processing failed) if it is non-empty, otherwise the HTTP status and body text when a response object is present and truthy. The record is then redacted ([I-EINV-EWB-017](/kb/rules/i-einv-ewb-1/#i-einv-ewb-017)) and queued for saving ([I-EINV-EWB-420](/kb/rules/i-einv-ewb-4/#i-einv-ewb-420)). In sandbox mode an alert that a sandbox request was made is shown once per web request.

**Conditions**

- The step runs for every request that got past the verb and outage checks.

**Steps**

1. Set the output.
2. Redact.
3. Queue the Integration Request.
4. Show the sandbox alert if not yet shown.

**Edge cases**

- The status and text branch depends on the truthiness of the response object.

**Porting notes**

- In the HTTP library used, a response with status 400 or above is falsy, so an error status with a non-JSON body would leave no output (library behaviour, not visible in this code).
- If processing of a raw archive reply raises, the payload is still bytes, which have no copy method; this final step then fails and replaces the original error without saving a record.

**Evidence** [base.py L239–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L239-L257) `BaseAPI._make_request`; [base.py L217–218](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L217-L218) `BaseAPI._make_request`; [base.py L223–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L223-L224) `BaseAPI._make_request`

---

<a id="i-einv-ewb-011"></a>

### I-EINV-EWB-011 · Service failure

`validation` · trigger `called-by:BaseAPI.handle_error_response` · applies to GST API clients · India-specific · confidence high

In the base error check, a reply without a `success` member counts as successful. A string value is converted to a Boolean, ignoring case: true or one mean success and false or zero mean failure, while any other string is judged by its own truthiness. On failure the client first looks for provider outage or limit patterns in the reply message ([I-EINV-EWB-466](/kb/rules/i-einv-ewb-4/#i-einv-ewb-466)) and then asks the subclass whether the error may be ignored; the default implementation ignores nothing. An error not ignored is raised with the reply message, or the whole reply as indented JSON when there is no message.

**Conditions**

- Used by clients that do not replace the error check: the GSP-encrypted NIC clients, the public GSTIN client and the static-resource client.

**Refused when**

- An unignored failure reports the provider message or the formatted response if missing.

**Evidence** [base.py L272–287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L272-L287) `BaseAPI.handle_error_response`; [data.py L1218–1239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1218-L1239) `sbool`; [base.py L328–330](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L328-L330) `BaseAPI.is_ignored_error`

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

HTTP 401, and HTTP 403 whose payload `error` equals `access_denied`, are reported as a GSP connection problem with a mail link to support. The link uses the client's support address when set and otherwise api-support@indiacompliance.app; its subject gets the company name appended when the client has one, and its body holds the reply payload, or a request to describe the issue when there is none; both are URL-encoded. HTTP 429 is reported as exhausted API credits. Any other HTTP 403 is reported as an invalid API key.

**Conditions**

- HTTP 401 and 403 with `access_denied` route to support, with 401 unconditional.
- The mail link uses the override or default support address, appends any company to the subject and URL-encodes the subject and error or a request for details.

**Refused when**

- A provider connection denial directs the caller to support.
- HTTP 429 reports depleted API credits.
- Other HTTP 403 responses report an invalid API key.

**Open questions**

- The client initialises the support address to empty and no code in this application was found to set it.

**Evidence** [base.py L332–355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L332-L355) `BaseAPI.handle_http_code`; [base.py L364–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L364-L379) `BaseAPI.get_support_email_link`; [base.py L30–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L30-L30) `<module>`; [base.py L81–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L81-L81) `BaseAPI.__init__`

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

Before saving, the client copies the default mask map, lets a subclass replace whole sections, and overwrites each listed key that exists with five asterisks in the request headers, the output, the data and the `body` member of the data. Header keys are x-api-key, auth-token, `auth_token`, `AuthToken`, password and Password. Output keys are the three token spellings plus sek, Sek, rek and Rek. Data and body keys are `app_key`, `AppKey`, both password spellings and `auth_token`. Matching is case sensitive and top level only, so the waybill token field `authtoken`, a nested token and a submitted `otp` are saved in clear.

**Conditions**

- It replaces each present key with five asterisks, skipping missing targets and empty key sets.

**Edge cases**

- Missing targets, empty key lists and absent keys are skipped.

**Evidence** [base.py L36–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L36-L36) `<module>`; [base.py L44–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L44-L64) `<module>`; [base.py L384–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L384-L397) `BaseAPI.mask_sensitive_info`; [base.py L399–409](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L399-L409) `BaseAPI._get_sensitive_info_mapping`; [base.py L411–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L411-L412) `BaseAPI._get_sensitive_info_overrides`; [base.py L414–420](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L414-L420) `BaseAPI._mask_sensitive_info`; [e_waybill.py L37–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L37-L45) `<module>`; [taxpayer_base.py L174–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L174-L182) `TaxpayerAuthenticate.autheticate_with_otp`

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

Before a standard NIC call, a non-empty JSON body is encrypted. For an address ending in auth, the body is serialised, Base64-encoded, encrypted with RSA and `PKCS1v15` padding under the NIC public key and Base64-encoded again; the key is `nic_public_key` from GST Settings or, if empty, is downloaded. For other addresses the serialised body is AES-encrypted with the session key (ECB mode, 16-byte block padding, Base64 output). The body becomes a `Data` member holding the ciphertext, merged with the query parameters, which are removed from the query string and win over a member of the same name. With no body the query parameters stay. Every address not ending in auth then gets the token header named by the client, with the stored token.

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

- GST Settings `nic_public_key` supplies the public key.

**Porting notes**

- ECB mode with no initialisation vector is what the portal interface expects here; reproduce it exactly.

**Evidence** [auth.py L55–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L55-L61) `StandardAuth.prepare_request`; [auth.py L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L67-L68) `StandardAuth._is_authentication_api`; [auth.py L79–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L79-L100) `StandardAuth._encrypt_request`; [auth.py L17–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L17-L23) `encrypt_using_public_key`; [auth.py L171–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L171-L176) `StandardAuth._get_public_key`; [cryptography.py L15–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L15-L27) `aes_encrypt_data`; [e_invoice.py L37–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L37-L45) `EInvoiceAPI`; [e_waybill.py L37–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L37-L45) `EWaybillAPI`

**Tests cited** `TestStandardAuth.test_encrypt_using_public_key`, `TestStandardAuth.test_auth_request_encryption_with_public_key`, `TestStandardAuth.test_regular_request_encryption_with_session_key`, `TestStandardAuth.test_prepare_request_adds_auth_token`, `TestStandardAuth.test_prepare_request_skips_auth_token_for_auth_api`

---

<a id="i-einv-ewb-022"></a>

### I-EINV-EWB-022 · Login reply

`state` · trigger `called-by:StandardAuth.process_response` · applies to NIC authentication · India-specific · confidence high

After a standard NIC call, the strategy looks at the data member of the reply, or the whole reply when that member is empty, and does nothing if that is empty. A dictionary holding the token key is a login reply. A non-empty token is stored on the client. A non-empty session key is decrypted with the Base64-decoded application key, stored, and given an expiry six hours from now. Whatever was obtained (token, and/or Base64 session key with expiry) is written to the combined e-Waybill / e-Invoice credential of the client's GSTIN and username and the cached GST Settings are cleared, even when the values equal the stored ones; nothing is written when both are empty. Any other reply is handled as ordinary data ([I-EINV-EWB-023](/kb/rules/i-einv-ewb-1/#i-einv-ewb-023)).

**Conditions**

- The reply's data member, or the reply itself, must be a dictionary containing the token key.
- Token and session key are tested independently.

**Steps**

1. The strategy inspects the configured data member or the whole response and skips empty data.
2. A dictionary containing the token key selects login processing.
3. It stores any truthy token and decrypts any supplied session key using the Base64-decoded application key, expiring it six hours from now.
4. If either branch supplied values, even identical values, it writes the token and/or Base64 session key with expiry to the combined waybill and invoice credential by registration and username and clears cached GST Settings.

**Edge cases**

- The invoice client Base64-encodes its application key before sending it, so decoding returns the original key text. The waybill client sends the stored 32-character key as is, and the same decoding yields a shorter binary value, three quarters of that length, which becomes the decryption key.

**Evidence** [auth.py L63–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L63-L65) `StandardAuth.process_response`; [auth.py L102–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L102-L115) `StandardAuth._decrypt_response`; [auth.py L117–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L117-L147) `StandardAuth._decrypt_session_key`; [e_invoice.py L189–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L189-L190) `StandardEInvoiceAPI.setup`; [e_waybill.py L171–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L171-L175) `StandardEWaybillAPI.setup`; [base.py L423–423](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L423-L423) `BaseAPI.generate_app_key`

**Tests cited** `TestStandardAuth.test_auth_response_decryption`, `TestStandardAuth.test_process_response_calls_decrypt`

---

<a id="i-einv-ewb-023"></a>

### I-EINV-EWB-023 · Standard reply integrity

`validation` · trigger `called-by:StandardAuth._decrypt_response_data` · applies to NIC authentication · India-specific · confidence high

For a standard NIC data reply, a response key, when present, is AES-decrypted with the session key. When the data member is a non-empty string it is removed and decrypted with that response key, or with the session key if there is none. A supplied digest is compared with the Base64 HMAC (SHA-256) of the Base64 form of the plaintext, keyed by the decrypted response key. The plaintext is parsed as JSON and becomes `result` only if the parsed value is truthy. Data that is empty or not a string is left as it is.

**Conditions**

- For nonempty string data it removes and decrypts the field with the response key or session key.
- If a digest is supplied it compares against HMAC over Base64 plaintext using the decrypted response key.
- Only truthy decoded JSON becomes result.

**Refused when**

- An unequal digest stops processing with an integrity warning.

**Edge cases**

- A digest sent without a response key gives the digest calculation no key and would fail.

**Evidence** [auth.py L149–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L149-L169) `StandardAuth._decrypt_response_data`; [cryptography.py L41–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L41-L43) `hmac_sha256`

**Tests cited** `TestStandardAuth.test_regular_response_decryption`, `TestStandardAuth.test_hmac_validation`, `TestStandardAuth.test_hmac_mismatch_error`

---

<a id="i-einv-ewb-024"></a>

### I-EINV-EWB-024 · Invoice client selection

`integration` · trigger `called-by:EInvoiceAPI.create; reached from e-invoice generation, duplicate-IRN lookup and cancellation, GSTIN status lookup, IRN-based e-waybill generation and sandbox e-waybill cancellation` · applies to e-Invoice API · India-specific · confidence high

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

The GSP-encrypted e-invoice client uses the path ei/api. In sandbox mode it replaces the company GSTIN, even one taken from the document, with 02AMBPG7773M002 and uses a fixed test username and password. Otherwise it loads the combined e-Waybill / e-Invoice credentials for the company GSTIN. It then installs the pass-through authentication strategy and adds the `gstin`, `user_name`, password and a fresh `requestid` headers.

**Conditions**

- The enriched client uses ei/api and the fixed test account for 02AMBPG7773M002 in sandbox.
- Otherwise it loads the combined service credentials.

**Settings**

- GST Settings — Otherwise it loads the combined service credentials.

**Edge cases**

- The audit reference still names the document even though the sandbox registration replaces its GSTIN.

**Evidence** [e_invoice.py L152–166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L152-L166) `EnrichedEInvoiceAPI.setup`; [e_invoice.py L72–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L72-L80) `EInvoiceAPI.set_default_headers`

---

<a id="i-einv-ewb-026"></a>

### I-EINV-EWB-026 · Standard invoice login

`integration` · trigger `called-by:StandardEInvoiceAPI.setup` · applies to e-Invoice API · India-specific · confidence high

The standard e-invoice client uses standard/ei/api and requires a company GSTIN, even when `bypass_auth` is set. Unless that flag is set it loads the combined credentials, Base64-encodes the application key, sets the default headers and runs standard authentication, which logs in only when no unexpired token and session key are stored ([I-EINV-EWB-020](/kb/rules/i-einv-ewb-1/#i-einv-ewb-020)). Login posts `UserName`, `Password`, `AppKey` and `ForceRefreshAccessToken` set to false to the auth endpoint. The wire names of the reply are `AuthToken`, `Data`, `Sek`, `Rek` and `Hmac`.

**Conditions**

- A company GSTIN is mandatory.
- Credential loading and login are skipped when `bypass_auth` is set.

**Settings**

- GST Settings — Unless bypassed it loads combined credentials, Base64-encodes the application key, sets default headers and starts standard authentication.

**Refused when**

- Missing company registration prevents invoice access.

**Edge cases**

- Unless bypassed it loads combined credentials, Base64-encodes the application key, sets default headers and starts standard authentication.

**Evidence** [e_invoice.py L179–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L179-L193) `StandardEInvoiceAPI.setup`; [e_invoice.py L206–214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L206-L214) `StandardEInvoiceAPI.authenticate`; [e_invoice.py L37–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L37-L45) `<module>`; [e_invoice.py L72–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L72-L80) `EInvoiceAPI.set_default_headers`; [auth.py L32–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L32-L40) `Auth.authenticate`

**Tests cited** `TestEInvoiceAuth.test_full_einvoice_cycle_with_auth`

---

<a id="i-einv-ewb-027"></a>

### I-EINV-EWB-027 · Invoice token retry

`integration` · trigger `called-by:StandardEInvoiceAPI._make_request` · applies to e-Invoice API · India-specific · confidence high

After any standard e-invoice call, including the login call itself, a reply whose `error_code` is 1005 (invalid token, set by the ignored-error check) makes the client drop its token in memory, authenticate again and repeat the original request once. The second reply is returned without a further token check of its own.

**Conditions**

- Only error 1005 triggers the retry.

**Edge cases**

- With `bypass_auth` no authentication strategy exists, so this retry path could not authenticate.

**Evidence** [e_invoice.py L195–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L195-L204) `StandardEInvoiceAPI._make_request`; [e_invoice.py L188–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L188-L193) `StandardEInvoiceAPI.setup`; [e_invoice.py L206–214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L206-L214) `StandardEInvoiceAPI.authenticate`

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

The standard e-invoice client replaces the base error check: only a reply whose `Status` equals numeric zero is a failure, and a missing status counts as success. Each entry of `ErrorDetails` is formatted as code and message. Those texts are first checked for provider outage or limit patterns ([I-EINV-EWB-466](/kb/rules/i-einv-ewb-4/#i-einv-ewb-466)), and only then may the error be ignored as recoverable ([I-EINV-EWB-028](/kb/rules/i-einv-ewb-1/#i-einv-ewb-028)).

**Conditions**

- `Status` equals 0.

**Refused when**

- A failure that is not ignored is reported as an e-invoice error with all details on separate lines, or with the whole formatted reply when there are none.
- A detail matching an outage or limit pattern raises that provider error first.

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

After invoice or e-waybill generation through the e-invoice client, the distance chosen by the portal is read from the information list of the last processed reply: the `info` member for the GSP client and the `InfoDtls` member for the standard client. The first entry whose `InfCd` is `EWBPPD` is taken, and the first run of digits in its `Desc` is written to the result's `distance` as a whole number. With no list, no such entry, no description or no digits, the result is unchanged.

**Conditions**

- If its Desc contains digits it assigns the first digit run as integer distance.
- Missing information or a failed match leaves distance unchanged.

**Steps**

1. The client takes the first `EWBPPD` alert in enriched info or standard `InfoDtls`.
2. If its Desc contains digits it assigns the first digit run as integer distance.
3. Missing information or a failed match leaves distance unchanged.

**Edge cases**

- Missing information or a failed match leaves distance unchanged.

**Open questions**

- For the standard client the list is read from the outer reply, not from the decrypted result that duplicate handling reads; whether the portal puts it there is not shown by the code.

**Evidence** [e_invoice.py L129–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L129-L140) `EInvoiceAPI.update_distance`; [e_invoice.py L168–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L168-L169) `EnrichedEInvoiceAPI.get_response_info`; [e_invoice.py L258–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L258-L259) `StandardEInvoiceAPI.get_response_info`; [__init__.py L1486–1486](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1486-L1486) `<module>`; [base.py L269–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L269-L270) `BaseAPI.process_response`

---

<a id="i-einv-ewb-033"></a>

### I-EINV-EWB-033 · Waybill client selection

`integration` · trigger `called-by:EWaybillAPI.create; reached from e-waybill generation, cancellation, vehicle and transporter update, validity extension, portal fetch by number or date, and transporter status lookup` · applies to e-Waybill API · India-specific · confidence high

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

The standard e-waybill client uses standard/ewb/ewayapi and requires a company GSTIN, even when `bypass_auth` is set. Unless that flag is set it loads the combined credentials, sets the `gstin`, `username`, `password` and `requestid` headers and runs standard authentication, which logs in only when no unexpired session is stored. Login posts action `ACCESSTOKEN` with `username`, `password` and `app_key` (the stored key, not Base64-encoded) to auth under standard/ewb, using the same request wrapper as other calls. The wire names of the reply are `authtoken`, `data`, `sek`, `rek` and `hmac`.

**Conditions**

- The standard/ewb/ewayapi client requires company registration even when authentication is bypassed.
- Unless `bypass_auth` is set, it loads combined credentials, sets GSTIN, username, password and request identifier headers and authenticates.
- Login posts action ACCESSTOKEN with username, password and `app_key` to auth under standard/ewb.

**Refused when**

- Missing company GSTIN blocks standard waybill access.

**Evidence** [e_waybill.py L161–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L161-L175) `StandardEWaybillAPI.setup`; [e_waybill.py L191–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L191-L200) `StandardEWaybillAPI.authenticate`; [e_waybill.py L37–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L37-L45) `<module>`; [e_waybill.py L72–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L72-L80) `EWaybillAPI.set_default_headers`; [auth.py L32–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L32-L40) `Auth.authenticate`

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

`integration` · trigger `called-by:EWaybillAPI.get_transporter_details (transporter status lookup), EWaybillAPI.get_e_waybill and EWaybillAPI.get_e_waybills_by_date (fetching e-waybills from the portal)` · applies to e-Waybill API · India-specific · confidence high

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

**Audit** round 1 (before the re-read): incomplete, then corrected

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

After direct e-waybill generation, the client looks at the reply's `alert` text. Only when it is non-empty, contains the word Distance and has a run of digits is the first digit run anywhere in the text written to `distance` as a whole number; otherwise the reply is unchanged.

**Conditions**

- Applies to generation through the e-waybill client only.

**Evidence** [e_waybill.py L130–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L130-L136) `EWaybillAPI.update_distance`; [__init__.py L1486–1486](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1486-L1486) `<module>`; [e_waybill.py L113–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L113-L116) `EWaybillAPI.generate_e_waybill`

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

The commonapi client refuses sandbox mode at setup, logs an optional document reference and adds a `requestid` header. Registration search stores the queried GSTIN on the client and issues a GET to search with action TP. Return tracking issues a separate GET to returns with action `RETTRACK`, the GSTIN and the financial year. The client treats the codes `RET13510` and `FO8000` as ignored no-documents replies ([I-EINV-EWB-043](/kb/rules/i-einv-ewb-1/#i-einv-ewb-043)).

**Conditions**

- Setup proceeds only outside sandbox mode.

**Refused when**

- Sandbox setup refuses party autofill.

**Edge cases**

- The search method holds a branch that substitutes fixed trade and legal names in sandbox mode, which cannot normally run because setup refuses sandbox mode.

**Evidence** [public.py L9–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L9-L16) `<module>`; [public.py L17–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L17-L27) `PublicAPI.setup`; [public.py L29–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L29-L40) `PublicAPI.get_gstin_info`; [public.py L42–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L42-L43) `PublicAPI.get_returns_info`

**Audit** round 3 (after the re-read): incomplete, then corrected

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

`integration` · trigger `called-by:otp_handler, which wraps the OTP request, OTP login, EVC OTP, duplicate-IRN lookup and the return download and upload endpoints` · applies to GST Credential · confidence high

The wrapper returns the attached service response for a requested or invalid OTP so the caller can continue the challenge.

**Conditions**

- The wrapper returns the attached service response for a requested or invalid OTP so the caller can continue the challenge.

**Refused when**

- All other exceptions propagate with the original failure.

**Edge cases**

- The wrapper returns the attached service response for a requested or invalid OTP so the caller can continue the challenge.

**Evidence** [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [taxpayer_base.py L35–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L35-L46) `otp_handler.wrapper`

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

**Edge cases**

- Booleans count as numbers in the merge and are added.
- An incoming null does not overwrite an existing value, but a null under a new key is copied.

**Evidence** [taxpayer_base.py L75–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L75-L92) `FilesAPI.get_all`; [__init__.py L1192–1212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1192-L1212) `<module>`; [base.py L114–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L114-L126) `BaseAPI.get_url`; [base.py L29–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L29-L30) `<module>`

---

<a id="i-einv-ewb-048"></a>

### I-EINV-EWB-048 · Download verification

`validation` · trigger `called-by:FilesAPI.process_response` · applies to GST Credential · India-specific · confidence high

Each downloaded archive skips the normal service error check and authentication strategy. The client compares the hexadecimal SHA-256 of the raw bytes with the hash listed for the file. It then reads the first member of the gzip tar archive whose name ends in .json, as UTF-8, AES-decrypts it with the decoded file key, Base64-decodes the plaintext and parses the JSON into attribute dictionaries.

**Conditions**

- The bytes reach this step when the reply is not JSON and the address contains tar.gz.

**Steps**

1. Verify the hash.
2. Extract the first .json member.
3. Decrypt, Base64-decode and parse.

**Refused when**

- A digest mismatch stops the download and identifies the possibly damaged file by URL.
- A reply that is not JSON on an address without tar.gz is refused as unparseable before this step.

**Porting notes**

- No default result is assigned for an archive lacking a readable JSON member.

**Evidence** [taxpayer_base.py L94–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L94-L105) `FilesAPI.process_response`; [taxpayer_base.py L107–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L107-L109) `FilesAPI.decrypt_data`; [__init__.py L1215–1232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1215-L1232) `<module>`; [cryptography.py L46–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L46-L47) `hash_sha256`; [base.py L216–223](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L216-L223) `BaseAPI._make_request`; [cryptography.py L30–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L30-L38) `aes_decrypt_data`

---

<a id="i-einv-ewb-049"></a>

### I-EINV-EWB-049 · Request login challenge

`integration` · trigger `called-by:TaxpayerAuthenticate.request_otp` · applies to GST Credential · India-specific · confidence high

To ask for an OTP, the Returns client posts action `OTPREQUEST` with its application key (encrypted by [I-EINV-EWB-054](/kb/rules/i-einv-ewb-1/#i-einv-ewb-054)) and username to authenticate, bypassing the token routing. Only when `status_cd` equals 1 does it add `error_type` `otp_requested` and the company GSTIN to the reply and raise the OTP-requested signal carrying it, which the OTP wrapper turns back into a normal return value. Otherwise the method returns nothing.

**Conditions**

- The client posts `OTPREQUEST` with application key and username to authenticate.
- Only `status_cd` equal to 1 produces an `otp_requested` response tagged with company GSTIN.
- Otherwise this method returns nothing.

**Steps**

1. The client posts `OTPREQUEST` with application key and username to authenticate.
2. Only `status_cd` equal to 1 produces an `otp_requested` response tagged with company GSTIN.
3. Otherwise this method returns nothing.

**Refused when**

- A successfully sent challenge interrupts the operation with the OTP-requested signal.

**Edge cases**

- When nothing is returned, the request routing that expected a reply object fails on the empty value.

**Evidence** [taxpayer_base.py L130–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L130-L145) `TaxpayerAuthenticate.request_otp`; [taxpayer_base.py L368–371](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L368-L371) `TaxpayerBaseAPI._request`; [gstr_utils.py L38–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L38-L42) `request_otp`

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

### I-EINV-EWB-051 · Submit the OTP

`integration` · trigger `called-by:TaxpayerAuthenticate.autheticate_with_otp; api:india_compliance.gst_india.utils.gstr_utils.authenticate_otp` · applies to GST Credential · India-specific · confidence high

With an OTP supplied, the Returns client posts action `AUTHTOKEN` with application key, username and the encrypted OTP to authenticate. After the reply it sets a cache marker that the GSTIN is authenticated, lasting 15 minutes, and returns the reply. An invalid-session error raises and sets no marker. Errors that are only classified and not raised, such as an expired or incorrect OTP (`RET13506`), still set the marker.

**Conditions**

- An OTP was supplied.

**Refused when**

- The reply carries an invalid-session error code (`AUTH4033`): `InvalidOTPError` is raised before the authenticated marker is set, telling the user in substance that the OTP or session is not accepted.
- The reply carries an OTP-requested code (`RETOTPREQUEST` or `EVCREQUEST`): `OTPRequestedError` is raised and no authenticated marker is set.

**Edge cases**

- The OTP login endpoint passes the returned reply through response processing a second time.
- On the whitelisted OTP endpoint, `otp_handler` catches `InvalidOTPError` and `OTPRequestedError` and returns the error reply to the browser instead of raising it.

**Evidence** [taxpayer_base.py L174–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L174-L190) `TaxpayerAuthenticate.autheticate_with_otp`; [taxpayer_base.py L116–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L116-L128) `TaxpayerAuthenticate`; [taxpayer_base.py L468–487](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L468-L487) `TaxpayerBaseAPI.is_ignored_error`; [gstr_utils.py L45–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L45-L52) `authenticate_otp`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`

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

Before a Returns call, a non-empty body has its login fields encrypted in place. A non-empty `app_key` is replaced by the client's application key, AES-encrypted with the session key when the action is `REFRESHTOKEN` and otherwise RSA-encrypted under the GSTN public certificate. The certificate is the stored `gstn_public_certificate`, downloaded if empty, and downloaded again if its validity ended before the current time. A non-empty `otp` is AES-encrypted with the application key.

**Conditions**

- The body is non-empty; each field is replaced only when present and non-empty.

**Refused when**

- A replacement download that equals the stored certificate is refused ([I-EINV-EWB-462](/kb/rules/i-einv-ewb-4/#i-einv-ewb-462)).
- An expired certificate is refused at encryption time ([I-EINV-EWB-079](/kb/rules/i-einv-ewb-1/#i-einv-ewb-079)).

**Edge cases**

- The client skips empty JSON.
- A supplied application key field receives session-key encryption during `REFRESHTOKEN` and certificate encryption otherwise.
- It uses the saved GSTN certificate or downloads a missing one and downloads again if validity ends before now.

**Porting notes**

- The certificate end date is compared with the site's current time; time zones are not converted.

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-057"></a>

### I-EINV-EWB-057 · Authenticated request routing

`integration` · trigger `called-by:TaxpayerBaseAPI._request` · applies to GST Credential · India-specific · confidence medium

For a Returns data call, the client first reads its token, which counts only while the expiry is strictly in the future. If there is none, or an OTP was supplied, it runs authentication and returns that reply at once when its `error_type` is `otp_requested` or `invalid_otp`. It then sends the token read earlier in the auth-token header, puts a supplied return type in the `rtn_typ` and `userrole` headers and a supplied period in `ret_period`, and sends `action` plus the caller's parameters, which win over it. GET adds the company `gstin` parameter; POST and PUT mark the client's audit records for GSTR Action linking. If the reply's `error_type` is `authorization_failed`, it starts a new OTP login and returns that result without repeating the data call.

**Conditions**

- Token present and unexpired, otherwise authentication runs first.

**Edge cases**

- An expired-or-incorrect-OTP reply is not one of the two early-return types, so the data call still proceeds.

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

After the login fields are protected, a non-empty `data` member of a Returns body is serialised to JSON, Base64-encoded and AES-encrypted with the session key, replacing the member. When `st` equals `EVC`, a `sign` member is added: the HMAC (SHA-256) of the Base64 text keyed by the `sid` value. Otherwise an `hmac` member is added, keyed by the session key. Both digests are Base64 text computed on the data before encryption.

**Conditions**

- The body and its `data` member are non-empty.

**Evidence** [taxpayer_base.py L434–449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L434-L449) `TaxpayerBaseAPI.encrypt_request`; [cryptography.py L41–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L41-L43) `hmac_sha256`

---

<a id="i-einv-ewb-060"></a>

### I-EINV-EWB-060 · Taxpayer rejection

`validation` · trigger `called-by:TaxpayerBaseAPI.handle_error_response` · applies to GST Credential · India-specific · confidence high

In the Returns client, a reply is a failure only when `status_cd` equals numeric zero; the failure is then classified ([I-EINV-EWB-061](/kb/rules/i-einv-ewb-1/#i-einv-ewb-061)). Independently of status, when the reply's `error_type` is `invalid_public_key`, the client downloads the GSTN certificate again. If it differs it is saved and the request is repeated ([I-EINV-EWB-464](/kb/rules/i-einv-ewb-4/#i-einv-ewb-464)); if it is unchanged the operation stops.

**Conditions**

- Only numeric zero `status_cd` invokes ignored-error classification.
- A resulting `invalid_public_key` triggers a static certificate refresh with an invalid-key diagnostic.

**Refused when**

- An unclassified failure shows the nested error message, or the whole formatted reply when there is none.
- An unchanged certificate after an invalid-key reply is refused with a message saying the GSTN key used for encryption appears invalid.

**Edge cases**

- Only numeric zero `status_cd` invokes ignored-error classification.

**Evidence** [taxpayer_base.py L451–466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L451-L466) `TaxpayerBaseAPI.handle_error_response`; [taxpayer_base.py L54–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L54-L62) `StaticResourcesAPI.get_gstn_public_certificate`; [base.py L225–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L225-L226) `BaseAPI._make_request`

---

<a id="i-einv-ewb-061"></a>

### I-EINV-EWB-061 · Taxpayer error mapping

`integration` · trigger `called-by:TaxpayerBaseAPI.is_ignored_error` · applies to GST Credential · India-specific · confidence high

When a Returns reply fails, the client reads the code in `error.error_cd` and, if it is a known one, records a classification in `error_type` and its own GSTIN on the reply. `RETOTPREQUEST` and `EVCREQUEST` give `otp_requested` and `AUTH4033` gives `invalid_otp`; both raise a signal carrying the reply. `AUTH158`, `AUTH4038`, `OTP0011` and `RT-R1R3BAV-1007` give `authorization_failed`. `TEC4002` gives `invalid_public_key`, or `authorization_failed` while the client is renewing its token. For `RET13506`, `RET00003` and `RET09001` the `error_type` is a free-text description (expired or wrong OTP, form already ready to file, latest summary missing), not a category name. Unknown codes are left unhandled.

**Conditions**

- The reply is a failure and carries a code in `error.error_cd`.

**Refused when**

- A challenge raises the OTP request with its reply.
- An invalid code raises the invalid OTP response.

**Edge cases**

- Code that branches on category names does not recognise the free-text classifications.
- Return and e-invoice clients add their own codes to this table ([I-EINV-EWB-067](/kb/rules/i-einv-ewb-1/#i-einv-ewb-067), [I-EINV-EWB-065](/kb/rules/i-einv-ewb-1/#i-einv-ewb-065)).

**Evidence** [taxpayer_base.py L116–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L116-L128) `<module>`; [taxpayer_base.py L332–336](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L332-L336) `<module>`; [taxpayer_base.py L468–487](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L468-L487) `TaxpayerBaseAPI.is_ignored_error`

**Tests cited** `TestReturnsLogin.test_failed_renew_asks_for_otp`

---

<a id="i-einv-ewb-062"></a>

### I-EINV-EWB-062 · Retrieve taxpayer files

`integration` · trigger `called-by:TaxpayerBaseAPI.get_files` · applies to GST Credential · India-specific · confidence high

To fetch a file-based download, the client sends a GET with the given action and endpoint, the period header `ret_period`, and the parameters `gstin`, `ret_period` and `token`. A supplied OTP is used only to authenticate before that GET. If the reply's `error_type` is `queued` or `no_docs_found` the reply is returned as it is. Every other reply, including one with any other classification, is handed to the file loader ([I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047)), which reads the decryption key `ek` and the list `urls` from it.

**Conditions**

- The token reference comes from an earlier request that the portal queued or prepared.

**Edge cases**

- A classification such as not generated or not applicable is not returned early, so the loader receives a reply without a key and would fail.

**Open questions**

- Whether the portal can return such a classification to a file-detail call is not shown by the code.

**Evidence** [taxpayer_base.py L489–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L489-L501) `TaxpayerBaseAPI.get_files`; [taxpayer_base.py L366–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L366-L391) `TaxpayerBaseAPI._request`; [taxpayer_base.py L393–395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L393-L395) `TaxpayerBaseAPI.get`; [taxpayer_base.py L174–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L174-L182) `TaxpayerAuthenticate.autheticate_with_otp`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="i-einv-ewb-063"></a>

### I-EINV-EWB-063 · Probe login

`validation` · trigger `called-by:TaxpayerBaseAPI.validate_auth_token from the GSTR-1, invoice management, return export and purchase reconciliation actions; TaxpayerBaseAPI.fetch_filing_preference also from the filing preference lookup` · applies to GST Credential · India-specific · confidence high

Before interactive Returns work, the client checks the cache marker saying this GSTIN is authenticated and does nothing when it exists. Otherwise it requests `GETPREF` at returns for the current financial year, only to prove the session works; a missing or rejected token starts an OTP login through the normal routing. When the request returns normally the marker is set for 15 minutes. The preference lookup itself returns the reply's `response` member.

**Conditions**

- The marker is per GSTIN and shared by all users.

**Edge cases**

- An OTP challenge raises out of the probe, so no marker is set by the probe itself.

**Porting notes**

- Authentication state is shared by registration across requests.

**Evidence** [taxpayer_base.py L503–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L503-L522) `TaxpayerBaseAPI.validate_auth_token`; [taxpayer_base.py L524–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L524-L525) `TaxpayerBaseAPI.fetch_filing_preference`

---

<a id="i-einv-ewb-065"></a>

### I-EINV-EWB-065 · Taxpayer invoice scope

`validation` · trigger `called-by:EInvoiceAPI.setup` · applies to Taxpayer e-Invoice · India-specific · confidence high

A document supplies company GSTIN and audit reference in preference to a separate registration. The client then delegates to taxpayer setup. `EINV30107`, `EINV30108` and `EINV30118` indicate no documents and `EINV30109` indicates queued work.

**Conditions**

- Sandbox mode is off and a company GSTIN is available from the document or the argument.

**Refused when**

- Sandbox mode refuses the taxpayer e-invoice API.
- An empty company GSTIN is refused with a statement that it is required.

**Evidence** [taxpayer_e_invoice.py L9–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L9-L34) `EInvoiceAPI.setup`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-066"></a>

### I-EINV-EWB-066 · Taxpayer invoice downloads

`integration` · trigger `called-by:EInvoiceAPI.get_irn_list, EInvoiceAPI.get_irn_details, EInvoiceAPI.download_files` · applies to Taxpayer e-Invoice · India-specific · confidence high

The taxpayer e-invoice client offers three GET calls to einvoice, each accepting an OTP. The list uses action `IRNLIST` with `rtnprd` (period), `suptyp` (supply type) and optional `stin` and `rtin`, which default to empty; it sends no period header. The detail call uses `IRNDTL` with the `irn` and no period. The file download uses `FILEDETL` with period and token through [I-EINV-EWB-062](/kb/rules/i-einv-ewb-1/#i-einv-ewb-062). Each GET also carries the company `gstin`.

**Conditions**

- The client was set up successfully ([I-EINV-EWB-065](/kb/rules/i-einv-ewb-1/#i-einv-ewb-065)).

**Edge cases**

- Within this application only the detail call has a caller (duplicate IRN handling); no caller of the list or download was found.

**Evidence** [taxpayer_e_invoice.py L36–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L36-L55) `EInvoiceAPI.get_irn_list`; [taxpayer_e_invoice.py L57–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L57-L65) `EInvoiceAPI.get_irn_details`; [taxpayer_e_invoice.py L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L67-L68) `EInvoiceAPI.download_files`; [taxpayer_e_invoice.py L9–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L9-L10) `<module>`; [taxpayer_base.py L393–395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L393-L395) `TaxpayerBaseAPI.get`; [e_invoice.py L304–306](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L304-L306) `handle_duplicate_irn_error`

---

<a id="i-einv-ewb-067"></a>

### I-EINV-EWB-067 · Returns response categories

`integration` · trigger `called-by:ReturnsAPI.is_ignored_error` · applies to GST returns · India-specific · confidence high

`RET11416`, `RET13508`, `RET13509`, `RET13510`, `RET2B1016`, RT-3BAS1009, `RET11417` and `RETWEB_04` indicate no documents. `RET2B1023` and `GTR2B`-002 indicate missing generation, `RET2B1018` an early request and `RTN_24` queued processing. `RET11402` and `RET2B1010` mean authorization failed. `GTR2B`-001 and `RTNECO`-01 mean inapplicability and `IMS2005` means no generation needed.

**Edge cases**

- The codes of the parent taxpayer class also apply, under [I-EINV-EWB-061](/kb/rules/i-einv-ewb-1/#i-einv-ewb-061).

**Evidence** [taxpayer_returns.py L12–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L12-L34) `<module>`

---

<a id="i-einv-ewb-068"></a>

### I-EINV-EWB-068 · Filing preparation

`integration` · trigger `called-by:ReturnsAPI.download_files, ReturnsAPI.get_return_status, ReturnsAPI.proceed_to_file` · applies to GST returns · India-specific · confidence high

At returns, file retrieval uses `FILEDET` with a token, and a status check is a GET with action `RETSTATUS`, parameters `ret_period` and `ref_id` and the period header. To prepare filing, the client posts action `RETNEWPTF` to returns/gstrptf with data holding `gstin` and `ret_period`, adding `isnil` set to Y only for a nil return; the return type is sent in the `rtn_typ` and `userrole` headers and the period in its header. Status and preparation accept a login OTP; file retrieval passes none.

**Edge cases**

- At returns the client retrieves files by `FILEDET` or checks `RETSTATUS` with period and reference.
- To proceed it posts `RETNEWPTF` to returns/gstrptf with type and period, sending registration and period in data.
- Only nil returns add `isnil` set to Y.

**Evidence** [taxpayer_returns.py L36–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L36-L37) `ReturnsAPI.download_files`; [taxpayer_returns.py L39–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L39-L46) `ReturnsAPI.get_return_status`; [taxpayer_returns.py L48–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L48-L63) `ReturnsAPI.proceed_to_file`; [taxpayer_base.py L373–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L373-L379) `TaxpayerBaseAPI._request`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-069"></a>

### I-EINV-EWB-069 · Inward return retrieval

`integration` · trigger `called-by:GSTR2aAPI.get_data and GSTR2bAPI.get_data (inward return download), GSTR2bAPI.regenerate and GSTR2bAPI.generation_status (GSTR-2B regeneration and its polling)` · applies to GST returns · India-specific · confidence high

GSTR-2A sends the caller action and `ret_period` to returns/gstr2a. GSTR-2B uses `GET2B` with `rtnprd` and only a truthy `file_num` at returns/gstr2b. Regeneration uses PUT `GEN2B` with `rtin` and itcprd and polling uses `GENSTS2B` with registration and `int_tran_id`. Both retrieval calls accept an OTP and set the period header. Neither regeneration nor status polling supplies that header.

**Conditions**

- GSTR-2B uses `GET2B` with `rtnprd` and only a truthy `file_num` at returns/gstr2b.
- Regeneration uses PUT `GEN2B` with `rtin` and itcprd and polling uses `GENSTS2B` with registration and `int_tran_id`.

**Steps**

1. GSTR-2A sends the caller action and `ret_period` to returns/gstr2a.
2. GSTR-2B uses `GET2B` with `rtnprd` and only a truthy `file_num` at returns/gstr2b.
3. Regeneration uses PUT `GEN2B` with `rtin` and itcprd and polling uses `GENSTS2B` with registration and `int_tran_id`.

**Edge cases**

- A `file_num` of zero or none is omitted.
- Regeneration is a PUT, so it is also marked for GSTR Action linking ([I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057)).

**Evidence** [taxpayer_returns.py L66–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L66-L69) `<module>`; [taxpayer_returns.py L70–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L70-L81) `GSTR2bAPI.get_data`; [taxpayer_returns.py L83–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L83-L90) `GSTR2bAPI.regenerate`; [taxpayer_returns.py L92–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L92-L100) `GSTR2bAPI.generation_status`; [taxpayer_returns.py L101–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L101-L105) `<module>`; [taxpayer_returns.py L106–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L106-L113) `GSTR2aAPI.get_data`; [taxpayer_base.py L401–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L401-L403) `TaxpayerBaseAPI.put`

---

<a id="i-einv-ewb-071"></a>

### I-EINV-EWB-071 · Outward return operations

`integration` · trigger `called-by:GSTR1API.get_gstr_1_data, GSTR1API.get_einvoice_data, GSTR1API.save_gstr_1_data, GSTR1API.reset_gstr_1_data and GSTR1API.file_gstr_1, used by GST Return Log generation, saving, reset, filing and download` · applies to GST returns · India-specific · confidence high

For the period, returns/gstr1 accepts a caller-selected read action, PUT `RETSAVE` with data or POST `RESET` with registration and period. `EINV` reads a section at returns/einvoice. Filing posts `RETFILE` with summary data, EVC and a `sid` made from PAN and OTP separated by a vertical bar. Both reads carry the period in the query and header, and the electronic invoice read uses `sec` for the section. Reads, save and reset accept a login OTP separately.

**Conditions**

- For the period, returns/gstr1 accepts a caller-selected read action, PUT `RETSAVE` with data or POST `RESET` with registration and period.
- Filing posts `RETFILE` with summary data, EVC and a `sid` made from PAN and OTP separated by a vertical bar.

**Steps**

1. For the period, returns/gstr1 accepts a caller-selected read action, PUT `RETSAVE` with data or POST `RESET` with registration and period.
2. `EINV` reads a section at returns/einvoice.
3. Filing posts `RETFILE` with summary data, EVC and a `sid` made from PAN and OTP separated by a vertical bar.

**Edge cases**

- Filing accepts no login OTP; the EVC code travels only inside `sid`. The body is signed as in [I-EINV-EWB-059](/kb/rules/i-einv-ewb-1/#i-einv-ewb-059).

**Evidence** [taxpayer_returns.py L132–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L132-L140) `GSTR1API.get_gstr_1_data`; [taxpayer_returns.py L142–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L142-L149) `GSTR1API.get_einvoice_data`; [taxpayer_returns.py L151–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L151-L157) `GSTR1API.save_gstr_1_data`; [taxpayer_returns.py L159–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L159-L171) `GSTR1API.reset_gstr_1_data`; [taxpayer_returns.py L173–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L173-L183) `GSTR1API.file_gstr_1`

---

<a id="i-einv-ewb-072"></a>

### I-EINV-EWB-072 · Summary return submission

`integration` · trigger `called-by:GSTR3bAPI.setup, GSTR3bAPI.get_data, GSTR3bAPI.save_gstr3b, GSTR3bAPI.submit_gstr3b, GSTR3bAPI.save_offset_liability_gstr3b, GSTR3bAPI.file_gstr_3b` · applies to GST returns · India-specific · confidence high

The GSTR-3B client is created with a company GSTIN and a return period that it keeps for every call, all at returns/gstr3b with the period header. It reads `RETSUM` with `gstin` and `ret_period`, saves with PUT `RETSAVE`, submits with POST `RETSUBMIT` and posts offsets with PUT `RETOFFSET`, each body holding the action and `data`. Filing posts `RETFILE` with `data`, `st` set to EVC and `sid` formed by joining PAN and OTP with a vertical bar. None of these calls accepts a login OTP.

**Edge cases**

- No caller of this client was found outside its own module.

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

- A no-documents reply is not returned early here, unlike the general file fetch, so it reaches the file loader.
- The inbox list sends no period header.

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

`integration` · trigger `called-by:GST API client session encryption and response decryption` · applies to GST API clients · confidence high

The session cipher helpers turn a text key into bytes and use AES in ECB mode with 16-byte block padding. Encryption takes text, pads its encoded bytes and returns Base64 text. Decryption reverses Base64, decrypts and removes the padding, returning bytes rather than text. Neither helper catches errors, so a bad key length or invalid padding propagates to the caller.

**Steps**

1. Convert a text key to bytes.
2. To write, encode the text, pad it to the block size, encrypt and Base64 encode.
3. To read, Base64 decode, decrypt and remove the padding.

**Refused when**

- An unusable key or data with invalid padding raises the library error unchanged.

**Edge cases**

- The decrypted value is returned as bytes; the caller decides how to decode it.

**Porting notes**

- The mode uses no initialization vector and carries no integrity check of its own.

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

`validation` · trigger `called-by:GST API client authentication (session key and password encryption)` · applies to GST API clients · confidence high

Empty input returns no value and the certificate is not read. Otherwise the helper loads a PEM X.509 certificate and refuses it when its expiry is strictly earlier than the current system time. It exports the public key in `SubjectPublicKeyInfo` form, encrypts text or bytes with RSA `PKCS1_v1_5` and returns Base64 text.

**Conditions**

- Input must be non-empty.
- The certificate expiry must not be before the current time.

**Steps**

1. Return early on empty input.
2. Load the certificate and test its expiry.
3. Export the public key, encode text input and encrypt it.

**Refused when**

- An expired certificate is refused with an expiry message.

**Edge cases**

- An expiry equal to the current time passes.
- The start of validity of the certificate is not checked.

**Porting notes**

- The certificate expiry carries no time zone and is compared with the site local time; a port should compare both in one zone.

**Open questions**

- The comparison mixes the certificate clock and the site clock; whether the offset is intended is not stated in the code.

**Evidence** [cryptography.py L50–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/cryptography.py#L50-L74) `encrypt_using_public_key`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-080"></a>

### I-EINV-EWB-080 · Print refresh

`automation` · trigger `before_print` · applies to e-Waybill Log · India-specific · confidence high

Before an e-Waybill Log is printed, nothing happens if it already has `data` and `is_latest_data` is set. Otherwise the referenced document is loaded, the e-waybill is fetched from the portal by `e_waybill_number`, and the log is updated directly with the reply as indented JSON in `data`, `is_latest_data` set to 1 and `valid_upto` parsed day-first from `validUpto` (India time converted to system time). The updated log is sent back to the open page and a green notice is shown.

**Conditions**

- The log lacks data or its data is marked not latest.

**Edge cases**

- A failed portal call stops the print.
- A reply without `validUpto` clears `valid_upto`.
- The document is loaded without running its load hooks, which matters where a party GSTIN is only set on load (Asset Movement).

**Open questions**

- Whether printing an Asset Movement e-waybill log that needs a refresh can fail for lack of the company GSTIN.

**Evidence** [e_waybill_log.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L13-L20) `eWaybillLog.before_print`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `<module>`; [e_waybill.py L812–820](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L812-L820) `_fetch_e_waybill_data`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `parse_datetime`; [asset_movement.py L82–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L82-L87) `onload`

**Tests cited** `TestEWaybill.test_print_e_waybill`

---

<a id="i-einv-ewb-081"></a>

### I-EINV-EWB-081 · Explicit log refresh

`permission` · trigger `api:india_compliance.gst_india.doctype.e_waybill_log.e_waybill_log.fetch_latest_data` · applies to e-Waybill Log · India-specific · confidence high

The POST endpoint loads the named waybill log with read permission and the linked document with print permission, running load hooks for each. It fetches details and requests log delivery. Only during a pending web response and if the log is absent from the document list does delivery apply field read permissions, append the log and collect document information.

**Conditions**

- The caller has read access to the log and print access to the linked document.
- The log is delivered in the response only while a web response is pending and the log is not already in it.

**Refused when**

- Missing read access to the log or print access to its reference stops retrieval with a permission failure.

**Evidence** [e_waybill_log.py L23–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L23-L28) `fetch_latest_data`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `<module>`

---

<a id="i-einv-ewb-082"></a>

### I-EINV-EWB-082 · Classification length

`validation` · trigger `validate of GST HSN Code; validate of Item (sales items only)` · applies to GST HSN Code · India-specific · confidence high

When `validate_hsn_code` is off, validation skips both checks. Otherwise the character count must be 4, 6 or 8 and at least `min_hsn_digits` converted to integer, trying numeric truncation next and defaulting to zero. An empty allowed set rejects all codes. This check does not inspect digit content.

**Conditions**

- When `validate_hsn_code` is off, validation skips both checks.
- Otherwise the character count must be 4, 6 or 8 and at least `min_hsn_digits` converted to integer, trying numeric truncation next and defaulting to zero.

**Settings**

- GST Settings controls classification validation and the minimum length.

**Refused when**

- An empty code prompts for a classification.
- A length outside the filtered set produces the permitted lengths.

**Edge cases**

- Only the number of characters is checked, not that they are digits.

**Evidence** [gst_hsn_code.py L16–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L16-L17) `GSTHSNCode.validate`; [gst_hsn_code.py L115–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L115-L133) `validate_hsn_code`; [__init__.py L632–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L632-L643) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [gst_settings.py L55–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L55-L61) `GSTSettings.validate`; [item.py L25–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item.py#L25-L30) `validate_hsn_code`

**Tests cited** `TestGSTHSNCode.test_validate_hsn_when_validate_hsn_code_disabled`, `TestGSTHSNCode.test_validate_hsn_with_invalid_hsn_length`, `TestGSTHSNCode.test_validate_hsn_with_8_digit_setting`

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Porting notes**

- The four fields are compared by plain inequality between the stored previous values and the incoming ones, with no date or type conversion; a re-implementation should compare typed values.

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

**Audit** round 3 (after the re-read): faithful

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

The account check keeps, for each company, the list of account types already used on earlier rows of `gst_accounts`. A row whose `account_type` is already in its company's list stops the save; an empty type counts as a type too. Different companies may use the same type. The check runs after the account checks of that row.

**Conditions**

- Settings validation runs this check outside installation.
- The validator keeps a separate list of account types for every company.

**Refused when**

- A repeated account type within a company is refused with the row number, the account type and the company.

**Evidence** [gst_settings.py L234–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L234-L245) `GSTSettings.validate_gst_accounts`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`; [gst_settings.py L206–213](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L206-L213) `GSTSettings.validate_gst_accounts`

**Tests cited** `TestGSTSettings.test_validate_duplicate_account_type_for_each_company`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="i-einv-ewb-100"></a>

### I-EINV-EWB-100 · Account ownership

`validation` · trigger `validate` · applies to GST Settings · India-specific · confidence high

For each nonempty configured account, the validator compares its retrieved company with the row company and accumulates mismatches before reporting them together. A missing lookup supplies a null owner. Duplicate accounts or types stop validation before this aggregate error.

**Conditions**

- Settings validation runs this check outside installation.
- For each nonempty configured account, the validator compares its retrieved company with the row company and accumulates mismatches before reporting them together.

**Refused when**

- Any account belonging to a different company than its row prevents saving; each affected row, account and actual owner is listed.
- A repeated account stops validation with its row and account name.
- A repeated account type within a company stops saving with the row and account type.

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

**Audit** round 3 (after the re-read): faithful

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

When `enable_api` and `validate_gstin_status` are both set and `gstin_status_refresh_interval` is below 15, saving raises it to 15 and shows a yellow alert. Otherwise the value is unchanged.

**Conditions**

- Settings validation runs this check outside installation.

**Settings**

- GST Settings — With `enable_api` and `validate_gstin_status` both on, `gstin_status_refresh_interval` below 15 including a missing value treated as zero is increased to 15 with a yellow alert.

**Edge cases**

- The code passes 0 as the second argument of the field getter, which is its filters argument and not its default. A falsy filter is ignored, so the 0 has no effect, and an interval with no stored value would make the comparison fail instead of counting as 0.

**Evidence** [gst_settings.py L395–408](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L395-L408) `GSTSettings.validate_gstin_status_refresh_interval`; [gst_settings.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L52-L61) `GSTSettings.validate`; [document.py L2448–2459](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2448-L2459) `Document.get`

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

**Edge cases**

- No caller of this check was found in the application.
- With the default threshold a session that expired less than 30 minutes ago still counts as valid.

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

`validation` · trigger `called-by:GSTSettings.is_gstr1_api_enabled from GSTR-1 generation, GST Return Log and GSTR-1 export` · applies to GST Settings · India-specific · confidence high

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

`automation` · trigger `called-by:GSTSettings.update_e_invoice_status (queued job); data patches` · applies to GST Settings · India-specific · confidence high

The reclassification job reads the cached GST Settings and, by default, handles Sales Invoice then Purchase Invoice. If e-invoicing is disabled, every submitted Pending invoice of the type becomes Not Applicable, whatever its posting date. Otherwise it works once for all companies, or once per company with country India when `apply_e_invoice_only_for_selected_companies` is set. If no applicability date resolves for a company, its Pending invoices become Not Applicable. With a date, eligible invoices on or after it become Pending and Pending ones before it become Not Applicable; in sandbox mode Purchase Invoices are promoted with no date cutoff and none are demoted by date.

**Edge cases**

- In selected-company mode an Indian company missing from the list has no date, so its Pending invoices are demoted; companies of other countries are not touched.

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

Before save the master expands `ACT`, `CNL`, `INA`, `PRO` and `SUS` to Active, Cancelled, Inactive, Provisional and Suspended respectively and preserves other status values. Only B sets `is_blocked` and other inputs including U become zero. It timestamps the check and uses registration date for a missing cancellation date on Cancelled records. Because only the letter B maps to one, a save of an already stored record whose `is_blocked` is the number 1 and whose incoming data does not carry B again sets it to 0.

**Conditions**

- Runs on every save of a GSTIN record. A missing cancellation date is filled only when the expanded status is Cancelled.

**Steps**

1. Expand the status abbreviation.
2. Map `is_blocked` from U or B, defaulting to 0.
3. Set `last_updated_on` to the current time.
4. Fill a missing `cancelled_date` from `registration_date` for Cancelled records.

**Edge cases**

- A status refresh that updates only some fields, such as a transporter ID refresh, saves the record and so can clear an earlier block.
- Direct database updates of the record skip this normalization.

**Evidence** [gstin.py L14–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L14-L32) `GSTIN.before_save`; [gstin.py L98–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L98-L104) `create_or_update_gstin_status`; [gstin.py L43–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L43-L47) `GSTIN.update_transporter_id_status`

---

<a id="i-einv-ewb-119"></a>

### I-EINV-EWB-119 · Manual registration check

`integration` · trigger `api:india_compliance.gst_india.doctype.gstin.gstin.GSTIN.update_gstin_status` · applies to GSTIN · India-specific · confidence high

The public document method refreshes the current GSTIN, passes the document as context and requests strict error handling. Imports bypass it. Otherwise strict lookup uses the public client and propagates failures. The status record itself is written as in [I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121).

**Refused when**

- A public service error propagates to the caller.

**Evidence** [gstin.py L34–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L34-L40) `GSTIN.update_gstin_status`; [gstin.py L76–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L76-L96) `create_or_update_gstin_status`; [gstin_info.py L226–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L226-L237) `fetch_gstin_status`; [gstin_info.py L252–254](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L252-L254) `fetch_gstin_status`

---

<a id="i-einv-ewb-120"></a>

### I-EINV-EWB-120 · Monotonic filing cutoff

`state` · trigger `called-by:GSTR-1 filing and return log synchronisation (update_gstr_1_filed_upto); filing restriction and GSTR-1 screens (get_gstr_1_filed_upto)` · applies to GSTIN · India-specific · confidence high

The filed-up-to date of a GSTIN is read as nothing when no GSTIN is given. To advance it, the six-character `return_period` (month then year) is converted to the last day of that month and the GSTIN row is read with a lock. A missing GSTIN record is inserted with status Active and this date, without permission checks. An existing record is changed only when it has no date or an earlier one, by a direct field write that leaves `last_updated_on` alone.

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

- A record created here gets a current `last_updated_on` and Active status without any portal lookup, so the refresh policy treats it as just checked.

**Porting notes**

- The read lock does not by itself guarantee serialization of concurrent inserts.

**Evidence** [gstin.py L50–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L50-L54) `get_gstr_1_filed_upto`; [gstin.py L57–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L57-L73) `update_gstr_1_filed_upto`; [__init__.py L1482–1488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1482-L1488) `<module>`; [gstin.py L26–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L26-L32) `GSTIN.before_save`

---

<a id="i-einv-ewb-121"></a>

### I-EINV-EWB-121 · Store status reply

`state` · trigger `called-by:create_or_update_gstin_status` · applies to GSTIN · India-specific · confidence high

Imports skip all work. A truthy supplied response wins, otherwise the transporter flag selects transporter lookup and the default is GSTIN lookup, both non-strict unless requested. With no result nothing changes. For an existing record the service removes the GSTIN from the input and loads by that key, while an insert retains it. Saving without permission checks applies status expansion under [I-EINV-EWB-118](/kb/rules/i-einv-ewb-1/#i-einv-ewb-118), sets blocked only for B, timestamps the record and defaults a missing cancellation date on Cancelled records to registration date. The optional callback receives the saved record and transaction date, posting date or null in that order before the record is returned. If a lookup is needed, GSTIN normalization and length and checksum checks precede the GSTIN service error handler, even in non-strict mode. The transporter route follows [I-EINV-EWB-165](/kb/rules/i-einv-ewb-2/#i-einv-ewb-165).

**Conditions**

- A truthy supplied response wins, otherwise the transporter flag selects transporter lookup and the default is GSTIN lookup, both non-strict unless requested.
- With no result nothing changes.
- For an existing record the service removes the GSTIN from the input and loads by that key, while an insert retains it.
- Saving without permission checks applies status expansion under [I-EINV-EWB-118](/kb/rules/i-einv-ewb-1/#i-einv-ewb-118), sets blocked only for B, timestamps the record and defaults a missing cancellation date on Cancelled records to registration date.
- The optional callback receives the saved record and transaction date, posting date or null in that order before the record is returned.
- Imports bypass the operation. Only a successful save can reach the optional callback.

**Steps**

1. Imports skip all work.
2. A truthy supplied response wins, otherwise the transporter flag selects transporter lookup and the default is GSTIN lookup, both non-strict unless requested.
3. With no result nothing changes.
4. For an existing record the service removes the GSTIN from the input and loads by that key, while an insert retains it.
5. Saving without permission checks applies status expansion under [I-EINV-EWB-118](/kb/rules/i-einv-ewb-1/#i-einv-ewb-118), sets blocked only for B, timestamps the record and defaults a missing cancellation date on Cancelled records to registration date.
6. The optional callback receives the saved record and transaction date, posting date or null in that order before the record is returned.
7. If a lookup is needed, GSTIN normalization and length and checksum checks precede the GSTIN service error handler, even in non-strict mode.
8. The transporter route follows [I-EINV-EWB-165](/kb/rules/i-einv-ewb-2/#i-einv-ewb-165).

**Refused when**

- A nonempty GSTIN with normalized length other than 15 fails before the service error handler.
- A bad check digit also fails before non-strict error handling.

**Edge cases**

- The block flag is recalculated on every save ([I-EINV-EWB-468](/kb/rules/i-einv-ewb-4/#i-einv-ewb-468)), so a reply without `is_blocked` clears an existing block.
- A new record created from a transporter lookup has only the transporter status, with no registration status.

**Evidence** [gstin.py L76–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L76-L114) `create_or_update_gstin_status`; [gstin.py L14–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L14-L32) `GSTIN.before_save`; [gstin_info.py L217–230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L217-L230) `fetch_gstin_status`; [__init__.py L393–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L393-L406) `<module>`; [__init__.py L558–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L558-L577) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-122"></a>

### I-EINV-EWB-122 · Backend status check

`automation` · trigger `called-by:get_and_validate_gstin_status from transaction validation and other GST document controllers when validate_gstin_status is on` · applies to GSTIN · India-specific · confidence high

Given a GSTIN and a document, the backend check takes `transaction_date`, else `posting_date`, and asks the refresh policy ([I-EINV-EWB-126](/kb/rules/i-einv-ewb-1/#i-einv-ewb-126)) with document status 0, even for a submitted document. When no refresh is due it reads `gstin`, `status`, `registration_date` and `cancelled_date` of the stored record and validates strictly. This includes the cases where the policy says no because API access is off or sandbox mode is on. When a refresh is due it queues, after commit on the short queue, a job that refreshes the record with the GSTIN and the original document; its job id combines GSTIN, date and hour. The job then takes the document's transaction or posting date and validates non-strictly, so it only logs problems.

**Conditions**

- Without GSTIN the backend stops.
- It prefers transaction date to posting date and applies [I-EINV-EWB-126](/kb/rules/i-einv-ewb-1/#i-einv-ewb-126) with document status zero, even for a submitted input.
- When no refresh is due, it reads GSTIN, status, registration and cancellation dates and validates strictly unless the row or date is missing.
- Otherwise it queues a short job after commit with the GSTIN and original document, keyed by registration, current date and hour.

**Steps**

1. Without GSTIN the backend stops.
2. It prefers transaction date to posting date and applies [I-EINV-EWB-126](/kb/rules/i-einv-ewb-1/#i-einv-ewb-126) with document status zero, even for a submitted input.
3. When no refresh is due, it reads GSTIN, status, registration and cancellation dates and validates strictly unless the row or date is missing.
4. Otherwise it queues a short job after commit with the GSTIN and original document, keyed by registration, current date and hour.
5. The callback uses non-strict validation.

**Refused when**

- Strict validation rejects a missing registration date or a date before registration under [I-EINV-EWB-124](/kb/rules/i-einv-ewb-1/#i-einv-ewb-124).
- Strict validation rejects cancellation on or before the transaction or another unacceptable status under [I-EINV-EWB-125](/kb/rules/i-einv-ewb-1/#i-einv-ewb-125).

**Edge cases**

- With no stored record or no date, strict validation does nothing.
- A missing date in the job makes the validator return at once.

**Porting notes**

- The job id is set without a deduplication flag, so it does not by itself prevent the same refresh being queued again.

**Evidence** [gstin.py L120–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L120-L153) `get_and_validate_gstin_status`; [gstin.py L184–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L184-L186) `validate_gstin_status`; [gstin.py L226–236](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L226-L236) `is_status_refresh_required`; [gstin.py L103–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L103-L112) `create_or_update_gstin_status`; [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `validate_gstin_status`

---

<a id="i-einv-ewb-124"></a>

### I-EINV-EWB-124 · Registration date boundary

`validation` · trigger `called-by:validate_gstin_status` · applies to GSTIN · India-specific · confidence high

Validation skips a missing record or transaction date. It checks registration presence before comparing dates and stops on the first defect. Non-strict mode logs the issue instead of raising it.

**Conditions**

- Validation skips a missing record or transaction date.
- It checks registration presence before comparing dates and stops on the first defect.
- Strict mode reports an unregistered or undated party when the registration date is missing.
- Strict mode rejects an earlier transaction date and supplies the registration date.

**Refused when**

- Strict mode reports an unregistered or undated party when the registration date is missing.
- Strict mode rejects an earlier transaction date and supplies the registration date.

**Edge cases**

- Validation skips a missing record or transaction date.
- Non-strict mode logs the issue instead of raising it.

**Evidence** [gstin.py L184–213](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L184-L213) `validate_gstin_status`; [gstin.py L188–196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L188-L196) `validate_gstin_status._throw`

---

<a id="i-einv-ewb-125"></a>

### I-EINV-EWB-125 · Cancellation date boundary

`validation` · trigger `called-by:validate_gstin_status` · applies to GSTIN · India-specific · confidence high

After passing registration checks, Cancelled status is acceptable only strictly before cancellation. If the stored cancellation date is missing the date comparison substitutes today. Active passes this stage and non-strict mode logs the first defect.

**Conditions**

- Record and transaction date exist. Registration must exist and be no later than the transaction.

**Refused when**

- Strict mode rejects transactions on or after cancellation with the cancellation date.
- Strict mode reports any status other than Active or Cancelled as unacceptable.

**Evidence** [gstin.py L184–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L184-L199) `validate_gstin_status`; [gstin.py L188–196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L188-L196) `validate_gstin_status._throw`; [gstin.py L215–223](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L215-L223) `validate_gstin_status`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `<module>`; [data.py L340–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L347) `<module>`; [gstin.py L201–213](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L201-L213) `validate_gstin_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-126"></a>

### I-EINV-EWB-126 · Registration refresh policy

`validation` · trigger `called-by:get_and_validate_gstin_status, get_gstin_status` · applies to GSTIN · India-specific · confidence high

A GSTIN status refresh is needed only when `validate_gstin_status` is on, API access is enabled, sandbox mode is off, a transaction date is given and the document status is not above zero. A missing GSTIN record, or a status other than Active or Cancelled, then forces a refresh. Otherwise a refresh is needed once the calendar days since `last_updated_on` reach `gstin_status_refresh_interval`. A missing update timestamp counts as today, giving zero days.

**Conditions**

- Status validation is on, API access is enabled and sandbox mode is off.
- A transaction date exists and the document status is not above zero.

**Steps**

1. Return false when any gate fails.
2. Read the status and last update of the GSTIN record.
3. Force a refresh for a missing record or an unsettled status, else compare the age in days with the interval.

**Settings**

- GST Settings controls status validation, API access, sandbox mode and the refresh interval.

**Edge cases**

- The backend validation caller passes no document status, so a submitted document with a date can still ask for a refresh.
- The interactive status endpoint skips this check entirely when a forced update is requested.

**Evidence** [gstin.py L226–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L226-L245) `is_status_refresh_required`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `<module>`; [data.py L340–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L347) `<module>`; [gstin.py L128–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L128-L139) `get_and_validate_gstin_status`; [gstin.py L171–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L171-L181) `get_gstin_status`

---

<a id="i-einv-ewb-127"></a>

### I-EINV-EWB-127 · Transporter lookup route

`integration` · trigger `api:india_compliance.gst_india.doctype.gstin.gstin.validate_gst_transporter_id; client (transporter id change on transaction forms, supplier form and e-Waybill dialogs)` · applies to GSTIN · India-specific · confidence high

An empty transporter identifier returns at once. The endpoint parses a serialized document context and requires `validate_gstin_status`, enabled API access and no sandbox mode. It prefers an existing GSTIN record. Otherwise an identifier starting with 88 or failing the check digit is looked up as a transporter identifier and any other one as a registration. A lookup that returns data creates or updates the GSTIN record, bypassing permissions.

**Conditions**

- The identifier is non-empty.
- Status validation is on, API access is enabled and sandbox mode is off.
- The browser helper calls the endpoint only for an identifier of exactly 15 characters.

**Steps**

1. Parse the context.
2. Use the stored record when present.
3. Otherwise choose the transporter or registration lookup.
4. Save the returned data on the GSTIN record.

**Settings**

- GST Settings `validate_gstin_status`, `sandbox_mode` and the API credentials gate the lookup.

**Edge cases**

- No lookup is made and no record is written while a data import is running.
- An existing record is used without a freshness check.

**Porting notes**

- The endpoint has no permission check of its own and can write a GSTIN record.

**Evidence** [gstin.py L251–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L251-L288) `validate_gst_transporter_id`; [gstin.py L311–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L311-L318) `has_gstin_check_digit_failed`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [utils.js L281–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L281-L289) `validate_gst_transporter_id`; [gstin.py L84–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L84-L104) `create_or_update_gstin_status`

**Tests cited** `TestGSTIN.test_validate_gst_transporter_id`

---

<a id="i-einv-ewb-128"></a>

### I-EINV-EWB-128 · Transporter advisory

`validation` · trigger `api:india_compliance.gst_india.doctype.gstin.gstin.validate_gst_transporter_id` · applies to GSTIN · India-specific · confidence medium

When the first lookup gives no record, nothing is shown. A record that is not Active and has no transporter status is refreshed through the transporter lookup. If either the registration status or the transporter status is then Active, nothing is shown, else an orange message says the identifier seems invalid. The message never blocks saving. The second result is used without a missing-value check, so a second lookup that returns nothing raises an error.

**Conditions**

- A first lookup result exists.

**Steps**

1. Stop when there is no result.
2. Refresh as transporter when the status is not Active and no transporter status is stored.
3. Warn unless one of the two statuses is Active.

**Refused when**

- An empty second lookup fails when its status is read.

**Porting notes**

- The second refresh result is dereferenced without a missing-result check.

**Evidence** [gstin.py L290–308](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L290-L308) `validate_gst_transporter_id`; [gstin.py L262–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L262-L288) `validate_gst_transporter_id`; [gstin.py L95–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L95-L96) `create_or_update_gstin_status`

**Tests cited** `TestGSTIN.test_validate_gst_transporter_id`

---

<a id="i-einv-ewb-129"></a>

### I-EINV-EWB-129 · Registration checksum

`calculation` · trigger `called-by:has_gstin_check_digit_failed` · applies to GSTIN · India-specific · confidence high

The helper assigns zero-based indices to digits followed by uppercase letters. An unknown body character gets minus one. Excluding the last character, weights alternate one and two from the left. For each product add its floor quotient and nonnegative remainder on division by the alphabet size. Compare the final character with the alphabet entry at the modular negative total. A validation error returns true and success returns false, while empty input raises an uncaught indexing error. The wrapper catches only the validation error, so an unexpected character in the body participates in the calculation and need not cause immediate rejection.

**Conditions**

- The final character is used as the check digit. All earlier characters contribute to the sum.

**Steps**

1. The helper assigns zero-based indices to digits followed by uppercase letters.
2. An unknown body character gets minus one.
3. Excluding the last character, weights alternate one and two from the left.
4. For each product add its floor quotient and nonnegative remainder on division by the alphabet size.
5. Compare the final character with the alphabet entry at the modular negative total.
6. A validation error returns true and success returns false, while empty input raises an uncaught indexing error.
7. The wrapper catches only the validation error, so an unexpected character in the body participates in the calculation and need not cause immediate rejection.

**Refused when**

- An incorrect final character raises a check-digit validation error which the helper catches.
- Empty input fails when reading the last character.

**Formula**

The expected index is the negative sum modulo the alphabet length.

**Evidence** [gstin.py L311–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L311-L318) `has_gstin_check_digit_failed`; [__init__.py L558–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L558-L577) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---
