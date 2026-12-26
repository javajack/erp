# GST constants, custom fields, setup and shared utilities (I-CONST-SETUP)

Every rule reference is written in full, for example I-CONST-SETUP-047.

## Purpose and scope

This package is the foundation of the Indian GST application. Other GST packages rely on it for:

- the vocabulary: states, party categories, registration formats, unit codes, port and currency lists, government reason codes;
- validation of GSTIN, PAN, postal code and document number;
- the extra fields added to the host ERP's documents, and the overrides of their behaviour;
- installation and removal;
- shared services: permission checks, background dispatch, portal health, API logging, print helpers;
- browser behaviour on forms, including estimated tax and e-Invoice and e-Waybill actions.

It creates no accounting or stock entries of its own.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Company Print Options | A label and value printed for a company | `print_label`, `print_value` | Child rows of Company (bank and registration details) | Child table; no submit | I-CONST-SETUP-103, I-CONST-SETUP-468 |
| GST Account | A company's tax accounts for one role | company, `account_type`, central, state, integrated accounts, optional two cess accounts | Child rows of GST Settings; links Company and Account | Child table; no submit | I-CONST-SETUP-104 |
| GST UOM Map | ERP unit to government unit code | unique `uom`, `gst_uom` | Child rows of GST Settings; links UOM | Child table; no submit | I-CONST-SETUP-105 |
| GSTR Import Log | State of one return download | registration, return type, classification, period, request id and time, flags | Found by registration, type, period and classification | Ordinary record, not submittable | I-CONST-SETUP-106, I-CONST-SETUP-107, I-CONST-SETUP-111 |
| India Compliance Taxes and Charges | Estimated tax row on documents that have no native tax table | charge type, account, rate, amount, running total, GST tax type, per-item rates | Child of Stock Entry, Asset Movement, Subcontracting Order and Receipt | Child table; no submit | I-CONST-SETUP-108, I-CONST-SETUP-184 |
| State-wise e-Waybill Threshold | Intrastate waybill limit for a state | state, `intrastate_applicable`, `intrastate_threshold` | Child rows of GST Settings | Child table; no submit | I-CONST-SETUP-109, I-CONST-SETUP-534 |
| e-Invoice Applicable Company | Start date of e-invoicing for a company | company, `applicable_from` | Child rows of GST Settings | Child table; no submit | I-CONST-SETUP-110, I-CONST-SETUP-498 |

## Lifecycle and states

The package has no submittable document type of its own. The states it manages are on other records.

| State | Where | How it moves | Rules |
|---|---|---|---|
| e-Invoice and e-Waybill status | Sales and purchase documents and others that carry the fields | A failed generation is marked Auto-Retry when eligible, else Failed; a timer retries Auto-Retry records | I-CONST-SETUP-018, I-CONST-SETUP-019, I-CONST-SETUP-084, I-CONST-SETUP-347, I-CONST-SETUP-349, I-CONST-SETUP-364, I-CONST-SETUP-549 |
| Retry pending flag | GST Settings | Set on an eligible failure; reset by the retry job | I-CONST-SETUP-018, I-CONST-SETUP-549 |
| Return download | GSTR Import Log | Recorded with a request id when queued; polled; then marked no data, cleared or deleted | I-CONST-SETUP-112, I-CONST-SETUP-547, I-CONST-SETUP-548 |
| Download poll job | Scheduled job record | Started when a request id is saved; stopped when none remain | I-CONST-SETUP-113, I-CONST-SETUP-547 |
| Portal health | Shared expiring keys | Slow flag lasts 600 seconds; outage flag 60 seconds per API; in-flight calls are tracked | I-CONST-SETUP-007 to I-CONST-SETUP-010, I-CONST-SETUP-550 |
| Generation outcome | e-Invoice and e-Waybill status | Not Applicable when portal rules exclude the document; Failed on a validation, missing-mandatory or unexpected error (the last is raised again) | I-CONST-SETUP-084 |
| Post-submit edits | Address and transport fields | Allowed on selected fields after submission | I-CONST-SETUP-141, I-CONST-SETUP-142 |

## Main flows

### Installation and removal

1. Installing the app runs GST setup after audit and income tax setup: fields, accounting dimensions, property setters, the India address template and the reconciliation email (I-CONST-SETUP-120, I-CONST-SETUP-124, I-CONST-SETUP-125).
2. Field groups are merged and created; existing custom fields are updated (I-CONST-SETUP-121). Fields for hrms, education and healthcare are added only when those apps are installed, at install time or later (I-CONST-SETUP-122).
3. Defaults are written over whatever was there (I-CONST-SETUP-129 to I-CONST-SETUP-131), some fields are hidden (I-CONST-SETUP-132), units are mapped (I-CONST-SETUP-133), automatic item tax additions are turned off (I-CONST-SETUP-134) and a print format default is chosen (I-CONST-SETUP-135).
4. HSN codes are loaded only if none exist (I-CONST-SETUP-127); HSN is added to item variant fields (I-CONST-SETUP-128). An upgrade or install patch can instead rebuild the HSN master, keeping used and seeded codes and padding short codes (I-CONST-SETUP-553).
5. After setup the account page role is configured when the site supplies `ic_api_secret`, and post-install patches run only if an Indian company exists (I-CONST-SETUP-120); one of them adjusts settings from past data (I-CONST-SETUP-129). Field definitions are applied again on later migrations, but default-only property overrides are not (I-CONST-SETUP-121, I-CONST-SETUP-136).
6. Uninstalling deletes the fields, overrides, dimension fields and variant entries (I-CONST-SETUP-145 to I-CONST-SETUP-148).

### Saving a party or an address

1. Normalise the GSTIN and check length, check character and, for operators, the collector format (I-CONST-SETUP-027 to I-CONST-SETUP-029).
2. Decide the category, asking the registration service when allowed, then validate category against the identifier (I-CONST-SETUP-542, I-CONST-SETUP-032, I-CONST-SETUP-033, I-CONST-SETUP-037, I-CONST-SETUP-038).
3. For parties, derive or check the PAN (I-CONST-SETUP-543). For addresses, check country, state, state code and postal code (I-CONST-SETUP-544).
4. On an address change, fill in linked unregistered customers and suppliers, but only those with no PAN or with the PAN contained in the address registration (I-CONST-SETUP-545).
5. When a registration changes, offer to copy it to other records that held the old one (I-CONST-SETUP-546, I-CONST-SETUP-458).

### Running a portal action

1. A request that is not AJAX, or that arrives while the portal is busy, queues the action after commit; otherwise it runs after the response is sent (I-CONST-SETUP-006, I-CONST-SETUP-012, I-CONST-SETUP-013).
2. An error is logged, the record reloaded and the user alerted (I-CONST-SETUP-014, I-CONST-SETUP-076).
3. The updated record reaches the open form in the reply or through a realtime event (I-CONST-SETUP-015 to I-CONST-SETUP-017, I-CONST-SETUP-507).
4. A generation failure rolls back and stores a status (I-CONST-SETUP-084, I-CONST-SETUP-019). Portal server errors, gateway timeouts and account limit errors instead follow the retry decision and generation returns without raising (I-CONST-SETUP-018, I-CONST-SETUP-019).

### Downloading returns

1. Record the attempt on the import log; a request id starts the poll job (I-CONST-SETUP-111 to I-CONST-SETUP-113).
2. Every five minutes queue one job per pending log, and stop the poll job when none remain (I-CONST-SETUP-547, I-CONST-SETUP-113).
3. Each job downloads and either waits, records no data, deletes the log on error or completes (I-CONST-SETUP-548).

### Estimated tax on goods movement documents

1. Set up filters and load the tax template and item rates (I-CONST-SETUP-486 to I-CONST-SETUP-489).
2. Compute line taxable values (I-CONST-SETUP-490, I-CONST-SETUP-494).
3. Compute tax rows and totals in the browser (I-CONST-SETUP-492). Stock Entry and subcontracting line values are refreshed only on quantity or item changes (I-CONST-SETUP-490); asset values come from the asset record (I-CONST-SETUP-494).
4. Stock returns and subcontracting receipts collect their source references (I-CONST-SETUP-496, I-CONST-SETUP-497). The stock fetch button adds at most 20 matching sends.

### e-Invoice and e-Waybill from a form

1. Test applicability (I-CONST-SETUP-498, I-CONST-SETUP-499, I-CONST-SETUP-510 to I-CONST-SETUP-513).
2. Show the actions that the state and permissions allow (I-CONST-SETUP-501, I-CONST-SETUP-502, I-CONST-SETUP-514 to I-CONST-SETUP-516).
3. Generate, look up or record a number (I-CONST-SETUP-503, I-CONST-SETUP-517 to I-CONST-SETUP-524).
4. Update vehicle or transporter, or extend validity (I-CONST-SETUP-527 to I-CONST-SETUP-533).
5. On cancelling the document, deal with the invoice reference first, then the waybill (I-CONST-SETUP-504 to I-CONST-SETUP-506, I-CONST-SETUP-525, I-CONST-SETUP-526).

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| GSTIN check character | Weighted base-36 sum, weights alternating 1 and 2 | I-CONST-SETUP-028 (browser variant I-CONST-SETUP-459) |
| PAN from GSTIN | Characters after the state code, up to index 12, if PAN shaped | I-CONST-SETUP-034 |
| Postal code against state | First three digits within the state's ranges | I-CONST-SETUP-035, I-CONST-SETUP-036 |
| Place of supply | Depends on sales, purchase or movement document | I-CONST-SETUP-044 to I-CONST-SETUP-046 |
| Overseas, foreign, import scope | Category plus place 96; goods versus services by HSN prefix 99 | I-CONST-SETUP-039, I-CONST-SETUP-041 |
| Interstate test | Source state code against place of supply; SEZ always interstate | I-CONST-SETUP-097 |
| Printed tax breakup | Group by HSN and rate, sum rounded line values | I-CONST-SETUP-098 to I-CONST-SETUP-102 |
| Date ranges and periods | Framework spans, fiscal year spans, MMYYYY sequences | I-CONST-SETUP-062 to I-CONST-SETUP-064, I-CONST-SETUP-070 to I-CONST-SETUP-072 |
| Time zones | India time to and from site time | I-CONST-SETUP-053, I-CONST-SETUP-054 |
| Nested data merge | Concatenate lists, add numbers, keep old over null | I-CONST-SETUP-065 |
| Template rate per account | Halve for intrastate accounts, negate for reversing roles | I-CONST-SETUP-471, I-CONST-SETUP-472 |
| Browser rounding and estimated totals | Selected rounding method; whole-unit rounding for chosen accounts | I-CONST-SETUP-491, I-CONST-SETUP-492 |
| Claim period options and deadline | Months in range plus Deferred | I-CONST-SETUP-485 |
| Movement and asset taxable value | Quantity times rate, rounded, plus any additional value; or the asset's depreciated value | I-CONST-SETUP-490, I-CONST-SETUP-494 |
| Waybill extension window | Eight hours either side of expiry | I-CONST-SETUP-531 |
| Waybill address reminder threshold | Interstate global limit or per-state intrastate limit against the absolute grand total | I-CONST-SETUP-534 |

## Ledger postings

| Posting | Status |
|---|---|
| General, stock, payment or tax ledger entries | None are created by this package. |

It only prepares the data that posting code elsewhere uses: account roles (I-CONST-SETUP-047 to I-CONST-SETUP-052), tax component of each account (I-CONST-SETUP-051), extra journal entry types (I-CONST-SETUP-144) and fields such as `company_gstin` on Journal Entry (I-CONST-SETUP-262) and `gst_tax_type` on Journal Entry Account (I-CONST-SETUP-315).

## Validations by document

| Document or input | Checks | Rules |
|---|---|---|
| Company, Customer, Supplier, Address | GSTIN length, check character, format per category | I-CONST-SETUP-027 to I-CONST-SETUP-033, I-CONST-SETUP-542 |
| Company, Customer, Supplier | PAN format | I-CONST-SETUP-543, I-CONST-SETUP-461 |
| Address | Country against category, state, state code prefix, postal code | I-CONST-SETUP-544, I-CONST-SETUP-035, I-CONST-SETUP-036, I-CONST-SETUP-138 |
| Parties | Duplicate PAN or GSTIN warning only, never blocking | I-CONST-SETUP-081 to I-CONST-SETUP-083 |
| Transporter | Registration or transporter id | I-CONST-SETUP-467 |
| Transaction numbers | At most 16 characters, limited character set. Sales Invoice is refused; Purchase Invoice only warns, and only for reverse charge without a supplier registration; other custom documents warn. The browser gate is stricter on the first character. Portal generation also needs a permitted document status | I-CONST-SETUP-069, I-CONST-SETUP-500, I-CONST-SETUP-551 |
| Purchase Invoice, Subcontracting Receipt | Supplier reference required by setting | I-CONST-SETUP-137 |
| Purchase Invoice (form) | HSN on import lines; reverse charge locking; claim period | I-CONST-SETUP-479 to I-CONST-SETUP-481 |
| Item | HSN required for sales items when validation is on | I-CONST-SETUP-319, I-CONST-SETUP-470 |
| Journal Entry, Expense Claim (form) | Company GSTIN required when a GST account is used | I-CONST-SETUP-474, I-CONST-SETUP-475 |
| Company filing scope | Registration must belong to the company and the user must have access | I-CONST-SETUP-022 to I-CONST-SETUP-025, I-CONST-SETUP-078, I-CONST-SETUP-079 |
| Country code | Exactly two characters for foreign countries (foreign documents and overseas reverse charge self-invoices) | I-CONST-SETUP-061 |
| Goods movement | When identical registrations are allowed | I-CONST-SETUP-075 |
| e-Invoice and e-Waybill (form) | Eligibility, number format, required dialog values | I-CONST-SETUP-499, I-CONST-SETUP-500, I-CONST-SETUP-510 to I-CONST-SETUP-513 |
| Portal calls | Refuse when unavailable | I-CONST-SETUP-011 |

## Configuration switches

| Setting (GST Settings unless stated) | Effect | Rules |
|---|---|---|
| `enable_api`, `api_secret`, `sandbox_mode`, `autofill_party_info` | Whether services run and party details are filled | I-CONST-SETUP-057, I-CONST-SETUP-542 |
| `api_secret` changed on save | Clears the shared account login session and sets the promotion flag | I-CONST-SETUP-116 |
| `enable_e_waybill_from_asset_movement`, `enable_api` | Asset Movement waybill actions and company address filling | I-CONST-SETUP-493, I-CONST-SETUP-513 |
| `validate_gstin_status` | Status refresh and transporter checks | I-CONST-SETUP-463, I-CONST-SETUP-467 |
| `enable_retry_einv_ewb_generation` | Automatic retry of failed generation | I-CONST-SETUP-018, I-CONST-SETUP-549 |
| `enable_e_invoice`, `e_invoice_applicable_from`, per-company list, `e_invoice_from_pi_applicable_from` | e-Invoice applicability | I-CONST-SETUP-498, I-CONST-SETUP-499 |
| `nil_exempt_e_invoice_treatment` | Whether invoices without taxable lines qualify | I-CONST-SETUP-499 |
| `enable_e_waybill` and per-type switches | Waybill availability by document type | I-CONST-SETUP-510 to I-CONST-SETUP-513 |
| `e_waybill_threshold`, intrastate table | Missing address reminders | I-CONST-SETUP-534, I-CONST-SETUP-535 |
| `auto_cancel_e_invoice`, `auto_cancel_e_waybill`, default reasons | Cancellation with or without a dialog | I-CONST-SETUP-504, I-CONST-SETUP-505, I-CONST-SETUP-525, I-CONST-SETUP-526 |
| `fetch_e_waybill_data` | Default of the data update checkbox | I-CONST-SETUP-529, I-CONST-SETUP-533 |
| `validate_hsn_code`, `min_hsn_digits` | Allowed HSN lengths and requirement | I-CONST-SETUP-042, I-CONST-SETUP-043, I-CONST-SETUP-319, I-CONST-SETUP-470 |
| `hsn_wise_tax_breakup` | Grouping of printed tax breakup | I-CONST-SETUP-099 |
| `enable_reverse_charge_in_sales` | Whether missing sales reverse charge accounts are tolerated | I-CONST-SETUP-047 |
| `require_supplier_invoice_no` | Supplier reference requirement | I-CONST-SETUP-137 |
| `round_off_gst_values` | Whole-unit rounding of estimated taxes | I-CONST-SETUP-487 |
| `enable_overseas_transactions` | Import category reminder | I-CONST-SETUP-460 |
| `enable_sales_through_ecommerce_operators` | E-commerce fields shown | I-CONST-SETUP-248, I-CONST-SETUP-249 |
| `gst_uom_map` | Overrides unit mapping | I-CONST-SETUP-058 |
| Accounts Settings `determine_address_tax_category_from` | Billing or shipping basis | I-CONST-SETUP-044, I-CONST-SETUP-134, I-CONST-SETUP-139 |
| Accounts Settings `enable_accounting_dimensions` | Visibility of dimension sections | I-CONST-SETUP-123 |
| System Settings rounding method, currency formats, week start | Rounding and date ranges | I-CONST-SETUP-101, I-CONST-SETUP-102, I-CONST-SETUP-062 |

Installation overrides several metadata defaults, so a fresh site differs from the field definitions (I-CONST-SETUP-129 to I-CONST-SETUP-131).

## Scheduled and background work

| Work | When | Rules |
|---|---|---|
| Poll queued return downloads | Every five minutes while requests are pending | I-CONST-SETUP-113, I-CONST-SETUP-547, I-CONST-SETUP-548 |
| Retry failed generation | Every five minutes; skipped in sandbox. Retries Sales and Purchase Invoice e-Invoices, then Sales Invoice waybills | I-CONST-SETUP-549 |
| Upgrade patches | Field re-creation, property overrides, HSN master repair | I-CONST-SETUP-121, I-CONST-SETUP-136, I-CONST-SETUP-553 |
| One-time reminders for Accounts Managers | Set by migrations, dismissed per user | I-CONST-SETUP-555 |
| Portal actions deferred from a request | After commit or after response | I-CONST-SETUP-012 to I-CONST-SETUP-014 |
| Bulk generation and transporter update | Queued on request | I-CONST-SETUP-538, I-CONST-SETUP-540 |

Event hooks: after install (I-CONST-SETUP-120), after another app installs (I-CONST-SETUP-122), Email Template rename and trash (I-CONST-SETUP-126), uninstall hooks (I-CONST-SETUP-145), party and address validate and update (I-CONST-SETUP-542 to I-CONST-SETUP-546).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_gstin_list`, `get_party_for_gstin`, `get_party_contact_details` | Registrations, party and contact lookup with permission checks; the party lookup checks only type-level access and keeps disabled records | I-CONST-SETUP-020, I-CONST-SETUP-021, I-CONST-SETUP-026, I-CONST-SETUP-554 |
| `get_hsn_code_list` | HSN search; no permission check | I-CONST-SETUP-043 |
| `get_all_gst_accounts` | All tax accounts of a company; no permission check | I-CONST-SETUP-052 |
| `check_duplicate_party` | Duplicate warning | I-CONST-SETUP-081 |
| `disable_item_tax_template_notification`, `disable_new_gst_category_notification` | Dismiss reminders for the current user | I-CONST-SETUP-067, I-CONST-SETUP-068, I-CONST-SETUP-555 |
| `get_api_secret`, `set_api_secret`, `get_auth_session`, `set_auth_session` | Account page credentials and session; page permission required | I-CONST-SETUP-114 to I-CONST-SETUP-118 |

The account page itself is loaded by I-CONST-SETUP-119 and its access rule is I-CONST-SETUP-080.

### Shared server services

| Service | Behaviour | Rules |
|---|---|---|
| API exchange log | Each portal call is queued as an Integration Request (not waiting for the caller's commit), with serialized payloads, and can be attached to a GSTR Action | I-CONST-SETUP-086, I-CONST-SETUP-087, I-CONST-SETUP-088 |
| Portal log links | Adds reference links, and log types when the API is available, to document dashboards | I-CONST-SETUP-073 |
| Movement helpers | Which lines and direction a movement has, and when both sides may share a registration | I-CONST-SETUP-074, I-CONST-SETUP-075 |
| Tax presence | Whether any tax row carries a GST component | I-CONST-SETUP-085 |
| Display text | Join alternatives; keep tax abbreviations in title case | I-CONST-SETUP-055, I-CONST-SETUP-056 |
| Site JSON file | Read a JSON file from the site's public or private files, with a containment check | I-CONST-SETUP-541 |

Methods of other packages called from the browser code here are described with their callers, for example `update_docs_with_previous_gstin` (I-CONST-SETUP-458), `mark_e_invoice_as_generated` (I-CONST-SETUP-503) and `generate_e_waybill` (I-CONST-SETUP-517).

## India-specific behaviour

### Vocabularies

- States and place of supply codes (I-CONST-SETUP-001, I-CONST-SETUP-002).
- Registration grammars, including government, collector, deductor and overseas forms (I-CONST-SETUP-030, I-CONST-SETUP-031).
- Unit codes and their exchange with government systems (I-CONST-SETUP-058 to I-CONST-SETUP-060).
- Party categories, supply types, filing and action codes, amendment sections (I-CONST-SETUP-149, I-CONST-SETUP-150).
- Reason codes, item limits (1000 for e-Invoice, 250 for waybill), the purchase e-invoicing start date constant 2026-12-15 and sandbox identities (I-CONST-SETUP-151 to I-CONST-SETUP-153).
- Port codes (I-CONST-SETUP-154 to I-CONST-SETUP-169) and currency names (I-CONST-SETUP-170 to I-CONST-SETUP-172).
- Separate-GSTIN ship-to is on at once in sandbox and in production only from 31 December 2099 (I-CONST-SETUP-040).

### Custom fields

The exact placement, type, defaults and display conditions of each field are in I-CONST-SETUP-173 to I-CONST-SETUP-457.

| Area | Rules |
|---|---|
| Subcontracting Order and Receipt, Stock Entry and Asset Movement: estimated tax sections, references | I-CONST-SETUP-173 to I-CONST-SETUP-196 |
| Asset Movement Item line fields | I-CONST-SETUP-197 to I-CONST-SETUP-222 |
| Company, Customer, Supplier, Address tax details and print options | I-CONST-SETUP-223 to I-CONST-SETUP-239, I-CONST-SETUP-298 to I-CONST-SETUP-305 |
| Header GSTIN, category, place of supply, e-commerce, export and shipping fields | I-CONST-SETUP-240 to I-CONST-SETUP-262 |
| Item line HSN, treatment, taxable value, rates and amounts | I-CONST-SETUP-263 to I-CONST-SETUP-284 |
| Invoice copy, tax type, credit claim, Bill of Entry and distribution fields | I-CONST-SETUP-285 to I-CONST-SETUP-297 |
| Payment Entry and Journal Entry | I-CONST-SETUP-306 to I-CONST-SETUP-315 |
| Tax Category, Item, Item Group, Item Tax Template, Expense Claim | I-CONST-SETUP-316 to I-CONST-SETUP-325 |
| Education and healthcare HSN fields | I-CONST-SETUP-326 to I-CONST-SETUP-332 |
| Reverse charge and out of scope flags and reasons | I-CONST-SETUP-333 to I-CONST-SETUP-345 |
| e-Invoice, waybill and transport fields, movement addresses | I-CONST-SETUP-346 to I-CONST-SETUP-457 |

Property overrides change address and item entry (I-CONST-SETUP-138), accounts settings (I-CONST-SETUP-139), receipt transport fields (I-CONST-SETUP-140), default formats (I-CONST-SETUP-143) and number series (I-CONST-SETUP-144).

### Browser behaviour

| Area | Rules |
|---|---|
| Registration and PAN entry, status, category guess, address defaults | I-CONST-SETUP-459 to I-CONST-SETUP-467 |
| Company, naming warning, HSN, item tax template | I-CONST-SETUP-468 to I-CONST-SETUP-473 |
| Journal, payment and purchase forms, reconciliation | I-CONST-SETUP-474 to I-CONST-SETUP-483 |
| Sales warnings and claim periods | I-CONST-SETUP-484, I-CONST-SETUP-485 |
| Goods movement forms | I-CONST-SETUP-486 to I-CONST-SETUP-497 |
| e-Invoice actions | I-CONST-SETUP-498 to I-CONST-SETUP-505 |
| Waybill actions, dialogs and reminders | I-CONST-SETUP-506 to I-CONST-SETUP-536 |
| Sales Invoice list bulk actions | I-CONST-SETUP-537 to I-CONST-SETUP-540 |

Several of these checks exist only in the browser. A new design should decide which of them the server must enforce (for example I-CONST-SETUP-475 and I-CONST-SETUP-480).

## Reports

The package defines no reports. It supplies print-format helpers, registered for templates by I-CONST-SETUP-552.

| Helper | Output | Rules |
|---|---|---|
| Item and total columns | Columns with a non-zero value, plus mandatory ones | I-CONST-SETUP-095, I-CONST-SETUP-096 |
| GST breakup | Taxable value and tax by HSN or item, with rate and amount per component | I-CONST-SETUP-097 to I-CONST-SETUP-102 |
| Waybill decoders, QR and barcode | Labels and encoded images | I-CONST-SETUP-089 to I-CONST-SETUP-094 |

## Porting notes

### Framework assumptions

- Custom fields, property setters, onload data, document versions and permission-filtered queries are host framework features (I-CONST-SETUP-003 to I-CONST-SETUP-005, I-CONST-SETUP-121, I-CONST-SETUP-136).
- Background work depends on a queue with job deduplication, commit callbacks and post-response callbacks (I-CONST-SETUP-012, I-CONST-SETUP-013, I-CONST-SETUP-547).
- Portal health lives in a shared cache; the slow and outage flags are shared across sites (I-CONST-SETUP-009, I-CONST-SETUP-010).
- Secrets are stored encrypted with a masked visible value (I-CONST-SETUP-114, I-CONST-SETUP-115).
- The HSN seed file is a separate data dependency (I-CONST-SETUP-127, I-CONST-SETUP-553).
- Journal and dropdown option lists are computed once at first import (I-CONST-SETUP-144).

### Concurrency and transaction hazards

- The action wrapper does not roll back after an error, so partial writes can be committed (I-CONST-SETUP-014).
- The API log job does not wait for the caller's transaction to commit (I-CONST-SETUP-086).
- The HSN repair renames records in committing batches; an interrupted run is partly applied and unused custom codes are lost (I-CONST-SETUP-553).
- A return request that reports a non-queue error deletes its import log (I-CONST-SETUP-548).
- Waybill extension closes its dialog without waiting for the portal reply (I-CONST-SETUP-533).
- Large write mode may cross transaction boundaries (I-CONST-SETUP-077).
- The import log index is not unique, so concurrent creators can race (I-CONST-SETUP-111).
- Recovery rolls back and then commits on its own (I-CONST-SETUP-084).
- A failed quick entry fetch can leave a shared form class replaced (I-CONST-SETUP-466).
- Rounding account lists load asynchronously and can be stale (I-CONST-SETUP-487).
- Account login state is stored site-wide and shared by users (I-CONST-SETUP-116, I-CONST-SETUP-118).

### Fragile areas

- Party lookup by registration has no record-level check and no defined choice among duplicates (I-CONST-SETUP-554).
- Editing a rate or additional value alone leaves the movement taxable value stale, and the Stock Entry taxable total is not refreshed (I-CONST-SETUP-490, I-CONST-SETUP-492).
- Lookups with no caller in this app: account list by component, map escaping, portal slow clearing, large write mode (I-CONST-SETUP-048, I-CONST-SETUP-049, I-CONST-SETUP-009, I-CONST-SETUP-077).
- Methods without permission checks (I-CONST-SETUP-043, I-CONST-SETUP-052), and rate loading in the browser tax service (I-CONST-SETUP-488).
- Metadata defaults and installed defaults disagree (I-CONST-SETUP-130).
- One stored pattern for GSTIN has no end anchor (I-CONST-SETUP-030).
- Uninstall removes dimension fields without checking ownership, and all HSN variant entries whoever added them (I-CONST-SETUP-147, I-CONST-SETUP-148).
- Rounding differs between server printing and browser estimates (I-CONST-SETUP-102, I-CONST-SETUP-491, I-CONST-SETUP-492).

## Open questions

- Which other words does the external title-casing library change (I-CONST-SETUP-056)?
- What happens when a Stock Entry is passed to the tax breakup, whose line type is not named as the lookup expects (I-CONST-SETUP-099)?
- The Expense Claim row removal handler is named for a different table and may never fire (I-CONST-SETUP-475).
- How does the dialog engine combine the fixed and conditional requirement on the cancellation remark (I-CONST-SETUP-505)?

Behaviour that looks unintended and needs a decision before it is copied:

- A category with no format matcher can fail at run time (I-CONST-SETUP-033).
- A missing unit with no mapping row fails instead of defaulting (I-CONST-SETUP-058).
- An unknown month or quarter label with a year fails (I-CONST-SETUP-070).
- An archive without a readable JSON member ends in an error from an unset result (I-CONST-SETUP-066).
- An invalid GSTIN typed in the browser can cause a further failure when a PAN field exists (I-CONST-SETUP-459).
- A timestamp that already carries a zone can fail outside the error handling (I-CONST-SETUP-053).
