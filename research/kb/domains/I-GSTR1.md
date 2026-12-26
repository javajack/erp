# GSTR-1 from books to acknowledgement

## Purpose and scope

This chapter describes the India Compliance implementation at revision `e5fa881547471e1e668e6c1298310ec408e62948`, reviewed on 26 December 2026. It covers the outward return built from sales, document sequences and advance tax movements. A user can prepare books alone, compare them with government records, export selected sections, submit an authenticated summary and optionally create accounting adjustments. Portal observations here describe what the client expects. They do not establish what an external service guarantees.

Keep three representations separate. Books preserve individual invoices where a portal section may contain only a total. A comparison uses one row per comparable key. Filing sends the portal's authenticated summary after a separate check of category totals. The same invoice can also supply an HSN commodity total, an operator total and part of a serial range. Adding all visible rows would double count it. See I-GSTR1-037, I-GSTR1-090, I-GSTR1-134 and I-GSTR1-162.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| GSTR-1 | A single shared form for choosing and displaying a return | Required Company link `company`, registration and year autocompletes `company_gstin` and `year`, period selector `month_or_quarter`. Optional `filing_preference` permits blank, Monthly or Quarterly. | Resolves a log by registration and period. The runtime object `__gst_data` drives the panels. | Singleton with hidden toolbar, no submission, hidden `file_nil_gstr1` initially off. See I-GSTR1-167 and I-GSTR1-168. |
| GST Return Log | Persistent record of one registration, return type and period | Required read-only `return_type`, `return_period` and `gstin` joined in that order with hyphens. Optional Company, frequency, filing status, filing date and acknowledgement. | Owns private File attachments, a table of GSTR Action children and a link to Integration Request through the reference name. | Ordinary read-only form fields, no submission, newest modification first. Logs are flagged `in_create` (made by the application, not from the list), and the list opens showing period, GSTIN and return type (I-GSTR1-280). Hidden generation status, latest and nil checks initially unset or off, hidden noncopying section summary. See I-GSTR1-095 through I-GSTR1-097. |
| GSTIN | Registration shared across periods | Registration identifier, filed-through cutoff and remembered PAN | Public filing sync and filing success can move the cutoff. | A missing record is created Active on lock advancement. See I-GSTR1-111 and I-GSTR1-165. |
| GSTR Import Log | Deferred retrieval of a portal file | Type, registration, period, classification, request identifier and estimated retrieval time | Resolves to a return-specific saver after download. | A token makes the request eligible for polling. See I-GSTR1-120 and I-GSTR1-126 through I-GSTR1-128. |

The return form shows an invitation to generate when the data object is absent, an empty-result panel for an object with no keys and tabs otherwise. Neither schema declares conditional required fields. System Manager, Accounts Manager, Accounts User and Auditor have create, read, write and export on both definitions. The log also grants email, print, report and share to all four. Only the two managers receive deletion rights there. No role receives delete on the singleton. Opening a log in the browser enables POST downloads on the designated attachments and navigation for GSTR1 records. Navigation waits in 200 millisecond intervals for form setup before filling its filters (I-GSTR1-098 and I-GSTR1-099).

## Lifecycle and states

Each log has three independent indicators of progress.

| Dimension | Changes and consequences |
|---|---|
| Generation | A cache hit or successful completion can set Generated. New work sets In Progress. Deferred sections set Queued, a runtime state absent from the schema choices. Either busy state blocks another generation. An escaping worker exception commits Failed and sends its explanation. A handled portal validation failure also commits Failed but the completion callback can then mark the log Generated and latest while returning a books fallback. See I-GSTR1-118, I-GSTR1-141, I-GSTR1-145 and I-GSTR1-173 through I-GSTR1-179. |
| Filing | The initial fallback is Not Filed. Reset and upload requests set Not Filed. Full upload success sets Uploaded. Agreement with the authenticated summary produces Ready to File, disagreement restores Not Filed. An acknowledgement produces Filed. Manual marking can reach Filed without an acknowledgement. See I-GSTR1-153 through I-GSTR1-165 and I-GSTR1-172. |
| Action | Reset, upload and preparation store the reference token, API request identifier and time. An empty child status means pending. The first pending child of the requested type is polled. `IP` remains pending, `P` becomes Processed, `PE` becomes Processed with Errors and `ER` becomes Error. An unknown code can leave an empty status. Force marks all unfinished children Ignored. Filing records a processed child using the acknowledgement. See I-GSTR1-109 and I-GSTR1-151 through I-GSTR1-165. |

The freshness flag is independent of all three. A change to a transaction clears it only on the log of the month in which the transaction is posted. A Quarterly closing month also reads the two earlier months, so its cached books can still be treated as current after a change in one of them, and a form open on the closing month shows no warning (I-GSTR1-282 and I-GSTR1-284).

The log holds books, filed, unfiled and reconciliation detail with matching summaries, plus raw portal data, upload errors and an authenticated summary. Detail writes timestamp the object and invalidate its summary, optionally invalidating reconciliation too. Raw and summary writes bypass that step. Deleting populated filed data cascades through both government copies and their summaries. A blank field stops the cascade. Private files store compact gzip-compressed JSON. A missing File record gives no result, while a missing underlying file also clears the pointer. Updates can overwrite or overlay only top-level keys (I-GSTR1-100 through I-GSTR1-104). Removing or reading an attachment whose File row is gone is tolerated, but updating one fails (I-GSTR1-285).

Public filing sync indexes responses by composite name, taking the last duplicate. It updates an existing GSTR1 log only on a changed acknowledgement, even when another response field changed. It still advances the locked GSTIN cutoff to the greatest filed month end when necessary. Filed GSTR3B rows are saved even on repeat. The shared log machinery can also create one IMS log for all periods (I-GSTR1-108 through I-GSTR1-114).

## Main flows

### Prepare a period

1. Start with the user's default company. Obtain distinct registrations from linked addresses excluding ISD, prepend a qualifying missing default and select the first option. The browser offers descending years through 2017, restricting 2017 to July onward and the current year through the current month. It starts from the previous month's year and normally selects the previous month. Changing filters clears the displayed result. Changing registration or month reloads frequency with a Monthly fallback (I-GSTR1-211 through I-GSTR1-215).
2. Identify the log with the final month padded to two digits followed by the year. The books date helper expects a month name. Use both endpoints of that month, extending back two months for Quarterly when the selected month number is divisible by three. Fetch or insert the log, respecting the busy check. A changed preference or explicit recomputation removes books. A synchronisation request first removes its specified snapshot (I-GSTR1-095, I-GSTR1-169 through I-GSTR1-175).
3. A books-only read can return stored data immediately. Otherwise a complete latest cache requires books and its summary, plus each applicable portal and comparison attachment. Log in only if needed, including checking the first two months at quarter end. An unacknowledged manual filing can trigger a nonthrowing public lookup. Authentication challenges resume the original call after code verification (I-GSTR1-105 through I-GSTR1-108, I-GSTR1-174 through I-GSTR1-177 and I-GSTR1-240).
4. The worker builds books alone if integration is unavailable or comparison is disabled for a nonfiled period. With integration, resolve missing status and frequency. The financial year starts in April and the first applicable quarterly response determines frequency. Propagate preferences across both return types for the year and invalidate changed logs. For a filed period fetch the summary first and derive a distinct section set. For an unfiled period request the fixed list in I-GSTR1-115. A nonempty saved portal copy can be reused regardless of freshness (I-GSTR1-116 through I-GSTR1-119 and I-GSTR1-142 through I-GSTR1-146).
5. Preserve the raw filed payload. Convert section wrappers and signs, save available detail and build books even if some downloads are pending. Immediate results proceed to reconciliation. Overlay aggregate groups for the nonfiled preview, flatten keyed detail into display lists, populate summaries and notify the requesting session. The browser reloads matching results and polls outstanding actions. A stale event for the same registration, month and year restores generation as the primary action (I-GSTR1-141 through I-GSTR1-150 and I-GSTR1-216 through I-GSTR1-219).

### Work with the return on screen

1. Summary tables are collapsible trees. A category link opens its detail view, cell clicks add or remove equality filters and a back arrow returns. Filters from an earlier category stay applied, with the control hidden, when the new category has no filter fields (I-GSTR1-276 through I-GSTR1-278 and I-GSTR1-277).
2. Each tab has its own title and, except reconciliation and errors, shows how old its data is (I-GSTR1-279).
3. The filing preference is filled from the period log, or Monthly, once month, year and registration are all set. The ledger balance above the data is read for the same date window as the books (I-GSTR1-224, I-GSTR1-286 and I-GSTR1-288).

### Build the books

1. Select submitted, in-scope invoice items in descending posting date, invoice name and item code order. Apply supplied company, registration and inclusive dates. Join the original invoice and refund totals where present. Settle monetary columns before grouping for any section (I-GSTR1-001 through I-GSTR1-010).
2. Reset cached predicates per row. A return or debit flag makes a note. A registered domestic buyer needs a billing GSTIN. Export requires overseas category and supply to `96-Other Countries`. A present supply prefix different from the seller prefix indicates interstate supply. Respect an existing subtype. Otherwise test operator reverse charge, registered invoice, large consumer, export, other consumer, nil group, registered note, unregistered note and operator sale in sequence. The first match wins. Assign the separate operator classification independently (I-GSTR1-011 through I-GSTR1-019).
3. Group document sections by subtype, invoice and floating rate. Keep the first item's header, one item per rate and the invoice face value separately. Nil groups keep invoice splits by treatment and recipient geography. Other consumer supplies retain invoice detail by place and rate. Operator rows group further by operator GSTIN. Retain HSN candidates even when all five money columns are zero and other work is skipped. Add advances and issued ranges only when populated (I-GSTR1-036 through I-GSTR1-049).
4. Apply quarterly rules before attaching rounding losses. In the first two months keep ordinary, reverse-charge, deemed-export and both SEZ registered sale groups plus registered notes. Drop HSN and serial ranges. Move other detail to the excluded list with its subtype. At quarter end read the previous two months' filed keys. This creates a missing log and runs a full generation for a month that has no filed attachment, which can recompute books and call the portal. The implementation retains invoice keys found in that set and moves **absent** keys to `already_included_docs_for_quarterly` (I-GSTR1-050 through I-GSTR1-053).

### Reconcile, upload and file

1. For other consumer, nil and both advance sections, sum numeric fields selected from the first books row except rate and face value. Compare to the first government row per key. Clear old placeholders and statuses. Provide blank shipping metadata for exports when omitted. For document ranges count drafts as cancellations on a copy (I-GSTR1-134 through I-GSTR1-137).
2. Compare numeric differences rounded to two places, plus buyer registration, supply location and stringified shipping details. Record missing sides before evaluating mismatch. Keep only exceptions, with both source rows. Before filing, mark book rows Uploaded, Not Uploaded or Mismatch and insert zeroed Missing in Books placeholders for government-only keys. Filed comparisons skip those annotations (I-GSTR1-138 through I-GSTR1-140).
3. Confirm any draft ranges. Rebuild the upload on the server from book aggregates, omitting matching uploads by default and requesting deletion of missing records. The period log and its stored books must already exist. Nil, HSN, document-range and quarterly side sections are not filtered by upload status (I-GSTR1-208 and I-GSTR1-293). Reset is a separate confirmed action that clears saved portal detail on success. Successful upload copies books and summary to the unfiled fields and empties reconciliation. Partial success preserves rejected rows for correction (I-GSTR1-153 through I-GSTR1-158, I-GSTR1-180, I-GSTR1-209 and I-GSTR1-241 through I-GSTR1-242).
4. Request filing preparation. A nil request or `RET00003` triggers immediate comparison. Other requests wait until polling leaves `IP`. Read the authenticated summary, update the nil indicator, store the successful payload and compare parent categories exactly. Ignore amendment and quarterly side rows in books. Compare only taxable value for nil, record count for issued documents and the five monetary fields elsewhere. Check for remaining nonzero portal categories too. A difference prevents readiness and identifies affected categories (I-GSTR1-159 through I-GSTR1-163).
5. Present ordinary and amended liabilities separately. Request verification using the remembered PAN or the ten characters after the registration prefix. Obtain the code. The dialog shows a declaration checkbox marked mandatory, but an unticked box is accepted. Send the stored authenticated payload with the PAN and trimmed code separated by a vertical bar. An invalid code permits retry. A stale summary resets readiness and clears the authenticated payload. Success stores the PAN, filing date and acknowledgement, updates the cutoff and offers journal suggestions (I-GSTR1-164 through I-GSTR1-166 and I-GSTR1-236 through I-GSTR1-239).
6. Manual marking first checks the public listing, even with force. A missing listing needs a forced retry. Undo is possible only without an acknowledgement. The browser in effect always sends `force`, so unfinished actions on the log are ignored (I-GSTR1-233). Lock the log and registration. Clear filed data and freshness for a previously filed return and set Not Filed. Only when the cutoff equals this month end restore it to the greatest earlier filed month end or clear it if none exists (I-GSTR1-172, I-GSTR1-182, I-GSTR1-183 and I-GSTR1-233).

## Calculations

### Invoice value and rounding

For each item, add central, state and integrated rates. Combine ordinary and non-ad valorem cess. Gross is taxable value plus the three GST amounts plus both cess amounts. The threshold calculation separately chooses the nonzero base rounded invoice total or the base grand total. Subtract grouped base refund tax after discount. For a linked note the joined refund used for **both** invoice comparisons comes from the current invoice (I-GSTR1-003 and I-GSTR1-004).

For each invoice and floating rate settle taxable value, integrated tax, central tax, state tax and combined cess independently.

1. Treat false weights as zero. Sum the raw signed amounts for a column and round the sum to two places. Record the raw sum less the rounded target as that group's loss.
2. Walk the items in query order. Until the last nonzero weight, round the cumulative signed sum to two places. At that weight use the group target instead. Allocate the rounded difference from the preceding cumulative target, starting at zero. Later rows receive zero. An all-zero group uses the last position.
3. Recalculate item tax from the four settled tax columns, then gross from taxable plus tax, rounding each total to two places. Sum rate lines into invoice totals with two-place rounding at each level. A distinct invoice/HSN/rate/treatment/unit reduction uses nine places for quantity on each addition. The final HSN books summary uses two places even for quantity.
4. Sum signed losses per field and report them under invoice field names at configured currency precision, defaulting to two places. The shared number converter strips commas, converts invalid input to zero and honours the System Settings rounding mode. Legacy ties at nonzero precision go toward positive infinity. The modern banker's algorithm tests a floating-point tolerance around the halfway point. Commercial rounding handles high magnitudes with decimal quantisation. Follow I-GSTR1-005 through I-GSTR1-010, I-GSTR1-040, I-GSTR1-043 and I-GSTR1-049 for the exact order and tie conditions.

### Advances

Read uncancelled Payment Entry movements on configured output accounts for the company, inclusive dates and optional registration. Use positive account-currency credits for receipts and positive debits for adjustments. Split out the configured cess match. Only the configured cess account counts as cess; a non-ad valorem cess account is added into the tax amount. A company without an Output account row cannot generate books at all. For a receipt, subtract only included base tax from base paid amount. For an adjustment, multiply allocated amount by the source exchange rate on a receipt and the target rate otherwise. Group receipts by payment and adjustments by referenced detail (I-GSTR1-033 through I-GSTR1-035).

Compute percentage as 100 times non-cess tax divided by taxable value, rounding to the nearest integer with even ties. There is no zero-divisor fallback. Keep receipts positive in direction and negate adjustments. Advance amounts are not rounded and are outside the recorded rounding difference. Matching seller and supply prefixes split signed tax equally between central and state without further rounding. Otherwise allocate it entirely to integrated tax. Place and floating rate identify each group. Portal output reverses the adjustment sign again (I-GSTR1-047, I-GSTR1-048 and I-GSTR1-075 through I-GSTR1-076).

### Issued serial ranges

Include all statuses from the scoped sales, eligible unregistered reverse-charge purchases, subcontractor dispatches and returned subcontracting receipts. Within each source, order by name, moving length-changing amendments and subsequent linked amendments behind ordinary names. Assign the first applicable exclusion for invalid number, opening, same registration or outside scope. Classify remaining records by nature. A sale flagged both ways is a credit for serial reporting, while the books transaction label favours debit (I-GSTR1-026 through I-GSTR1-030 and I-GSTR1-036).

Compare adjacent names within their nature by concatenating letter runs and digit runs separately. Letters and digit lengths must agree. Strip common ending digits while preserving at least one digit. Require the next remaining integer to exceed the preceding by exactly one. Keep first and last names and status counts. Total issued includes drafts, submitted and cancelled documents. The books net is submissions. For filing add drafts to cancellations and subtract that count from total. The successive-name test can join names that are not truly consecutive, such as names differing only in a month. The first range wins on duplicate nature and first serial (I-GSTR1-031, I-GSTR1-032, I-GSTR1-046 and I-GSTR1-081 through I-GSTR1-083).

## Ledger postings

Generation, comparison, filing and unfiling do not themselves book tax. After qualifying filing responses the browser offers the rounding proposal first and waits for its dialog to close or be skipped before asking for reverse charge. Journal creation requires the user's choice. The date defaults to the period end and automatic submission starts enabled. The journal's server remark refers to reverse charge even for a rounding proposal (I-GSTR1-184 through I-GSTR1-186, I-GSTR1-225 through I-GSTR1-227).

| Operation | Debit | Credit | Basis and reversal |
|---|---|---|---|
| Rounding Journal Entry | Each configured output tax account with positive residual. Round Off for a negative net. | Each output account with negative residual. Round Off for a positive net. | Use absolute residuals in account currency. Ignore taxable loss, zero amounts and missing accounts. Use the first available cess account, ordinary before non-ad valorem. Balance only included rows. Cancellation follows I-GSTR1-250. |
| Sales reverse-charge Journal Entry | Account head for a positive tested tax amount | Account head for a negative tested tax amount | Use the grouped sum or sum of negated amounts respectively in account currency. The unselected side is null. The proposal supplies no independent balancing line. Cancellation follows I-GSTR1-250. |
| Submitted Journal Entry | Validated debit amounts | Validated credit amounts | Round account amounts, multiply by exchange rate and round to company precision. Process and post through ERPNext's payment and general ledger routines. A saved draft has no submission posting. A closed accounting period, a disabled account or a frozen or period-closed date refuses the posting. See I-GSTR1-247 through I-GSTR1-249. |
| Journal cancellation | Original credits | Original debits | Swap all three currency representations. With an ordinary full cancellation, mutable ledgers mark original and reverse rows cancelled and retain the original date. Immutable ledgers keep the originals and post active reversals on cancellation day by default. Closed, frozen or period-closed dates refuse cancellation. See I-GSTR1-250. |

The reverse-charge suggestion checks whether sales reverse-charge accounts exist for the selected company. Its actual tax query uses submitted reverse-charge sales in the date window with a populated GST tax type. It omits company, GSTIN and membership in that account list. The liability display instead filters by company, GSTIN, period and configured output accounts. It computes credits less debits, combining both cess accounts, with no explicit cancellation predicate (I-GSTR1-184, I-GSTR1-187 and I-GSTR1-224).

## Validations by document

- **GSTR-1.** Respect the four required selectors. Return-period conversion checks for a six-character period and quarterly lookup rejects a month outside the calendar. Company-specific access checks resolve the registration to a company and test read rights for the specified reference type. A blank registration bypasses that lookup. The all-registration sentinel requires a company argument or bound company. Electronic verification additionally requires return write permission. Exports require export rights (I-GSTR1-107, I-GSTR1-121, I-GSTR1-143, I-GSTR1-167 and I-GSTR1-191 through I-GSTR1-192).
- **GST Return Log.** Actions require registration access and log write permission. The busy guard precedes snapshot deletion. An unfinished child blocks another action unless forced. An empty upload exits and a nonempty payload without a recognised section produces a warning. Presence of a recognised key suffices. Acknowledged filings cannot be undone even with force (I-GSTR1-151, I-GSTR1-155, I-GSTR1-173 and I-GSTR1-180 through I-GSTR1-183).
- **Sales Invoice and Payment Entry.** Submission and pre-cancellation call the cutoff guard through the transaction overrides. Taxed customer payments stop scanning at the first qualifying nonzero GST tax. Submitted sales also check relevant shipping changes. A scope change requires cancellation and amendment. Electronic invoice or waybill links can block address or place changes. When restrictions apply, a date on or before an existing cutoff requires Administrator or the configured role. Permitted actions invalidate the posting month's log and broadcast staleness. Permitted backdating within the restricted interval also records a comment (I-GSTR1-113 and I-GSTR1-251 through I-GSTR1-253).
- **Journal Entry.** Creation permission gates suggestions and saving. Missing output or round-off setup can suppress the rounding suggestion. Reject a foreign account outside multi-currency mode, an ordinary zero line, a line with both sides or an unbalanced ordinary submission. A single processed posting row also fails (I-GSTR1-185, I-GSTR1-186 and I-GSTR1-247 through I-GSTR1-249).
- **Books generation.** It needs an Output account row for the company (I-GSTR1-047). Operator sales require read access to Supplier and buyer name lookups require read access to the party type (I-GSTR1-044 and I-GSTR1-045).
- **Portal data.** A download needs the log's company GSTIN. A bad filing date stops the whole acknowledgement batch, an empty queued payload is refused and so is a downloaded file whose hash differs. An unknown numeric document nature code or a missing first serial makes reading document ranges fail (I-GSTR1-081, I-GSTR1-110, I-GSTR1-115, I-GSTR1-119 and I-GSTR1-309).
- **Browser and conversion checks.** A PAN must have five letters, four digits and a final letter after trimming and uppercasing the validation copy. The original value is sent. Verification code and acknowledgement become required after the request. Empty section selections stop browser downloads. Consumer and advance supply classification needs the seller GSTIN. The JSON export loop skips HSN before its legacy missing-code rejection can run (I-GSTR1-059, I-GSTR1-208, I-GSTR1-231, I-GSTR1-232 and I-GSTR1-236 through I-GSTR1-238).

## Configuration switches

| Setting | Effect | Rule IDs |
|---|---|---|
| GST Settings `enable_api`, `api_secret`, site `ic_api_secret`, `sandbox_mode` | General API access needs its switch and a secret. Sandbox prevents live Returns use. The browser accepts the boot indicator `ic_api_enabled_from_conf` in place of a configured secret. | I-GSTR1-105, I-GSTR1-174, I-GSTR1-211, I-GSTR1-256 |
| GST Settings `enable_gstr_1_api` and `credentials` | Require the return switch and a matching registration's Returns credential for server comparison. The browser switch alone does not test that row. | I-GSTR1-105, I-GSTR1-211 |
| GST Settings `compare_unfiled_data` | Include the unfiled snapshot in cache and authentication decisions. Generation requests it for a nonfiled period when the setting equals one. | I-GSTR1-106, I-GSTR1-107, I-GSTR1-142 |
| GST Settings `keep_gst_login_till_api_access_ends` | Allow scheduled renewal outside the usual daytime hours. | I-GSTR1-125 |
| GST Settings `restrict_changes_after_gstr_1`, `role_allowed_to_modify` | Enforce the filing cutoff and allow the named role to override it. | I-GSTR1-113 |
| GST Settings `enable_sales_through_ecommerce_operators` | Show operator sales in the invoice overview. | I-GSTR1-024 |
| GST Settings `gst_uom_map` | Prefer a configured unit translation to built-in code and description matching. | I-GSTR1-021 |
| GST Settings `gst_accounts`, `enable_reverse_charge_in_sales` | Use the first matching company and type. The reverse-charge suggestion suppresses missing-account errors regardless of the sales switch. | I-GSTR1-047, I-GSTR1-184, I-GSTR1-185, I-GSTR1-187 |
| System Settings `rounding_method` and default `currency_precision` | Select tie handling and precision for accumulated residuals respectively. | I-GSTR1-005, I-GSTR1-006, I-GSTR1-049 |
| User default `gstr1_download_sections` | Share the saved selection between government Excel and JSON dialogs. | I-GSTR1-191, I-GSTR1-230 |
| Accounts Settings `merge_similar_account_heads`, `use_legacy_budget_controller`, `enable_immutable_ledger` | Control ledger merging, budget validation path and cancellation treatment. | I-GSTR1-249, I-GSTR1-250 |

## Scheduled and background work

The application hooks have two direct scheduled targets in this package. Both are in `india_compliance.gst_india.utils.gstr_utils`. The transaction paths above enter indirectly through overrides.

1. Every ten minutes `auto_refresh_authtoken`, which does nothing when the API is not enabled or sandbox mode is on, considers distinct registrations with Returns tokens expiring from now inclusive to sixty minutes ahead exclusive. Normally hours 08 through 19 qualify. The final check skips expiry at or before now. Reset only the matching old credential after failed authorisation. Clear cached settings on changes, log per-registration failures and commit per registration outside tests The renewal posts `REFRESHTOKEN` and stores the new token, expiry and session key. A failure that does not clear the token is retried on the next run (I-GSTR1-125, I-GSTR1-254 through I-GSTR1-256 and I-GSTR1-308).
2. Every five minutes `download_queued_request` selects token-bearing import logs and queues a long worker per log with a deduplicating job identifier. Estimated time does not delay selection. Stop the scheduled job when empty and reactivate it on token registration. A pending response keeps the request. No documents records absence. Other error types returned in a reply delete the log. An exception raised during download or saving also asks for deletion, but the job's rollback undoes it, so the row is polled again. A missing or refused login still clears the stored token. Success clears the request token and calls the saver. Downloaded files are hash-checked, decrypted and merged, adding numbers that share a key. The IMS client recognises only the queued reply and treats a no-documents reply as a file list. Filed GSTR1 appends raw and converted data, while unfiled appends converted data. A section callback can already mark generation complete (I-GSTR1-119, I-GSTR1-120, I-GSTR1-126 through I-GSTR1-128 and I-GSTR1-309 through I-GSTR1-311).

The generation worker uses the long queue. Public filing-list processing waits for commit. Result alerts use a long worker and can link directly to Integration Request. Browser polling runs independently at delays of 2, 3, 15, 30, 60, 120, 300, 600 and 720 seconds. A resume starts immediately. The retry comparison permits an index beyond the final defined delay. A missing response status can leave controls disabled (I-GSTR1-108, I-GSTR1-129, I-GSTR1-177 through I-GSTR1-179 and I-GSTR1-244 through I-GSTR1-246).

## Callable methods

The controller module is `india_compliance.gst_india.doctype.gstr_1.gstr_1`. Its first four methods run on the form document. Exports use the adjacent `gstr_1_export` module. Authentication uses `india_compliance.gst_india.utils.gstr_utils`.

| Module | Method | Purpose | Rule IDs |
|---|---|---|---|
| Controller | `GSTR1.recompute_books` | Invalidate books and request generation. | I-GSTR1-170 |
| Controller | `GSTR1.sync_with_gstn` | Refresh a specified portal snapshot and rebuild books. | I-GSTR1-171 |
| Controller | `GSTR1.mark_as_filed` | Check the public listing, optionally override it, advance the cutoff and regenerate. | I-GSTR1-172 |
| Controller | `GSTR1.generate_gstr1` | Resolve the log, serve cached files, issue an authentication challenge or start work. | I-GSTR1-173–I-GSTR1-177 |
| Controller | `perform_gstr1_action` | Dispatch a log action. Upload replaces caller data with server-built JSON. | I-GSTR1-151–I-GSTR1-166, I-GSTR1-180 |
| Controller | `check_action_status` | Poll the action processor and attach the current return selectors. | I-GSTR1-181 |
| Controller | `mark_as_unfiled` | Reverse a provisional filing and recalculate the registration cutoff if needed. | I-GSTR1-182–I-GSTR1-183 |
| Controller | `get_journal_entries` | Suggest a reverse-charge journal. | I-GSTR1-184 |
| Controller | `get_gst_and_round_off_accounts` | Look up output and rounding accounts and propose the period end. | I-GSTR1-185 |
| Controller | `make_journal_entry` | Save the requested journal and optionally submit it. | I-GSTR1-186 |
| Controller | `get_net_gst_liability` | Read output balances from the ledger. | I-GSTR1-187 |
| Controller | `get_filing_preference_from_log` | Read the existing log frequency without creating a record. | I-GSTR1-188 |
| Exports | `set_section_preference` | Store the user's section selection, without validating names or checking company access. | I-GSTR1-191, I-GSTR1-295 |
| Exports | `download_filed_as_excel` | Produce a government workbook from filed detail if linked, otherwise books. | I-GSTR1-192–I-GSTR1-199 |
| Exports | `download_books_as_excel` | Export local invoice and supporting schedules. | I-GSTR1-200–I-GSTR1-201 |
| Exports | `download_reconcile_as_excel` | Export summary and paired exception sheets. | I-GSTR1-202–I-GSTR1-206 |
| Exports | `get_gstr_1_json` | Create a filtered portal payload and filename. | I-GSTR1-207–I-GSTR1-210 |
| Authentication | `request_otp` | Start Returns login for a registration. Accepts any allowed request method. | I-GSTR1-121–I-GSTR1-122, I-GSTR1-307 |
| Authentication | `authenticate_otp` | Submit a login code and store the session. | I-GSTR1-123, I-GSTR1-255–I-GSTR1-256, I-GSTR1-305 |
| Authentication | `generate_evc_otp` | Request the filing verification code for the PAN and form. | I-GSTR1-124, I-GSTR1-307 |

The action argument resolves a method on the log. The browser uses `reset_gstr1`, `upload_gstr1`, `proceed_to_file_gstr1` and `file_gstr1`. It also retrieves liabilities through `get_amendment_data`. Status requests construct the processing method name from the action. The two entry points check GST Return Log write permission and the registration's company access (I-GSTR1-151 through I-GSTR1-166, I-GSTR1-180 and I-GSTR1-181).

## India-specific behaviour

Large consumer treatment requires interstate supply and an absolute amount **strictly greater** than 250,000 through 31 July 2024 or 100,000 thereafter. The final limit continues beyond 31 March 2099. A linked note uses the larger magnitude of its own and the original comparison totals. Smaller domestic notes can join other consumer totals. Nil-rated, exempt or non-GST nonexports follow the special treatment path, except for operator reverse charge. Deemed export takes precedence over SEZ for registered classification. SEZ and overseas groups distinguish payment of tax. Operator collection under section 52 and operator payment under section 9(5) have different liability treatment (I-GSTR1-012 through I-GSTR1-019 and I-GSTR1-090).

Large consumer and large unregistered note tests require an interstate supply (I-GSTR1-013). An empty code at login whose new request is neither accepted nor refused ends in an unexplained error (I-GSTR1-305).

From 1 May 2025 the HSN summary separates registered nonexport buyers from everyone else. Earlier dates use one bucket unless the split was explicitly selected. Service codes starting with 99 have zero quantity and the other-unit designation in books. On output the service exception sends `NA` for a hyphenated unit. Limit a trimmed HSN description to 30 characters and remove trailing whitespace again (I-GSTR1-020, I-GSTR1-021 and I-GSTR1-084 through I-GSTR1-086).

### Portal sections

The projection rules in the final column list individual field correspondences. Inbound dates are day, month and four-digit year separated by hyphens. Internal dates put year first. Group headers come from the first record on output. Retain zero and false when pruning empty dictionary values. A dictionary emptied only by recursion does not trigger a second pruning pass. The general government mapper has separate defaulting, place and accumulation behaviour (I-GSTR1-054 through I-GSTR1-061 and I-GSTR1-092 through I-GSTR1-094).

| Portal key | Shape and interpretation | Rules |
|---|---|---|
| `b2b` | Buyer `ctin` owns `inv`. Number wrapped tax items from one. Choose `SEWP`, `SEWOP` or `DE` before ordinary reverse-charge classification. | I-GSTR1-062 through I-GSTR1-064, I-GSTR1-258 |
| `b2cl` | Place `pos` owns `inv`. Use wrapped items with taxable, integrated and cess amounts. | I-GSTR1-065, I-GSTR1-066, I-GSTR1-259 |
| `b2cs` | Flat place and rate totals. Matching seller and supply codes produce `INTRA`, otherwise `INTER`. | I-GSTR1-067, I-GSTR1-068, I-GSTR1-260 |
| `cdnr`, `cdnur` | Registered buyers own `nt` lists. Unregistered notes are flat. A credit negates face and item amounts on import. Send absolute amounts and omit the place for export notes. | I-GSTR1-069 through I-GSTR1-072, I-GSTR1-261, I-GSTR1-262 |
| `exp` | Group `inv` by `exp_typ` using `WPAY` or `WOPAY`. Preserve shipping details and use flat tax items. | I-GSTR1-073, I-GSTR1-074, I-GSTR1-264 |
| `at`, `txpd` | Place groups own flat `itms`. Repeated inbound place and rate replace the earlier single-row list. | I-GSTR1-075, I-GSTR1-076, I-GSTR1-257, I-GSTR1-303 |
| `nil` | The `inv` list separates interstate registered and unregistered (`INTRB2B`, `INTRB2C`) and intrastate registered and unregistered (`INTRAB2B`, `INTRAB2C`). Skip all-zero treatments on input. | I-GSTR1-077, I-GSTR1-078, I-GSTR1-266 |
| `supeco` | `clttx` holds collection and `paytx` payment. Round net supply only. | I-GSTR1-079, I-GSTR1-080, I-GSTR1-267 |
| `doc_issue` | Group serial ranges in `doc_det` by nature number `doc_num`. Number entries in `docs` independently within each nature. | I-GSTR1-081 through I-GSTR1-083, I-GSTR1-263 |
| `hsn` | The old `data` and split `hsn_b2b`, `hsn_b2c` buckets have independent row numbers. | I-GSTR1-084 through I-GSTR1-086, I-GSTR1-265 |
| `sec_sum` | Inbound overview. Missing required export or operator breakdowns invalidate the whole mapped summary. | I-GSTR1-088 through I-GSTR1-091 and I-GSTR1-268 through I-GSTR1-270 |

When advance rows are written, all rows of one place share the first row's header, so a later row's differential, delete marker and errors are lost (I-GSTR1-303). The upload error report cannot show rejected document ranges or operator rows, nor errors sent on individual invoices (I-GSTR1-302). Customer names are looked up once per section read and stored on the rows (I-GSTR1-306). The general mapper turns a numeric state into number and name, and any other place string back into its number (I-GSTR1-304).

### Location and unit reference

The following lookup values preserve leading zeros and the implementation's spellings. A recognised place expands to its code and name separated by a hyphen. The section reader preserves an unknown number. For units, check the configured mapping first, then the uppercased code or description and finally `OTH` (I-GSTR1-021, I-GSTR1-058 and I-GSTR1-086).

| Code | Supply location | Code | Supply location | Code | Supply location |
|---|---|---|---|---|---|
| `01` | Jammu and Kashmir | `14` | Manipur | `29` | Karnataka |
| `02` | Himachal Pradesh | `15` | Mizoram | `30` | Goa |
| `03` | Punjab | `16` | Tripura | `31` | Lakshadweep Islands |
| `04` | Chandigarh | `17` | Meghalaya | `32` | Kerala |
| `05` | Uttarakhand | `18` | Assam | `33` | Tamil Nadu |
| `06` | Haryana | `19` | West Bengal | `34` | Puducherry |
| `07` | Delhi | `20` | Jharkhand | `35` | Andaman and Nicobar Islands |
| `08` | Rajasthan | `21` | Odisha | `36` | Telangana |
| `09` | Uttar Pradesh | `22` | Chhattisgarh | `37` | Andhra Pradesh |
| `10` | Bihar | `23` | Madhya Pradesh | `38` | Ladakh |
| `11` | Sikkim | `24` | Gujarat | `96` | Other Countries |
| `12` | Arunachal Pradesh | `26` | Dadra and Nagar Haveli and Daman and Diu | `97` | Other Territory |
| `13` | Nagaland | `27` | Maharashtra |  |  |

| Code | Unit | Code | Unit | Code | Unit |
|---|---|---|---|---|---|
| `BAG` | BAGS | `GGK` | GREAT GROSS | `PRS` | PAIRS |
| `BAL` | BALE | `GMS` | GRAMMES | `QTL` | QUINTAL |
| `BDL` | BUNDLES | `GRS` | GROSS | `ROL` | ROLLS |
| `BKL` | BUCKLES | `GYD` | GROSS YARDS | `SET` | SETS |
| `BOU` | BILLION OF UNITS | `KGS` | KILOGRAMS | `SQF` | SQUARE FEET |
| `BOX` | BOX | `KLR` | KILOLITRE | `SQM` | SQUARE METERS |
| `BTL` | BOTTLES | `KME` | KILOMETRE | `SQY` | SQUARE YARDS |
| `BUN` | BUNCHES | `LTR` | LITRES | `TBS` | TABLETS |
| `CAN` | CANS | `MLT` | MILILITRE | `TGM` | TEN GROSS |
| `CBM` | CUBIC METERS | `MTR` | METERS | `THD` | THOUSANDS |
| `CCM` | CUBIC CENTIMETERS | `MTS` | METRIC TON | `TON` | TONNES |
| `CMS` | CENTIMETERS | `NOS` | NUMBERS | `TUB` | TUBES |
| `CTN` | CARTONS | `OTH` | OTHERS | `UGS` | US GALLONS |
| `DOZ` | DOZENS | `PAC` | PACKS | `UNT` | UNITS |
| `DRM` | DRUMS | `PCS` | PIECES | `YDS` | YARDS |

## Reports

The package presents these views inside the return and its exports. The shared filters are company, registration, month, year and filing frequency. The download endpoints use the registration and period to recover stored data.

### Invoice and books views

The invoice overview answers which categories received the selected sales items. It adds settled taxable value and each of the four taxes by subtype and counts distinct invoice numbers. It sums those counts and amounts for each parent, omitting HSN, advances and ranges. For overlap it subtracts the sizes of the three pairwise intersections among nil invoices, operator invoices and all remaining invoices. A number in all three sets is subtracted three times. Category drill-down can match either the primary or the operator subtype (I-GSTR1-022 through I-GSTR1-025).

The books summary answers what the period contributes. Show description, count, taxable value, integrated, central and state taxes and cess. Count distinct populated document numbers within a subtype. Without numbers, count HSN and operator rows individually and use reportable net serial counts for documents. Exclude missing-books placeholders. Add child values to parents, suppress parents without children, blank zero parent counts and round numeric fields to two places. Quarterly side lists omit HSN, documents and operator collection, taking only taxable value for registered reverse charge and operator payment. The liability footer follows the contribution flags. A separate rounding row appears only with a nonzero residual (I-GSTR1-130 through I-GSTR1-133, I-GSTR1-223 and I-GSTR1-228).

Detail shows document identifiers, customer, date, place, rate where applicable and money columns. The exact choices for each tab appear in I-GSTR1-272 through I-GSTR1-275. Filter registered sales and notes by buyer GSTIN, reverse charge and place. Filter exports by port, consumer sales, advances and unregistered notes by place, nil and serial records by type, legacy HSN by code and unit and operator rows by operator GSTIN. All filters must pass. Hide placeholders, hide upload status when filed and link advance receipts to payments and adjustments to sales (I-GSTR1-221, I-GSTR1-222 and I-GSTR1-228).

The books workbook adds sheets for nil, HSN, advances received, advances adjusted and documents when they have rows. It prints the stored detail unchanged: aggregate groups are ignored, adjustment amounts stay negative, excluded ranges stay listed and drafts are not added to cancellations. Operator supplies appear nowhere in it (I-GSTR1-289 through I-GSTR1-292).

Return tabs offer their own actions. The filing tab is a draft summary until the status is Filed, always offers government Excel, offers JSON only while not Filed and shows portal actions only with API access (I-GSTR1-229). Overview rows carry two flags saying whether they count toward the taxable and tax totals (I-GSTR1-281).

### Filing and comparison views

The filing preview falls back to a deep copy of books overlaid with aggregates. When a filed summary is present, use the portal figures. The portal overview separates reported and actual monetary fields using the translations in I-GSTR1-268 through I-GSTR1-270, reconstructs nil taxable value from the three treatments and uses net document count for serials. A parent or child disappears when count plus taxable and all four taxes rounds to zero. Collapse amendments for present parent categories into one liability row. HSN, serials and collection operators contribute neither taxable value nor taxes. Registered reverse charge and operator payment contribute taxable value only. Ready to File focuses the filing preview (I-GSTR1-088 through I-GSTR1-091 and I-GSTR1-268 through I-GSTR1-270, I-GSTR1-218 and I-GSTR1-243).

Reconciliation answers which keys differ from filed or unfiled records. Its summary uses books less portal and includes a negative filed amendment row where available. Detail exposes match status, differing fields and both records. The browser highlights strict inequalities, so presentation can differ from the rounded server check. The error tab separately lists rejected sections with error code and explanation, invoice, buyer registration and place. It has no liability footer (I-GSTR1-135 through I-GSTR1-140, I-GSTR1-149, I-GSTR1-150, I-GSTR1-234 and I-GSTR1-235).

### Downloads

All workbook downloads read only stored files of an existing period log and generate nothing. Missing data ends in an unhandled error. Section names are not checked: unknown ones silently contribute nothing (I-GSTR1-293 and I-GSTR1-294).

| Output | Selection and columns | Computation |
|---|---|---|
| Government Excel | Use the filed pointer if present, otherwise books. Filter by section after processing. Include invoice and buyer identifiers as applicable, notes, shipping, place, rate, taxable value and cess. Supporting sheets add the treatment amounts, advance gross, HSN quantity and values, operator amounts and serial counts. | Expand tax lines, overlay aggregates, remove placeholders and excluded ranges, move drafts to cancellations, scale the differential by 100 and use absolute note and adjustment amounts except type D. Template V2.1 begins May 2025 and V2.0 covers earlier periods. Insert into existing sheets at row five. See I-GSTR1-189 through I-GSTR1-199 and the sheet names in I-GSTR1-271. |
| Books Excel | Single invoice sheet with customer, document, shipping, reverse charge, upload, place, face value and rate amounts. Add populated nil, HSN, receipt, adjustment and range sheets. | Expand rate lines and transfer other consumer document totals into item columns. Omit missing-books rows, totals and a separate operator sheet. See I-GSTR1-200 and I-GSTR1-201. |
| Reconciliation Excel | Overview followed by paired books and portal columns for the relevant invoice, shipping, treatment, amount, quantity and serial fields plus match status. | Taxable difference is books less portal. Tax difference is the sum of the four component differences without further rounding. Omit these two differences on ranges. See I-GSTR1-202 through I-GSTR1-206. |
| Government JSON | Return registration and period with selected portal sections. Apply section filtering after conversion and cleanup. | For status-sensitive sections inspect the first row of each key. Remove matching uploads unless requested. Drop portal-only rows unless deletion is requested, in which case mark the first row `D`. Skip this processing for nil, HSN, serials, quarterly side lists and rounding. See I-GSTR1-207 through I-GSTR1-210. |

The API-enabled JSON endpoint defaults both inclusion and deletion off. The enabled browser starts with deletion on and inclusion off. Disabled integration forces inclusion on and deletion off. The form upload explicitly enables deletion. The browser treats a full section selection as unrestricted and saves the user's choices across formats (I-GSTR1-180 and I-GSTR1-230 through I-GSTR1-232).

The reconciliation workbook uses the last stored comparison without recomparing. Unpaired identity columns come from the portal record, or the books record when the portal has none, and are blank for grouped categories. Paired cells that differ are highlighted in bold red by an exact spreadsheet rule. The documents sheet shows books cancellations without drafts, so a cell can look unequal although the comparison treated it as equal. The quarterly side lists and metadata never reach the upload JSON (I-GSTR1-296 through I-GSTR1-299 and I-GSTR1-301).

## Porting notes

- Preserve insertion order, mutable row identity, distinctions among absent, empty, zero and false values and the point at which keyed objects become lists. Shallow replacement of a nested section can discard older entries. Blank cleanup applies to original dictionary values. Repeated exports must leave source draft counts intact (I-GSTR1-057, I-GSTR1-083, I-GSTR1-102 and I-GSTR1-148).
- Keep the raw-data lock keyed by return type, period and registration. Row locks protect cutoff changes and manual undo. The general busy check and attachment read-modify-write paths do not establish an equivalent lock. A queued callback can set Generated before other sections arrive. Preserve commit boundaries and notification routing when replacing the framework queue (I-GSTR1-104, I-GSTR1-111, I-GSTR1-119 and I-GSTR1-178 through I-GSTR1-183).
- The implementation materialises joined sales rows, copies books for preview, groups by floating rate and can regenerate two prior periods. Government spreadsheet filtering occurs after expansion. Account for these costs when sizing workers. Keep the original sort order for cumulative allocation and the separate first-row assumptions in comparisons (I-GSTR1-001, I-GSTR1-007, I-GSTR1-052, I-GSTR1-134, I-GSTR1-192 and I-GSTR1-218).
- The date helper can convert a missing cutoff to today during comment creation even though the permission guard permitted the change. A numeric zero section count suppresses a filed section request, including nil, while an absent count passes. The filed action mapping omits operator sales. The queued worker has no dispatch entry for GSTR3B. Preserve these distinctions for compatibility (I-GSTR1-113, I-GSTR1-116 and I-GSTR1-127).

- Invalidation is per posting month, which misses the quarter-closing log (I-GSTR1-282). Workbook fill styles are stored on a shared class and carry into later exports in the same server process (I-GSTR1-300).
- The legacy missing-HSN refusal in the JSON export is unreachable (I-GSTR1-208). The login code endpoints are not restricted to non-idempotent request methods (I-GSTR1-307). Do not rely on deleting a failed queued download inside a transaction that is rolled back (I-GSTR1-311).

## Open questions

1. Is the quarter-end movement of absent keys into the already-included list intentional? The observed direction is documented in I-GSTR1-053.
2. Which non-nil values can the portal supply for `isnil`? Section selection tests truthiness, while the saved flag requires equality with `Y` (I-GSTR1-116 and I-GSTR1-118).
3. How should a database with strict grouping interpret a reverse-charge group containing both positive and negative taxes? The sign test reads an ungrouped amount and the result uses a grouped sum (I-GSTR1-184).
4. Should quarterly nil eligibility convert the selected month name to a month number? The browser applies the remainder test to the selector itself. Ordinary month labels do not yield a numeric remainder (I-GSTR1-220).
5. Is losing the delete marker of a later advance row intended (I-GSTR1-303)?
6. A portal login request met while resolving the filing preference appears to be assigned as the preference (I-GSTR1-143). This was read from code, not run.
7. An empty public returns response appears to make filing status lookup and manual marking fail even with force (I-GSTR1-108 and I-GSTR1-172). This was not run.
8. Can the portal answer an IMS file request with a no-documents reply (I-GSTR1-310)?
