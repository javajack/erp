# I-EINV-EWB independent audit

26 December 2026 · Round 1 · India Compliance at `e5fa881547471e1e668e6c1298310ec408e62948`

Of 70 sampled rules, 36 need a correction or additional detail. The 11 high-severity findings affect tax calculations, portal decisions or the records used to establish compliance. The input contained no dispositions.

## Rule verdicts

| Verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 34 | 34 |
| incomplete | 10 | 17 | 2 | 0 | 29 |
| inaccurate | 1 | 3 | 3 | 0 | 7 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 11 | 20 | 5 | 34 | 70 |

Disposition counts are 0 agree and 0 disagree. Function checks are counted separately.

## Recurring issues

- **Rounding and grouping affect the amount.** Rules 225 and 227 give the row formula and rate list but leave out when signed rows combine and how each tax component carries its rounding difference into the next row.
- **A helper can change the outcome.** Rule 259 promises a red alert that bulk mode suppresses. Rule 287 omits which invoice number the match uses. Rule 308 calls transit type optional even though the status determines whether the client clears or requires it.
- **An operation can cross more than one event.** Rule 206 misses the commit boundary, 273 stops before PDF cleanup and 426 combines evidence from two different submitted-document hooks without describing the later status update.
- **Some metadata points to the wrong place.** Rules 037, 140 and 237 assign distinct operations to a single trigger. Rule 406 labels a fixed diagnostic dictionary as a GST Settings dependency. Schema flags in 344 and 357 describe the field definitions. The controller separately enforces conditional requirements.

## Function coverage

Each count includes distinct checks, defaults, transformations, writes and delivery choices. Related field copies in one operation count together. The JSONL notes enumerate the operations and the missing lists identify gaps against only the rule IDs supplied for each function. A gap can overlap a rule finding.

| Function | Compared rules | Found | Missing |
|---|---|---:|---:|
| `EWaybillData.get_extend_validity_data` | 308 | 25 | 13 |
| `log_and_process_e_invoice_generation` | 188, 189, 271, 401 | 16 | 4 |
| `StandardAuth._decrypt_session_key` | 022 | 10 | 1 |
| `update_e_waybill_log_for_extention` | 295, 296 | 21 | 4 |
| `TaxpayerAuthenticate.autheticate_with_otp` | 050, 051 | 14 | 0 |
| `get_and_validate_gstin_status` | 122 | 9 | 1 |
| **Total** | | 95 | 23 |

## High-severity findings

### I-EINV-EWB-206 · Defer portal cancellation (incomplete)

e_invoice.py 693–696 and 734–747 initiate one combined action. The rule misses the commit condition and routing decision in utils/__init__.py 143–163 and 122–140. A rollback must prevent irreversible portal cancellation. The eligibility checks are at e_invoice.py 1271–1279, e_waybill.py 1993–2002 and utils/__init__.py 999–1017.

**Corrected rule**

During invoice cancellation require enabled API access with a settings or site secret and at least one eligible auto-cancellation (linked identifier, feature and auto-cancel enabled, relevant timestamp present and at most one day old). Register one combined action with the document type and name. Run it only after commit, after the response for AJAX when the portal is not busy, otherwise via the queue. A rollback dispatches nothing. The wrapper reports failures against the document.

### I-EINV-EWB-225 · Line value and unit (incomplete)

transaction_data.py 290–322 resets per-tax residuals and can group before computing values. Lines 324–353 and 607–636 show how signed rows can net before taking magnitudes. Lines 523–526 round the magnitude first. The path runs at e_invoice.py 831 and for non-IRN waybills at e_waybill.py 1272–1276. constants/__init__.py 91, 153–199 and utils/__init__.py 1025–1037 support the treatment and unit choices.

**Corrected rule**

For invoices and plain waybills, initialize each tax residual to zero. If grouping is enabled, require matching HSN and effective UOM per item code and group in first-seen order, retaining first-row attributes and summing signed quantities, individually rounded signed line values and tax amounts. Assign sequential group indices. Use absolute quantity rounded on magnitude to three places and absolute line value to two. Allocate only Taxable and Zero-Rated to taxable and the rest to non-taxable, zeroing the other part. Carry index, HSN and treatment, and apply filter 3 to the item name with a three-character minimum and 300-character limit. Use UOM or stock UOM. On the first exact settings match, trim the part of the mapped GST unit before the opening parenthesis. Otherwise try the uppercase code, then the first description matching the uppercased unit, then OTH. Apply tax and document-specific adjustments.

### I-EINV-EWB-227 · Permitted aggregate rates (incomplete)

transaction_data.py 362–379 does more than add rates. For every component it obtains the progressive amount and copies the rate before validating. Lines 390–401 carry signed residuals across rows. constants/__init__.py 15–23 and 1431–1445 confirm the three-rate sum and allowed values. transaction_data.py 639–653 rejects unsupported sums for invoices and non-IRN waybills (e_invoice.py 831, e_waybill.py 1272–1276).

**Corrected rule**

For each invoice or plain waybill line, add each tax component’s previous residual to its signed amount. Round the magnitude to two places and restore the sign. Carry the adjusted amount minus that signed rounded result to the next line for the same component. Store the absolute rounded amount and original rate for each of CGST, SGST, IGST and both cess components. Sum only CGST, SGST and IGST rates individually rounded to three places. Require exact membership in 0, 0.1, 0.25, 1, 1.5, 3, 5, 6, 7.5, 12, 18, 28 or 40 percent. Reject other totals with row, item, rate and master link.

### I-EINV-EWB-229 · Address prerequisites (incomplete)

transaction_data.py 403–440 normalizes state and PIN before presence checks. Lines 442–466 and 529–604 also enforce sanitized lengths, resolve country code and retain GST category. e_waybill.py 1765–1769 converts state to integer. e_invoice.py 1003–1019 selects which party requires a GSTIN. These branches and errors are missing. utils/__init__.py 465–510 and 1085–1116 cover PIN and country errors.

**Corrected rule**

Use PIN 999999 for state 97. Outside India set state to 96 and PIN to 999999. Report the first missing field with the address. Require title, first line, city, PIN and GST state number in order, then address GSTIN when requested. Invoices require it for the company and for a non-overseas party except on self-invoices. For India require six digits with a nonzero start and enforce inclusive prefix ranges only for mapped state names, absent in this projection. Report invalid PINs against the address. Filter title with filter 2 and lines and city with filter 3. Enforce minimum lengths before and after filtering of 3 for title and city and 1 for line one, raising address errors. Limit city to 50 and the title and address lines to 100. Omit a second line shorter than three characters before or after filtering. Return integer PIN, integer state for waybills, GST category and validated uppercase two-character foreign country code. Prefer mapped GSTIN, address GSTIN then URP.

### I-EINV-EWB-245 · Additional invoice addresses (incomplete)

e_invoice.py 1021–1026 clears both additional addresses and returns on self-invoices. The stated independent dispatch and shipping rules at 1028–1046 never run there. utils/__init__.py 594–609 defines foreign by two fields and gates suppression using sandbox or IST date. constants/__init__.py 11 sets the date.

**Corrected rule**

Initialize both extra addresses as absent and skip them for a reverse-charge self-invoice. Otherwise prefer a populated port address only for Overseas with place of supply 96-Other Countries, falling back to shipping address. Load a nonempty destination differing from customer address. In sandbox or from 2099-12-31 IST suppress equal buyer and shipping GSTINs unless shipping is URP. Load a populated dispatch address differing from company address independently.

### I-EINV-EWB-273 · Cancelled waybill state (incomplete)

e_waybill.py 414–439 supplies the log lookup key, reason, dates and transaction changes correctly. The call at 415 also refreshes onload information and schedules cancellation cleanup even without fetch (1027–1035, 1056–1064). Lines 924–955 remove matching attachments and signal deletion. constants/e_waybill.py 63–68 maps the reasons.

**Corrected rule**

Use the old number to update the log as cancelled. Map Duplicate, Order Cancelled, Data Entry Mistake and Others to string codes 1–4. Default remark to reason and use now for code 312, otherwise parse cancelDate day first except for manual cancellation. Update onload information and arrange after-commit deletion of matching waybill PDFs and a document information refresh. Clear the number, set only Sales Invoice status to the supplied value or Cancelled and version the document.

### I-EINV-EWB-280 · Consume scheduled extensions (incomplete)

hooks.py 519 confirms 01:00. e_waybill.py 679 invokes 654–675, selecting only uncancelled scheduled logs expiring from one day ago through now. The rule omits that window. It can consume an entry outside the eight-hour extension limit at 1491–1506. Lines 685–703 support the failure order.

**Corrected rule**

At 01:00 select only uncancelled logs with extension scheduled and validity ending between one day ago and now inclusive. Skip an empty result. Clear each flag before the protected block, decode its JSON and call scheduled extension by reference type and name. Log decode or execution failures with the number and traceback and continue without resetting the flag, even for a bill already beyond the extension window.

### I-EINV-EWB-287 · Match active document (incomplete)

e_waybill.py 858–860 compares against a derived number. Lines 842–851 use the supplier bill number for a non-return Purchase Invoice with a bill number, otherwise the document name. Omitting this choice risks linking the wrong portal record.

**Corrected rule**

Query the direct API for the supplied day in day/month/year format. Match docNo against the populated supplier bill number on a non-return Purchase Invoice, otherwise against document name. Take the first exact match with status ACT. Return false if absent. Copy ewbNo and ewbDate into ewayBillNo and ewayBillDate respectively, persist through the ordinary waybill success path and return true.

### I-EINV-EWB-308 · Extension request (inaccurate)

e_waybill.py 1343–1345 calls 1515–1533. Transit type is never optional for In Transit and is actively cleared for In Movement. Line 1359 sends an empty string when absent. Lines 1491–1513 gate extension by time and transporter. constants/e_waybill.py 77–83 and 126–127 confirm the codes. Lines 1349–1361 use direct integer casts for bill and PIN, a tolerant conversion for distance and a string state code.

**Corrected rule**

Require a linked bill, a time within eight hours either side of expiry inclusive, no assigned transporter other than the company GSTIN and a transport mode. Road requires a vehicle, Ship a vehicle and receipt number, and Rail or Air a receipt number. Clear transit type for In Movement (M). Require Road, Warehouse or Others for In Transit (T), mapped to R, W or O. Reject a falsy remaining distance and, when original distance is truthy, a larger value before integer conversion. Prepare transport, send integer bill number, PIN and converted distance, mapped state string, filtered place up to 50, vehicle, receipt, mode, status and transit code or blank. Map calamity, law and order, transshipment, accident and others to 1, 2, 4, 5 and 99. Use filter 3 for place, remark or fallback reason, and transit address lines. Require at least three characters before and after filtering, otherwise send null. Limit remarks and lines to 100 characters. For T add three filtered address lines and override mode with In Transit.

### I-EINV-EWB-311 · Goods and transport gate (incomplete)

e_waybill.py 1424–1440 correctly tests prefix 99 without quantity but leaves the same-GSTIN exceptions unspecified. Lines 1442–1454 exempt Delivery Note and choose the party field. utils/__init__.py 1537–1543 and 1558–1564 exempt Asset Movement and particular stock entries. transaction_data.py 194–217 defines the transport checks.

**Corrected rule**

Require at least one HSN outside prefix 99, regardless of quantity. Without a transporter ID require a mode, vehicle for Road, vehicle and receipt number for Ship, and receipt number for Rail or Air. Permit equal GSTINs on Delivery Note, Asset Movement and non-return Material Transfer or Material Issue Stock Entries. Otherwise reject a company GSTIN equal to billing GSTIN on sales or supplier GSTIN on other documents.

### I-EINV-EWB-426 · Address edit gate before reassessment (incomplete)

transaction.py 2168–2171 gates the scope comparison on field existence. The cited e_invoice.py 671–684 is a separate on-update hook (hooks.py 237, 276–279), with ignored-validation, IRN, cancellation and unchanged-field exits. The rule omits this reassessment and the remaining validations at transaction.py 2195–2208. gst_settings.py 640–674 also makes the filed-period restriction conditional. See also transaction.py 2129–2132, 2160–2194 and 2211–2225, purchase_invoice.py 104–105 and e_invoice.py 686–690.

**Corrected rule**

When a customer or supplier address changes before update of a submitted GST-validated invoice, copy its GSTIN into the billing or supplier GSTIN field respectively and its category into GST category where those fields exist, defaulting to blank and Unregistered. If the scope flag exists, reject a change of scope even without an address edit. Stop on unchanged address and place. Block changes with a linked waybill or IRN. For sales, block updates through the filed date when restrictions are enabled unless the user is Administrator or has the exempt role. Allowed sales changes invoke return-log freshness handling. Validate supply place, overseas eligibility, sales OIDAR restrictions, configured GSTIN status, category and accounts. Separately after update, skip ignored validations, an IRN, either cancelled status or no relevant change. Reassess and persist status, retaining Failed or Auto-Retry if reassessment yields Pending.

## Evidence and limits

Static review covered all 167 source references in the 70 sampled records and the six listed functions. I checked surrounding callers, helpers, settings, constants and hook registrations where they affected the described behavior. I did not run or import the pinned project or consult the web. The review assesses the implementation at this commit and makes no determination about statutory requirements.

Line numbers refer to files under `sources/india-compliance/india_compliance/`. Unqualified invoice and waybill modules refer to `gst_india/utils/`. The API clients are in `gst_india/api_classes/`. Rule 349 cites through line 739 of `gst_settings.json`, which ends at 738. The relevant fields are present. The incomplete verdict reflects omitted permissions.

The sampled ledger-effect arrays are empty. The reviewed writes affect documents, logs, credentials, caches and attachments. I found no direct general-ledger postings in the sampled ranges.
