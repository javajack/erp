---
title: "GST returns (part 5): purchase reconciliation, credit month and IMS"
description: "Matching inward records to books, classifying differences, deciding actions, the input credit claim month and Invoice Management System decisions."
sidebar:
  order: 99
---

Everything on this part is [India]. Records and imports are in part 4.

## Requirements: candidates

### GSTR-R-301 Run a reconciliation

Running requires write permission on the tool and is skipped during install or migration. It processes B2B, CDNR, ISD, IMPG, IMPGSEZ and ECOM in order with their amendment classes (imports have none), then returns the rows; matching writes links, statuses and claim months before returning ([I-GSTR2-RECO-171](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-171)). The scope comes from the form's company, registration, return, dates and ignored switch ([I-GSTR2-RECO-170](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-170)). The browser requires company or GSTIN, return and both dates ([I-GSTR2-RECO-240](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-240)).

### GSTR-R-302 Inward population

Exclude Amended, TDS, TCS and, by default, Ignore ([I-GSTR2-RECO-005](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-005)). A specific GSTIN matches exactly; All with a company uses its linked addresses including ISD, and All without one accepts any recipient GSTIN ([I-GSTR2-RECO-128](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-128)). In 2B mode require the statement month in range, except linked unamended rows without a statement month whose supplier period is in range (full view); combined mode accepts statement, supplier or other period ([I-GSTR2-RECO-129](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-129)). Unmatched rows have no match status ([I-GSTR2-RECO-130](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-130)). Credit notes and ISD credit notes are compared with all amounts negated ([I-GSTR2-RECO-131](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-131)).

- Without company permission the GSTIN list lookup is blocked ([I-GSTR2-RECO-128](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-128)).

### GSTR-R-303 Book candidates

| Book | Candidate conditions | Amounts and date | Rules |
|---|---|---|---|
| Purchase invoice | Submitted, in scope, status not Not Applicable, items Taxable or Zero-Rated; category Regular, Tax Deductor, Tax Collector or ISD for B2B, CDNR, ISD, ECOM, else SEZ, Overseas or UIN; return flag matches; posting date in window; status not Reconciled or Match Found | Signed item sums; returns use posting date, others bill date else posting date | [I-GSTR2-RECO-132](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-132), [I-GSTR2-RECO-133](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-133), [I-GSTR2-RECO-134](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-134) |
| Bill of entry | Submitted, same item rule; SEZ purchases for IMPGSEZ, Overseas otherwise; same window and status | Header taxable total; tax heads are the absolute value of the signed item sums, per head; supplier GSTIN only for SEZ | [I-GSTR2-RECO-135](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-135), [I-GSTR2-RECO-136](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-136) |
| ISD recipient invoice | Submitted, status not Not Applicable, credit flag matching, posting date in window, not already linked by an inward record (Reconciled or Match Found status is not tested) | Distributed tax sums with sign; taxable and reverse charge zero; bill date = posting date | [I-GSTR2-RECO-137](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-137), [I-GSTR2-RECO-138](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-138) |

All three are also limited to the company, to the company GSTIN (any populated one for All) and, with ignored rows off, exclude status Ignored ([I-GSTR2-RECO-133](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-133), [I-GSTR2-RECO-135](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-135), [I-GSTR2-RECO-137](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-137)).

Window: for automatic matching the start is the GST fiscal year start of (report start minus one year); the end is the report end ([I-GSTR2-RECO-141](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-141)). Links already held are listed by type and name ([I-GSTR2-RECO-139](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-139)). Linked books stay in the report even across registration or dates, but a cancelled or Not Applicable book does not come back ([I-GSTR2-RECO-140](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-140)).

## Requirements: matching

### GSTR-R-304 Order of passes

CDNR: debit notes against non-returns, then credit notes against returns. ISD: ISD invoice then ISD credit note the same way. Other categories: non-returns. A pass with no inward rows is skipped. Candidates are grouped by supplier GSTIN; ISD uses recipient invoices then legacy purchases; imports use bills of entry. Run registration rules first, then PAN rules on survivors (not for IMPG, ISD or ISDA) ([I-GSTR2-RECO-142](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-142)).

### GSTR-R-305 Match rules

All rules require the same GST fiscal year (label from bill date, book falling back to posting date) ([I-GSTR2-RECO-148](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-148)). Registration rules also require the same supplier GSTIN; PAN rules the same PAN (GSTIN without first 2 and last 3 characters) ([I-GSTR2-RECO-143](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-143), [I-GSTR2-RECO-145](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-145)). "Equal" means recipient GSTIN, place of supply and reverse charge are equal. Amounts compare taxable value and each tax (PAN rules: taxable, combined GST and cess).

| Order | Level | Number | Equal | Amounts | Status | Rules |
|---|---|---|---|---|---|---|
| 1 | GSTIN | exact | yes | exact | Exact Match | [I-GSTR2-RECO-143](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-143) |
| 2 | GSTIN | fuzzy | yes | exact | Suggested Match | [I-GSTR2-RECO-143](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-143) |
| 3 | GSTIN | exact | yes | within 1 | Suggested Match | [I-GSTR2-RECO-143](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-143) |
| 4 | GSTIN | fuzzy | yes | within 1 | Suggested Match | [I-GSTR2-RECO-143](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-143) |
| 5 | GSTIN | exact | no | none | Mismatch | [I-GSTR2-RECO-144](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-144) |
| 6 | GSTIN | fuzzy | no | none | Mismatch | [I-GSTR2-RECO-144](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-144) |
| 7 | GSTIN | none | yes | within 1 | Mismatch | [I-GSTR2-RECO-144](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-144) |
| 8, 9 | PAN | exact, then fuzzy | yes | within 1 | Mismatch | [I-GSTR2-RECO-145](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-145) |
| 10 | PAN | fuzzy | no | none | Mismatch | [I-GSTR2-RECO-145](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-145) |
| 11 | PAN | none | yes | within 1 | Mismatch | [I-GSTR2-RECO-145](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-145) |

Numberless rules (7 and 11) also reject dates more than 10 days apart except for CDNR ([I-GSTR2-RECO-144](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-144), [I-GSTR2-RECO-145](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-145), [I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146)).

### GSTR-R-306 Comparisons

- Stop at the first failing field. Exact treats null, zero and blank as alike; rounding accepts an absolute difference of at most 1 with no prior rounding; an empty field list passes; an unknown mode is refused ([I-GSTR2-RECO-147](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-147)).
- Fuzzy number: both numbers present and dates at most 10 days apart. Clean each: remove both years of the fiscal year, full-year/short-year and short forms, with hyphen, slash or no separator; turn slashes and hyphens into spaces; collapse spaces; strip leading zeros. Accept a partial ratio of 100, else a single-candidate score of at least 90 ([I-GSTR2-RECO-149](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-149), [I-GSTR2-RECO-150](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-150)). A statement row with a number but no bill date fails with an error.
- Before a tolerant cess comparison add non-ad-valorem cess into cess; before combined GST compute CGST + SGST + IGST if missing. These changes persist for later candidates ([I-GSTR2-RECO-151](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-151)).

### GSTR-R-307 Consume pairs and persist

Within each rule each book takes its first successful inward row; both are removed from further matching and the inward match is written at once ([I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146)). Set inward match status and link; after the rule set the matched books to Match Found, even for a mismatch; then recalculate claim months of linked books ([I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146), [I-GSTR2-RECO-152](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-152)). The source defines no tie-break; a new system must (Architecture-neutral requirement, [I-GSTR2-RECO-146](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-146)).

## Requirements: rows, differences and statuses

### GSTR-R-308 Assemble rows

Restrict to named documents when names are given, else full view; each inward row consumes the book keyed by its link name once; remaining books appear alone ([I-GSTR2-RECO-155](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-155), [I-GSTR2-RECO-157](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-157), [I-GSTR2-RECO-158](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-158)). A full-view refresh also happens when both name lists are empty. Missing purchase shows Only in 2A/2B; missing inward shows Only in Books with action Ignore for ignored books, else No Action ([I-GSTR2-RECO-162](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-162)). In 2B view a linked row without statement month shows Matched but Not in 2B ([I-GSTR2-RECO-156](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-156), [I-GSTR2-RECO-158](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-158)). For supplier GSTIN, bill number, bill date and reverse charge the book value wins over the inward value; a classification missing on the inward row is inferred from the book's GST category (return B2B becomes CDNR; ISD ITC classification wins) ([I-GSTR2-RECO-159](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-159), [I-GSTR2-RECO-163](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-163)). Supplier name: book party, inward, registration legal or trade name, else Unknown, then the latest inward name ([I-GSTR2-RECO-160](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-160), [I-GSTR2-RECO-161](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-161)).

### GSTR-R-309 Differences

Taxable difference = round(inward taxable - book taxable, 2). Tax difference = round(sum of inward CGST, SGST, IGST, cess, non-ad-valorem cess - book sum, 2) ([I-GSTR2-RECO-164](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-164)). One-sided rows carry the whole amount (negated when only the book exists). Rounding follows the system method (legacy banker's default: scale by 100, round to 8 decimals, half toward positive infinity; banker's and commercial as their definitions) ([I-GSTR2-RECO-165](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-165), [I-GSTR2-RECO-166](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-166)). Labels for paired rows: add "Rounding Difference" for Exact or Suggested when either difference exceeds 0.01, then name each unequal field ([I-GSTR2-RECO-167](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-167)). Non-ad-valorem cess can be labelled as a cess difference although totals agree. Exports flatten the rows and derive PAN ([I-GSTR2-RECO-153](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-153)).

## Requirements: manual work

### GSTR-R-310 Candidates and preview

Searching requires write permission; blank from date defaults to 1 April of the fiscal year of (form from date - 1 year), blank to date to the form's to date ([I-GSTR2-RECO-280](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-280)). Book search filters posting range and supplier (no supplier filter for bills of entry); linked books are hidden unless "show matched" ([I-GSTR2-RECO-185](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-185)). Inward search filters supplier, bill date, statement month (2B mode, within the form's dates, not the search range) and class by book type; linked rows hidden unless shown ([I-GSTR2-RECO-186](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-186), [I-GSTR2-RECO-127](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-127)). The preview needs write permission and compares any two named documents; the inward row is held to the view filters, the book to company and ignored filters but not dates or GSTIN ([I-GSTR2-RECO-154](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-154), [I-GSTR2-RECO-178](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-178), [I-GSTR2-RECO-210](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-210), [I-GSTR2-RECO-214](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-214)).

### GSTR-R-311 Manual link

Missing name or type: do nothing. Otherwise release the inward record's old book (to Unreconciled) and every other inward record on the requested book, then set Manual Match and Match Found and recalculate the claim month. No check is made on company, amounts or submission ([I-GSTR2-RECO-118](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-118), [I-GSTR2-RECO-119](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-119), [I-GSTR2-RECO-179](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-179), [I-GSTR2-RECO-104](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-104)). The invoice tab replaces the affected rows ([I-GSTR2-RECO-211](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-211), [I-GSTR2-RECO-279](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-279)).

- Refused without write permission on the reconciliation tool (on IMS, without IMS write) ([I-GSTR2-RECO-179](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-179), [I-GSTR2-RECO-104](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-104)).
- A released inward record also has its decisions reset as on unlink ([I-GSTR2-RECO-118](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-118)).

### GSTR-R-312 Unlink

Only rows with both names; set books Unreconciled, keep claim month ([I-GSTR2-RECO-120](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-120)). Clear link fields; status Unlinked if excluded from rematch, else blank; reset local action to No Action except Ignore and Pending, and reset only an Accepted IMS decision ([I-GSTR2-RECO-121](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-121)). The browser confirms and offers exclusion, off by default ([I-GSTR2-RECO-180](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-180), [I-GSTR2-RECO-212](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-212), [I-GSTR2-RECO-105](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-105)).

- Refused without tool (or IMS) write permission ([I-GSTR2-RECO-180](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-180), [I-GSTR2-RECO-105](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-105)).
- The book type and name sent are not compared with the stored link ([I-GSTR2-RECO-120](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-120)).

### GSTR-R-313 Local decisions

Accept only linked rows, Ignore only unlinked rows (no other check) ([I-GSTR2-RECO-182](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-182)). Store the action on inward rows; books become Reconciled (Accept), Unreconciled (Pending), Ignored (Ignore); claim month is not recalculated ([I-GSTR2-RECO-183](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-183), [I-GSTR2-RECO-287](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-287)). The browser also forbids Pending on Only in Books rows and updates the screen before the reply ([I-GSTR2-RECO-248](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-248), [I-GSTR2-RECO-249](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-249), [I-GSTR2-RECO-247](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-247)).

- Refused without write permission on the tool ([I-GSTR2-RECO-182](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-182)).

### GSTR-R-314 Copy supplier details to books

- Only bill number and date; refusal on an empty or other field list ([I-GSTR2-RECO-122](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-122)).
- Only stored links to purchase invoices or bills of entry, and only populated values that differ; refusal notices for no complete match or nothing to change ([I-GSTR2-RECO-123](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-123), [I-GSTR2-RECO-286](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-286)). Draft and cancelled books are candidates.
- Check company, type and field write access for all before writing; Administrator skips only the field check ([I-GSTR2-RECO-124](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-124)). Copying itself needs tool (or IMS) write permission ([I-GSTR2-RECO-181](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-181), [I-GSTR2-RECO-106](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-106)).
- With the uniqueness setting, skip a new purchase invoice number already used on another non-cancelled purchase invoice of the supplier in that fiscal year ([I-GSTR2-RECO-125](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-125)).
- Write the passing ones, record versions, report skips ([I-GSTR2-RECO-126](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-126)). No document validation runs; a new system must decide which to run. Screens reload ([I-GSTR2-RECO-181](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-181), [I-GSTR2-RECO-213](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-213), [I-GSTR2-RECO-106](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-106)).

### GSTR-R-315 Cancelled and new books

Document validation sets a purchase Unreconciled if it has a supplier GSTIN, is in scope and is not Composition, Unregistered or Overseas, else Not Applicable; bills of entry set Unreconciled; draft recipient invoices too ([I-GSTR2-RECO-217](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-217)). Cancelling a book blanks match status and link and sets No Action on the inward records linked to it, but keeps their IMS decision ([I-GSTR2-RECO-218](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-218)). A purchase started from a portal-only row carries the inward snapshot; before save it warns on differing fields (tax sums rounded to inward precision) without blocking; after submit it links back when the source form has the reconciliation tabs and its invoice tab is active ([I-GSTR2-RECO-214](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-214), [I-GSTR2-RECO-215](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-215), [I-GSTR2-RECO-216](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-216)).

## Requirements: input credit claim month

### GSTR-R-316 Default and validation

Claim month (MMYYYY or Deferred) on purchase invoices, bills of entry and ISD recipient invoices. Out-of-scope documents are cleared; an empty value is filled with the posting month ([I-GSTR2-RECO-021](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-021)). Refusals: empty (required, unless mandatory checks are bypassed) or not "Deferred" or MMYYYY ([I-GSTR2-RECO-023](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-023)). After submit only a changed value is validated (opening purchases, and purchases without company GSTIN whose company is outside India or Unregistered, skip it) ([I-GSTR2-RECO-022](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-022)). A month whose GSTR-3B is filed only warns ([I-GSTR2-RECO-024](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-024)).

### GSTR-R-317 Offered months

Deferred first, then months from the earlier of current month and November after the fiscal year (the statutory deadline, November of the next year for April to December postings) down to the earlier of fiscal year start and posting month minus 3; filed months stay selectable with a badge; the list is not enforced on save ([I-GSTR2-RECO-025](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-025), [I-GSTR2-RECO-026](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-026)). Without a company GSTIN or posting date no months are offered ([I-GSTR2-RECO-026](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-026)). Months order by year then month ([I-GSTR2-RECO-027](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-027)). Reports select by claim month (Deferred or empty never matches) or posting date ([I-GSTR2-RECO-028](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-028)).

### GSTR-R-318 Recalculation priority

1. A current value in the filed-month set stays.
2. Explicit IMS Rejected or Pending gives Deferred.
3. Explicit Accepted or No Action with an IMS month gives that month.
4. A matched inward record with Rejected or Pending gives Deferred.
5. Else the later of posting month and statement (2B) month; filed months are not skipped ([I-GSTR2-RECO-029](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-029), [I-GSTR2-RECO-030](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-030)).

Reconciliation recalculates every matched book ([I-GSTR2-RECO-031](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-031)). IMS decisions recalculate linked books; Rejected and Pending only move books with a real period ([I-GSTR2-RECO-032](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-032)). Bulk writes skip validation and add an audit comment ([I-GSTR2-RECO-033](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-033)). Unfiled user choices, including Deferred, are overwritten; drafts, cancelled and out-of-scope books are not excluded ([I-GSTR2-RECO-290](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-290)).

## Requirements: IMS

### GSTR-R-319 View and match

Showing IMS invoices is a write: it needs IMS write permission and runs matching with no date limit over unmatched inward rows with a previous portal action (Invoice, then Debit Note, then Credit Note) using registration then PAN rules ([I-GSTR2-RECO-088](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-088), [I-GSTR2-RECO-097](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-097)). Candidates are submitted, in-scope, non-reverse-charge purchases of the company and GSTIN (returns for the Credit Note pass, non-returns otherwise), status Unreconciled, category Regular, Tax Deductor, Tax Collector or ISD, not place-of-supply ineligible ([I-GSTR2-RECO-092](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-092), [I-GSTR2-RECO-094](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-094)). Book amounts are item sums of all treatments ([I-GSTR2-RECO-093](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-093)). Credit notes show negated amounts, declarations not negated ([I-GSTR2-RECO-090](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-090)). The list contains all rows with a previous action; upload pending unless actions are equal and no declaration is dirty ([I-GSTR2-RECO-089](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-089), [I-GSTR2-RECO-098](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-098), [I-GSTR2-RECO-099](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-099)). Preview and search ([I-GSTR2-RECO-103](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-103), [I-GSTR2-RECO-273](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-273), [I-GSTR2-RECO-107](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-107), [I-GSTR2-RECO-271](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-271)). Link, unlink and copy check IMS write permission but not that the names belong to the form company or GSTIN; copy adds access checks on the books ([I-GSTR2-RECO-274](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-274)). Link choices include invoices of every company and registration ([I-GSTR2-RECO-271](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-271)).

### GSTR-R-320 Decide

Values: Accepted, Rejected, Pending, No Action; write permission required; no server check of ownership, pending allowed or linkage ([I-GSTR2-RECO-100](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-100)). Rejected on unlinked rows saves the local action and sets Ignore; any other decision on a still unlinked row restores it if the old decision was Rejected ([I-GSTR2-RECO-101](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-101)). Then recalculate claim months, apply declaration overrides and reload ([I-GSTR2-RECO-102](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-102)). The server must add the browser's restrictions (Design decision: the client checks can be bypassed; [I-GSTR2-RECO-100](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-100), [I-GSTR2-RECO-228](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-228)).

Browser restrictions: drop Pending where not allowed, drop Accepted on portal-only rows; warn (not block) on unfiled suppliers when accepting ([I-GSTR2-RECO-227](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-227), [I-GSTR2-RECO-228](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-228)). Accepting a linked credit note or amendment whose signed tax differs by more than 1 in any head (and reduction not blocked) requires review ([I-GSTR2-RECO-229](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-229)). Review shows declarations; remarks required when below supplier value ([I-GSTR2-RECO-230](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-230)); fill from supplier or from the lower of book and supplier ([I-GSTR2-RECO-231](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-231)); closing cancels the whole action ([I-GSTR2-RECO-232](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-232)).

### GSTR-R-321 Declared reversal

Server: each head = max(0, min(requested, supplier amount)); CGST and SGST then both take their smaller; reduction required if any non-zero; no rounding ([I-GSTR2-RECO-095](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-095)). Skip blocked or missing records; mark for upload only if remarks or values changed ([I-GSTR2-RECO-096](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-096)). Entered with negative credit-note values the fill shortcuts declare nil ([I-GSTR2-RECO-270](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-270)).

- No check of company, GSTIN, document type or an Accepted decision ([I-GSTR2-RECO-096](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-096)).

### GSTR-R-322 Upload payload

Send absolute taxable and tax amounts, document value unchanged, action code only if not No Action ([I-GSTR2-RECO-084](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-084)). Remarks only for Accepted, Rejected, Pending and not blocked ([I-GSTR2-RECO-085](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-085)). Reduction only for Accepted, declaration-capable, not blocked: all zero sends "not required"; else "required" with the four amounts only if any differs from supplier tax at 2 decimals ([I-GSTR2-RECO-086](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-086)). Group by document type and amendment (B2B, B2BDN, B2BCN plus A) ([I-GSTR2-RECO-112](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-112)). Save sends decisions other than No Action; reset sends No Action rows; changed or dirty rows only ([I-GSTR2-RECO-091](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-091)).

### GSTR-R-323 Save, reset, poll

Require registration access, write on IMS and on the return log, an existing IMS log and no unfinished save or reset ([I-GSTR2-RECO-109](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-109), [I-GSTR2-RECO-110](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-110)). The pending check is unlocked, so two saves can both send; a new system must serialise. Poll the first unfinished action: IP unchanged, P, PE, ER recorded and notified; P with nothing outstanding ([I-GSTR2-RECO-113](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-113)). P and PE queue acknowledgement of successful rows only ([I-GSTR2-RECO-114](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-114), [I-GSTR2-RECO-087](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-087)). Refresh-and-reupload downloads first and stops if anything queued ([I-GSTR2-RECO-111](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-111)). Browser: upload saves then resets, polls after 2, 3, 15, 30, 60, 120, 300, 600, 720 seconds, offers resynchronisation on PE or ER and treats a final IP as success ([I-GSTR2-RECO-233](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-233), [I-GSTR2-RECO-234](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-234)), then marks rows uploaded ([I-GSTR2-RECO-235](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-235)). IMS flows: company, GSTIN and period required ([I-GSTR2-RECO-220](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-220), [I-GSTR2-RECO-221](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-221), [I-GSTR2-RECO-222](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-222)).

### GSTR-R-324 Periods, suggestions and summaries

Offered months, newest first: from the current month (when the cutoff is last month or later, else last month) down to but excluding the cutoff, which is the latest filed GSTR-3B month, else seven months back; never before July 2017; the list can be empty ([I-GSTR2-RECO-116](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-116), [I-GSTR2-RECO-276](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-276)). A row whose bill or posting date is after the month end is shown "Suggested Mark as Pending" ([I-GSTR2-RECO-224](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-224)).

## Requirements: summaries, exports and screen

### GSTR-R-325 Summaries

By status (reconciliation: share of rows with action other than No Action, 2 decimals), by supplier (same, with a title row) and IMS counts by category and decision ([I-GSTR2-RECO-219](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-219), [I-GSTR2-RECO-225](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-225), [I-GSTR2-RECO-226](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-226), [I-GSTR2-RECO-242](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-242), [I-GSTR2-RECO-243](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-243)). Views, filters and hovers ([I-GSTR2-RECO-206](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-206), [I-GSTR2-RECO-207](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-207), [I-GSTR2-RECO-208](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-208), [I-GSTR2-RECO-209](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-209), [I-GSTR2-RECO-223](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-223), [I-GSTR2-RECO-241](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-241), [I-GSTR2-RECO-244](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-244), [I-GSTR2-RECO-268](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-268), [I-GSTR2-RECO-269](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-269)). A Cancelled registration is shown Active if the bill date is before the cancellation date ([I-GSTR2-RECO-208](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-208)).

### GSTR-R-326 Exports and supplier mail

Workbook needs export permission; summaries come from the browser, detail is requeried; filing flags as Yes or No; totals by spreadsheet formula; differing paired cells red ([I-GSTR2-RECO-201](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-201), [I-GSTR2-RECO-202](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-202), [I-GSTR2-RECO-203](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-203), [I-GSTR2-RECO-204](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-204), [I-GSTR2-RECO-205](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-205), [I-GSTR2-RECO-245](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-245), [I-GSTR2-RECO-282](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-282), [I-GSTR2-RECO-283](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-283)). The supplier attachment is created by a permission-only check as a non-private file and no message is sent automatically ([I-GSTR2-RECO-246](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-246), [I-GSTR2-RECO-281](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-281)). IMS export needs IMS export permission and writes the rows the browser sends ([I-GSTR2-RECO-117](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-117), [I-GSTR2-RECO-236](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-236)).

- The exported action percentage is the count of acted rows, not divided by the group's rows, so it shows as count x 100 percent ([I-GSTR2-RECO-202](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-202)).

## Worked examples

**Fuzzy and rounding** ([I-GSTR2-RECO-149](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-149), [I-GSTR2-RECO-150](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-150), [I-GSTR2-RECO-151](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-151)). Fiscal year 2025-2026. Book "INV/2025-26/0042", statement "0042", dates 3 days apart, taxable 1,000.00 against 1,000.60. Cleaning removes "2025-26", turns slashes into spaces and strips leading zeros at the start only, giving "INV 0042" and "42". The partial ratio of "42" within "INV 0042" is 100, so fuzzy passes. The difference 0.60 is within 1: rule 4, Suggested Match. The difference 1.01 would fail rules 3 and 4.

**Differences** ([I-GSTR2-RECO-131](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-131), [I-GSTR2-RECO-164](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-164)). Credit note: taxable 5,000 with CGST 450 and SGST 450 on both sides; compared as -5,000, -450, -450; differences zero.

**Claim month** ([I-GSTR2-RECO-029](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-029), [I-GSTR2-RECO-030](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-030)). Posted 10 June, matched with 2B month 072026: claim 072026. If the supplier invoice is Pending in IMS: Deferred. If the book already holds 062026 and June is filed: stays 062026.

**Declaration** ([I-GSTR2-RECO-095](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-095), [I-GSTR2-RECO-086](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-086)). Supplier CGST 90, SGST 90; request CGST 60, SGST 40: both become 40; sent as required with IGST 0, CGST 40, SGST 40, cess 0.
