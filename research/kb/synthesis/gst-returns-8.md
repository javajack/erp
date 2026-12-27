---
title: "GST returns (part 8): ITC-04, statement exports and GST reports"
description: "The job-work statement, the GSTR-2A and 2B workbook export, purchase, sales, HSN, ISD and balance reports, and supporting return behaviour."
sidebar:
  order: 102
---

Everything on this part is [India].

## Requirements: ITC-04 job work

**ITC-04** reports goods sent to a job worker (Table 4) and received back (Table 5A).

### GSTR-R-601 Report filters

Category, from and to date are required and the from date must not be after the to date; the screen report enforces this, the export does not (I-GSTR3B-ISD-248). Corroboration: (I-RPT-053, I-RPT-054, I-RPT-055, I-RPT-056). Company is optional in the queries. The screen defaults to the previous half year (I-RPT-053).

### GSTR-R-602 Dispatch selection

Table 4: submitted stock entries with purpose Send to Subcontractor where bill-to GSTIN (empty if null) differs from bill-from, and return subcontracting receipts where supplier GSTIN differs from company GSTIN, reported with stored signs (I-GSTR3B-ISD-250, I-GSTR3B-ISD-251, I-RPT-057). Items: fixed assets are Capital Goods, others Inputs; missing code takes name, missing description and place empty, absent treatment Not Defined; rate = CGST + SGST + IGST rates; total tax includes both cesses; total = taxable + tax (I-GSTR3B-ISD-249, I-RPT-058).

- Rows are those posted within both dates inclusive, for the company and company-side GSTIN when given; the unit is the line unit for stock entries and the stock unit for receipts; each source is ordered by document number descending, which is the challan number (I-RPT-056, I-RPT-057).

### GSTR-R-603 Receipts and original challans

Table 5A: Material Transfer returns (worker bills from, company bills to) and non-return subcontracting receipts, both only where the two registrations differ (I-GSTR3B-ISD-253, I-GSTR3B-ISD-254, I-RPT-059). Original challans come from reference links, type-matched to stock entries and receipts; several links multiply rows, none leaves the number empty (I-GSTR3B-ISD-252, I-RPT-059).

- The job worker challan of a stock return is the stock entry number, with the line unit; of a subcontracting receipt it is the supplier delivery note (empty if none), with the receipt number as original invoice and the stock unit. The screen report keeps rows without an original challan (I-RPT-059).

### GSTR-R-604 Period code

Given start and end (year and month), extend the end month by 12 per later year; take the first code whose range contains both: 13 (April-June), 14 (July-September), 15 (October-December), 16 (January-March), 17 (April-September), 18 (months 10-15), 19 (months 4-15). fp = code followed by the start date's calendar year. Outside all ranges the export is refused (I-GSTR3B-ISD-256, I-RPT-061). A January-March range carries the calendar year, not the financial-year start (I-GSTR3B-ISD-256).

- A partial range, such as one month, takes the first code that contains it. The source does not check here that the start is not after the end, and does not require a registration: the file then carries an empty gstin and a file name built from the missing value (I-RPT-061).

### GSTR-R-605 Build the JSON

1. Run both tables, stock entries before receipts, regardless of the screen category (I-GSTR3B-ISD-257).
2. Flag invalid data when any receipt lacks an original challan (I-GSTR3B-ISD-257).
3. Dispatches group by invoice number: state, challan number and date, flag N and no job worker GSTIN; items with absolute quantity, value and combined cess, three rates, description and unit; goods type 8b inputs, 7b otherwise (I-GSTR3B-ISD-258, I-RPT-062).
4. Receipts group by original and worker challan, skipping those without an original; signed quantity; nature Job Work. The group carries the worker GSTIN, state and flag N; each line carries both challan numbers and dates (I-GSTR3B-ISD-259, I-RPT-062).
5. Units resolve by the configured map, else standard code, else description, else OTH, and the code is exported; a place written number-name exports its number (a bare number expands to number and name) (I-GSTR3B-ISD-260, I-RPT-063).
6. Omit empty values but keep zero; round value, rates, cess and quantity to 2 decimals with system rounding (I-GSTR3B-ISD-261, I-RPT-064).
7. Return gstin, fp, the flag and file name ITC-04-Gov-GSTIN-fp.json (I-GSTR3B-ISD-255).

Refusals: missing export right (I-GSTR3B-ISD-255); a receipt with a challan number but no original date aborts the export (I-GSTR3B-ISD-389). With the flag set the browser asks before downloading (I-GSTR3B-ISD-392, I-RPT-060). The source checks the export right against the report name instead of a document type, so users other than the administrator are expected to get a not-found failure (I-RPT-060). Design decision: our system checks a real export right, one held on a document type. [decision GSTR-R-605]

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

## Requirements: GST reports

### GSTR-R-621 Access to reports

Every report needs a role (Custom Role replaces the standard list; empty means all), report permission on its reference document type, not disabled, and select permission on linked filter values (I-RPT-166, I-RPT-167). Row permissions filter results; server totals sum numeric cells without rounding and average percentages over all rows (in a tree report, rows under a parent are left out of both) (I-RPT-168, I-RPT-169). A total column that links to a currency shows the first row's value (I-RPT-169). Standard role lists and totals: (I-RPT-150, I-RPT-151, I-RPT-152, I-RPT-153, I-RPT-154, I-RPT-155, I-RPT-156, I-RPT-157, I-RPT-158, I-RPT-159, I-RPT-160, I-RPT-161, I-RPT-162, I-RPT-163, I-RPT-164, I-RPT-165). A live run that passes 15 seconds marks the report prepared for later requests, unless automation is off (I-RPT-170).

### GSTR-R-622 Sales register

Requires company and ordered date range (I-RPT-085, I-RPT-086). Lines: submitted in-scope invoices (I-RPT-088); invoice totals net of GST refund charges (I-RPT-089). Settle per invoice and rate as in part 2 before any category filter (I-RPT-090); HSN view combines by invoice, HSN, rate, treatment and original unit (before conversion to the GST unit), rounding quantity to 9 and money to 2 (I-RPT-091). Large-consumer and class precedence as in part 2 (I-RPT-092, I-RPT-093, I-RPT-094, I-RPT-095, I-RPT-096, I-RPT-087). Overview: subcategory amounts and distinct counts, parents sum children; a negative adjustment removes counts double-counted across nil, operator and other sets (I-RPT-097, I-RPT-098). Columns and totals: (I-RPT-099, I-RPT-100), export of the summary (I-RPT-110).

- An unregistered note that is an export or passes the large-consumer test is "Credit/Debit Notes (Unregistered)", typed EXPWP or EXPWOP for an export and B2CL otherwise, while a smaller domestic unregistered note counts as other consumer sales (nil, exempt and non-GST rows and operator reverse charge are set aside first) (I-RPT-093); nil-group rows are typed by interstate or intrastate and registered or unregistered recipient (I-RPT-094).
- A category filter tests the requested category directly, so overlapping rows can match (the nil group includes export rows); the operator filter matches any operator GSTIN (I-RPT-095).
- Overview counts distinct invoice numbers. With the e-commerce operator setting off (the default), a line with an operator GSTIN and reverse charge is missing from the overview amounts (I-RPT-097).
- The count adjustment is minus the sum of the three pairwise overlaps of the nil, operator and other invoice sets, added only if they overlap, even with the operator setting off (I-RPT-098).
- The overview total adds the top-level rows and the count adjustment, plus only the taxable value of the section 9(5) child row; other child rows and the operator parent are left out (I-RPT-100).
- The summary file holds the whole report result; filters typed into the grid do not narrow it (I-RPT-110).

Note: the large-consumer threshold is above 250,000 up to 31 July 2024 and above 100,000 afterwards, strictly, and only for interstate supplies (I-RPT-092).

### GSTR-R-623 HSN summaries and filing file

Outward: company and a GSTIN that belongs to it are required (I-RPT-105, I-RPT-104); settled items filtered by exact HSN, after the invoice rounding settlement (I-RPT-106); split B2B and B2C by a checkbox, set when the start date is 1 May 2025 or later, which the user may still change; if no value is passed there is no split (I-RPT-103, I-RPT-106, I-REST-183). Inward: purchases and bills only, reversal copies excluded (I-RPT-101, I-RPT-102). Group by HSN, unit and rate; sum and round each to 2; value = rounded sum of taxable and taxes (I-RPT-107, I-RPT-108). Rows: (I-RPT-109). Filing export: rows numbered including skipped totals, non-total rows need an HSN, description cut to 30 characters; split file has hsn_b2b and hsn_b2c (I-RPT-111, I-RPT-112, I-RPT-113).

- Inward cess comes out as zero: the queries and the grouping use different field names (I-RPT-108).
- The filing export needs Sales Invoice access and both dates (I-RPT-111).
- An end date before the start date is refused; equal or missing dates pass this check. A missing GSTIN, one of another company, or no permission on the company is refused (I-RPT-104, I-RPT-105).
- Inward drops only lines classed ITC Reversed, so an ineligible line copied for reversal counts once under its own class; all other classes are kept (I-RPT-102).
- Inward differs from outward: no rounding settlement across an invoice's lines (values are rounded only when summed per group), service lines keep their quantity (outward sets it to zero), purchases applicable for distribution are included (the ITC availed summary excludes them), and documents are picked by posting date unless the claim period basis, which the screen selects by default, is chosen (I-RPT-101) (I-RPT-180).
- The unit is exported as its government code, OTH if unknown; a unit containing a hyphen on a code starting 99 becomes NA (I-RPT-109).
- The filing export adds tax totals without further rounding. The source skips total rows only by the literal label "Total", so it treats a translated label as an HSN line (I-RPT-112). Design decision: our system marks total rows independently of language, so a total row is never exported as an HSN line. [decision GSTR-R-623]

### GSTR-R-624 Inward registers and ITC availed

Purchase register and GSTR-3B Details: sections 4 and 5; claim period or posting date (I-RPT-065, I-RPT-066, I-RPT-067, I-RPT-068, I-RPT-081, I-RPT-082, I-RPT-083, I-RPT-084). Amounts and journals as in part 6 (I-RPT-069, I-RPT-070, I-RPT-071, I-RPT-072, I-RPT-073, I-RPT-074, I-RPT-075, I-RPT-076). Overview: subcategory counts and parent sums, net credit (section 4) = available - reversed, visible totals subtract reversed values and skip duplicate reclaim journals (I-RPT-077, I-RPT-078, I-RPT-079, I-RPT-080, I-REST-185). ITC availed summary: purchases, bills and recipient invoices, excluding bill-applicable, ISD, out-of-scope and place-restricted purchases (bill lines matching no Item are dropped), classed as imports of goods, services, reverse charge (unregistered or registered), ISD or domestic, then capital, service or input (imported services and ISD are not split) (I-RPT-141, I-RPT-142, I-RPT-143, I-RPT-144, I-RPT-145, I-RPT-146, I-RPT-147, I-RPT-148, I-RPT-149).

- A purchase line is classed by first match: composition group (nil-rated or exempt treatment, or composition supplier), then non-GST, then its credit class as available credit, or ineligible when the header reason is the place-of-supply restriction; the line ineligibility flag alone does not move it. Composition, exempt and non-GST lines are left out of section 4, and lines with an empty credit class out of both sections (I-RPT-072).
- A parent count is the sum of its child counts, without removing documents counted in two children (I-RPT-078). The purchase register overview shows zero as its total in every column (I-RPT-080).
- ITC availed includes returns, debit and credit notes at their stored signs and no journal entries; without a GSTIN it covers the whole company (I-RPT-142). Recipient invoices are not filtered by eligibility (I-RPT-145).

### GSTR-R-625 Ledger-based reports

| Report | Requirement | Rules |
|---|---|---|
| Account-wise summary | Submitted documents; non-opening and in scope (bills of entry are not tested for either, and journals are not tested for scope); item credit = base net x tax rate / 100 + cess; extra tax is spread over pre-GST charges, last takes remainder, and the eligible share of each counts as availed; for purchases, journal reversals subtract availed credit | I-RPT-019, I-RPT-020, I-RPT-021, I-RPT-022, I-RPT-023, I-RPT-024, I-RPT-025, I-RPT-026, I-RPT-027, I-RPT-028, I-RPT-029 |
| Advance detail | Output accounts required; paid, allocated and converted amounts per payment | I-RPT-030, I-RPT-031, I-RPT-032, I-RPT-033, I-RPT-034, I-RPT-035 |
| GST balance | Trial (opening, debit, credit, closing) or by registration; company ledger read needed; missing registration warns | I-RPT-036, I-RPT-037, I-RPT-038, I-RPT-039, I-RPT-040, I-RPT-041, I-RPT-042, I-RPT-043, I-RPT-044, I-RPT-045 |
| Rate-wise summary | Buckets by rate or treatment | I-RPT-114, I-RPT-115, I-RPT-116 |

- Account-wise summary: item tax counts as availed only when the line is not marked ineligible; reverse charge lines count like others, sales use the same columns for output tax, and lines without an expense account are pooled (I-RPT-024). Each non-final share of extra tax is charge x tax ratio; with no pre-GST charge the remainder stays unassigned (I-RPT-028).
- Advance detail: without a period start only payments unallocated today are listed; period mode also lists fully allocated ones (I-RPT-032). Tax sums are in account currency without conversion (I-RPT-033); allocated amounts use the reference amount times the party-side exchange rate, and the summary mode takes only one reference per payment, which can understate them (I-RPT-034).
- GST balance: a tree dimension selection includes its descendants; only ledger rows with no finance book or the selected book count (I-RPT-041).

Fill missing registrations: unlock fields, set submitted journals that use a configured GST account and have no registration to the first registration (even when there are several), copy voucher registrations to GST-account ledger rows in committed batches of 100,000, relock when none pending; needs Journal Entry write per company: companies without it are skipped and named, and the repair is refused only when none qualifies (I-RPT-046, I-RPT-047, I-RPT-048, I-RPT-049, I-RPT-050, I-RPT-051, I-RPT-052).

### GSTR-R-626 ISD register

Company and ordered dates required (I-RPT-131, I-RPT-132, I-RPT-133, I-RPT-134, I-RPT-135). Purchase view: submitted ISD purchases by rate; interstate by category or state prefix (I-RPT-136, I-RPT-137). Distribution and received views sum stored values by document and eligibility (I-RPT-138, I-RPT-139). Totals count an invoice value once (I-RPT-140). Bulk distribution from a purchase (I-REST-206, I-REST-207, I-REST-208, I-REST-209, I-REST-210, I-REST-211, I-REST-212) repeats part 7; screen defaults and filters (I-REST-213, I-REST-214, I-REST-215, I-REST-216, I-REST-217, I-REST-218, I-REST-219, I-REST-220, I-REST-221). The server filter keeps negative non-zero branches (I-REST-210).

- A recipient state with no known state code stops the query (I-RPT-134).
- Purchase view lists every submitted, distributor-applicable purchase, including restricted, out-of-scope and bill-of-entry ones, with returns at stored signs unless only returns are asked for (I-RPT-136).
- Distribution and received views give one row per document from the stored values, without recalculation; a document with no source rows still shows, and the supplier and purchase filters do not apply (I-RPT-138, I-RPT-139).

### GSTR-R-627 Other report screens

Customs summary (assessable = taxable - duty, charge columns by account) (I-RPT-001, I-RPT-002, I-RPT-003, I-RPT-004, I-RPT-005, I-RPT-006, I-RPT-007, I-RPT-008). GSTIN status report and forced lookup (I-RPT-117, I-RPT-118, I-RPT-119, I-RPT-120, I-RPT-121, I-RPT-122, I-RPT-123, I-RPT-124, I-RPT-125). API usage (I-RPT-126, I-RPT-127, I-RPT-128, I-RPT-129, I-RPT-130).

- Customs summary: company and ordered dates required; submitted bills only (I-RPT-002, I-RPT-003, I-RPT-004).
- GSTIN status: a party type other than Customer or Supplier is refused; a forced lookup refuses a wrong length or check digit (I-RPT-117, I-RPT-123).
- The source forced lookup checks no permission on the registration or party. Design decision: our system checks the user's permission before a forced lookup. [decision GSTR-R-627]
- In the source the lookup result is saved ignoring permissions; a portal "not found" answer (FO8000) is stored as status Invalid, and a cancelled registration without a cancellation date takes the registration date (I-RPT-122, I-RPT-124).
- API usage: the form requires both dates (the report itself does not) (I-RPT-126, I-RPT-127). It counts only India Compliance API requests, the end date included to its last instant, whatever their outcome or company, grouped by URL, by creation date or by referenced record (I-RPT-127, I-RPT-128, I-RPT-130).

## Requirements: shared return helpers

### GSTR-R-631 Mapping of sections and codes

Outward categories map to portal keys and sheets; inward codes keep separate 2A and 2B variants; IMS credit and debit note types map to CDNR and CDNRA (B2B and B2BA keep theirs) (I-REST-165, I-REST-167, I-REST-168). Excluded totals: combined and split HSN, documents issued and section 52; tax totals also exclude reverse-charge B2B and section 9(5) (I-REST-166). Portal field translation emits all fields on full downloads so stale values clear; sparse sends only present ones; replacing a code keeps an unknown one, decoding one blanks an unknown one (a missing differential rate code decodes to 1) (I-REST-154, I-REST-155, I-REST-156, I-REST-157, I-REST-158, I-REST-159, I-REST-162, I-REST-163, I-REST-164). Item amounts accumulate or replace document totals without rounding (I-REST-160, I-REST-161).

- Blank values (null, empty text, empty list or mapping) are dropped from exports while zero and false are kept; a supplied blank overrides a default (I-REST-156, I-REST-164).
- Replacing a document total writes zero when no item contributes; accumulating adds to the existing total, so it must run only once (I-REST-160, I-REST-161).

### GSTR-R-632 Periods, pickers, portal session

Period text and financial year, month limits, company registrations, status badges, claim month following the posting date (I-REST-174, I-REST-175, I-REST-176, I-REST-181, I-REST-183, I-REST-184, I-REST-236). OTP retry and regeneration polling (I-REST-190, I-REST-191, I-REST-192). Exported file delivery (I-REST-239). Return filters and detail screens (I-REST-223, I-REST-224, I-REST-225, I-REST-226, I-REST-227, I-REST-228, I-REST-229, I-REST-230, I-REST-231, I-REST-232, I-REST-233, I-REST-234, I-REST-235). Installation defaults enable the outward API, unfiled comparison, transaction freeze, ISD expense distribution and automatic recipient invoices, and reconciliation on Tuesday and Friday with period two (I-REST-061).

- The claim month is set only on drafts with a posting date, for purchase invoices, bills of entry and ISD recipient invoices; a value of Deferred is kept (I-REST-181).
- Installation also applies every accounting dimension to bills of entry and ISD documents, adds a default India address template and reconciliation email if missing, and keeps the portal login through API access expiry (I-REST-061).

### GSTR-R-633 Audit trail

When the audit trail is on it cannot be switched off and linked ledger deletion is impossible; change tracking of the protected types cannot be turned off; change history of the protected vouchers, including bills of entry and ISD invoices, cannot be edited or deleted (I-REST-002, I-REST-003, I-REST-004, I-REST-010, I-REST-011, I-REST-012, I-REST-013).

- The India module puts these in the protected set: Accounts Settings, Dunning, Invoice Discounting, Journal Entry, Payment Entry, Period Closing Voucher, Process Deferred Accounting, purchase, sales and POS invoices, Asset, Asset Capitalization, Asset Movement, Asset Repair, Asset Depreciation Schedule, Asset Value Adjustment, Delivery Note, Landed Cost Voucher, Purchase Receipt, Stock Entry, Stock Reconciliation, Subcontracting Receipt, Cost Center Allocation, Exchange Rate Revaluation, Bill of Entry, ISD Distribution Invoice and ISD Recipient Invoice (I-REST-002).

### GSTR-R-634 Tax columns on grouped print lines

When a transaction is printed with same items grouped, the system must add up the taxable value and the central, state, integrated, cess and per-quantity cess amounts of the merged lines, as well as quantity and amount. One line per item code is kept, in the first line's place, with rate = amount / quantity (zero for zero quantity) and lines renumbered (I-REST-255).

### GSTR-R-635 Default GST rate on reverse charge rows

When default tax templates are created with a rate other than 18, each shipped tax row must take the chosen rate, or half of it rounded to 3 decimals for a shipped half-rate row, and keep its sign, so that sales reverse charge rows still cancel the forward tax. [decision GSTR-R-635] A template title the company already has is not created again; at exactly 18 the shipped rows are used unchanged (I-REST-259).

- Design decision: the system keeps the sign. The source drops it, so with a custom rate the sales reverse charge rows would add tax; this was read from the code and data and not run (I-REST-259). [decision GSTR-R-635]

### GSTR-R-636 Setup wizard after the base setup

When the setup wizard loads and the base ERP has already completed it, the system must skip the India slides and mark the India module's setup as complete, without checking any company's country (I-REST-260). Marking needs the System Manager role; others are refused before any write (I-REST-068).

### GSTR-R-637 C-Form invoice details

On save, the C-Form check reads each named invoice's C-Form applicability and current tag (I-REST-261). A C-Form is a central sales tax form, not a GST return.

- Design decision: our system also takes invoice date, territory, net total and grand total from the invoice on the server, not from the values the caller sends. A row that names no invoice has no such values, so it adds nothing to the invoiced total. [decision GSTR-R-637] The source sums whatever grand totals the rows carry, including rows without an invoice number, when rows come by import or interface, and does not detect a later change or a different customer or company (I-REST-261, I-REST-045).

## Worked examples

**ITC-04 period** (I-GSTR3B-ISD-256). April 2026 to September 2026: code 17, fp 172026. October 2026 to March 2027: months 10 to 15, code 18, fp 182026.

**2B months** (I-GSTR3B-ISD-269). On 13 December a request to December is clipped to October; on 14 December to November.
