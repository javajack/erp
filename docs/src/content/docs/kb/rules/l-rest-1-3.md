---
title: "L-REST-1: rules 241 to 360"
description: "Rule catalogue for Loan security, collateral, origination, integrations and reports (part 1), part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Loan security, collateral, origination, integrations and reports (part 1)](/kb/lending/l-rest-1/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-rest-1-241"></a>

### L-REST-1-241 · Deleting custom fields

`automation` · trigger `uninstall` · applies to Custom Field · confidence high

For each document type (a single name or a group) the named custom fields are deleted directly from the Custom Field table and the cache of that type cleared.

**Evidence** [install.py L561–584](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/install.py#L561-L584) `delete_custom_fields`

---

<a id="l-rest-1-242"></a>

### L-REST-1-242 · Adapter registry per site

`integration` · trigger `adapter use` · applies to all transactions · confidence high

Adapters are registered by their `key` in a registry kept per site. On first use each site loads built in adapters (none), sample adapters only in developer mode, and those named by the hook `lending_integration_adapters`.

**Evidence** [__init__.py L25–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/adapters/__init__.py#L25-L26) `_site`; [__init__.py L29–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/adapters/__init__.py#L29-L30) `registry`; [__init__.py L33–36](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/adapters/__init__.py#L33-L36) `register`; [__init__.py L39–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/adapters/__init__.py#L39-L49) `_load`; [__init__.py L12–22](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/adapters/__init__.py#L12-L22) `<module>`

---

<a id="l-rest-1-243"></a>

### L-REST-1-243 · Unknown adapter is refused

`validation` · trigger `adapter lookup` · applies to Lending Settings, Loan Origination Settings · confidence high

Looking up a key that is not registered is refused, listing the registered keys or none; otherwise a new adapter instance is created.

**Refused when**

- An unregistered adapter key is refused.

**Evidence** [__init__.py L52–64](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/adapters/__init__.py#L52-L64) `get_adapter_class`; [__init__.py L67–68](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/adapters/__init__.py#L67-L68) `get_adapter`

---

<a id="l-rest-1-244"></a>

### L-REST-1-244 · Listing adapter keys

`permission` · trigger `whitelisted GET adapter_choices` · applies to Loan Origination Settings · confidence high

Keys are listed sorted, optionally only of one provider type. The public method needs read permission on Loan Origination Settings.

**Evidence** [__init__.py L71–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/adapters/__init__.py#L71-L78) `adapter_keys`; [__init__.py L82–86](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/adapters/__init__.py#L82-L86) `adapter_choices`

---

<a id="l-rest-1-245"></a>

### L-REST-1-245 · Idempotent integration call

`state` · trigger `credit bureau pull` · applies to Integration Request · confidence high

Before calling, the latest Integration Request for the same service, operation and document is read. If Completed its stored output is returned without calling. If it exists with any status other than Failed, the call is refused as already in flight.

**Refused when**

- A call whose earlier request is still open is refused.

**Evidence** [api.py L13–69](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/api.py#L13-L69) `run_integration`; [log.py L22–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L22-L23) `<module>`

---

<a id="l-rest-1-246"></a>

### L-REST-1-246 · Outcomes of an integration call

`state` · trigger `credit bureau pull` · applies to Integration Request · confidence high

A new request is logged and a savepoint taken. If the provider call fails, the change is rolled back, the request marked failed and status Failed returned. If parsing or persisting fails after an answer, the change is rolled back and the request is left unrecorded (status Authorized), so it is not retried. On success the savepoint is released, the output stored and status Completed returned.

**Refused when**

- Errors are caught and reported in the result rather than raised.
- A call whose earlier request is still open is refused.

**Evidence** [api.py L13–69](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/api.py#L13-L69) `run_integration`

---

<a id="l-rest-1-247"></a>

### L-REST-1-247 · Rate limit error and adapter base interface

`integration` · trigger `adapter implementation` · applies to all transactions · confidence high

A rate limited error carries the retry delay given by the provider. A base adapter defines pull and parse as required operations and persist as optional, returning nothing by default.

**Refused when**

- Pull is not implemented on the base adapter.
- Parse is not implemented on the base adapter.

**Evidence** [base.py L23–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L23-L25) `RateLimited.__init__`; [base.py L44–45](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L44-L45) `BaseAdapter.pull`; [base.py L47–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L47-L48) `BaseAdapter.parse`; [base.py L50–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L50-L51) `BaseAdapter.persist`

---

<a id="l-rest-1-248"></a>

### L-REST-1-248 · Adapter settings record

`validation` · trigger `adapter use` · applies to all transactions · confidence high

An adapter reads its credentials from the cached settings document it names; an adapter naming none is refused.

**Refused when**

- An adapter without a settings doctype is refused.

**Evidence** [base.py L34–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L34-L42) `BaseAdapter.settings`

---

<a id="l-rest-1-249"></a>

### L-REST-1-249 · Sandbox or production environment

`validation` · trigger `adapter use` · applies to all transactions · confidence high

`enable_production` selects production and takes precedence over `enable_sandbox`; with neither the call is refused.

**Settings**

- adapter settings `enable_production`
- adapter settings `enable_sandbox`

**Refused when**

- Neither environment enabled is refused.

**Evidence** [base.py L55–64](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L55-L64) `BaseAdapter.environment`

---

<a id="l-rest-1-250"></a>

### L-REST-1-250 · Base address of an adapter

`defaulting` · trigger `adapter use` · applies to all transactions · confidence high

The address is `production_url` or `sandbox_url` by environment, with trailing slashes removed; an empty value is refused. The logged target address is empty when it cannot be resolved because of a validation error.

**Refused when**

- A missing address is refused.

**Evidence** [base.py L66–77](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L66-L77) `BaseAdapter.get_base_url`; [base.py L79–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L79-L83) `BaseAdapter.target_url`

---

<a id="l-rest-1-251"></a>

### L-REST-1-251 · Credentials, extra configuration and basic authentication

`integration` · trigger `adapter request` · applies to all transactions · confidence high

Credentials are the client id and secret, prefixed sandbox_ outside production, read as passwords. Extra configuration is JSON from `extra_config` with a default for missing keys. Requests use JSON headers and HTTP Basic authentication; missing id or secret is refused.

**Refused when**

- Missing credentials for the environment are refused.

**Evidence** [base.py L85–86](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L85-L86) `BaseAdapter.cred`; [base.py L88–91](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L88-L91) `BaseAdapter.creds`; [base.py L93–99](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L93-L99) `BaseAdapter.config`; [base.py L101–115](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L101-L115) `BaseAdapter.auth_headers`

---

<a id="l-rest-1-252"></a>

### L-REST-1-252 · Adapter HTTP request

`integration` · trigger `adapter request` · applies to all transactions · confidence high

Requests are sent without retries, with the settings `timeout` or 30 seconds. Status 429 raises the rate limit error with Retry-After; other error statuses raise. A raw request returns the response, otherwise the parsed JSON, or an empty object for an empty body.

**Refused when**

- A rate limited response is raised as a rate limit error.

**Evidence** [base.py L117–141](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/base.py#L117-L141) `BaseAdapter.request`

---

<a id="l-rest-1-253"></a>

### L-REST-1-253 · Bureau report record

`automation` · trigger `successful bureau pull` · applies to Credit Bureau Report · India-specific · confidence high

A report is created with bureau, time of report, applicant type and applicant, PAN, loan lead, external id, score as a whole number (missing is 0), total EMI (missing is 0), whether obligations are known, and the raw payload. It is inserted ignoring permissions, the PDF attached, then submitted. The result returns the report name and score.

**Evidence** [bureau.py L35–55](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L35-L55) `BureauAdapter.persist`

---

<a id="l-rest-1-254"></a>

### L-REST-1-254 · Attaching the bureau report file

`automation` · trigger `bureau pull` · applies to Credit Bureau Report, File · confidence high

Without a link or content no file is attached. Otherwise a private PDF file named after the report is inserted inside a savepoint; a failure is rolled back and logged, and the report continues without the file.

**Evidence** [bureau.py L57–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L57-L90) `BureauAdapter.attach_report`

---

<a id="l-rest-1-255"></a>

### L-REST-1-255 · Fetching the report document

`validation` · trigger `bureau pull` · applies to Credit Bureau Report · confidence high

Any download error is logged and gives no document. A body above 10 times 1024 times 1024 bytes is discarded and logged. Logged links omit the query string.

**Evidence** [bureau.py L93–112](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L93-L112) `fetch_document`; [bureau.py L115–118](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L115-L118) `unsigned`; [bureau.py L24–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L24-L24) `<module>`

---

<a id="l-rest-1-256"></a>

### L-REST-1-256 · Following redirects for the report

`integration` · trigger `bureau pull` · applies to Credit Bureau Report · confidence high

Each hop is vetted again; at most 3 redirects are followed, relative locations are resolved against the current address, and only one byte more than the limit is read.

**Refused when**

- More than the permitted redirects raise an integration error.

**Evidence** [bureau.py L121–134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L121-L134) `download_document`; [bureau.py L24–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L24-L25) `<module>`

---

<a id="l-rest-1-257"></a>

### L-REST-1-257 · Request pinned to the vetted address

`permission` · trigger `bureau pull` · applies to Credit Bureau Report · confidence high

The request is sent to the vetted IP address while the Host header and certificate check keep the original host name; redirects are not followed automatically, the time limit is 30 seconds and the body is streamed.

**Evidence** [bureau.py L137–157](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L137-L157) `get_vetted_document`; [bureau.py L163–166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L163-L166) `PinnedHostAdapter.__init__`; [bureau.py L168–172](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L168-L172) `PinnedHostAdapter.init_poolmanager`

---

<a id="l-rest-1-258"></a>

### L-REST-1-258 · Report link must be public https

`validation` · trigger `bureau pull` · applies to Credit Bureau Report · confidence high

Only https links are accepted and every resolved address must be a global one; the first is used. The default port is 443.

**Refused when**

- A non https link is refused.
- A link resolving inside the private network is refused.

**Evidence** [bureau.py L175–196](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L175-L196) `validate_document_url`; [bureau.py L199–202](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L199-L202) `authority`

---

<a id="l-rest-1-259"></a>

### L-REST-1-259 · Choosing the bureau adapter

`validation` · trigger `bureau pull` · applies to Loan Origination Settings · confidence high

The adapter comes from `credit_bureau_adapter`; an empty setting is refused.

**Settings**

- Loan Origination Settings.`credit_bureau_adapter`

**Refused when**

- No configured adapter is refused.

**Evidence** [bureau.py L205–211](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L205-L211) `select_bureau_adapter`

---

<a id="l-rest-1-260"></a>

### L-REST-1-260 · Pulling a credit bureau report

`integration` · trigger `bureau pull task or caller` · applies to Loan Lead, Loan Application · confidence high

The originating lead is found and its consent checked, then the idempotent integration call runs with operation Credit Bureau Pull against the source document, using the given or configured adapter.

**Evidence** [bureau.py L214–225](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L214-L225) `pull_credit_bureau_report`; [bureau.py L19–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L19-L19) `<module>`

---

<a id="l-rest-1-261"></a>

### L-REST-1-261 · Originating lead of a source document

`data-model` · trigger `bureau pull` · applies to Loan Lead · confidence high

A lead is its own origin; other documents use their `loan_lead` link, and without one there is none.

**Evidence** [bureau.py L228–235](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L228-L235) `originating_lead`

---

<a id="l-rest-1-262"></a>

### L-REST-1-262 · Bureau consent is required

`validation` · trigger `bureau pull` · applies to Loan Lead · confidence high

The lead must have `bureau_consent` and `bureau_consent_on`; without a lead or either, the pull is refused.

**Refused when**

- A pull without recorded consent is refused.

**Evidence** [bureau.py L238–245](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L238-L245) `validate_bureau_consent`

---

<a id="l-rest-1-263"></a>

### L-REST-1-263 · Bureau pull request data

`data-model` · trigger `bureau pull` · applies to Loan Lead · India-specific · confidence high

The request carries name, PAN and mobile from the source document or else the lead, gender, consent time and version from the lead, applicant type (not for a lead source), applicant and lead name.

**Evidence** [bureau.py L248–261](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L248-L261) `build_pull_context`

---

<a id="l-rest-1-264"></a>

### L-REST-1-264 · Workflow task: pull the bureau report

`automation` · trigger `workflow task Pull Credit Bureau Report` · applies to Loan Lead · confidence high

Needs write permission. A failed result shows an orange notice naming the Integration Request; an unrecorded one a red notice that the enquiry is spent and must be settled before pulling again. The result is returned and the workflow is not stopped.

**Evidence** [bureau.py L264–287](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/bureau.py#L264-L287) `run_bureau_pull_task`; [hooks.py L389–392](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L389-L392) `<module>`

---

<a id="l-rest-1-265"></a>

### L-REST-1-265 · Logging an integration request

`data-model` · trigger `any provider call` · applies to Integration Request · confidence high

A queued remote Integration Request is created with service, operation, reference document, target address and the redacted request data, ignoring permissions.

**Evidence** [log.py L26–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L26-L42) `start`

---

<a id="l-rest-1-266"></a>

### L-REST-1-266 · Finding and reading an earlier request

`data-model` · trigger `idempotent call` · applies to Integration Request · confidence high

The latest request by creation time for service, operation and reference is returned with name, status and output; stored output is parsed, empty giving an empty object.

**Evidence** [log.py L45–57](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L45-L57) `find_existing`; [log.py L60–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L60-L61) `stored_output`

---

<a id="l-rest-1-267"></a>

### L-REST-1-267 · Recording a successful call

`state` · trigger `provider answered` · applies to Integration Request · confidence high

The output merges the parsed answer and extra values. An external id is stored as `request_id`; status becomes Completed with the redacted output, without touching the modified time.

**Evidence** [log.py L64–75](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L64-L75) `succeed`

---

<a id="l-rest-1-268"></a>

### L-REST-1-268 · Recording a failed or unrecorded call

`state` · trigger `provider error` · applies to Integration Request · confidence high

A call the provider never answered is Failed and may be repeated; one answered but not stored is Authorized, keeping the external id. Either stores the error type and message and writes an error log linked to the request.

**Evidence** [log.py L78–80](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L78-L80) `fail`; [log.py L83–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L83-L90) `leave_unrecorded`; [log.py L93–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L93-L107) `record_error`; [log.py L22–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L22-L23) `<module>`

---

<a id="l-rest-1-269"></a>

### L-REST-1-269 · Redaction of logged data

`permission` · trigger `logging` · applies to Integration Request · confidence high

Objects are redacted recursively: a value under a sensitive key name becomes ***, lists are processed item by item, and any text containing a web address is replaced.

**Evidence** [log.py L110–120](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L110-L120) `redact`; [log.py L10–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/log.py#L10-L17) `<module>`

---

<a id="l-rest-1-270"></a>

### L-REST-1-270 · Sample verification references and OTP

`integration` · trigger `developer mode only` · applies to Loan Lead · confidence high

References are a prefix and a random 10 character code in upper case; only OTP 123456 passes.

**Refused when**

- A wrong or expired OTP raises an integration error.

**Porting notes**

- Test stand-in.

**Evidence** [sample_verification.py L33–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L33-L34) `reference`; [sample_verification.py L37–39](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L37-L39) `check_otp`; [sample_verification.py L24–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L24-L27) `<module>`

---

<a id="l-rest-1-271"></a>

### L-REST-1-271 · Sample tax id check

`validation` · trigger `developer mode only` · applies to Loan Lead · confidence high

The upper cased tax id must be 4 to 20 letters or digits; success returns the name upper cased and a reference.

**Refused when**

- An invalid tax id raises an integration error.

**Porting notes**

- Test stand-in.

**Evidence** [sample_verification.py L45–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L45-L50) `SampleTaxIdAdapter.verify_tax_id`

---

<a id="l-rest-1-272"></a>

### L-REST-1-272 · Sample KYC journey

`integration` · trigger `developer mode only` · applies to Loan Lead · confidence high

Starting stores the name and tax id for 3600 seconds and returns a consent page link. Fetching returns Pending until consent is given, then Verified with a date of birth 35 years ago and a fixed address; an expired request is refused.

**Refused when**

- An expired KYC request raises an integration error.
- A fetch or consent for a KYC request that has expired raises an integration error.

**Porting notes**

- Test stand-in.

**Evidence** [sample_verification.py L56–64](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L56-L64) `SampleKycAdapter.start`; [sample_verification.py L66–80](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L66-L80) `SampleKycAdapter.fetch`; [sample_verification.py L83–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L83-L89) `give_consent`

---

<a id="l-rest-1-273"></a>

### L-REST-1-273 · Sample bank account check

`validation` · trigger `developer mode only` · applies to Loan Lead · confidence high

The branch code must be 3 to 15 letters or digits and the account number 4 to 34 digits; success echoes the name with a sample bank and reference.

**Refused when**

- An invalid branch code raises an integration error.
- An invalid account number raises an integration error.

**Porting notes**

- Test stand-in.

**Evidence** [sample_verification.py L95–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L95-L106) `SampleBankVerificationAdapter.verify`

---

<a id="l-rest-1-274"></a>

### L-REST-1-274 · Sample eSign journey

`integration` · trigger `developer mode only` · applies to Loan Application · confidence high

Starting stores an unsigned request for 3600 seconds. Fetching returns Rejected when it has expired, Pending until signed and Signed afterwards. Signing needs an existing request and the OTP.

**Refused when**

- Signing an expired request raises an integration error.

**Porting notes**

- Test stand-in.

**Evidence** [sample_verification.py L112–116](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L112-L116) `SampleESignAdapter.start`; [sample_verification.py L118–125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L118-L125) `SampleESignAdapter.fetch`; [sample_verification.py L128–134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/sample_verification.py#L128-L134) `sign`

---

<a id="l-rest-1-275"></a>

### L-REST-1-275 · Verification provider contract

`integration` · trigger `adapter implementation` · applies to Loan Lead, Loan Application · confidence high

Tax id verification takes tax id and name and returns verified, name on record and reference. KYC starts with name, mobile, tax id and return address and later returns Pending, Verified or Rejected with identity data. Bank verification takes account number, branch code and name. eSign starts with the file, reference, signer and return address, returns Pending, Signed or Rejected, and may download the signed PDF (nothing by default).

**Refused when**

- Tax id verification is not implemented on the base adapter.
- KYC start is not implemented on the base adapter.
- KYC fetch is not implemented on the base adapter.
- Bank verification is not implemented on the base adapter.
- eSign start is not implemented on the base adapter.
- eSign fetch is not implemented on the base adapter.

**Evidence** [verification.py L42–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L42-L44) `TaxIdAdapter.verify_tax_id`; [verification.py L53–56](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L53-L56) `KycAdapter.start`; [verification.py L58–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L58-L61) `KycAdapter.fetch`; [verification.py L68–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L68-L70) `BankVerificationAdapter.verify`; [verification.py L79–82](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L79-L82) `ESignAdapter.start`; [verification.py L84–86](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L84-L86) `ESignAdapter.fetch`; [verification.py L88–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L88-L90) `ESignAdapter.download`

---

<a id="l-rest-1-276"></a>

### L-REST-1-276 · Configured verification adapter

`validation` · trigger `portal verification steps` · applies to Loan Origination Settings · confidence high

Each service reads its adapter key from its field in Loan Origination Settings; an unset one is refused with a contact us message.

**Refused when**

- A service that is not set up is refused.

**Evidence** [verification.py L93–94](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L93-L94) `adapter_key`; [verification.py L97–102](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L97-L102) `adapter`

---

<a id="l-rest-1-277"></a>

### L-REST-1-277 · Portal wording from adapters

`defaulting` · trigger `portal pages` · applies to Loan Origination Settings · confidence high

Default labels are overridden by the labels of every configured and registered adapter; non empty values are translated.

**Evidence** [verification.py L105–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L105-L113) `portal_labels`

---

<a id="l-rest-1-278"></a>

### L-REST-1-278 · Logged verification call

`integration` · trigger `portal verification steps` · applies to Integration Request · confidence high

Each call is logged and run. An integration error marks the request failed and is raised as Refused; success stores the output and returns it.

**Refused when**

- A provider refusal is raised to the caller.

**Evidence** [verification.py L116–134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_integrations/verification.py#L116-L134) `call`

---

<a id="l-rest-1-279"></a>

### L-REST-1-279 · Loan GL posting is gated by accounting and import flags

`posting` · trigger `make_gl_entries of loan documents` · applies to Loan, Loan Disbursement, Loan Demand, Loan Interest Accrual, Loan Repayment · confidence high

No GL entries are made when loan accounting is disabled for the company. For Loan Disbursement, Loan Demand, Loan Interest Accrual and Loan Repayment they are also skipped when the document is flagged imported or an import is running.

**Settings**

- Company.`enable_loan_accounting`

**Evidence** [loan_controller.py L10–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/controllers/loan_controller.py#L10-L28) `LoanController.make_gl_entries`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-rest-1-280"></a>

### L-REST-1-280 · Chart access requires Loan Security read

`permission` · trigger `dashboard chart call` · applies to Loan Security · confidence high

The chart data is served only to users with read permission on Loan Security.

**Refused when**

- Users without the permission are refused.

**Evidence** [top_10_pledged_loan_securities.py L18–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/dashboard_chart_source/top_10_pledged_loan_securities/top_10_pledged_loan_securities.py#L18-L25) `check_permission`; [top_10_pledged_loan_securities.py L21–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/dashboard_chart_source/top_10_pledged_loan_securities/top_10_pledged_loan_securities.py#L21-L23) `check_permission.wrapper`

---

<a id="l-rest-1-281"></a>

### L-REST-1-281 · Top 10 pledged securities chart

`report` · trigger `dashboard chart` · applies to Loan Security · confidence high

Current pledged quantities, optionally for one company, are sorted by quantity descending and the first 10 are shown; each bar is quantity times the latest price of the security (0 if none).

**Conditions**

- The latest price is that of the record with the latest validity start, whether or not still valid.

**Edge cases**

- Ranking is by quantity, not by value.

**Evidence** [top_10_pledged_loan_securities.py L31–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/dashboard_chart_source/top_10_pledged_loan_securities/top_10_pledged_loan_securities.py#L31-L70) `get_data`; [applicant_wise_loan_security_exposure.py L149–181](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/report/applicant_wise_loan_security_exposure/applicant_wise_loan_security_exposure.py#L149-L181) `get_loan_security_details`

---

<a id="l-rest-1-282"></a>

### L-REST-1-282 · Bulk repayment log dashboard

`report` · trigger `form dashboard` · applies to Bulk Repayment Log, Loan Repayment · confidence high

The dashboard lists Loan Repayment records linked through `bulk_repayment_log`.

**Evidence** [bulk_repayment_log_dashboard.py L1–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/bulk_repayment_log/bulk_repayment_log_dashboard.py#L1-L11) `get_data`

---

<a id="l-rest-1-283"></a>

### L-REST-1-283 · Promise to pay reconciliation

`state` · trigger `validate` · applies to Collection Case · confidence high

On every save, unless the case is Resolved, Closed or Hardship Requested, each Open promise whose promised date is before today and has no actual paid amount becomes Broken and the case status becomes Broken PTP. Otherwise, if an Open promise remains, the status becomes Promise to Pay. With no open promise the status is unchanged.

**Edge cases**

- A promise dated today is not yet broken.
- A partial payment amount prevents it from being marked Broken.
- Any Broken promise takes priority over other open ones.

**Evidence** [collection_case.py L47–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.py#L47-L48) `CollectionCase.validate`; [collection_case.py L50–74](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.py#L50-L74) `CollectionCase.reconcile_promise_to_pay`

---

<a id="l-rest-1-284"></a>

### L-REST-1-284 · Overdue amount in dunning message

`calculation` · trigger `dunning notification template` · applies to Collection Case · confidence high

The overdue amount is payable principal plus interest of the loan as of today (not the whole outstanding), formatted like the outstanding amount field.

**Evidence** [collection_case.py L76–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.py#L76-L84) `CollectionCase.get_formatted_overdue_amount`

---

<a id="l-rest-1-285"></a>

### L-REST-1-285 · Dunning rule day range

`validation` · trigger `validate` · applies to Dunning Rule · confidence high

Saving a dunning rule is refused when its minimum days past due is greater than its maximum days past due.

**Refused when**

- A minimum above the maximum is refused.

**Evidence** [dunning_rule.py L28–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/dunning_rule/dunning_rule.py#L28-L30) `DunningRule.validate`

---

<a id="l-rest-1-286"></a>

### L-REST-1-286 · Limit change log creation

`automation` · trigger `loan booking, limit renewal, disbursement, repayment` · applies to Loan Limit Change Log, Loan, Loan Disbursement, Loan Repayment · confidence high

A log record is created from the supplied values and saved ignoring permissions.

**Evidence** [loan_limit_change_log.py L27–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_limit_change_log/loan_limit_change_log.py#L27-L30) `create_loan_limit_change_log`

---

<a id="l-rest-1-287"></a>

### L-REST-1-287 · Security value and sell LTV on save

`calculation` · trigger `validate` · applies to Loan Security · confidence high

Available security value is original value minus utilized value, treating empty values as zero. The sell LTV rule is then checked.

**Formula**

available = original - utilized

**Evidence** [loan_security.py L39–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.py#L39-L41) `LoanSecurity.validate`; [loan_security.py L43–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.py#L43-L46) `LoanSecurity.update_available_security_value`

---

<a id="l-rest-1-288"></a>

### L-REST-1-288 · Sell LTV cannot be below loan to value

`validation` · trigger `validate` · applies to Loan Security, Loan Security Type · confidence high

A non zero sell LTV cannot be lower than the loan to value ratio.

**Refused when**

- A sell LTV below the loan to value ratio is refused.

**Evidence** [loan_security_type.py L40–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.py#L40-L46) `validate_sell_ltv`

---

<a id="l-rest-1-289"></a>

### L-REST-1-289 · Price or value of a security

`defaulting` · trigger `pledge row entry` · applies to Loan Security, Pledge · confidence high

If a price is valid now, it is returned as the value with no quantity; otherwise quantity 1 and the available security value of the security.

**Evidence** [loan_security.py L50–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.py#L50-L59) `get_loan_security_price_or_value`

---

<a id="l-rest-1-290"></a>

### L-REST-1-290 · Haircut fallback to the security type

`defaulting` · trigger `valuation` · applies to Loan Security, Loan Security Type · confidence high

The haircut of the security is used when non zero, else the haircut of its type.

**Evidence** [loan_security.py L61–68](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.py#L61-L68) `get_haircut_percentage`

---

<a id="l-rest-1-291"></a>

### L-REST-1-291 · Loan security dashboard

`report` · trigger `form dashboard` · applies to Loan Security · confidence high

The security dashboard links Loan Application, Loan Security Price, Loan Security Assignment and Loan Security Release by `loan_security`.

**Evidence** [loan_security_dashboard.py L1–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security_dashboard.py#L1-L8) `get_data`

---

<a id="l-rest-1-292"></a>

### L-REST-1-292 · Assignment validation order

`validation` · trigger `validate` · applies to Loan Security Assignment · confidence high

Saving checks the securities list, then mutual fund rows, then computes values, then security limits.

**Evidence** [loan_security_assignment.py L59–63](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L59-L63) `LoanSecurityAssignment.validate`

---

<a id="l-rest-1-293"></a>

### L-REST-1-293 · Assignment submit and update after submit checks

`validation` · trigger `before submit, update after submit` · applies to Loan Security Assignment · confidence high

Before submit a direct pledge is validated; before an update after submit the mutual fund rows are validated again.

**Evidence** [loan_security_assignment.py L65–66](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L65-L66) `LoanSecurityAssignment.before_submit`; [loan_security_assignment.py L68–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L68-L70) `LoanSecurityAssignment.before_update_after_submit`

---

<a id="l-rest-1-294"></a>

### L-REST-1-294 · Assignment submission effects

`posting` · trigger `on submit` · applies to Loan Security Assignment, Loan, Sanctioned Loan Amount · confidence high

If a loan is linked its maximum loan amount grows by the maximum loan value and it becomes secured. Without a loan application the status becomes Pledged with the current pledge time, and the applicant sanctioned amount is created with the company and maximum loan value as limit when none exists, or recalculated. Finally a linked loan shortfall is rechecked with cure method Additional Pledge.

**Conditions**

- With a loan application the status is not set to Pledged here.

**Evidence** [loan_security_assignment.py L72–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L72-L100) `LoanSecurityAssignment.on_submit`

---

<a id="l-rest-1-295"></a>

### L-REST-1-295 · Capability check after submit update

`validation` · trigger `on update after submit` · applies to Loan Security Assignment · confidence high

Updating a submitted assignment checks that the securities can book the loan.

**Evidence** [loan_security_assignment.py L102–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L102-L103) `LoanSecurityAssignment.on_update_after_submit`

---

<a id="l-rest-1-296"></a>

### L-REST-1-296 · Assignment cancellation

`state` · trigger `before cancel and on cancel` · applies to Loan Security Assignment, Loan · confidence high

Cancellation is checked against later releases; the status becomes Cancelled, the pledge time is cleared, the maximum loan value is removed from a linked loan and the applicant sanctioned amount recalculated.

**Evidence** [loan_security_assignment.py L105–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L105-L106) `LoanSecurityAssignment.before_cancel`; [loan_security_assignment.py L108–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L108-L113) `LoanSecurityAssignment.on_cancel`

---

<a id="l-rest-1-297"></a>

### L-REST-1-297 · A pledge already released cannot be cancelled

`validation` · trigger `before cancel` · applies to Loan Security Assignment, Loan Security Release · confidence high

Only a Pledged assignment is checked, with the loan and applicant locked. Cancellation is refused when a submitted Approved release of the same applicant includes any of its securities, made at or after the pledge time (or with no unpledge time), and belonging to the same loan or to no loan; with no loan on the assignment only releases without a loan count.

**Refused when**

- A blocking release is named and must be cancelled first.

**Evidence** [loan_security_assignment.py L115–161](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L115-L161) `LoanSecurityAssignment.validate_no_release_after_pledge`

---

<a id="l-rest-1-298"></a>

### L-REST-1-298 · Assignment securities list checks

`validation` · trigger `validate and requested pledge` · applies to Loan Security Assignment, Pledge · confidence high

At least one security is required. A security may not repeat; mutual fund rows are distinct by security, holding and purchase date. Disabled securities are refused.

**Refused when**

- An empty list is refused.
- A repeated security is refused.
- A disabled security is refused.

**Evidence** [loan_security_assignment.py L163–193](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L163-L193) `LoanSecurityAssignment.validate_securities`

---

<a id="l-rest-1-299"></a>

### L-REST-1-299 · Concentration and exposure limits: when checked

`validation` · trigger `validate and requested pledge` · applies to Loan Security Assignment, Loan Security Type · confidence high

Nothing is checked unless some security type of the rows sets `max_single_security_pct` or `max_exposure_per_security`. On a submitted document the loan and the capped securities are locked. Current pledges and current prices are read for capped securities, and row quantities are totalled per security.

**Evidence** [loan_security_assignment.py L195–242](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L195-L242) `LoanSecurityAssignment.validate_security_limits`

---

<a id="l-rest-1-300"></a>

### L-REST-1-300 · Single security concentration limit

`validation` · trigger `validate` · applies to Loan Security Assignment · confidence high

Each row security share of the collateral, rounded to 2 decimals, must not exceed the type `max_single_security_pct` when set; the message names the loan collateral or this pledge.

**Refused when**

- Too high a share is refused.

**Evidence** [loan_security_assignment.py L244–272](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L244-L272) `LoanSecurityAssignment.validate_security_limits`

---

<a id="l-rest-1-301"></a>

### L-REST-1-301 · Exposure limit per security

`validation` · trigger `validate` · applies to Loan Security Assignment · confidence high

When the type sets `max_exposure_per_security`, the quantity already pledged by everyone plus the quantity on this document, times the current price (or the row price), must not exceed it.

**Refused when**

- Exceeding the exposure limit is refused.

**Formula**

exposure = (pledged elsewhere + this) * price

**Evidence** [loan_security_assignment.py L274–289](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L274-L289) `LoanSecurityAssignment.validate_security_limits`

---

<a id="l-rest-1-302"></a>

### L-REST-1-302 · Collateral share of each security

`calculation` · trigger `concentration check` · applies to Loan Security Assignment · confidence high

Quantities of this document plus, for a linked loan, its current pledges are valued at the current price, falling back to the row price or the latest pledge price on the loan. Each share is its value over the total times 100; a zero total gives no shares.

**Formula**

share = value / total * 100

**Evidence** [loan_security_assignment.py L291–317](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L291-L317) `LoanSecurityAssignment.get_security_shares`

---

<a id="l-rest-1-303"></a>

### L-REST-1-303 · Fallback pledge prices of a loan

`calculation` · trigger `concentration check` · applies to Pledge · confidence high

Prices are those on pledge rows of the loan submitted Pledged assignments, the latest pledge time winning.

**Evidence** [loan_security_assignment.py L319–333](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L319-L333) `LoanSecurityAssignment.get_loan_pledge_prices`

---

<a id="l-rest-1-304"></a>

### L-REST-1-304 · Valuation of pledge rows on the server

`calculation` · trigger `validate` · applies to Loan Security Assignment, Pledge · confidence high

Quantity is compulsory. A missing price is taken from the current price, else refused. The haircut is the row haircut or the type haircut. Amount is quantity times price; post haircut amount is amount less the haircut percent, truncated to a whole number. Totals are summed into total security value and maximum loan value.

**Refused when**

- A missing quantity is refused.
- No valid price is refused.

**Edge cases**

- No rounding of amount before summing.

**Formula**

amount = qty * price; post = int(amount - amount * haircut / 100)

**Evidence** [loan_security_assignment.py L335–365](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L335-L365) `LoanSecurityAssignment.set_loan_and_security_values`

---

<a id="l-rest-1-305"></a>

### L-REST-1-305 · Booking capability for a sanctioned loan

`validation` · trigger `update after submit` · applies to Loan Security Assignment, Loan · confidence high

Only for a linked loan whose status is Sanctioned: the available value of the distinct securities must cover the loan amount (currency precision, default 2), else the shortfall is stated and refused. The total available value is then added to the loan maximum amount.

**Refused when**

- Insufficient security value is refused.

**Open questions**

- The loan maximum amount is increased again by the available value on each such update.

**Evidence** [loan_security_assignment.py L367–393](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L367-L393) `LoanSecurityAssignment.check_loan_securities_capability_to_book_additional_loans`

---

<a id="l-rest-1-306"></a>

### L-REST-1-306 · Row locks for loan and securities

`automation` · trigger `limit checks and price updates` · applies to Loan, Loan Security · confidence high

A loan row is locked for update; securities are locked in name order to avoid deadlocks.

**Evidence** [loan_security_assignment.py L396–397](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L396-L397) `lock_loan`; [loan_security_assignment.py L400–403](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L400-L403) `lock_loan_securities`

---

<a id="l-rest-1-307"></a>

### L-REST-1-307 · Changing loan maximum amount for pledges

`posting` · trigger `assignment submit and cancel` · applies to Loan · confidence high

The loan maximum amount is raised by the pledged maximum value and the loan flagged secured, or lowered on cancel (values at currency precision, default 2), by direct database update.

**Evidence** [loan_security_assignment.py L406–422](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L406-L422) `update_loan`

---

<a id="l-rest-1-308"></a>

### L-REST-1-308 · Utilising and releasing security value

`calculation` · trigger `disbursement and repayment, and their cancellation` · applies to Loan Security · confidence high

Only for secured loans. A disbursement, or a cancelled repayment, increases utilised value; a repayment or cancelled disbursement frees it. The amount is spread over the securities of the loan Pledged assignments: when increasing, a security that would exceed its original value is filled to the original with available 0 and the remainder carried on; when freeing, one that would exceed the original gets available equal to original and utilised 0. Values use currency precision (default 2) and processing stops when the amount is used up.

**Steps**

1. Compute direction
2. Walk distinct securities of Pledged assignments of the loan
3. Write utilised and available values

**Evidence** [loan_security_assignment.py L425–499](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L425-L499) `update_loan_securities_values`; [loan_disbursement.py L198–198](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L198-L198) `LoanDisbursement.on_submit`; [loan_repayment.py L294–294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L294-L294) `LoanRepayment.on_submit`

---

<a id="l-rest-1-309"></a>

### L-REST-1-309 · Marking an assignment Released

`state` · trigger `whitelisted release action` · applies to Loan Security Assignment · confidence high

With write permission, the assignment status is set to Released with the release time and the trimmed reference (empty stored as none), written directly without status or loan checks.

**Evidence** [loan_security_assignment.py L503–514](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L503-L514) `release_loan_security_assignment`

---

<a id="l-rest-1-310"></a>

### L-REST-1-310 · Price record validation and holder limits

`automation` · trigger `validate, on update, on trash` · applies to Loan Security Price, Sanctioned Loan Amount · confidence high

Saving validates the dates. Saving or deleting a price then recalculates the sanctioned amount of every applicant with a Pledged assignment containing that security, unless the update flag to skip it is set.

**Evidence** [loan_security_price.py L31–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L31-L32) `LoanSecurityPrice.validate`; [loan_security_price.py L34–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L34-L35) `LoanSecurityPrice.on_update`; [loan_security_price.py L37–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L37-L38) `LoanSecurityPrice.on_trash`; [loan_security_price.py L40–64](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L40-L64) `LoanSecurityPrice.update_sanctioned_limits_for_security_holders`

---

<a id="l-rest-1-311"></a>

### L-REST-1-311 · Price validity window checks

`validation` · trigger `validate` · applies to Loan Security Price · confidence high

Valid from must not be later than valid upto, and no other price of the same security may have its start or end inside this window.

**Refused when**

- A reversed window is refused.
- An overlapping price is refused.

**Edge cases**

- A window that fully contains this one is not detected.

**Evidence** [loan_security_price.py L66–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L66-L84) `LoanSecurityPrice.validate_dates`

---

<a id="l-rest-1-312"></a>

### L-REST-1-312 · Current price lookup

`calculation` · trigger `valuation` · applies to Loan Security Price · confidence high

The price of a security at a time (default now) is the record whose window contains it; none gives nothing.

**Evidence** [loan_security_price.py L88–102](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L88-L102) `get_loan_security_price`

---

<a id="l-rest-1-313"></a>

### L-REST-1-313 · Current price maps

`calculation` · trigger `valuation and reports` · applies to Loan Security Price · confidence high

Prices of a list of securities valid at a time (default now) are returned as a map; the current price report map returns price and validity end for every security valid now.

**Evidence** [loan_security_price.py L104–118](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L104-L118) `get_loan_security_price_map`; [loan_security_price.py L121–130](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L121-L130) `get_current_prices`

---

<a id="l-rest-1-314"></a>

### L-REST-1-314 · Holiday list of a price update

`defaulting` · trigger `before insert` · applies to Loan Security Price Update · confidence high

An empty holiday list takes the default holiday list of the default company.

**Evidence** [loan_security_price_update.py L40–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L40-L44) `LoanSecurityPriceUpdate.before_insert`

---

<a id="l-rest-1-315"></a>

### L-REST-1-315 · Price update save and submit flow

`automation` · trigger `validate, before submit, on submit` · applies to Loan Security Price Update · confidence high

Saving validates items and counts missing pledged securities. Before submit the running prices are recorded; on submit prices are created and a shortfall check is queued.

**Evidence** [loan_security_price_update.py L46–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L46-L48) `LoanSecurityPriceUpdate.validate`; [loan_security_price_update.py L50–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L50-L51) `LoanSecurityPriceUpdate.before_submit`; [loan_security_price_update.py L53–56](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L53-L56) `LoanSecurityPriceUpdate.on_submit`

---

<a id="l-rest-1-316"></a>

### L-REST-1-316 · Restoring stored previous prices on cancel

`state` · trigger `before cancel` · applies to Loan Security Price Update · confidence high

The previous price and its end date are reloaded from the database so that values changed in memory do not matter.

**Evidence** [loan_security_price_update.py L58–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L58-L72) `LoanSecurityPriceUpdate.before_cancel`

---

<a id="l-rest-1-317"></a>

### L-REST-1-317 · Cancelling a price update

`state` · trigger `on cancel` · applies to Loan Security Price Update, Loan Security Price · confidence high

All price records created by the update are deleted without refreshing sanctioned limits, the previous prices are restored and the shortfall check queued.

**Edge cases**

- Sanctioned limits are not recalculated here.

**Evidence** [loan_security_price_update.py L74–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L74-L83) `LoanSecurityPriceUpdate.on_cancel`

---

<a id="l-rest-1-318"></a>

### L-REST-1-318 · Listing securities on a price update

`automation` · trigger `whitelisted get_securities and NAV job` · applies to Loan Security Price Update · confidence high

Rows without a security are dropped, then every active security of the type not yet listed is appended in name order and the missing count refreshed.

**Evidence** [loan_security_price_update.py L86–93](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L86-L93) `LoanSecurityPriceUpdate.get_securities`

---

<a id="l-rest-1-319"></a>

### L-REST-1-319 · Price update item checks

`validation` · trigger `validate` · applies to Loan Security Price Update · confidence high

A security may appear once, must be of the document security type, and needs a price above zero.

**Refused when**

- A repeated security is refused.
- A security of another type is refused.
- A missing or non positive price is refused.

**Evidence** [loan_security_price_update.py L95–124](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L95-L124) `LoanSecurityPriceUpdate.validate_items`

---

<a id="l-rest-1-320"></a>

### L-REST-1-320 · Missing price count

`calculation` · trigger `validate and listing` · applies to Loan Security Price Update · confidence high

Missing count is the number of pledged securities of the type that are not listed.

**Evidence** [loan_security_price_update.py L126–128](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L126-L128) `LoanSecurityPriceUpdate.set_missing_count`

---

<a id="l-rest-1-321"></a>

### L-REST-1-321 · Creating prices from an update

`posting` · trigger `on submit` · applies to Loan Security Price · confidence high

New prices run from the price date to the last valid date at 23:59:59. Running previous prices are ended one second before the new start. Each row creates a price record linked to the update, ignoring permissions and skipping the sanctioned limit refresh.

**Edge cases**

- Sanctioned limits are refreshed later, not by these inserts.

**Evidence** [loan_security_price_update.py L130–155](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L130-L155) `LoanSecurityPriceUpdate.create_prices`

---

<a id="l-rest-1-322"></a>

### L-REST-1-322 · Restoring previous price validity

`posting` · trigger `price update cancel` · applies to Loan Security Price · confidence high

For each row with an existing previous price, its end is restored to the stored value, but cut to one second before the next price starting on or after the price date. If that next price came from another update, that update takes over the previous price reference.

**Evidence** [loan_security_price_update.py L157–175](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L157-L175) `LoanSecurityPriceUpdate.restore_previous_prices`

---

<a id="l-rest-1-323"></a>

### L-REST-1-323 · Handing the previous price to a later update

`automation` · trigger `price update cancel` · applies to Loan Security Price Update Item · confidence high

The later update item for the same security receives the previous price and its end date directly in the database.

**Evidence** [loan_security_price_update.py L177–185](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L177-L185) `LoanSecurityPriceUpdate.hand_over_previous_price`

---

<a id="l-rest-1-324"></a>

### L-REST-1-324 · Recording running prices before submit

`validation` · trigger `before submit` · applies to Loan Security Price Update · confidence high

The securities are locked and prices ending on or after the price date are locked and read by start date. A security with a price starting on or after the price date is refused. Otherwise the price running into the date is stored as previous price with its end date.

**Refused when**

- A later price for a listed security is refused and must be cancelled or deleted first.

**Evidence** [loan_security_price_update.py L187–232](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L187-L232) `LoanSecurityPriceUpdate.set_previous_prices`

---

<a id="l-rest-1-325"></a>

### L-REST-1-325 · Price validity period

`calculation` · trigger `price creation` · applies to Loan Security Price Update · confidence high

Validity is the price validity days of the type, at least 1, counted as working days on the holiday list from the price date, minus one day.

**Settings**

- Loan Security Type.`price_validity_days`
- Loan Security Price Update.`holiday_list`

**Evidence** [loan_security_price_update.py L234–239](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L234-L239) `LoanSecurityPriceUpdate.get_last_valid_date`

---

<a id="l-rest-1-326"></a>

### L-REST-1-326 · Active and pledged securities of a type

`calculation` · trigger `price update` · applies to Loan Security · confidence high

Active securities are those of the type not disabled. Pledged ones are active securities of the type appearing on submitted Pledged assignments.

**Evidence** [loan_security_price_update.py L241–249](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L241-L249) `LoanSecurityPriceUpdate.get_active_securities`; [loan_security_price_update.py L251–269](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L251-L269) `LoanSecurityPriceUpdate.get_pledged_securities`

---

<a id="l-rest-1-327"></a>

### L-REST-1-327 · Queued shortfall check after price changes

`automation` · trigger `price update submit and cancel` · applies to Process Loan Security Shortfall · confidence high

A shortfall job is queued on the long queue to run after commit.

**Evidence** [loan_security_price_update.py L272–273](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L272-L273) `run_shortfall_check`; [loan_security_price_update.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L16-L16) `<module>`

---

<a id="l-rest-1-328"></a>

### L-REST-1-328 · Release save locks the loan

`automation` · trigger `save` · applies to Loan Security Release · confidence high

Before a Loan Security Release is saved, the row of the loan it names, if any, is locked for update so that concurrent releases on the same loan run one after another.

**Evidence** [loan_security_release.py L46–53](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L46-L53) `LoanSecurityRelease.save`

---

<a id="l-rest-1-329"></a>

### L-REST-1-329 · Release validation order

`validation` · trigger `validate` · applies to Loan Security Release · confidence high

Folio balances are read, mutual fund rows split across folios, duplicates and unpledge quantity checked, then folio units checked.

**Evidence** [loan_security_release.py L55–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L55-L62) `LoanSecurityRelease.validate`

---

<a id="l-rest-1-330"></a>

### L-REST-1-330 · Folio balances of a release

`calculation` · trigger `validate` · applies to Loan Security Release · confidence high

Balances are read for the mutual fund securities of the rows, for the loan and applicant, excluding this release, locked when required.

**Evidence** [loan_security_release.py L64–72](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L64-L72) `LoanSecurityRelease.get_folio_balances`

---

<a id="l-rest-1-331"></a>

### L-REST-1-331 · Release submit and later checks

`state` · trigger `before submit and before update after submit` · applies to Loan Security Release · confidence high

Submitting clears the unpledge time and checks quantities still pledged. An update after submit that newly sets status Approved locks the loan, revalidates the unpledge quantity (with locking reads when a loan exists) and requires revoked liens; quantities are rechecked in every update.

**Evidence** [loan_security_release.py L74–77](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L74-L77) `LoanSecurityRelease.before_submit`; [loan_security_release.py L212–220](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L212-L220) `LoanSecurityRelease.before_update_after_submit`

---

<a id="l-rest-1-332"></a>

### L-REST-1-332 · Approved release cannot exceed quantity still pledged

`validation` · trigger `submit and approval` · applies to Loan Security Release · confidence high

Only for an Approved release not yet unpledged: with the applicant locked, the total quantity per security must not exceed current pledges, and folio units are checked with locked balances.

**Refused when**

- Releasing more than still pledged is refused.

**Evidence** [loan_security_release.py L79–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L79-L103) `LoanSecurityRelease.validate_qty_still_pledged`; [loan_security_release.py L105–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L105-L106) `LoanSecurityRelease.get_release_qty`

---

<a id="l-rest-1-333"></a>

### L-REST-1-333 · Release cancellation

`state` · trigger `on cancel` · applies to Loan Security Release, Loan, Sanctioned Loan Amount · confidence high

The loan status is reverted, the release status returns to Requested and the applicant sanctioned amount is recalculated.

**Evidence** [loan_security_release.py L108–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L108-L111) `LoanSecurityRelease.on_cancel`

---

<a id="l-rest-1-334"></a>

### L-REST-1-334 · Release rows must be unique

`validation` · trigger `validate` · applies to Loan Security Release · confidence high

A release may not list the same security twice for the same mutual fund holding; rows without a holding compare by security alone.

**Refused when**

- A repeated security and holding is refused.

**Evidence** [loan_security_release.py L113–125](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L113-L125) `LoanSecurityRelease.validate_duplicate_securities`

---

<a id="l-rest-1-335"></a>

### L-REST-1-335 · Release quantity cannot exceed pledged quantity

`validation` · trigger `validate and approval` · applies to Loan Security Release · confidence high

Pledged quantities are those of the loan and applicant (locked reads on approval). The total released per security must not exceed them.

**Refused when**

- Unpledging more than pledged is refused, naming the loan or applicant.

**Evidence** [loan_security_release.py L127–166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L127-L166) `LoanSecurityRelease.validate_unpledge_qty`

---

<a id="l-rest-1-336"></a>

### L-REST-1-336 · Loan to value after release

`validation` · trigger `validate and approval` · applies to Loan Security Release, Loan · confidence high

For a release with a loan, the remaining quantity of each pledged security is valued at the current price and multiplied by the loan to value percent; the pending principal of the loan (2 decimals) must not exceed the sum (2 decimals).

**Edge cases**

- A security without a current price is valued at zero.

**Formula**

allowed = sum((pledged - released) * price * ltv / 100)

**Evidence** [loan_security_release.py L168–198](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L168-L198) `LoanSecurityRelease.validate_unpledge_qty`

---

<a id="l-rest-1-337"></a>

### L-REST-1-337 · Loan to value breach message

`validation` · trigger `loan to value check` · applies to Loan Security Release · confidence high

The refusal states the security value after unpledge, the pending principal and the maximum loan allowed.

**Refused when**

- A loan to value breach is refused.

**Evidence** [loan_security_release.py L200–210](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L200-L210) `LoanSecurityRelease._throw`

---

<a id="l-rest-1-338"></a>

### L-REST-1-338 · Approval on update after submit

`state` · trigger `on update after submit` · applies to Loan Security Release · confidence high

Whenever a submitted Loan Security Release is updated, the approval step runs; it acts only on an Approved release that has not been unpledged yet.

**Evidence** [loan_security_release.py L222–223](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L222-L223) `LoanSecurityRelease.on_update_after_submit`; [loan_security_release.py L225–231](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L225-L231) `LoanSecurityRelease.approve`

---

<a id="l-rest-1-339"></a>

### L-REST-1-339 · Release approval step

`state` · trigger `on update after submit` · applies to Loan Security Release, Loan, Sanctioned Loan Amount · confidence high

A submitted release is approved once: only when its status is Approved and `unpledge_time` is empty. If it names a loan, the loan status is updated; then the unpledge time is set to now and the applicant sanctioned amount is recalculated. A release without a loan skips the loan step.

**Evidence** [loan_security_release.py L225–231](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L225-L231) `LoanSecurityRelease.approve`; [loan_security_release.py L222–223](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L222-L223) `LoanSecurityRelease.on_update_after_submit`

---

<a id="l-rest-1-340"></a>

### L-REST-1-340 · Loan status after a release

`state` · trigger `approval and cancellation of a release` · applies to Loan, Loan Security Release · confidence high

On approval, the pledged quantities still left on the loan are summed over all securities; if the total is zero the loan becomes Closed with today as closure date. On cancellation, a loan that is Closed goes back to Loan Closure Requested and any other status is left alone.

**Edge cases**

- Closure here does not look at dues; the approval has already required the pending principal to be covered by what remains pledged.
- Closure date is not cleared on cancellation.
- Cancellation calls this even when the release has no loan.

**Evidence** [loan_security_release.py L233–246](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L233-L246) `LoanSecurityRelease.update_loan_status`; [loan_security_release.py L108–109](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L108-L109) `LoanSecurityRelease.on_cancel`

---

<a id="l-rest-1-341"></a>

### L-REST-1-341 · Recalculating the sanctioned amount of an applicant

`calculation` · trigger `release approval and cancel, sale submit and cancel, assignment submit and cancel, price save and delete` · applies to Sanctioned Loan Amount, Loan Security Release, Loan Security Sale, Loan Security Assignment, Loan Security Price · confidence high

Nothing happens without applicant and applicant type, or without an existing Sanctioned Loan Amount for them. Otherwise the quantities the applicant still has pledged are valued at current prices and each security loan to value percent, summed, and written directly to `sanctioned_amount_limit`. No pledges give 0 and a missing price counts as 0.

**Edge cases**

- No rounding is applied.
- The pledged quantities are selected by applicant name only, not by applicant type.
- No record is created here when none exists.

**Formula**

limit = sum(qty * price * ltv / 100)

**Evidence** [loan_security_release.py L249–284](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L249-L284) `update_sanctioned_loan_amount_for_applicant`; [loan_security_price.py L63–64](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L63-L64) `LoanSecurityPrice.update_sanctioned_limits_for_security_holders`

---

<a id="l-rest-1-342"></a>

### L-REST-1-342 · Pledged quantity lookup with permission

`permission` · trigger `whitelisted get_pledged_security_qty` · applies to Loan, Loan Security Release · confidence high

Returns quantity still pledged per security for a loan and or applicant. With a loan the user needs read permission on that loan, otherwise read permission on Loan in general.

**Evidence** [loan_security_release.py L288–294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L288-L294) `get_pledged_security_qty`

---

<a id="l-rest-1-343"></a>

### L-REST-1-343 · Applicant lock

`automation` · trigger `quantity checks` · applies to Loan Security Release, Loan Security Sale, Loan Security Assignment · confidence high

Checks that must not race lock the applicant record itself (the row named by applicant type and applicant) for update.

**Evidence** [loan_security_release.py L297–298](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L297-L298) `lock_applicant`

---

<a id="l-rest-1-344"></a>

### L-REST-1-344 · Pledged quantities of many loans

`report` · trigger `pledged collateral and loan to value reports` · applies to Loan, Loan Security Assignment · confidence high

For a list of loans the pledged quantities are returned as loan then security; an empty list gives an empty result.

**Evidence** [loan_security_release.py L301–303](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L301-L303) `get_current_pledges_by_loan`

---

<a id="l-rest-1-345"></a>

### L-REST-1-345 · Sources of the pledged quantity calculation

`calculation` · trigger `all collateral checks and reports` · applies to Loan Security Assignment, Loan Security Release, Loan Security Sale · confidence high

Pledged units are the quantities on submitted assignments with status Pledged or Repossessed. Units taken out are unpledge quantities on submitted releases with status Approved plus `sold_qty` on submitted security sales. Each is summed per applicant type, applicant and security, and also per loan when grouping by loan. The filters are a loan or list of loans, applicant name, securities and company, and all three reads can lock their rows.

**Conditions**

- Pledge Requested, Released, Unpledged and cancelled assignments do not count.

**Evidence** [loan_security_release.py L306–409](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L306-L409) `get_current_pledges`

---

<a id="l-rest-1-346"></a>

### L-REST-1-346 · Netting pledged and released units

`calculation` · trigger `all collateral checks and reports` · applies to Loan Security Assignment, Loan Security Release, Loan Security Sale · confidence high

Taken out units are netted against pledged units on the same grouping key, and each result is floored at zero. The results are then added up per security, per loan and security, or per applicant type, applicant and security, as requested. A security taken out but never pledged does not appear.

**Edge cases**

- Without grouping by loan the netting is per applicant and security, so a release on one loan can offset a pledge on another when a single applicant is queried across loans.

**Formula**

remaining = max(pledged - released - sold, 0)

**Evidence** [loan_security_release.py L414–428](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L414-L428) `get_current_pledges`; [loan_security_release.py L323–324](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L323-L324) `get_current_pledges.loan_field`

---

<a id="l-rest-1-347"></a>

### L-REST-1-347 · Security sale validation

`validation` · trigger `validate` · applies to Loan Security Sale · confidence high

While a draft, the status is Draft, the amount to recover is set and the applicant e-mail is looked up. On every validation the shortfall loan, the items and the proceeds are then checked and computed.

**Evidence** [loan_security_sale.py L80–87](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L80-L87) `LoanSecuritySale.validate`

---

<a id="l-rest-1-348"></a>

### L-REST-1-348 · Checks before submitting a security sale

`validation` · trigger `before submit` · applies to Loan Security Sale, Lending Settings · confidence high

Submission requires sold items with prices, any needed redemption request, net proceeds not below zero, a shortfall that is not already Completed, and, when charges are entered, a `sale_charge` in Lending Settings.

**Settings**

- Lending Settings.`sale_charge`

**Refused when**

- Deductions and charges above the gross proceeds are refused.
- Charges without a configured sale charge are refused.

**Evidence** [loan_security_sale.py L89–97](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L89-L97) `LoanSecuritySale.before_submit`

---

<a id="l-rest-1-349"></a>

### L-REST-1-349 · Security sale submission effects

`posting` · trigger `on submit` · applies to Loan Security Sale, Loan Security Assignment, Loan Security Shortfall · confidence high

The status becomes Sold, assignment statuses are updated, the applicant sanctioned amount recalculated, a linked shortfall marked as sold, and the loan shortfall rechecked. No repayment is made until the proceeds are applied.

**Evidence** [loan_security_sale.py L99–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L99-L106) `LoanSecuritySale.on_submit`

---

<a id="l-rest-1-350"></a>

### L-REST-1-350 · Security sale cancellation

`posting` · trigger `on cancel` · applies to Loan Security Sale, Loan Repayment, Loan Demand, Sales Invoice · confidence high

The status becomes Cancelled; the repayments made from the proceeds are cancelled newest first, then the sale charge voucher; assignment statuses and the sanctioned amount are recalculated; a shortfall cured by this sale is reopened and the loan shortfall rechecked.

**Evidence** [loan_security_sale.py L108–117](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L108-L117) `LoanSecuritySale.on_cancel`

---

<a id="l-rest-1-351"></a>

### L-REST-1-351 · Reopening a shortfall cured by a cancelled sale

`state` · trigger `sale cancel` · applies to Loan Security Shortfall · confidence high

A linked shortfall that is Completed with cure method Sale goes back to Sale Triggered and its cure method is cleared. Other cure methods are left as they are.

**Evidence** [loan_security_sale.py L119–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L119-L131) `LoanSecuritySale.reopen_cured_shortfall`

---

<a id="l-rest-1-352"></a>

### L-REST-1-352 · Cancelling a linked voucher

`posting` · trigger `sale cancel` · applies to Loan Security Sale · confidence high

A linked document is cancelled only if a name is recorded and it is currently submitted.

**Evidence** [loan_security_sale.py L133–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L133-L135) `LoanSecuritySale.cancel_linked`

---

<a id="l-rest-1-353"></a>

### L-REST-1-353 · Proposing what to sell: eligible holdings and order

`calculation` · trigger `whitelisted prefill_items: form button and margin call sale` · applies to Loan Security Sale · confidence high

The amount to recover is set first. Securities of the loan with pledged quantity above zero and positive cover per unit are ranked by pledged quantity times current price, largest first, and existing item rows are replaced.

**Evidence** [loan_security_sale.py L138–154](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L138-L154) `LoanSecuritySale.prefill_items`; [margin_call.py L133–133](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/margin_call.py#L133-L133) `<module>`

---

<a id="l-rest-1-354"></a>

### L-REST-1-354 · Proposing what to sell: quantities

`calculation` · trigger `whitelisted prefill_items` · applies to Loan Security Sale · confidence high

Holdings are taken in rank order until nothing remains to recover. Each row sells the smaller of the pledged quantity and the remaining amount divided by cover per unit rounded up to a whole unit, and records pledged quantity and expected price. The remainder is reduced by quantity times cover. Mutual fund rows are then split by folio and pledged quantities refreshed.

**Edge cases**

- A shortfall in total collateral leaves part of the amount uncovered without any message.

**Formula**

sell_qty = min(pledged, ceil(remaining / cover))

**Evidence** [loan_security_sale.py L155–168](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L155-L168) `LoanSecuritySale.prefill_items`

---

<a id="l-rest-1-355"></a>

### L-REST-1-355 · Applying sale proceeds: guards

`validation` · trigger `whitelisted apply_proceeds` · applies to Loan Security Sale, Loan Repayment · confidence high

The sale status is read with a lock and the record reloaded. The user needs submit permission on the sale and create permission on Loan Repayment. Only a submitted sale with status Sold qualifies. The proceeds date defaults to the posting date and must be neither before it nor after today.

**Refused when**

- A sale that is not submitted and Sold is refused.
- A proceeds date before the posting date is refused.
- A future proceeds date is refused.

**Evidence** [loan_security_sale.py L170–185](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L170-L185) `LoanSecuritySale.apply_proceeds`

---

<a id="l-rest-1-356"></a>

### L-REST-1-356 · Applying sale proceeds: result

`posting` · trigger `whitelisted apply_proceeds` · applies to Loan Security Sale · confidence high

After the proceeds are applied to the loan, the status becomes Proceeds Applied with the surplus amount and the proceeds date.

**Evidence** [loan_security_sale.py L187–190](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L187-L190) `LoanSecuritySale.apply_proceeds`

---

<a id="l-rest-1-357"></a>

### L-REST-1-357 · Amount to recover by a sale

`calculation` · trigger `draft validation and prefill` · applies to Loan Security Sale, Loan Security Shortfall · confidence high

Without a loan nothing is set. With a shortfall, its shortfall amount is copied, overdue dues are interest, penalty and charges payable as of the posting date (or today), and the amount to recover is shortfall plus overdue dues plus deductions plus charges, recomputed every time. Without a shortfall, only an empty amount is filled with the loan closure payable amount.

**Edge cases**

- A manually entered amount is kept when there is no shortfall.

**Formula**

recover = shortfall + interest + penalty + charges_payable + deductions + charges

**Evidence** [loan_security_sale.py L192–212](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L192-L212) `LoanSecuritySale.set_amount_to_recover`

---

<a id="l-rest-1-358"></a>

### L-REST-1-358 · Cover obtained per unit sold

`calculation` · trigger `prefill` · applies to Loan Security Sale · confidence high

Without a shortfall each unit covers its price. With a shortfall a unit covers price times the part of its value that the loan to value ratio did not already count, because the sold unit also leaves the collateral.

**Edge cases**

- A security with a 100 percent ratio gives no cover and is not proposed.

**Formula**

cover = price * (100 - ltv) / 100

**Evidence** [loan_security_sale.py L214–222](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L214-L222) `LoanSecuritySale.get_cover_per_unit`

---

<a id="l-rest-1-359"></a>

### L-REST-1-359 · Folio balances for a sale

`calculation` · trigger `prefill and validation` · applies to Loan Security Sale, Mutual Fund Holding · confidence high

Balances are read for the mutual fund securities of the items within the loan, excluding this sale.

**Evidence** [loan_security_sale.py L224–230](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L224-L230) `LoanSecuritySale.get_folio_balances`

---

<a id="l-rest-1-360"></a>

### L-REST-1-360 · Pledged quantity shown on sale items

`defaulting` · trigger `prefill and validation` · applies to Loan Security Sale · confidence high

A row naming a holding shows the folio balance, other rows the pledged quantity of the security on the loan.

**Evidence** [loan_security_sale.py L232–237](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L232-L237) `LoanSecuritySale.set_pledged_qty`

---
