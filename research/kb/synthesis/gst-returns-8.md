---
title: "GST returns (part 8): ITC-04, statement exports and GST reports"
description: "The job-work statement, the GSTR-2A and 2B workbook export, purchase, sales, HSN, ISD and balance reports, and supporting return behaviour."
sidebar:
  order: 102
---

Everything on this part is [India]. Requirements resting only on the reporting and remaining packages carry [single pass].

## Requirements: ITC-04 job work

**ITC-04** reports goods sent to a job worker (Table 4) and received back (Table 5A).

### GSTR-R-601 Report filters

Category, from and to date are required and the from date must not be after the to date; the screen report enforces this, the export does not (I-GSTR3B-ISD-248). [single pass] corroboration: (I-RPT-053, I-RPT-054, I-RPT-055, I-RPT-056). Company is optional in the queries. The screen defaults to the previous half year (I-RPT-053).

### GSTR-R-602 Dispatch selection

Table 4: submitted stock entries with purpose Send to Subcontractor where bill-to GSTIN (empty if null) differs from bill-from, and return subcontracting receipts where supplier GSTIN differs from company GSTIN, reported with stored signs (I-GSTR3B-ISD-250, I-GSTR3B-ISD-251, I-RPT-057). Items: fixed assets are Capital Goods, others Inputs; missing code takes name, missing description and place empty, absent treatment Not Defined; rate = CGST + SGST + IGST rates; total tax includes both cesses; total = taxable + tax (I-GSTR3B-ISD-249, I-RPT-058).

### GSTR-R-603 Receipts and original challans

Table 5A: Material Transfer returns (worker bills from, company bills to) and non-return subcontracting receipts, both only where the two registrations differ (I-GSTR3B-ISD-253, I-GSTR3B-ISD-254, I-RPT-059). Original challans come from reference links, type-matched to stock entries and receipts; several links multiply rows, none leaves the number empty (I-GSTR3B-ISD-252, I-RPT-059).

### GSTR-R-604 Period code

Given start and end (year and month), extend the end month by 12 per later year; take the first code whose range contains both: 13 (April-June), 14 (July-September), 15 (October-December), 16 (January-March), 17 (April-September), 18 (months 10-15), 19 (months 4-15). fp = code followed by the start date's calendar year. Outside all ranges the export is refused (I-GSTR3B-ISD-256, I-RPT-061). A January-March range carries the calendar year, not the financial-year start (I-GSTR3B-ISD-256).

### GSTR-R-605 Build the JSON

1. Run both tables, stock entries before receipts, regardless of the screen category (I-GSTR3B-ISD-257).
2. Flag invalid data when any receipt lacks an original challan (I-GSTR3B-ISD-257).
3. Dispatches group by invoice number: challan date, flag N, items with absolute quantity, value and combined cess, three rates; goods type 8b inputs, 7b otherwise (I-GSTR3B-ISD-258, I-RPT-062).
4. Receipts group by original and worker challan, skipping those without an original; signed quantity; nature Job Work (I-GSTR3B-ISD-259).
5. Units resolve by the configured map, else standard code, else description, else OTH, and the code is exported; a place written number-name exports its number (a bare number expands to number and name) (I-GSTR3B-ISD-260, I-RPT-063).
6. Omit empty values but keep zero; round value, rates, cess and quantity to 2 decimals with system rounding (I-GSTR3B-ISD-261, I-RPT-064).
7. Return gstin, fp, the flag and file name ITC-04-Gov-GSTIN-fp.json (I-GSTR3B-ISD-255).

Refusals: missing export right (I-GSTR3B-ISD-255); a receipt with a challan number but no original date aborts the export (I-GSTR3B-ISD-389). With the flag set the browser asks before downloading (I-GSTR3B-ISD-392, I-RPT-060).

### GSTR-R-606 Portal format conversion

Import direction: received goods take challan numbers from the first item only; dispatch entries sum value, rates and cess into header totals; later duplicates win; a received-goods entry without items fails (I-GSTR3B-ISD-262, I-GSTR3B-ISD-264, I-REST-169). Export adds both challan numbers to each receipt item (I-GSTR3B-ISD-263). Sections m2jw and table5A are routed by module (I-GSTR3B-ISD-265).

## Requirements: GSTR-2A and 2B workbook export

A singleton export workspace takes company, GSTIN, return type (default GSTR-2B) and a month range; change tracking is off; System Manager, Accounts Manager and Accounts User (I-GSTR3B-ISD-197).

### GSTR-R-611 Access

Sync, summary, status, build and download need export permission, and a specific GSTIN also needs read on its company and on the export document for it, and a GSTIN no company owns is refused; All requires a company (I-GSTR3B-ISD-266). Month bounds need only export permission (I-GSTR3B-ISD-268, I-GSTR3B-ISD-382). Only registered return types are supported (I-GSTR3B-ISD-267).

### GSTR-R-612 Months

GSTR-2A from July 2017 to the current month; GSTR-2B from July 2020 to last month from day 14, else two months back; requested dates are clipped; an empty range is refused (I-GSTR3B-ISD-268, I-GSTR3B-ISD-269).

### GSTR-R-613 Sync

Intersect selected months with the supported range, remove 2B months marked never to redownload; nothing left returns a notice (I-GSTR3B-ISD-270). Authenticate first (cache 15 minutes; OTP replies go back to the caller), then queue after commit with timeout 1800 seconds (I-GSTR3B-ISD-271). Download, delete exports of the logs and rebuild summaries (I-GSTR3B-ISD-274). Fetch and store as in part 4: sections per category, queued and inapplicable handling, multipart merge, a missing part stops (I-GSTR3B-ISD-275, I-GSTR3B-ISD-276, I-GSTR3B-ISD-277). The raw payload is stored per log after checking GSTIN (and 2A period), under a file lock, clearing the cached summary; an empty or mismatched payload is refused (I-GSTR3B-ISD-386).

### GSTR-R-614 Sync status and summaries

A month is synced when its log holds raw data (I-GSTR3B-ISD-273, I-GSTR3B-ISD-297, I-GSTR3B-ISD-384). Summaries build from raw data on demand and are cached only if they have sections; they write on read (I-GSTR3B-ISD-272, I-GSTR3B-ISD-292, I-GSTR3B-ISD-293, I-GSTR3B-ISD-383). Count one document per flat record or nested document, sum stored amounts without netting credit notes, exclude rejected documents (I-GSTR3B-ISD-294). Lines replace document amounts; 2A documents without lines are counted with zero amounts (I-GSTR3B-ISD-295); other sections use their own fields (I-GSTR3B-ISD-296). Government note keys are aliased (I-GSTR3B-ISD-298); 2B credit reversals form one section (I-GSTR3B-ISD-299). Sections rank B2B, B2BA, CDNR, CDNRA, ISD, ISDA, ECOM, ECOMA, IMPG, IMPGSEZ, TDS, TCS; range totals sum months (I-GSTR3B-ISD-289, I-GSTR3B-ISD-290). Credit cards: available = nonrevsup + isdsup + revsup + imports minus othersup (from available and unavailable); unavailable first three of unavailable; reversal nonrevsup; each rounded to 2 decimals (I-GSTR3B-ISD-300), summed across months (I-GSTR3B-ISD-291).

### GSTR-R-615 Build, reuse and deliver

| Step | Requirement | Rules |
|---|---|---|
| Reuse | Private file on a requested log, created after both the latest sync and 24 hours ago | I-GSTR3B-ISD-286, I-GSTR3B-ISD-278 |
| Queue | Long queue, 1500 seconds, one per file name; second requester gets busy | I-GSTR3B-ISD-279 |
| Worker | Rechecks freshness, builds and stores privately with date, time and hash | I-GSTR3B-ISD-280, I-GSTR3B-ISD-282 |
| Name | One workbook, else zip; grouping monthly default, all when one group | I-GSTR3B-ISD-284, I-GSTR3B-ISD-285, I-GSTR3B-ISD-283, I-GSTR3B-ISD-306 |
| Group | Financial-year buckets of 1, 3, 6 or 12 months; "all" is one group across years | I-GSTR3B-ISD-305 |
| Notify | Realtime; a link notification after more than 60 seconds | I-GSTR3B-ISD-281 |
| Download | Permission, fresh file re-derived from the request; access logged | I-GSTR3B-ISD-287, I-GSTR3B-ISD-385 |
| Sweep | Daily 03:00 delete tagged files older than a day, or the given logs | I-GSTR3B-ISD-288 |

Refusals: a selection with no data asks to synchronise (I-GSTR3B-ISD-283); absent or stale file on download (I-GSTR3B-ISD-287).

### GSTR-R-616 Workbook content

Payloads of the months are merged, later nulls not erasing, numbers adding (I-GSTR3B-ISD-303). Rows: one per 2B document with line totals replacing amounts (I-GSTR3B-ISD-312); supplier sheets write per-item rows, a total row and a blank (I-GSTR3B-ISD-323); oversized tabs continue at Part 2 and on, maximum sheet row 1,048,576 including headers (I-GSTR3B-ISD-309). The 2A workbook leaves the ISDA and TDSA tabs unfilled (I-GSTR3B-ISD-320). Column layout, routing, labels and readme: (I-GSTR3B-ISD-301, I-GSTR3B-ISD-302, I-GSTR3B-ISD-304, I-GSTR3B-ISD-307, I-GSTR3B-ISD-308, I-GSTR3B-ISD-310, I-GSTR3B-ISD-311, I-GSTR3B-ISD-313, I-GSTR3B-ISD-314, I-GSTR3B-ISD-315, I-GSTR3B-ISD-316, I-GSTR3B-ISD-317, I-GSTR3B-ISD-318, I-GSTR3B-ISD-319, I-GSTR3B-ISD-320, I-GSTR3B-ISD-321, I-GSTR3B-ISD-322, I-GSTR3B-ISD-324, I-GSTR3B-ISD-325, I-GSTR3B-ISD-326, I-GSTR3B-ISD-327). TCS returned supplies = round(gross - net, 2) (I-GSTR3B-ISD-326). Styling (I-GSTR3B-ISD-337, I-GSTR3B-ISD-338, I-GSTR3B-ISD-339, I-GSTR3B-ISD-340, I-GSTR3B-ISD-341, I-GSTR3B-ISD-342, I-GSTR3B-ISD-343, I-GSTR3B-ISD-375, I-GSTR3B-ISD-387).

### GSTR-R-617 Export screen

(I-GSTR3B-ISD-328, I-GSTR3B-ISD-329, I-GSTR3B-ISD-330, I-GSTR3B-ISD-331, I-GSTR3B-ISD-332, I-GSTR3B-ISD-333, I-GSTR3B-ISD-334, I-GSTR3B-ISD-335, I-GSTR3B-ISD-336, I-GSTR3B-ISD-358). Sync needs the API enabled with a secret or the configuration flag that stands in for it (I-GSTR3B-ISD-331). Progress: fetch = half of reported, save = 50 plus half (I-GSTR3B-ISD-333).

## Requirements: GST reports [single pass]

### GSTR-R-621 Access to reports [single pass]

Every report needs a role (Custom Role replaces the standard list; empty means all), report permission on its reference document type, not disabled, and select permission on linked filter values (I-RPT-166, I-RPT-167). Row permissions filter results; server totals sum numeric cells and average percentages over all rows (I-RPT-168, I-RPT-169). Standard role lists and totals: (I-RPT-150, I-RPT-151, I-RPT-152, I-RPT-153, I-RPT-154, I-RPT-155, I-RPT-156, I-RPT-157, I-RPT-158, I-RPT-159, I-RPT-160, I-RPT-161, I-RPT-162, I-RPT-163, I-RPT-164, I-RPT-165). A live run that passes 15 seconds marks the report prepared for later requests, unless automation is off (I-RPT-170).

### GSTR-R-622 Sales register [single pass]

Requires company and ordered date range (I-RPT-085, I-RPT-086). Lines: submitted in-scope invoices (I-RPT-088); invoice totals net of GST refund charges (I-RPT-089). Settle per invoice and rate as in part 2 before any category filter (I-RPT-090); HSN view combines by invoice, HSN, rate, treatment and unit, rounding quantity to 9 and money to 2 (I-RPT-091). Large-consumer and class precedence as in part 2 (I-RPT-092, I-RPT-093, I-RPT-094, I-RPT-095, I-RPT-096, I-RPT-087). Overview: subcategory amounts and distinct counts, parents sum children; a negative adjustment removes counts double-counted across nil, operator and other sets (I-RPT-097, I-RPT-098). Columns and totals: (I-RPT-099, I-RPT-100), export of the summary (I-RPT-110).

Note: the large-consumer threshold is above 250,000 up to 31 July 2024 and above 100,000 afterwards, strictly, and only for interstate supplies (I-RPT-092).

### GSTR-R-623 HSN summaries and filing file [single pass]

Outward: company and a GSTIN that belongs to it are required (I-RPT-105, I-RPT-104); settled items filtered by exact HSN (I-RPT-106); split B2B and B2C by a checkbox, set when the start date is 1 May 2025 or later (I-RPT-103, I-REST-183). Inward: purchases and bills only, reversal copies excluded (I-RPT-101, I-RPT-102). Group by HSN, unit and rate; sum and round each to 2; value = rounded sum of taxable and taxes (I-RPT-107, I-RPT-108). Rows: (I-RPT-109). Filing export: rows numbered including skipped totals, non-total rows need an HSN, description cut to 30 characters; split file has hsn_b2b and hsn_b2c (I-RPT-111, I-RPT-112, I-RPT-113).

- Inward cess comes out as zero: the queries and the grouping use different field names (I-RPT-108).
- The filing export needs Sales Invoice access and both dates (I-RPT-111).

### GSTR-R-624 Inward registers and ITC availed [single pass]

Purchase register and GSTR-3B Details: sections 4 and 5; claim period or posting date (I-RPT-065, I-RPT-066, I-RPT-067, I-RPT-068, I-RPT-081, I-RPT-082, I-RPT-083, I-RPT-084). Amounts and journals as in part 6 (I-RPT-069, I-RPT-070, I-RPT-071, I-RPT-072, I-RPT-073, I-RPT-074, I-RPT-075, I-RPT-076). Overview: subcategory counts and parent sums, net credit = available - reversed, visible totals skip duplicate reclaim journals (I-RPT-077, I-RPT-078, I-RPT-079, I-RPT-080, I-REST-185). ITC availed summary: purchases, bills and recipient invoices, excluding bill-applicable, ISD, out-of-scope and place-restricted purchases (bill lines matching no Item are dropped), classed as imports of goods, services, reverse charge (unregistered or registered), ISD or domestic, then capital, service or input (imported services and ISD are not split) (I-RPT-141, I-RPT-142, I-RPT-143, I-RPT-144, I-RPT-145, I-RPT-146, I-RPT-147, I-RPT-148, I-RPT-149).

### GSTR-R-625 Ledger-based reports [single pass]

| Report | Requirement | Rules |
|---|---|---|
| Account-wise summary | Submitted documents; non-opening and in scope (bills of entry are not tested for either); item credit = base net x tax rate / 100 + cess; extra tax is spread over pre-GST charges, last takes remainder, and the eligible share of each counts as availed; for purchases, journal reversals subtract availed credit | I-RPT-019, I-RPT-020, I-RPT-021, I-RPT-022, I-RPT-023, I-RPT-024, I-RPT-025, I-RPT-026, I-RPT-027, I-RPT-028, I-RPT-029 |
| Advance detail | Output accounts required; paid, allocated and converted amounts per payment | I-RPT-030, I-RPT-031, I-RPT-032, I-RPT-033, I-RPT-034, I-RPT-035 |
| GST balance | Trial (opening, debit, credit, closing) or by registration; company ledger read needed; missing registration warns | I-RPT-036, I-RPT-037, I-RPT-038, I-RPT-039, I-RPT-040, I-RPT-041, I-RPT-042, I-RPT-043, I-RPT-044, I-RPT-045 |
| Rate-wise summary | Buckets by rate or treatment | I-RPT-114, I-RPT-115, I-RPT-116 |

Fill missing registrations: unlock fields, set journals to the first registration, copy voucher registrations to ledger rows in committed batches of 100,000, relock when none pending; needs Journal Entry write per company (I-RPT-046, I-RPT-047, I-RPT-048, I-RPT-049, I-RPT-050, I-RPT-051, I-RPT-052).

### GSTR-R-626 ISD register [single pass]

Company and ordered dates required (I-RPT-131, I-RPT-132, I-RPT-133, I-RPT-134, I-RPT-135). Purchase view: submitted ISD purchases by rate; interstate by category or state prefix (I-RPT-136, I-RPT-137). Distribution and received views sum stored values by document and eligibility (I-RPT-138, I-RPT-139). Totals count an invoice value once (I-RPT-140). Bulk distribution from a purchase (I-REST-206, I-REST-207, I-REST-208, I-REST-209, I-REST-210, I-REST-211, I-REST-212) repeats part 7; screen defaults and filters (I-REST-213, I-REST-214, I-REST-215, I-REST-216, I-REST-217, I-REST-218, I-REST-219, I-REST-220, I-REST-221). The server filter keeps negative non-zero branches (I-REST-210).

### GSTR-R-627 Other report screens [single pass]

Customs summary (assessable = taxable - duty, charge columns by account) (I-RPT-001, I-RPT-002, I-RPT-003, I-RPT-004, I-RPT-005, I-RPT-006, I-RPT-007, I-RPT-008). GSTIN status report and forced lookup (I-RPT-117, I-RPT-118, I-RPT-119, I-RPT-120, I-RPT-121, I-RPT-122, I-RPT-123, I-RPT-124, I-RPT-125). API usage (I-RPT-126, I-RPT-127, I-RPT-128, I-RPT-129, I-RPT-130).

- Customs summary: company and ordered dates required; submitted bills only (I-RPT-002, I-RPT-003, I-RPT-004).
- GSTIN status: a party type other than Customer or Supplier is refused; a forced lookup refuses a wrong length or check digit (I-RPT-117, I-RPT-123).
- API usage: both dates required (I-RPT-126).

## Requirements: shared return helpers [single pass]

### GSTR-R-631 Mapping of sections and codes [single pass]

Outward categories map to portal keys and sheets; inward codes keep separate 2A and 2B variants; IMS types map to CDNR and CDNRA (I-REST-165, I-REST-167, I-REST-168). Excluded totals: combined and split HSN, documents issued and section 52; tax totals also exclude reverse-charge B2B and section 9(5) (I-REST-166). Portal field translation emits all fields on full downloads so stale values clear; sparse sends only present ones; replacing a code keeps an unknown one, decoding one blanks an unknown one (I-REST-154, I-REST-155, I-REST-156, I-REST-157, I-REST-158, I-REST-159, I-REST-162, I-REST-163, I-REST-164). Item amounts accumulate or replace document totals without rounding (I-REST-160, I-REST-161).

### GSTR-R-632 Periods, pickers, portal session [single pass]

Period text and financial year, month limits, company registrations, status badges, claim month following the posting date (I-REST-174, I-REST-175, I-REST-176, I-REST-181, I-REST-183, I-REST-184, I-REST-236). OTP retry and regeneration polling (I-REST-190, I-REST-191, I-REST-192). Exported file delivery (I-REST-239). Return filters and detail screens (I-REST-223, I-REST-224, I-REST-225, I-REST-226, I-REST-227, I-REST-228, I-REST-229, I-REST-230, I-REST-231, I-REST-232, I-REST-233, I-REST-234, I-REST-235). Installation defaults enable the outward API, unfiled comparison, transaction freeze, ISD expense distribution and automatic recipient invoices, and reconciliation on Tuesday and Friday with period two (I-REST-061).

### GSTR-R-633 Audit trail [single pass]

When the audit trail is on it cannot be switched off and linked ledger deletion is impossible; change tracking of the protected types cannot be turned off; change history of the protected vouchers, including bills of entry and ISD invoices, cannot be edited or deleted (I-REST-002, I-REST-003, I-REST-004, I-REST-010, I-REST-011, I-REST-012, I-REST-013).

## Worked examples

**ITC-04 period** (I-GSTR3B-ISD-256). April 2026 to September 2026: code 17, fp 172026. October 2026 to March 2027: months 10 to 15, code 18, fp 182026.

**2B months** (I-GSTR3B-ISD-269). On 13 December a request to December is clipped to October; on 14 December to November.
