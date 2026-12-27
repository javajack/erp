---
title: "GST returns (part 4): inward statements and imports"
description: "The supplier-statement record, GSTR-2A, 2B and IMS downloads and uploads, and how rows are identified, replaced, amended and removed."
sidebar:
  order: 98
---

Everything on this part is [India]. An **inward record** is one document a supplier or the portal reports to the buyer. A **book** is a purchase invoice, bill of entry or ISD recipient invoice. **IMS** is the portal's Invoice Management System.

## Requirements: the inward record

### GSTR-R-201 Record and permissions

The system must keep one tracked, non-submittable record per inward document: company and both GSTINs, document type (invoice, credit note, debit note, ISD invoice, ISD credit note, bill of entry), supply type, classification (B2B, B2BA, CDNR, CDNRA, ISD, ISDA, IMPG, IMPGSEZ, ECOM, ECOMA, TDS, TCS), bill and original bill data, value, taxes, filing, credit, amendment, decision and declaration fields, plus optional rate lines (number, rate, taxable value, IGST, CGST, SGST, cess) ([I-GSTR2-RECO-001](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-001), [I-GSTR2-RECO-003](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-003), [I-GSTR2-RECO-004](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-004), [I-GSTR2-RECO-264](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-264), [I-GSTR2-RECO-265](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-265), [I-GSTR2-RECO-266](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-266)). Link search uses supplier name, bill date, number and value ([I-GSTR2-RECO-267](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-267)). Rights: System Manager full; Accounts Manager without create, write and delete; Accounts User read, report, export; imports bypass document permissions ([I-GSTR2-RECO-002](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-002)). Both workspaces (reconciliation and IMS) are non-submitting single forms ([I-GSTR2-RECO-005](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-005), [I-GSTR2-RECO-006](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-006)).

### GSTR-R-202 Derived flags on save

A classification ending in A sets "amended"; a supplier filing date sets the filing flags; neither is cleared later. A blank classification fails ([I-GSTR2-RECO-007](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-007)). An empty local IMS decision inherits the previous portal decision, and amendment linking runs only for records whose match status is not Amended and that have an amendment flag or another return period ([I-GSTR2-RECO-008](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-008)).

### GSTR-R-203 Deletion

Deleting a record linked to a book must set that book to Unreconciled; a pointer to another inward record needs no cleanup; the claim month is not recalculated ([I-GSTR2-RECO-009](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-009)).

## Requirements: statement identity and upsert

### GSTR-R-204 Identity and refresh

Look up by bill number, classification, supplier GSTIN and bill date widened to the GST year (1 April to 31 March). Add document type when given, supplier period when the number is absent, and credit availability for ISD and ISDA. The recipient GSTIN is not part of the key ([I-GSTR2-RECO-011](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-011), [I-GSTR2-RECO-025](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-025)). Update the match or create it, overwriting every incoming field including empty ones; lookup and insert are not locked ([I-GSTR2-RECO-010](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-010)).

### GSTR-R-205 Protect unsent declarations

If the stored IMS decision is non-empty and differs from the previous portal action, and the reduction switch, declared amounts or remarks differ, keep the stored values and flag the declaration for upload ([I-GSTR2-RECO-012](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-012)). Because an IMS download first blanks the previous action, every record with a filled decision (including No Action) counts, so its differing local declaration survives and is queued even with no user change.

### GSTR-R-206 Portal rejection and acknowledgement

- An incoming portal "Rejected" on an unlinked record saves the local action and sets Ignore; a later non-rejected import does not restore it ([I-GSTR2-RECO-013](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-013)).
- After a successful upload set previous action to the sent action (No Action if none) and clear the declaration flag on every record matching the identity filters, across recipients ([I-GSTR2-RECO-014](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-014)).
- Records listed in the portal's error report are skipped (key: number and supplier GSTIN) ([I-GSTR2-RECO-087](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-087)). The original request is read back from the request log; if missing, acknowledgement stops and records stay pending ([I-GSTR2-RECO-115](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-115)).

### GSTR-R-207 Amendments

1. Counterpart section: for an amendment, the first original code (order B2B, CDNR, ISD, IMPG, IMPGSEZ, ECOM) contained in its classification, so IMPGSEZ resolves to IMPG; for an original, the A-suffixed code (imports map to themselves) ([I-GSTR2-RECO-015](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-015)).
2. Predecessor: original number and exact date, supplier GSTIN, counterpart class; else another amendment with those coordinates; recipient not restricted ([I-GSTR2-RECO-016](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-016)).
3. New amendment: if the predecessor already points to another amendment, move that pointer to the new one and treat that earlier amendment as the predecessor from here on. Unless the predecessor is already Amended, mark it Amended with No Action, point it to the successor and copy its match status, action and link fields to the successor, filling a missing other return period from the supplier period ([I-GSTR2-RECO-017](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-017)).
4. Original arriving after its amendment (not flagged amended, with another return period): mark it Amended with No Action even if no amendment is found, and link to the amendment if found ([I-GSTR2-RECO-018](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-018)).
5. Receiver GSTIN changed: clear the link, mark Amended with No Action, warn about reversal (when the predecessor had a link) without blocking and without changing the book ([I-GSTR2-RECO-019](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-019)).

## Requirements: downloads and uploads

### GSTR-R-208 Access

All endpoints with a registration check: GSTIN must resolve to a company the user can read; "All" requires a company ([I-GSTR2-RECO-020](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-020)). File probing and date helpers have no tool check of their own ([I-GSTR2-RECO-278](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-278)). Regeneration and status calls must check a server-chosen permission; the source checks whatever document type the caller names ([I-GSTR2-RECO-289](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-289)).

### GSTR-R-209 Which months

- Available months: from the start of the range to the earlier of its end and today (2A) or, for 2B, the earlier of its end and the previous month from day 14 onward, else two months back; nothing when the start is later ([I-GSTR2-RECO-168](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-168)).
- Non-2A months are restricted by the GSTR-3B logs' filing preference: a Quarterly month only if divisible by 3; months without a log are dropped when any log exists ([I-GSTR2-RECO-169](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-169)).
- Remove 2B months marked never to redownload (even when forced); unless forced, remove any month that has a log row ([I-GSTR2-RECO-189](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-189)). Named periods resolve to dates ([I-GSTR2-RECO-177](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-177)).
- Import logs hold per GSTIN, type, period and class: empty flag, request id, retry time, no-redownload flag ([I-GSTR2-RECO-190](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-190), [I-GSTR2-RECO-256](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-256)).

### GSTR-R-210 Run a manual download

Require registration and write access; one running job per GSTIN and return type; validate the login before queueing; job timeout 1800 seconds ([I-GSTR2-RECO-175](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-175)). Refresh filing status, when live lookup is allowed, if the latest filed 3B month is earlier than the month before the latest month being downloaded ([I-GSTR2-RECO-187](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-187), [I-GSTR2-RECO-188](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-188)); a download error is shown to the user and the job ends normally ([I-GSTR2-RECO-187](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-187)). A valid session is cached 15 minutes ([I-GSTR2-RECO-259](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-259)). A login-code request stops an IMS download before queueing ([I-GSTR2-RECO-275](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-275)).

### GSTR-R-211 GSTR-2A

- Request B2B, B2BA, CDN, CDNA, ISD, IMPG, IMPGSEZ, ECOM, ECOMA, TDS, TCS in that order ([I-GSTR2-RECO-035](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-035), [I-GSTR2-RECO-260](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-260)).
- "No documents" logs an empty category; a token logs a queued category and excludes it; "not applicable" is skipped ([I-GSTR2-RECO-036](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-036)).
- Any other error or an empty block aborts the period before saving and ends the run ([I-GSTR2-RECO-037](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-037)).
- Refusal: the envelope must be non-empty with exactly the requested GSTIN and period ([I-GSTR2-RECO-046](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-046)).
- Keep the raw data with queued categories preserved; an absent, non-excluded category is processed as empty ([I-GSTR2-RECO-047](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-047)).

### GSTR-R-212 GSTR-2B

- Per month: "not generated" records a protected no-data result if that month's return is portal-filed, else remembers the first such month for regeneration ([I-GSTR2-RECO-038](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-038)). Filing evidence is a filed 3B log with acknowledgement, else a portal refresh when enabled ([I-GSTR2-RECO-039](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-039)).
- No documents and inapplicable record data not found (inapplicable also blocks redownload); queued records the request id and delay; none of these touches stored rows ([I-GSTR2-RECO-040](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-040)). An early request or other error alerts and continues, writing no log ([I-GSTR2-RECO-041](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-041)).
- Multi-part responses: fetch every part, fold them (numbers under one key add, null never overwrites), save once; a missing part aborts and ends the run ([I-GSTR2-RECO-042](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-042)).
- Refusal: non-empty block with the requested GSTIN; the period is not compared ([I-GSTR2-RECO-048](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-048)). Store the raw copy, log the month (which resets earlier empty or queued flags) and import documents and rejections ([I-GSTR2-RECO-049](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-049)).
- At the end notify queued work, finish progress if the last period had no data, and signal regeneration ([I-GSTR2-RECO-043](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-043)).

### GSTR-R-213 Regeneration

Request and poll by reference ([I-GSTR2-RECO-053](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-053), [I-GSTR2-RECO-054](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-054)). The browser polls after 2, 3, 15, 30, 60, 120, 300, 600, 720 seconds and redownloads that period on success ([I-GSTR2-RECO-255](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-255)). The source ends its wait on the first in-progress answer, so it redownloads only when the first reply is already successful; wait for a terminal status instead.

### GSTR-R-214 Raw statement and queued files

The raw statement is a locked, private compressed file per return, period and registration, keeping the requested stored sections beneath the new payload (new keys win) and clearing the section summary ([I-GSTR2-RECO-257](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-257)). A job every 5 minutes fetches each outstanding request id (the stored retry time is ignored); empty 2A clears that category; other failures delete the log; success saves, for 2A with unreceived categories excluded ([I-GSTR2-RECO-052](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-052)). Queued-file answers are passed back until ready; each file's hash must match ([I-GSTR2-RECO-263](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-263)). Portal codes: no documents, not generated, early, queued, inapplicable, authorisation failure, no generation needed; an unknown failure code raises ([I-GSTR2-RECO-261](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-261)). The "data not found" flag on a 2A import log is cleared when 2B shows that supplier month and class ([I-GSTR2-RECO-051](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-051)).

### GSTR-R-215 Upload a statement file

Refusals, in order: no write permission; the requested month does not equal the month probed from the file exactly (an unreadable file, a GSTR-1 shaped file posing as 2A or an unsupported type probes nothing); the file GSTIN is missing, differs from a specific selection, is not among the company's non-ISD registrations (All does not waive this) or company access fails ([I-GSTR2-RECO-173](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-173), [I-GSTR2-RECO-174](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-174), [I-GSTR2-RECO-277](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-277), [I-GSTR2-RECO-172](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-172)). A file is sales-shaped if it has outward keys or a b2b or b2ba supplier without the filing-status key ([I-GSTR2-RECO-045](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-045)).

### GSTR-R-216 Dispatch categories

Run every category the return supports, except excluded ones, even if the payload lacks it (absent means empty) ([I-GSTR2-RECO-050](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-050)). Snapshot existing names, update supplier registrations, save each transaction, report progress and settle leftovers ([I-GSTR2-RECO-056](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-056)). Header amounts are replaced by line sums when lines exist, without rounding ([I-GSTR2-RECO-058](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-058)); each feed filters its leftovers by recipient and category ([I-GSTR2-RECO-059](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-059)).

### GSTR-R-217 Field reading

| Source | Key points | Rules |
|---|---|---|
| General | Missing fields and unknown codes become null and overwrite; period "Mon-yy" becomes MMYYYY; dates read day first, converted from India time | [I-GSTR2-RECO-055](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-055) |
| Nested supplier sections | B2B and ECOM use inv, notes nt, ISD doclist; imports and TDS, TCS flat, except 2B IMPGSEZ under boe | [I-GSTR2-RECO-057](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-057) |
| 2A supplier | GSTIN, 3B filed flag, filing and cancellation dates, supplier period; no name | [I-GSTR2-RECO-060](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-060), [I-GSTR2-RECO-061](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-061) |
| 2B supplier | GSTIN, name, period, filing date, generation date, statement month | [I-GSTR2-RECO-064](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-064), [I-GSTR2-RECO-065](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-065) |
| B2B, ECOM | Type, supply type, place (unknown code blank), reverse charge, rate factor 1 or 0.65 (null is 1), IRN, ITC availability and reason (2B), originals on amendments | [I-GSTR2-RECO-068](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-068), [I-GSTR2-RECO-069](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-069), [I-GSTR2-RECO-070](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-070) |
| Notes | 2A: note number, type and date override invoice identity; 2B: number and type override, the invoice date field is kept | [I-GSTR2-RECO-071](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-071), [I-GSTR2-RECO-072](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-072) |
| Imports | Value = taxable + IGST + cess; 2B credit is Yes | [I-GSTR2-RECO-073](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-073) |
| ISD | Value = IGST + CGST + SGST + cess | [I-GSTR2-RECO-074](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-074), [I-GSTR2-RECO-075](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-075) |
| TDS | Deducted amount is both taxable and document value; no cess | [I-GSTR2-RECO-076](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-076) |
| TCS | Taxable and supply value kept separately | [I-GSTR2-RECO-077](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-077) |
| Registration name | Legal name, else trade name | [I-GSTR2-RECO-034](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-034) |

Amended 2A distributions keep no original document identity ([I-GSTR2-RECO-288](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-288)). Supplier registrations are stamped with update time, and a cancellation date sets Cancelled ([I-GSTR2-RECO-062](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-062)).

### GSTR-R-218 Leftover rows

| Feed | Effect on rows not seen in the refresh | Rules |
|---|---|---|
| 2A | Delete unfiled rows of that recipient, class and supplier month, whatever created them; queued categories excluded | [I-GSTR2-RECO-063](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-063) |
| 2B | Blank the statement month and download flag, keep the row | [I-GSTR2-RECO-066](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-066) |
| 2B rejected list | Only when leftovers exist, delete one record per rejection found by identity plus recipient, not limited to leftovers | [I-GSTR2-RECO-067](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-067) |
| IMS | Blank previous action and declaration flag for all rows of the class and type, then delete unseen IMS-only, unfiled rows | [I-GSTR2-RECO-079](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-079), [I-GSTR2-RECO-285](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-285) |

An IMS save runs all six categories, so a queued or missing category is emptied too ([I-GSTR2-RECO-285](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-285)). The new system must remove only for categories the portal actually answered (see Do not copy).

### GSTR-R-219 IMS snapshot

Download B2B, B2BA, CN, CNA, DN, DNA for period ALL; queued ones are logged; create the IMS return log ([I-GSTR2-RECO-044](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-044), [I-GSTR2-RECO-078](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-078), [I-GSTR2-RECO-258](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-258), [I-GSTR2-RECO-262](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-262)). Map portal actions A, R, P, N to Accepted, Rejected, Pending, No Action; pending allowed only if the block flag is N; a supplier counts as filed unless the status is exactly "Not Filed"; missing status counts as filed ([I-GSTR2-RECO-080](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-080)). Reduction flags set only on Y; for amendments and credit notes a null declared amount defaults to supplier tax unless the request flag is N ([I-GSTR2-RECO-081](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-081)). Dates exchange as day-month-year, originals included ([I-GSTR2-RECO-082](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-082), [I-GSTR2-RECO-083](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-083)).

One running download per registration ([I-GSTR2-RECO-108](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-108)).

## Requirements: scheduled work

### GSTR-R-220 Daily automatic work

Gate: API enabled with secret, not sandbox, automatic reconciliation on, today's weekday switch on (Tuesday and Friday default on) ([I-GSTR2-RECO-197](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-197)).

- 02:00: one deduplicated job ([I-GSTR2-RECO-195](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-195)). Start month = current month minus (configured months - 1), default 2 months; companies with a Returns credential ([I-GSTR2-RECO-196](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-196)). Only registrations with an unexpired session ([I-GSTR2-RECO-198](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-198)). Force 2A from the later of the start and the day after the latest filed month, then fill missing 2A and 2B over the whole window ([I-GSTR2-RECO-199](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-199)).
- 04:00: reconcile every selected company with All, both statements, ignored excluded, without permission check; one failure stops the rest ([I-GSTR2-RECO-200](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-200)).

## Requirements: screen behaviour of imports

### GSTR-R-221 Dialogs and progress

The form defaults company and This Fiscal Year, offers All plus non-ISD registrations ([I-GSTR2-RECO-237](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-237)), ignores stale completeness replies ([I-GSTR2-RECO-238](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-238)), offers to recover missing 2B data ([I-GSTR2-RECO-239](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-239)), and imports by dialog with history ([I-GSTR2-RECO-176](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-176), [I-GSTR2-RECO-250](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-250), [I-GSTR2-RECO-251](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-251), [I-GSTR2-RECO-252](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-252), [I-GSTR2-RECO-253](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-253)). Progress finishes only at 100 percent of the last period; orange or red messages suppress the success headline ([I-GSTR2-RECO-254](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-254)).

### GSTR-R-222 Missing 2B check

A 2B month is missing if a registration has no log for an applicable month, a data-not-found log or a pending request; a no-data month keeps warning, and a range whose start month is after the latest month available for 2B raises no warning ([I-GSTR2-RECO-192](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-192), [I-GSTR2-RECO-191](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-191), [I-GSTR2-RECO-284](/kb/rules/i-gstr2-reco-3/#i-gstr2-reco-284), [I-GSTR2-RECO-170](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-170)).

## Worked examples

**2B availability** ([I-GSTR2-RECO-168](/kb/rules/i-gstr2-reco-2/#i-gstr2-reco-168)). On 13 December the newest 2B month is October; on 14 December it is November.

**Fiscal window of identity** ([I-GSTR2-RECO-011](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-011)). A bill dated 15 February 2026 searches 1 April 2025 to 31 March 2026, so the same number in April 2026 is a different document.

**Lines replace header** ([I-GSTR2-RECO-058](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-058)). Header IGST 100 with lines 60 and 39.99 becomes 99.99.

**Leftovers** ([I-GSTR2-RECO-063](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-063), [I-GSTR2-RECO-066](/kb/rules/i-gstr2-reco-1/#i-gstr2-reco-066)). A supplier removes invoice X before filing: the next 2A import of that month deletes it; a 2B import of that month only blanks its statement month.
