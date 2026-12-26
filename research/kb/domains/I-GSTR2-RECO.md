# Inward supplies, purchase reconciliation and invoice management

## Purpose and scope

This chapter describes India Compliance at commit `e5fa881547471e1e668e6c1298310ec408e62948`, reviewed on 26 December 2026. Its subject is the recipient’s side of GST. Each reference such as **I-GSTR2-RECO-011** identifies an entry in the accompanying rule file. The test references are examples of intended behaviour read from the repository. No application code was run.

A supplier can report a bill before the buyer books it, amend it after a match, or leave it out of a later statement. The system keeps one working inward record that can carry evidence from GSTR-2A, GSTR-2B and the Invoice Management System (IMS). The buyer can associate that record with a purchase, make a local reconciliation decision, and separately tell the portal what to do with the invoice. Four questions must be answered independently.

| Question | Authoritative data | Rules |
|---|---|---|
| What did the supplier report? | The downloaded document, children, source flags and retained statement file | I-GSTR2-RECO-010–I-GSTR2-RECO-014, I-GSTR2-RECO-047–I-GSTR2-RECO-050, I-GSTR2-RECO-257 |
| Which purchase does it correspond to? | Inward match status and dynamic book link | I-GSTR2-RECO-118–I-GSTR2-RECO-121, I-GSTR2-RECO-142–I-GSTR2-RECO-152 |
| What has been decided? | Local action, book reconciliation status, IMS decision, previous portal action and declaration flag | I-GSTR2-RECO-091, I-GSTR2-RECO-100–I-GSTR2-RECO-102, I-GSTR2-RECO-182–I-GSTR2-RECO-183 |
| In which month will the books claim input tax credit (ITC)? | Book claim period, filing history and decision context | I-GSTR2-RECO-021–I-GSTR2-RECO-033 |

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| GST Inward Supply | The working supplier document or flat tax record | Recipient and supplier GSTINs, section, type, bill, periods, tax, filing, credit and amendment data | Company, items and dynamic target by type and name | Random hash name, tracked changes, ordinary non-submittable document. Separate source, match, filing, IMS and declaration indicators. I-GSTR2-RECO-001–I-GSTR2-RECO-003 |
| GST Inward Supply Item | A reported rate and amount breakdown | Integer item number, floating rate, taxable value and four tax heads | Child of the inward record through `items` | Child table, no independent permissions or submission. I-GSTR2-RECO-004, I-GSTR2-RECO-058 |
| GST Invoice Management System | Interactive portal review | Company, company GSTIN and claim month | Combines inward data with Purchase Invoice and the registration’s IMS log | Singleton without submission. Ordinary save disabled in the browser. I-GSTR2-RECO-005–I-GSTR2-RECO-006, I-GSTR2-RECO-220 |
| Purchase Reconciliation Tool | Interactive matching and exception review | Company, GSTIN, period, date bounds, return selection and ignored toggle | Queries inward records and all three book types | Singleton without submission. A scheduled run builds an in-memory instance. I-GSTR2-RECO-005–I-GSTR2-RECO-006, I-GSTR2-RECO-170, I-GSTR2-RECO-200 |
| Purchase Invoice | Supplier invoice or return, including older distributor bookings | Supplier, bill coordinates, posting date, tax items, claim period and status | Can be linked directly and can also supply an import entry’s party | Submitted records in scope are candidates. I-GSTR2-RECO-132–I-GSTR2-RECO-134, I-GSTR2-RECO-217 |
| Bill of Entry | Import booking | Entry number and date, posting date, taxable total, item taxes and claim period | Entry items reference purchase invoices | Submitted entries are grouped once per entry. I-GSTR2-RECO-135–I-GSTR2-RECO-136 |
| ISD Recipient Invoice | Distributed credit or credit note | Distribution reference or external number, party registration, posting date and distributed taxes | ISD Source Item children | Draft validation initializes status. Submitted rows enter matching. I-GSTR2-RECO-137–I-GSTR2-RECO-138, I-GSTR2-RECO-217 |
| GST Return Log and GSTR Action | Return file, filing evidence and portal requests | Type, month, registration, acknowledgement, filing preference, token, request ID and status | IMS uses period ALL. A request ID leads to Integration Request data | Unresolved actions block another send. I-GSTR2-RECO-039, I-GSTR2-RECO-099, I-GSTR2-RECO-109–I-GSTR2-RECO-115, I-GSTR2-RECO-257–I-GSTR2-RECO-258 |
| GSTR Import Log | History of an attempted import | Return type, recipient, period, optional class, empty flag, retry and repeat-download flags | Drives missing-data alerts and queued fetches | A populated request ID activates polling. I-GSTR2-RECO-190–I-GSTR2-RECO-192, I-GSTR2-RECO-256 |

### Stored field contract

The inward header has no mandatory field or conditional mandatory expression in its definition. The field list below excludes layout elements. Blank is permitted on the document, supply, original type, classification, availability and match selectors. See I-GSTR2-RECO-001–I-GSTR2-RECO-004 for naming, permitted choices, rights and child structure.

| Group | Stored fields and interpretation |
|---|---|
| Parties and identity | `company` links Company. `company_gstin`, `supplier_name`, `supplier_gstin`, `bill_no` and `place_of_supply` are text. `bill_date` is a date. `doc_type`, `supply_type` and `classification` select document kind, supply treatment and section. |
| Value | `document_value`, `taxable_value`, `igst`, `cgst`, `sgst` and `cess` are floats. `diffprcnt` and `port_code` are data fields. `is_reverse_charge` is a check. The optional child table carries `item_number`, `rate`, `taxable_value`, `igst`, `cgst`, `sgst` and `cess`. |
| Filing and provenance | `sup_return_period` and `return_period_2b` store separate months. `gstr_1_filing_date`, `registration_cancel_date` and `gen_date_2b` are dates. `gstr_1_filled` and `gstr_3b_filled` are checks. `irn_source`, `irn_number` and `irn_gen_date` describe the invoice reference. |
| Credit and amendment | `itc_availability` and `reason_itc_unavailability` describe credit. `is_amended`, `amendment_type`, `other_return_period`, `original_doc_type`, `original_bill_no` and `original_bill_date` describe the predecessor. |
| Local reconciliation | `action` defaults to No Action. `match_status` is independent. `link_doctype` links DocType and controls the indexed dynamic `link_name`. |
| Read-only IMS and source data | `ims_action`, `is_pending_action_allowed`, `is_supplier_return_filed`, `supplier_return_form`, `itc_reduction_required`, `is_itc_reduction_blocked`, `declared_igst`, `declared_cgst`, `declared_sgst`, `declared_cess`, `remarks` and `is_remarks_blocked` are read-only. `previous_action`, `previous_ims_action`, `is_downloaded_from_ims`, `is_downloaded_from_2a`, `is_downloaded_from_2b` and `is_declaration_pending_upload` are also hidden. All header checks default off. |

The supplier name is the title. Search uses bill date, supplier name, number and document value. The forms use creation time descending. The list shows classification, match status, bill number and bill date, filters on classification, match status and action, and pages 50 rows; supplier GSTIN and link name are indexed (I-GSTR2-RECO-264–I-GSTR2-RECO-267). Both workspaces expose a company link and GSTIN autocomplete. IMS uses period autocomplete. The purchase tool requires a period selection and shows editable `from_date` and `to_date` only for Custom. Presets cover this and last month, quarter and fiscal year, plus this quarter or fiscal year through the previous month. The statement choice is GSTR 2B or Both GSTR 2A & 2B. Ignored rows start excluded. The three HTML states are an initial prompt, results, and no results (I-GSTR2-RECO-005–I-GSTR2-RECO-006, I-GSTR2-RECO-177, I-GSTR2-RECO-237–I-GSTR2-RECO-240).

## Lifecycle and states

A match makes a book eligible for review. Acceptance finalizes local reconciliation. A separate IMS action affects upload and claim timing. For example, rejecting an already linked invoice can defer credit while preserving the local purchase match (I-GSTR2-RECO-101–I-GSTR2-RECO-102).

| Event | Inward state | Book effect | Rules |
|---|---|---|---|
| Validate a book | No link is created by validation alone | Qualifying purchases start Unreconciled. Other purchase invoices start Not Applicable. Entries and draft recipient invoices initialize to Unreconciled. | I-GSTR2-RECO-217 |
| Automatic match | Exact Match, Suggested Match or Mismatch, with the selected target | Match Found and claim recalculation, even for Mismatch | I-GSTR2-RECO-143–I-GSTR2-RECO-152 |
| Manual association | Manual Match replaces competing links | New target becomes Match Found, prior target returns to Unreconciled | I-GSTR2-RECO-118–I-GSTR2-RECO-119 |
| Local Accept, Pending or Ignore | Store the action on the inward side when present | Reconciled, Unreconciled or Ignored respectively | I-GSTR2-RECO-182–I-GSTR2-RECO-183, I-GSTR2-RECO-248 |
| Unlink | Clear both link fields. Blank status allows matching again. Unlinked excludes it. Preserve Ignore and Pending, reset other ordinary decisions and reset Accepted IMS only. | Unreconciled with unchanged claim period | I-GSTR2-RECO-120–I-GSTR2-RECO-121 |
| Cancel a book | Clear status and target, set No Action and leave the IMS decision alone | The cancelled book no longer passes submission filters | I-GSTR2-RECO-218 |
| Delete an inward record | A pointer to another inward document needs no book cleanup | A complete book link resets its target to Unreconciled | I-GSTR2-RECO-009 |
| Amendment | The predecessor becomes Amended and points to the replacement. The successor inherits the prior match unless the receiver changed. | No new posting or automatic financial reversal here | I-GSTR2-RECO-015–I-GSTR2-RECO-019 |

**Display-only states** include Only in Books, Only in 2A/2B and Matched but Not in 2B. The last requires a linked nonamended record with no statement month, an in-range supplier period and a loaded book. It is applied after computing differences. IMS adds Suggested Mark as Pending when a matched bill or book posting falls beyond the selected month end. None of these display labels by itself writes a decision (I-GSTR2-RECO-129, I-GSTR2-RECO-155–I-GSTR2-RECO-162, I-GSTR2-RECO-224). Each grid status carries a hover explanation (I-GSTR2-RECO-268).

Three state effects are easy to miss. A late original is marked Amended even when no amendment is stored, keeping its link and leaving the purchase status as it was (I-GSTR2-RECO-018). A changed receiver GSTIN warns about reversal but does not change the matched purchase (I-GSTR2-RECO-019). The shared status writer updates books directly, with no document validation, events, submission-status condition or permission check of its own (I-GSTR2-RECO-287).

## Main flows

### 1. Acquire and normalize a statement

1. Choose the company, registration, return and dates. For a file, probe the month first. Sales-only keys or a supplier missing the filing-status key disqualify a supposed 2A file. Check the file’s actual registration against the selection, company’s non-ISD list and user access. A file for another company fails even with All (I-GSTR2-RECO-020, I-GSTR2-RECO-045, I-GSTR2-RECO-172–I-GSTR2-RECO-174, I-GSTR2-RECO-250–I-GSTR2-RECO-252). The typed month must equal the probed month exactly, and this is tested before the registration (I-GSTR2-RECO-277, I-GSTR2-RECO-278).
2. For portal downloads, derive available months and remove protected or already imported periods. A single explicit period bypasses that selection. Validate the session, limit duplicate jobs and refresh stale filing information before the network dispatch (I-GSTR2-RECO-168–I-GSTR2-RECO-169, I-GSTR2-RECO-175–I-GSTR2-RECO-176, I-GSTR2-RECO-187–I-GSTR2-RECO-190, I-GSTR2-RECO-259–I-GSTR2-RECO-261).
3. Collect 2A sections in request order. Stage empty and queued logs until the period’s requests finish. A bad category stops the save. That refusal ends the whole run, so later months are not requested. For 2B request one month at a time. Assemble all parts before saving, distinguish early requests from unavailable or queued months, and offer regeneration for only the first eligible ungenerated period (I-GSTR2-RECO-035–I-GSTR2-RECO-043).
4. Retain the raw statement in a locked private attachment, invalidate the section summary and normalize working keys. A queued 2A section keeps its previous raw block and escapes normal cleanup. Successful 2B import can clear earlier empty 2A flags for the supplier months and classes it reveals (I-GSTR2-RECO-046–I-GSTR2-RECO-052, I-GSTR2-RECO-256–I-GSTR2-RECO-257).
5. Dispatch every supported, nonexcluded class, including classes missing from an otherwise present document map. Expand suppliers or flat records, calculate amounts, update registrations, upsert each inward record and settle the remaining prior names. Report per-category progress, and report completion even for a month with nothing created (I-GSTR2-RECO-055–I-GSTR2-RECO-077). A mapped field that the portal omits is written as null, so a re-import clears a stale value, and every supported category is run even when the payload lacks it (I-GSTR2-RECO-050, I-GSTR2-RECO-055).

| Feed | Prior population | Effect when absent from refreshed data |
|---|---|---|
| 2A | Recipient and class, supplier month equals requested month and supplier filing flag off | Delete the leftover documents, whichever source created them. Categories that are empty, inapplicable or absent from a file are cleaned too; queued categories are excluded. A queued partial reply isolates the received classes. I-GSTR2-RECO-036, I-GSTR2-RECO-047, I-GSTR2-RECO-052, I-GSTR2-RECO-063 |
| 2B | Recipient, class and statement month | Blank statement month and remove the download flag. Only when leftovers exist also delete individually identified rejections with the additional recipient filter. I-GSTR2-RECO-066–I-GSTR2-RECO-067 |
| IMS | Unfiled, IMS-only rows under the recipient, classification and document type | Delete unseen names. Before this, reset the previous decision and dirty flag for the whole recipient, classification and type population. A save runs all six categories, so a queued, empty or missing category is emptied the same way. I-GSTR2-RECO-079, I-GSTR2-RECO-285 |

### 2. Resolve identity and amendments

1. Search by supplier registration, class, number and the GST year containing the bill date. Keep an absent date as a filter. Add document type when supplied, supplier period when the number is absent and eligibility for ISD or ISDA. One number can therefore represent separate fiscal years, notes and eligible and ineligible distributions (I-GSTR2-RECO-011). Amended 2A distributions are stored without any original document identity (I-GSTR2-RECO-288).
2. When the stored IMS decision is non-empty and differs from the previous portal action, and the incoming declaration amounts, reduction switch or remarks differ, keep the stored values and mark the declaration for upload. Because an IMS download first blanks the previous action, any differing local declaration then survives and is queued even if the user changed nothing (I-GSTR2-RECO-012). Apply unlinked rejection handling and save through the document lifecycle. A class ending in A sets the amendment flag. A filing date sets both filing indicators. An absent local action inherits a nonempty previous action (I-GSTR2-RECO-007–I-GSTR2-RECO-014).
3. For an amendment use original number and **exact** original date, supplier GSTIN and counterpart class. Fall back to another amendment sharing those coordinates. A later replacement can redirect an already amended original and inherit its former target’s match. For a late original, mark it amended even if the counterpart lookup fails. A receiver change invalidates the processing document’s link and can warn about a previous claim (I-GSTR2-RECO-015–I-GSTR2-RECO-019).

### 3. Find and review purchase matches

1. Run B2B, CDNR, ISD, IMPG, IMPGSEZ and ECOM in order, with the mapped amendment class alongside each original. Within CDNR process debit before credit. Within ISD process invoice before credit. Credits seek returns. Skip a pass with no eligible inward rows (I-GSTR2-RECO-130, I-GSTR2-RECO-142, I-GSTR2-RECO-171).
2. For the selected statement months exclude Amended, TDS and TCS and normally Ignore. Combined mode accepts the statement, supplier or counterpart period. For automatic book candidates look back to the April start of the fiscal year containing the report start shifted back one year. The report end remains a hard posting cutoff (I-GSTR2-RECO-128–I-GSTR2-RECO-141).
3. Match within supplier registration first. ISD combines recipient invoices with legacy Purchase Invoices. Imports use Bills of Entry. Regroup survivors by PAN except for overseas IMPG and ISD. Consume the first successful pair immediately. A pair is unavailable to all subsequent passes (I-GSTR2-RECO-142–I-GSTR2-RECO-152). The first two Mismatch passes compare neither recipient GSTIN nor amounts, so under All they can pair a book of one registration with a statement row of another (I-GSTR2-RECO-144).
4. Generate rows from the selected inward records, linked books even across registration or date boundaries within the company, and unpaired books in the actual report period. Apply the shared company and ignored filters. Retain underlying documents for named comparisons and exports (I-GSTR2-RECO-140, I-GSTR2-RECO-153–I-GSTR2-RECO-158). When both returned name lists are empty, a refresh or export is treated as the full view and returns every row (I-GSTR2-RECO-155, I-GSTR2-RECO-203).
5. Review differences, link or unlink, or choose a local decision. Copying accepts only selected bill coordinates and follows persisted links. It checks company, document and translated field rights before writing. A duplicate invoice number can skip one purchase while others succeed (I-GSTR2-RECO-118–I-GSTR2-RECO-127, I-GSTR2-RECO-178–I-GSTR2-RECO-183, I-GSTR2-RECO-185–I-GSTR2-RECO-186, I-GSTR2-RECO-280, I-GSTR2-RECO-209–I-GSTR2-RECO-213). Draft and cancelled purchases can receive copied values, the last of two differing sources wins, and links to ISD Recipient Invoice are never corrected. Rows returned after link, unlink or copy still obey the view filters. The side-by-side dialog shows the portal column first (I-GSTR2-RECO-123, I-GSTR2-RECO-269, I-GSTR2-RECO-279, I-GSTR2-RECO-286).
6. Creation from a portal-only row opens a Purchase Invoice with party, company address, bill and return defaults. Validation compares the captured amounts and identifying fields and warns on disagreement. Submission schedules a return to the source tool after two seconds and attempts a silent link on the invoice tab (I-GSTR2-RECO-214–I-GSTR2-RECO-216).

### 4. Process IMS decisions

1. Download six invoice and note classes without a month filter. Establish the IMS ALL log. Use the selected period for credit assignment and date advice. The browser chooses the first offered month. The latest filing controls the descending options and July 2017 is the lower bound (I-GSTR2-RECO-044, I-GSTR2-RECO-078–I-GSTR2-RECO-083, I-GSTR2-RECO-116, I-GSTR2-RECO-220–I-GSTR2-RECO-224, I-GSTR2-RECO-258). The period list is empty when the current month or a later one is already filed, and holds six months when no filing is recorded (I-GSTR2-RECO-276). A one-time-password prompt returns to the caller and queues nothing (I-GSTR2-RECO-275).
2. Restrict active inward rows to those with a previous decision. Reconcile invoice, debit and credit passes. Limit book candidates to submitted, in-scope, non-reverse-charge purchases meeting the IMS eligibility and status filters. Show only inward-led rows (I-GSTR2-RECO-088–I-GSTR2-RECO-094, I-GSTR2-RECO-097–I-GSTR2-RECO-099). Matching has no date or period limit, includes rows with local action Ignore and writes each pair at once, so showing the invoices is a write operation. Candidates must be Unreconciled, of an eligible GST category and not ineligible through the place-of-supply restriction. A single-pair preview always returns one row, possibly with a side empty (I-GSTR2-RECO-088, I-GSTR2-RECO-094, I-GSTR2-RECO-097, I-GSTR2-RECO-273).
3. The browser skips blocked pending choices and unlinked acceptances. An unfiled supplier gives a warning. Material differences on eligible credit notes or amendments hold acceptance for declaration review. Dismissing the review abandons the action for the whole selection (I-GSTR2-RECO-227–I-GSTR2-RECO-232).
4. The server validates decision vocabulary and write rights, updates local actions for unlinked rejections or restorations, writes the IMS decision for all named records and recalculates supported linked claims. It then cleans supplied overrides and returns refreshed rows (I-GSTR2-RECO-095–I-GSTR2-RECO-096, I-GSTR2-RECO-100–I-GSTR2-RECO-102). Claim periods are recalculated before the overrides are stored. An empty name list returns every active row (I-GSTR2-RECO-102).
5. Save changed decisions other than No Action, then reset changed No Action rows. A dirty declaration also qualifies. Wait for each request’s status. P and PE enqueue acknowledgement of successful records only. The client treats PE and ER as requiring synchronization. A fresh download with queued categories stops the continuation until a later user attempt (I-GSTR2-RECO-084–I-GSTR2-RECO-087, I-GSTR2-RECO-091, I-GSTR2-RECO-108–I-GSTR2-RECO-115, I-GSTR2-RECO-233–I-GSTR2-RECO-235, I-GSTR2-RECO-262). A final in-progress answer, or the P answer given when nothing is outstanding, is treated as success. An unknown status code leaves the action unresolved. A failed note listed only by its note number is acknowledged as uploaded, and a failed acknowledgement job leaves records pending (I-GSTR2-RECO-087, I-GSTR2-RECO-113, I-GSTR2-RECO-115, I-GSTR2-RECO-234).

## Calculations

### Comparison order

The following table specifies enabled comparisons. A field that is omitted imposes no test. Exact field comparison treats false values as empty. Amount tolerance means an absolute difference **at most 1 per compared field**, without first rounding. All rows require the same GST fiscal year. The registration passes also require supplier GSTIN equality. The PAN passes group by the GSTIN with its first two and final three characters removed (I-GSTR2-RECO-143–I-GSTR2-RECO-151). Exact amount tests compare raw floating sums with no rounding (I-GSTR2-RECO-143).

| Pass | Bill number | Recipient GSTIN, place and reverse charge | Amount tests | Outcome |
|---|---|---|---|---|
| Registration 1 | Exact | Equal | Taxable and each tax exact | Exact Match |
| Registration 2 | Fuzzy | Equal | Taxable and each tax exact | Suggested Match |
| Registration 3 | Exact | Equal | Taxable and each tax within tolerance | Suggested Match |
| Registration 4 | Fuzzy | Equal | Taxable and each tax within tolerance | Suggested Match |
| Registration 5 | Exact | Omitted | Omitted | Mismatch |
| Registration 6 | Fuzzy | Omitted | Omitted | Mismatch |
| Registration 7 | Omitted | Equal | Taxable and each tax within tolerance | Mismatch |
| PAN 1 and 2 | Exact, then fuzzy | Equal | Taxable, combined GST and cess within tolerance | Mismatch |
| PAN 3 | Fuzzy | Omitted | Omitted | Mismatch |
| PAN 4 | Omitted | Equal | Taxable, combined GST and cess within tolerance | Mismatch |

Fuzzy comparison requires both numbers and dates no more than ten days apart. Remove fiscal-year variants with full or abbreviated years, replace separators with spaces, collapse whitespace and strip leading zeroes. Accept a perfect RapidFuzz partial ratio, otherwise require a default single-candidate score of at least 90. Numberless passes apply the ten-day guard except on CDNR. Exact-number passes have no additional day-distance requirement. Combined GST is central plus state plus integrated tax. Tolerant cess comparison first folds non-ad-valorem cess into the purchase cess and clears the separate amount (I-GSTR2-RECO-147–I-GSTR2-RECO-151). That change persists for later candidates. A statement row with a bill number but no bill date raises a runtime error in a fuzzy comparison (I-GSTR2-RECO-150, I-GSTR2-RECO-151).

### Values and signs

| Quantity | Computation | Rules |
|---|---|---|
| Inward header from items | For each taxable or tax component sum the truthy child amounts and replace the header if the item list is nonempty. Otherwise retain the provided header. | I-GSTR2-RECO-058, I-GSTR2-RECO-061, I-GSTR2-RECO-065 |
| Import document | Taxable amount plus IGST and cess. Missing values contribute zero. A 2B import gets available credit. | I-GSTR2-RECO-073 |
| ISD document | Sum IGST, CGST, SGST and cess without a taxable base. On the book side use distributed source-item amounts and a zero taxable base. | I-GSTR2-RECO-074–I-GSTR2-RECO-075, I-GSTR2-RECO-138 |
| Deduction or collection | TDS document value equals the deduction base. TCS keeps reported supply and taxable amounts separately. | I-GSTR2-RECO-076–I-GSTR2-RECO-077 |
| Book and portal signs | Keep signed book item sums. Use the absolute sum per entry tax head for imports. Negate taxable and four taxes on inward credit notes for comparison. Upload absolute taxable and tax amounts to IMS. | I-GSTR2-RECO-084, I-GSTR2-RECO-090, I-GSTR2-RECO-093, I-GSTR2-RECO-131–I-GSTR2-RECO-138 |
| Differences | For taxable value and total tax independently subtract the book amount from the inward amount and round to two places. Total tax includes both cess components. For exact or suggested matches only, a displayed absolute difference over 0.01 adds a rounding label. | I-GSTR2-RECO-164–I-GSTR2-RECO-167 |
| Which book lines and dates count | Purchase matching counts only Taxable and Zero-Rated items; IMS counts all treatments and never offers reverse charge. A return is matched on posting date but shown with its bill date. An import's taxable value is the entry header total. A distributor invoice already Reconciled is still a candidate if not linked in the posting window. | I-GSTR2-RECO-092, I-GSTR2-RECO-132–I-GSTR2-RECO-137 |
| Difference labels | Raw values are compared before extra cess is folded in, so non-ad-valorem cess can be labelled as a cess difference although totals agree. | I-GSTR2-RECO-167 |
| Declared reversal | Review when any signed tax head differs by more than 1. The server bounds each submitted head between zero and the stored supplier figure, then makes CGST and SGST equal to their smaller value. Zero sends N, full reversal sends Y without components, and a difference at two places sends all four amounts. | I-GSTR2-RECO-081, I-GSTR2-RECO-085–I-GSTR2-RECO-086, I-GSTR2-RECO-095, I-GSTR2-RECO-229–I-GSTR2-RECO-232 |

For a credit note the review dialog compares signed (negative) supplier and book amounts with positive stored declarations. Using either fill-all shortcut therefore ends as a nil declaration with no reduction required. The dialog does not enforce its numeric limits, the upload makes amounts absolute before testing the declaration, and the server does not check that an overridden record is selected, accepted or of an eligible type (I-GSTR2-RECO-084, I-GSTR2-RECO-096, I-GSTR2-RECO-270).

The calculations use stored amounts directly. There is no foreign-exchange conversion or quantity allocation in the matching routine. Detail cards display system currency. For example, the tested credit note has taxable value 5,000 and central and state tax of 450 each. The comparison presents both book and portal values as negative, giving zero differences. IMS sends positive amounts back to the portal (I-GSTR2-RECO-003, I-GSTR2-RECO-084, I-GSTR2-RECO-090, I-GSTR2-RECO-131, I-GSTR2-RECO-164, I-GSTR2-RECO-210).

### Credit timing

1. In ordinary validation clear the period outside GST scope. Otherwise calculate only a missing period. A filed choice gives an advisory and remains selectable. Submitted edits validate only changed periods with a previous snapshot (I-GSTR2-RECO-021–I-GSTR2-RECO-024).
2. For batch changes protect an existing period in the registration’s filed set. Explicit IMS Rejected or Pending defers. Explicit Accepted or No Action with a supplied IMS month uses that month. For adverse IMS updates select only existing concrete claims. When using an inward match instead, its adverse decision also defers (I-GSTR2-RECO-029–I-GSTR2-RECO-032).
3. Otherwise choose the later of posting month and any 2B month. A newly chosen month is not advanced just because it is filed. Write results by type and period and add informational comments for each assigned name. An unlink retains that choice (I-GSTR2-RECO-030–I-GSTR2-RECO-033, I-GSTR2-RECO-120). A batch run overwrites any unfiled choice, including Deferred. It does not filter out draft, cancelled or out-of-scope books, so a match or acceptance can give an out-of-scope document a claim month again (I-GSTR2-RECO-029, I-GSTR2-RECO-290).
4. Offer Deferred first and then months newest first, including badged filed months. The lower endpoint is the earlier of GST year start and three months before posting. The upper endpoint is the earlier of current month end and the end of November following the GST year. The selector bounds do not impose a separate validation cutoff. Claim-period filtering is available for the three supported book types and otherwise falls back to posting date (I-GSTR2-RECO-023–I-GSTR2-RECO-028).

## Ledger postings

The package writes operational records, links, decisions and credit periods. It does not create general, stock, payment or tax ledger entries. A reversal declaration is an instruction in the IMS payload. The underlying book documents have their own accounting lifecycles outside these procedures.

| Operation | Debit | Credit | Amount and reversal | Rules |
|---|---|---|---|---|
| Import, match, decision and copy | None | None | Updates records and metadata. Unlinking and cancellation release associations. | I-GSTR2-RECO-010, I-GSTR2-RECO-119–I-GSTR2-RECO-126, I-GSTR2-RECO-152, I-GSTR2-RECO-183, I-GSTR2-RECO-218 |
| Credit period or declaration | None | None | A change can alter period selection or the data sent to the portal. No voucher amount is posted or reversed here. | I-GSTR2-RECO-029–I-GSTR2-RECO-033, I-GSTR2-RECO-084–I-GSTR2-RECO-086, I-GSTR2-RECO-095–I-GSTR2-RECO-096 |
| Changed recipient | None | None | The warning refers to reversal, while the handler clears the target and retires the match. | I-GSTR2-RECO-019 |

## Validations by document

| Document or operation | Enforcement | Rules |
|---|---|---|
| GST Inward Supply and GST Inward Supply Item | System Manager has full ordinary inward rights. Accounts Manager has read, report, print, export, email and share. Accounts User has read, report and export. Children have no separate grant. The import save and missing-row deletion paths bypass ordinary record permissions. | I-GSTR2-RECO-002, I-GSTR2-RECO-004, I-GSTR2-RECO-010, I-GSTR2-RECO-063, I-GSTR2-RECO-067, I-GSTR2-RECO-079 |
| Both workspaces | System Manager and Accounts Manager have create, read, write, print, export, email and share. Accounts User has those rights except share. API checks remain separate. The registration guard resolves the actual company. All requires a company on a decorated request. | I-GSTR2-RECO-005, I-GSTR2-RECO-020 |
| Purchase Reconciliation Tool | Generation in the browser requires company or registration, return and both dates. Import requires company. A wrong month, missing or conflicting registration, ISD-only registration or registration outside the company fails file upload. The server checks write access, not access to the company or GSTIN sent with the form, and skips generation during installation and migration. | I-GSTR2-RECO-171–I-GSTR2-RECO-176, I-GSTR2-RECO-240, I-GSTR2-RECO-250–I-GSTR2-RECO-252, I-GSTR2-RECO-277 |
| GST Invoice Management System | The browser requires company, registration and period. The server checks write permission and rejects decisions outside the four IMS values. The grid’s linked-acceptance and pending restrictions are client checks. A reduction below a supplier amount requires a nonblank remark in review. Decision, link, unlink and copy requests do not check that the named records belong to the form company or GSTIN. | I-GSTR2-RECO-100, I-GSTR2-RECO-221, I-GSTR2-RECO-228–I-GSTR2-RECO-232, I-GSTR2-RECO-274 |
| Purchase Invoice and Bill of Entry corrections | Require complete selection and a nonempty list restricted to bill number and date. Use only populated changes from actual stored links. Preflight every affected company, target type and requested field. Reject duplicate supplier numbers per posting fiscal year when enabled, with other valid rows proceeding. | I-GSTR2-RECO-122–I-GSTR2-RECO-126 |
| Purchase Invoice, Bill of Entry and ISD Recipient Invoice | Require an in-scope credit month or Deferred, subject to the mandatory bypass. Reject malformed months. Filing is an advisory during manual validation and a protection against batch replacement. | I-GSTR2-RECO-021–I-GSTR2-RECO-033 |
| GST Return Log | Save and reset require an existing downloaded baseline and return-log write permission. An unfinished save or reset blocks a new nonempty submission of either kind. Missing original Integration Request data prevents acknowledgement. | I-GSTR2-RECO-099, I-GSTR2-RECO-109–I-GSTR2-RECO-115 |

## Configuration switches

| Setting or input | Effect | Rule IDs |
|---|---|---|
| GST Settings `enable_api`, `api_secret` and site `ic_api_secret` | Server access requires enablement plus a configured secret. Browser controls use the secret or boot configuration flag. | I-GSTR2-RECO-039, I-GSTR2-RECO-197, I-GSTR2-RECO-222, I-GSTR2-RECO-239 |
| GST Settings `sandbox_mode` | Excludes live filing refresh and the automatic reconciliation workflow. | I-GSTR2-RECO-039, I-GSTR2-RECO-188, I-GSTR2-RECO-197 |
| GST Settings `enable_auto_reconciliation` and `keep_gst_login_till_api_access_ends` | Off by default. Enabling automatic work also sets login retention. | I-GSTR2-RECO-197 |
| GST Settings weekday flags | `reconcile_on_tuesday` and `reconcile_on_friday` default on. Monday, Wednesday, Thursday, Saturday and Sunday default off. The flag for the current day is evaluated for both jobs. | I-GSTR2-RECO-197 |
| GST Settings `inward_supply_period` and `credentials` | Default two months including this month; zero or less moves the start into a later month because nothing validates it. Returns credentials choose companies and live sessions further limit downloads. | I-GSTR2-RECO-196–I-GSTR2-RECO-199 |
| Accounts Settings `check_supplier_invoice_uniqueness` | Enables the extra duplicate check during purchase number corrections. | I-GSTR2-RECO-125 |
| System Settings `rounding_method` | Controls two-place differences and portal comparisons. The browser separately applies the system method to percentages. Legacy banker’s, banker’s and commercial implementations differ at boundaries. | I-GSTR2-RECO-165–I-GSTR2-RECO-166, I-GSTR2-RECO-219 |
| Reconciliation `include_ignored`, `gst_return` and `period` | Control ignored rows, applicable month fields and date selection. | I-GSTR2-RECO-128–I-GSTR2-RECO-129, I-GSTR2-RECO-140–I-GSTR2-RECO-141, I-GSTR2-RECO-177, I-GSTR2-RECO-237–I-GSTR2-RECO-240 |
| Form metadata `default_email_template` | When present, render with supplier summary fields overlaid on form values. | I-GSTR2-RECO-246 |
| GST Settings `autofill_party_info` and `validate_gstin_status` | With the API enabled and sandbox off, either one shows the supplier status refresh button. | I-GSTR2-RECO-208 |
| GSTR3B log `filing_preference` | Quarterly periods are limited to months divisible by three. If only some periods have logs, only mapped periods survive the preference filter. | I-GSTR2-RECO-169 |

## Scheduled and background work

The two direct package entries in the application’s cron wiring run daily at 02:00 and 04:00. The daily eligibility check runs inside the workflow. The hook list contains no direct package document-event or override targets. Other document controllers reach package helpers during validation or updates, and the shared returns scheduler invokes package savers indirectly (I-GSTR2-RECO-021–I-GSTR2-RECO-022, I-GSTR2-RECO-052, I-GSTR2-RECO-195–I-GSTR2-RECO-200, I-GSTR2-RECO-217–I-GSTR2-RECO-218).

| Trigger | Work and boundaries | Rules |
|---|---|---|
| 02:00 daily | Enqueue a deduplicated long worker with a fixed key and 1,800-second timeout. For each eligible GSTIN force 2A from the later of configured start and month after latest filing. Then fill missing 2A and 2B across the configured range. The job calls the download function directly; a downloader error is reported and the loop continues. | I-GSTR2-RECO-195–I-GSTR2-RECO-199 |
| 04:00 daily | Reconcile every selected company using All, both statements and ignored rows excluded. This pass does not require a live session for each registration. It runs with no permission check, and one company's failure stops the remaining companies. | I-GSTR2-RECO-196–I-GSTR2-RECO-197, I-GSTR2-RECO-200 |
| Every five minutes while polling is enabled | The shared scheduler selects logs with request IDs, queues a deduplicated long worker per log and stops when none remain. A stored retry time does not filter this query. Exceptions request log deletion before propagation. | I-GSTR2-RECO-052, I-GSTR2-RECO-256, I-GSTR2-RECO-263 |
| Manual downloads | Long jobs deduplicate by registration and return type for purchases and by registration for IMS. Authentication can reuse a 15-minute cache. Client progress uses session events. | I-GSTR2-RECO-108, I-GSTR2-RECO-175, I-GSTR2-RECO-187–I-GSTR2-RECO-189, I-GSTR2-RECO-253–I-GSTR2-RECO-254, I-GSTR2-RECO-259 |
| IMS synchronization and acknowledgement | A long refresh signals the client to upload only without queued categories. Processed and partly processed actions schedule a second worker to retrieve and acknowledge the original request. Completion notifications also run on a long queue. | I-GSTR2-RECO-111–I-GSTR2-RECO-115, I-GSTR2-RECO-233–I-GSTR2-RECO-235 |
| Regeneration | A session event asks the browser to initiate regeneration, poll by reference and download just the processed period. The first eligible ungenerated period is the only candidate signalled per run. In the browser, a first in-progress reply settles the wait with no status and the final callback fails. | I-GSTR2-RECO-038–I-GSTR2-RECO-043, I-GSTR2-RECO-053–I-GSTR2-RECO-054, I-GSTR2-RECO-255 |

## Callable methods

The following are the whitelisted methods. Document methods use their owning singleton. Module operations are named by their workspace or utility so identical method names remain distinguishable. The rule triggers carry the full dotted paths.

| Method | Purpose and access | Rule IDs |
|---|---|---|
| `PurchaseReconciliationTool.reconcile_and_generate_data` | Write access. Run matching and return refreshed comparisons. | I-GSTR2-RECO-171 |
| `PurchaseReconciliationTool.upload_gstr` | Write access. Validate file period, registration and access and persist the selected statement. | I-GSTR2-RECO-173–I-GSTR2-RECO-174 |
| `PurchaseReconciliationTool.download_gstr` | Registration and write access, OTP handling. Queue a date range or a specific month. | I-GSTR2-RECO-175, I-GSTR2-RECO-187–I-GSTR2-RECO-189 |
| `PurchaseReconciliationTool.get_import_history` | Registration and write access. Return missing registrations by month and single-registration timestamps. | I-GSTR2-RECO-176, I-GSTR2-RECO-190 |
| `PurchaseReconciliationTool.get_return_period_from_file` | Probe the attachment for its period. No explicit tool rights check in this method. | I-GSTR2-RECO-172, I-GSTR2-RECO-278 |
| `PurchaseReconciliationTool.get_date_range` | Resolve preset bounds without an explicit tool permission check. | I-GSTR2-RECO-177, I-GSTR2-RECO-278 |
| `PurchaseReconciliationTool.get_invoice_details` | Write access. Compare up to two supplied names. | I-GSTR2-RECO-154, I-GSTR2-RECO-178 |
| `PurchaseReconciliationTool.link_documents` | Write access. Replace conflicting associations and return affected rows. | I-GSTR2-RECO-118–I-GSTR2-RECO-119, I-GSTR2-RECO-179 |
| `PurchaseReconciliationTool.unlink_documents` | Write access. Remove links with optional exclusion from future matching. | I-GSTR2-RECO-120–I-GSTR2-RECO-121, I-GSTR2-RECO-180 |
| `PurchaseReconciliationTool.copy_details` | Write access plus target checks. Copy bill coordinates to eligible books. | I-GSTR2-RECO-122–I-GSTR2-RECO-126, I-GSTR2-RECO-181 |
| `PurchaseReconciliationTool.apply_action` | Write access. Set local decisions and book statuses. | I-GSTR2-RECO-182–I-GSTR2-RECO-183 |
| `PurchaseReconciliationTool.get_link_options` | Write access. Search a selected side and return effective filters. | I-GSTR2-RECO-127, I-GSTR2-RECO-185–I-GSTR2-RECO-186, I-GSTR2-RECO-280 |
| Purchase module `get_date_range_and_check_missing_documents` | Registration and read access. Also check company access. Resolve dates and assess missing 2B months; a range with no applicable month answers no missing data. | I-GSTR2-RECO-191–I-GSTR2-RECO-192, I-GSTR2-RECO-284 |
| Purchase module `generate_excel_attachment` | Email permission. Create and return a nonprivate supplier attachment, with no company or GSTIN check. | I-GSTR2-RECO-281 |
| Purchase module `download_excel_report` | Export permission. Generate the general or supplier workbook from browser data, with no company or GSTIN check. | I-GSTR2-RECO-282, I-GSTR2-RECO-201–I-GSTR2-RECO-205 |
| `GSTInvoiceManagementSystem.autoreconcile_and_get_data` | Write access. Match and return inward-led rows and unfinished actions. | I-GSTR2-RECO-097–I-GSTR2-RECO-099 |
| `GSTInvoiceManagementSystem.update_action` | Write access. Apply IMS decisions, update claims and optionally store declarations. | I-GSTR2-RECO-095–I-GSTR2-RECO-096, I-GSTR2-RECO-100–I-GSTR2-RECO-102 |
| `GSTInvoiceManagementSystem.get_invoice_details` | Write access. Preview a pairing under the current registration and company. | I-GSTR2-RECO-103 |
| `GSTInvoiceManagementSystem.link_documents` | Write access. Link and refresh IMS rows. | I-GSTR2-RECO-104, I-GSTR2-RECO-118–I-GSTR2-RECO-119 |
| `GSTInvoiceManagementSystem.unlink_documents` | Write access. Unlink and refresh IMS rows. | I-GSTR2-RECO-105, I-GSTR2-RECO-120–I-GSTR2-RECO-121 |
| `GSTInvoiceManagementSystem.copy_details` | Write access plus target checks. Copy and reload changed rows. | I-GSTR2-RECO-106, I-GSTR2-RECO-122–I-GSTR2-RECO-126 |
| `GSTInvoiceManagementSystem.get_link_options` | Write access. Search purchase invoices of any company, applying dates only as a pair. | I-GSTR2-RECO-107, I-GSTR2-RECO-271 |
| IMS module `download_invoices` | Registration and IMS write access, OTP handling. Queue the snapshot. | I-GSTR2-RECO-044, I-GSTR2-RECO-108, I-GSTR2-RECO-275 |
| IMS module `save_invoices` | Registration and both IMS and log write rights, OTP handling. Submit pending explicit decisions. | I-GSTR2-RECO-109, I-GSTR2-RECO-112 |
| IMS module `reset_invoices` | Same rights and OTP handling. Submit cleared decisions. | I-GSTR2-RECO-110, I-GSTR2-RECO-112 |
| IMS module `sync_with_gstn_and_reupload` | Same rights and token validation. Start a new download before retry. | I-GSTR2-RECO-111 |
| IMS module `check_action_status` | Return-log registration and write access, OTP handling. Poll the first unresolved matching action. | I-GSTR2-RECO-113–I-GSTR2-RECO-115 |
| IMS module `download_excel_report` | IMS export access. Produce a single invoice sheet. | I-GSTR2-RECO-117, I-GSTR2-RECO-236 |
| IMS module `get_period_options` | Registration access. Offer months after the latest local filing; no IMS permission check. | I-GSTR2-RECO-116, I-GSTR2-RECO-276 |
| Return utility `regenerate_gstr_2b` | Inward registration guard, supplied type permission and OTP handling. Ask for generation. The caller chooses which type permission is tested. | I-GSTR2-RECO-053, I-GSTR2-RECO-289 |
| Return utility `check_regenerate_status` | Inward registration guard and supplied type permission. Retrieve status if a reference exists, without OTP handling. | I-GSTR2-RECO-054, I-GSTR2-RECO-289 |
| Credit utility `get_itc_period_options` | Return-log registration guard. Offer Deferred and the eligible dated choices. | I-GSTR2-RECO-020, I-GSTR2-RECO-026 |

## India-specific behaviour

A GSTIN identifies a registration. For residual matching its PAN portion omits the first two and final three characters. Registrations under one company can differ. A linked book can still appear when its own registration differs from the selected portal registration. The GST financial year begins on April first. Period strings use month followed by year, but chronological comparisons put year first (I-GSTR2-RECO-025–I-GSTR2-RECO-028, I-GSTR2-RECO-098, I-GSTR2-RECO-140, I-GSTR2-RECO-145, I-GSTR2-RECO-148).

| Section | Treatment | Rules |
|---|---|---|
| B2B, B2BA, ECOM, ECOMA | Registered and marketplace invoices share a transformation. Decode place, reverse charge, rate factor, reference number and original coordinates. A missing rate factor maps to one. | I-GSTR2-RECO-055–I-GSTR2-RECO-061, I-GSTR2-RECO-064–I-GSTR2-RECO-070 |
| CDNR, CDNRA | Supplier credit and debit notes use distinct number and type fields. Return direction determines which book can match. | I-GSTR2-RECO-071–I-GSTR2-RECO-072, I-GSTR2-RECO-131, I-GSTR2-RECO-142 |
| IMPG, IMPGSEZ | Import entry and SEZ entry. Only the SEZ book projection exposes the linked supplier registration, category and supply place. | I-GSTR2-RECO-073, I-GSTR2-RECO-135–I-GSTR2-RECO-136 |
| ISD, ISDA | Distributor invoices and distributor credits keep different types and can split by eligibility. PAN matching is skipped. | I-GSTR2-RECO-011, I-GSTR2-RECO-074–I-GSTR2-RECO-075, I-GSTR2-RECO-137–I-GSTR2-RECO-138, I-GSTR2-RECO-142 |
| TDS, TCS | Flat records use the supplier period in the absence of a bill number. They are stored outside reconciliation. | I-GSTR2-RECO-011, I-GSTR2-RECO-076–I-GSTR2-RECO-077, I-GSTR2-RECO-128 |
| IMS | Invoice, credit and debit classes and their amendments share the inward table. The section code, local action and portal action have separate mappings. | I-GSTR2-RECO-078–I-GSTR2-RECO-087, I-GSTR2-RECO-112, I-GSTR2-RECO-262 |

## Reports

The package has no separate report entry in the extracted report checklist. Its reports are generated by the two tools and their exports.

### Purchase reconciliation

The report answers which supplier records have corresponding purchases, which differ and which are absent from a statement or the books. Choose company or registration, statement scope and period. The frontend adds supplier, match, action, classification, reverse charge, purchase type and dimension filters. Conditions combine by intersection. A supplier export adds its registration to the active filters (I-GSTR2-RECO-128–I-GSTR2-RECO-141, I-GSTR2-RECO-206–I-GSTR2-RECO-209, I-GSTR2-RECO-237–I-GSTR2-RECO-245).

| View | Columns and calculation | Rules |
|---|---|---|
| Match Summary | Display status, counts of populated inward and book names, sums of signed taxable and tax differences, and percentage acted on. Divide the count with action different from No Action by the number of rows, multiply by 100 and round to two places. | I-GSTR2-RECO-164, I-GSTR2-RECO-207, I-GSTR2-RECO-219, I-GSTR2-RECO-242 |
| Supplier View | Use the same measures per supplier GSTIN. Prefer a booked row with supplier, then any supplier, then a known name, then the first row. Download and email operate on that supplier. | I-GSTR2-RECO-160–I-GSTR2-RECO-161, I-GSTR2-RECO-243, I-GSTR2-RECO-245–I-GSTR2-RECO-246 |
| Document View | Show supplier identity, bill coordinates, classification, match status, both links, signed differences, difference labels, credit eligibility, IRN presence and local action. Sort by GSTIN, date and number. For a missing inward side leave IRN presence blank. | I-GSTR2-RECO-155–I-GSTR2-RECO-167, I-GSTR2-RECO-207–I-GSTR2-RECO-210, I-GSTR2-RECO-244 |
| Workbook | Match summary, supplier summary unless supplier-specific, then invoice detail. General columns include action, match, supplier, PAN, classification, dimensions, both names, differences, statement and credit months, availability and reason, filing flags and IRN metadata. Each side then shows number, date, supplier GSTIN, recipient GSTIN only for All, place, reverse charge, taxable value, CGST, SGST, IGST and cess. | I-GSTR2-RECO-153, I-GSTR2-RECO-281–I-GSTR2-RECO-282, I-GSTR2-RECO-201–I-GSTR2-RECO-205 |

The workbook accepts the client’s summary rows and requeries invoice detail by the selected names. The browser supplies an action **count** to a percentage-formatted workbook field. There is no division by row count in this projection. Do not infer the on-screen percentage formula from that cell format. A supplier-specific file uses the supplier summary title and registration. Email composition creates an attachment before opening the composer (I-GSTR2-RECO-281, I-GSTR2-RECO-202–I-GSTR2-RECO-204, I-GSTR2-RECO-242–I-GSTR2-RECO-246).

Each sheet starts with filter lines (company, GSTIN, date range labelled 2B or 2A/2B). With data it ends in a totals row of spreadsheet sum formulas over numeric columns, and a non-blank cell that differs from its counterpart is bold red. Reverse charge and filing flags are written as Yes or No. Supplier files are named from the supplier name and GSTIN, others from GSTIN, period and report (I-GSTR2-RECO-201–I-GSTR2-RECO-204, I-GSTR2-RECO-283).

### Invoice management

This view answers which active IMS records are linked, what action has been chosen and whether anything still needs uploading. Company, registration and period are required on the client. The server matches independently of the selected month. The client adds an advisory for later dates, and filters by supplier, status, decision, document type, upload state, pending permission, classification, filing and dimensions (I-GSTR2-RECO-088–I-GSTR2-RECO-099, I-GSTR2-RECO-220–I-GSTR2-RECO-224).

| View | Columns and calculation | Rules |
|---|---|---|
| Match Summary | Two name counts and two sums of signed differences per displayed status. Use IMS decisions other than No Action as numerator and all group rows as denominator for the two-place percentage. | I-GSTR2-RECO-219, I-GSTR2-RECO-225 |
| Actions Summary | For invoices, credit notes and debit notes count No Action, Accepted, Pending and Rejected separately. The tab follows filters while the cards use all records. Nonzero cards toggle a decision filter. | I-GSTR2-RECO-226 |
| Document View and export | Show supplier name and registration, bill number and date, match, action, inward and book links, posting date, tax and taxable differences and classification. Export the filtered rows on one sheet with company and registration in the header. The server writes the rows the browser sends, without re-reading them or checking access to that company. | I-GSTR2-RECO-117, I-GSTR2-RECO-223, I-GSTR2-RECO-236 |

## Porting notes

- **Dates and nulls.** On a system whose time zone is behind India, date-only portal values are stored one day early. Omitted portal fields overwrite stored values with null (I-GSTR2-RECO-010, I-GSTR2-RECO-055).
- **Preserve different scopes.** Lookup for a new inward payload lacks recipient GSTIN, whereas cleanup is scoped to the recipient. Rejection deletion explicitly adds the recipient. IMS clears previous decisions more broadly than its deletable set. Upload acknowledgement and predecessor lookup also omit the recipient GSTIN, so they can touch another registration or company (I-GSTR2-RECO-014, I-GSTR2-RECO-016). Write tests with identical supplier numbers across companies, fiscal years, types and split ISD eligibility (I-GSTR2-RECO-011, I-GSTR2-RECO-063, I-GSTR2-RECO-066–I-GSTR2-RECO-067, I-GSTR2-RECO-079).
- **Keep ordering observable.** Matching scans candidate pairs for every rule and stops at the first success. Large suppliers can require quadratic comparisons per pass. Unordered database results, names shared across book types and several purchase rows grouped under a customs entry can change which data survives. A deterministic tie-break would be a behavioural decision (I-GSTR2-RECO-136, I-GSTR2-RECO-142–I-GSTR2-RECO-146, I-GSTR2-RECO-157).
- **Separate document saves and direct writes.** Inward imports use a lifecycle save. Matching and period changes write directly. Corrections use bulk updates, clear caches and create versions on tracked changes. Claim batches insert comments. Do not assume validation and change history run on every write (I-GSTR2-RECO-010, I-GSTR2-RECO-033, I-GSTR2-RECO-126, I-GSTR2-RECO-152).
- **Plan for concurrency.** Raw snapshots have per-log file locks. Inward lookup followed by insertion, manual relinking, grouped status updates and pending-action checks show no common lock. A failed download dispatch can be caught after earlier writes. Queue deduplication is by job key, not a database transaction. A delayed acknowledgement depends on the original Integration Request still existing (I-GSTR2-RECO-010, I-GSTR2-RECO-109–I-GSTR2-RECO-115, I-GSTR2-RECO-118–I-GSTR2-RECO-121, I-GSTR2-RECO-175, I-GSTR2-RECO-187, I-GSTR2-RECO-257).
- **Separate display and stored values.** A signed credit amount is suitable for comparison. The outbound conversion makes the supplier heads positive. Match labels compare raw fields, while detail cells compare numeric values at two places. The browser’s local success path precedes or runs independently of some server writes (I-GSTR2-RECO-084, I-GSTR2-RECO-131, I-GSTR2-RECO-167, I-GSTR2-RECO-213, I-GSTR2-RECO-235, I-GSTR2-RECO-249).
- **Treat checks at their actual boundary.** Some APIs check only the tool permission while others use a company-aware decorator. The browser restricts pending, acceptance and remarks more tightly than the direct decision methods. The supplier attachment is created as nonprivate. Preserve these distinctions in compatibility tests and review the desired permission model separately (I-GSTR2-RECO-020, I-GSTR2-RECO-100–I-GSTR2-RECO-107, I-GSTR2-RECO-182–I-GSTR2-RECO-183, I-GSTR2-RECO-281, I-GSTR2-RECO-228–I-GSTR2-RECO-232, I-GSTR2-RECO-248).
- **Do not assume a complete live portal response.** Work can split across multiple files and callbacks. The raw file, import log and inward record may update at different times. A queued category has explicit isolation in the 2A path. IMS has no equivalent skip list: a save empties every category that brought no data (I-GSTR2-RECO-285). Retry handling, completion indicators and progress state are scoped differently (I-GSTR2-RECO-036–I-GSTR2-RECO-044, I-GSTR2-RECO-052, I-GSTR2-RECO-079, I-GSTR2-RECO-234, I-GSTR2-RECO-254–I-GSTR2-RECO-255, I-GSTR2-RECO-263).

## Open questions

1. Which database order resolves ties between several valid matches or multiple joined purchases on an entry? The source supplies no secondary selection rule (I-GSTR2-RECO-136, I-GSTR2-RECO-146).
2. Which deployed RapidFuzz version and default scoring behaviour should serve as the compatibility reference for borderline cleaned numbers? The source fixes the thresholds but leaves the fallback scorer implicit (I-GSTR2-RECO-150).
3. Is it intended that a regeneration poll which first returns IP ends the wait with no status, and that the IMS upload loop makes one call beyond its delay array and treats a final IP as success? Both follow from reading the code (I-GSTR2-RECO-234, I-GSTR2-RECO-255).
4. Do empty successful 2B responses always contain a usable document map? The saver passes the block through and the dispatcher expects keyed access (I-GSTR2-RECO-049–I-GSTR2-RECO-050).
5. How do supported browsers present the review input when a signed credit makes its maximum negative while its minimum is zero? The server later bounds the submitted amounts independently (I-GSTR2-RECO-095, I-GSTR2-RECO-230). Is a nil declaration after the fill-all shortcuts on a credit note intended (I-GSTR2-RECO-270)?
6. Which record is used when several satisfy an inward identity or predecessor lookup (I-GSTR2-RECO-010, I-GSTR2-RECO-016)? Is a missing supplier GSTIN stored as null or empty, which decides Bill of Entry pairing (I-GSTR2-RECO-146)?
7. What shape does the portal error report take for credit and debit notes (I-GSTR2-RECO-087), and does 2A send original document fields for amended distributions (I-GSTR2-RECO-288)?
8. Can an out-of-scope document be matched or linked in practice (I-GSTR2-RECO-290)? Is the changed-receiver warning seen during a background import (I-GSTR2-RECO-019)?
