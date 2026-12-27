---
title: "GST returns (part 6): GSTR-3B"
description: "How the monthly or quarterly summary return is derived from the books, stored, regenerated and exported."
sidebar:
  order: 100
---

Everything on this part is [India]. GSTR-3B is the summary return: outward liability, input tax credit (ITC) and inward exempt supplies.

## Requirements: the saved return

### GSTR-R-401 Record

One saved report per company GSTIN, period (month or calendar quarter) and year, named from GSTR3B, period label, year and GSTIN; a purchase filter (ITC Claim Period by default, or Posting Date); optional background generation; a read-only JSON output; create, read and write for Accounts Manager, Accounts User and System Manager, no delete ([I-GSTR3B-ISD-198](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-198), [I-GSTR3B-ISD-378](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-378)).

Refusals: missing company GSTIN ([I-GSTR3B-ISD-200](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-200)); another report with the same GSTIN, period label and year, whatever its company, filter or status; a quarterly and a monthly report for an overlapping month can both exist ([I-GSTR3B-ISD-201](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-201)).

### GSTR-R-402 Generate on every save

Each save clears the output and sets In Process. Without background generation the data is rebuilt inside validation and set Generated, and an error aborts the save ([I-GSTR3B-ISD-202](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-202)). With it, one long-queue job per document, deduplicated by name, runs after commit ([I-GSTR3B-ISD-203](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-203)). Success stores output and Generated and notifies ([I-GSTR3B-ISD-204](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-204)); failure rolls back, stores Failed, notifies and re-raises ([I-GSTR3B-ISD-205](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-205)). The stored output is therefore never a frozen filed copy.

### GSTR-R-403 Filing status

A virtual field reads the GSTR3B return log for GSTIN, ending month and year; incomplete inputs or an empty status read as Not Filed ([I-GSTR3B-ISD-199](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-199)). Filing state itself is tracked in the return log (part 3).

## Requirements: assembling the return

### GSTR-R-404 Template and period

Load the template, fill the GSTIN, set ret_period to the last month (two digits) and year, and run from the first day of the first month to the last day of the last month; quarters are Jan-Mar, Apr-Jun, Jul-Sep, Oct-Dec of the calendar year given ([I-GSTR3B-ISD-206](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-206)). The template holds sup_details rows (taxable, zero-rated, nil/exempt, reverse charge, non-GST), inter_sup lists (unregistered, composition, UIN) and eco_dtls ([I-GSTR3B-ISD-368](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-368)), plus inward_sup (GST, NONGST), itc_avl (IMPG, IMPS, ISRC, ISD, OTH), itc_rev and itc_inelg (RUL, OTH) and itc_net, all starting at zero; unused rows are kept ([I-GSTR3B-ISD-369](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-369)).

### GSTR-R-405 Order and rounding

Read outward data then inward data with fresh filters, then round every numeric value recursively to 2 decimals, serialise and mark Generated ([I-GSTR3B-ISD-207](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-207)). This final rounding comes after aggregation ([I-GSTR3B-ISD-207](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-207)); advance and adjustment tax halves are rounded earlier ([I-GSTR3B-ISD-243](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-243)). Conversions use the system rounding method: legacy banker's by default, current banker's or commercial as configured; a failed number reads as zero ([I-GSTR3B-ISD-360](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-360), [I-GSTR3B-ISD-361](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-361), [I-GSTR3B-ISD-362](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-362), [I-GSTR3B-ISD-363](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-363)).

### GSTR-R-406 Outward sources

Three sources by posting date only ([I-GSTR3B-ISD-236](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-236)):

1. Submitted in-scope sales invoices in company, GSTIN and date bounds, with no other exclusion: returns, debit notes, opening and same-company invoices are all read ([I-GSTR3B-ISD-237](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-237)).
2. Purchases under reverse charge ([I-GSTR3B-ISD-236](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-236)).
3. Advances received and adjusted, from general ledger rows of payment entries on the output tax accounts ([I-GSTR3B-ISD-241](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-241)).

### GSTR-R-407 Outward classification

First match wins: nil or exempt; non-GST; operator GSTIN with reverse charge (E-commerce 9(5)); zero-rated; otherwise taxable. Purchases must be reverse charge and go to inward reverse charge; unclassified rows drop ([I-GSTR3B-ISD-238](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-238)). A reverse-charge sales invoice keeps its taxable value and reports zero tax ([I-GSTR3B-ISD-239](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-239)).

### GSTR-R-408 Interstate disclosure

Flag only taxable Unregistered, Registered Composition or UIN Holder sales with both IGST and rate positive ([I-GSTR3B-ISD-240](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-240)). Group by category and place of supply, store the state code before the first hyphen, sum taxable value and IGST; a zero-IGST invoice contributes nothing and net-zero or negative groups are still listed ([I-GSTR3B-ISD-209](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-209)).

### GSTR-R-409 Advances

Advances are positive credits, adjustments positive debits, on the configured output accounts, cess separate ([I-GSTR3B-ISD-241](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-241)). Base = base paid minus included taxes for advances; for adjustments minus allocated amount times the party exchange rate ([I-GSTR3B-ISD-242](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-242)). Same state (first two characters of place of supply and GSTIN) splits the signed tax into two halves each rounded to 2 decimals, otherwise IGST; rate = round(100 x tax / base, 2), zero on a zero base; base and cess are not rounded here ([I-GSTR3B-ISD-243](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-243)). Generation fails without an Output GST account row ([I-GSTR3B-ISD-241](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-241)).

### GSTR-R-410 Outward grouping

Group by voucher type, number, category and sub-category, summing taxable value and taxes; first-row metadata wins, so advance and adjustment rows of one payment net together and the first line's interstate flag governs the group ([I-GSTR3B-ISD-244](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-244)).

### GSTR-R-411 Accumulation into supply rows

Taxable and reverse-charge rows add value, IGST, CGST, SGST and total cess; zero-rated adds value, IGST and cess; nil, non-GST and operator rows add value only. A row without both categories is skipped; an unmapped category stops generation ([I-GSTR3B-ISD-208](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-208)).

### GSTR-R-412 Inward sources

For a full run read purchases, bills of entry, reversal and reclaim journals, then ISD receipts; an unknown source type is refused ([I-GSTR3B-ISD-227](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-227)). Documents must be submitted, of the company and any GSTIN given. Under ITC Claim Period filtering, purchases, bills of entry and ISD receipts use every claim month in the range (bounds swapped if reversed), so empty or Deferred is excluded and a document claimed inside but posted outside is included; journals use posting date ([I-GSTR3B-ISD-222](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-222)).

| Source | Rows | Rules |
|---|---|---|
| Purchase | Not bill-of-entry applicable, not out of scope; signed item values; rate = sum of three GST rates; total = value + taxes | [I-GSTR3B-ISD-223](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-223) |
| Bill of entry | Import of goods; cess combined | [I-GSTR3B-ISD-224](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-224) |
| Journal | Not opening, type Reversal Of ITC or Reclaim of ITC Reversal; reversal = credit - debit, reclaim = debit - credit; no taxable value; any account with a GST tax type counts | [I-GSTR3B-ISD-225](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-225) |
| ISD receipt | Distributed expense as value, components as signed tax | [I-GSTR3B-ISD-226](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-226) |

### GSTR-R-413 Inward classification

For purchases: nil, exempt or composition first; then non-GST; then the place-of-supply restriction (ineligible credit only); else the ITC classification as available, also reversed if ineligible. Exempt-group lines never reverse; a line without classification gets a blank sub-category and is missing from table 4 ([I-GSTR3B-ISD-230](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-230)). Customs rows are always available as Import Of Goods and distributor receipts as ISD, plus a reversal when ineligible, in the rules 42 and 43 and section 17(5) group ([I-GSTR3B-ISD-231](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-231)). Reversal journals go to Others only for that reason, else the statutory group; a reclaim enters All Other ITC and also the reclaim disclosure so net counts it once ([I-GSTR3B-ISD-232](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-232)). Rows lacking a sub-category take the first passing category; only available credit can spawn disclosure copies, reversal then reclaim ([I-GSTR3B-ISD-229](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-229)).

### GSTR-R-414 Location split, units, grouping

Composition, exempt, nil-rated and non-GST purchases split: SEZ is interstate; else missing place is local; else compare the first two characters with 96 for overseas or the supplier (else company) GSTIN prefix ([I-GSTR3B-ISD-233](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-233)). Units: HSN starting 99 gives OTH; else configured unit map, standard code, description, OTH ([I-GSTR3B-ISD-234](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-234)). Invoice grouping keys voucher type, number, category and sub-category, summing amounts and location amounts ([I-GSTR3B-ISD-235](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-235)).

### GSTR-R-415 Credit and inward rows

Exempt-type rows go to GST or NONGST with interstate and intrastate amounts separately ([I-GSTR3B-ISD-210](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-210)). Credit rows: Import Of Goods, Import Of Service, reverse charge, ISD and Others enter itc_avl; rule reversals and others enter itc_rev; reclaim and place restriction enter itc_inelg. Signed amounts are added and also added to itc_net with +1 (available), -1 (reversed), 0 (disclosure). For each tax: net = available - reversed ([I-GSTR3B-ISD-211](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-211)).

## Requirements: drill-down and exports

### GSTR-R-416 Inward drill-down

Section 4 reads all sources for available, reversed and ineligible; section 5 reads purchases only; unknown sections read none; filtering by sub-category uses containment ([I-GSTR3B-ISD-228](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-228)). GSTR-3B Details groups by invoice; the purchase register groups unless summarised by item ([I-GSTR3B-ISD-228](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-228)).

### GSTR-R-417 Downloads

Reading a saved report's JSON, workbook or PDF needs read permission and a non-empty output, whatever the status ([I-GSTR3B-ISD-212](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-212)). JSON is streamed unchanged, named from GSTIN, period and year ([I-GSTR3B-ISD-213](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-213)); workbook and PDF use the same name ([I-GSTR3B-ISD-214](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-214), [I-GSTR3B-ISD-215](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-215)).

The workbook utility ([I-GSTR3B-ISD-216](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-216), a missing template stops it) writes GSTIN to C5, financial year to G5 and month to G6 (month 13 or above fails, 0 is blank; skipped for unreadable periods) ([I-GSTR3B-ISD-217](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-217)); supply rows 11 to 15 and 23 without SGST ([I-GSTR3B-ISD-218](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-218)); interstate rows from 88 by place ([I-GSTR3B-ISD-219](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-219)); credit rows 31-35, 37-38, 41-42 leaving net formulas alone ([I-GSTR3B-ISD-220](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-220)); inward rows 48-49 with 2-decimal values, skipping merged cells ([I-GSTR3B-ISD-221](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-221)).

### GSTR-R-418 Regenerate GSTR-2B

A saved report offers regeneration for its period (quarter: last month). OTP and error replies stop it; polling runs after 2, 3, 15, 30, 60, 120, 300, 600, 720 seconds; P succeeds, ER raises, exhaustion reports failure, a failed status call ends silently ([I-GSTR3B-ISD-247](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-247)).

### GSTR-R-419 Screen behaviour

New reports default to the previous month and year and the first GSTIN ([I-GSTR3B-ISD-245](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-245), [I-GSTR3B-ISD-357](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-357)); company registration choices exclude ISD addresses, the company default first only if absent and allowed ([I-GSTR3B-ISD-356](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-356)); save is shown as generate or regenerate, downloads need output and read access, list colours show status ([I-GSTR3B-ISD-246](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-246)).

## Worked examples

**Quarter label** ([I-GSTR3B-ISD-206](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-206)). Jul - Sep 2026: from 1 July 2026 to 30 September 2026, ret_period 092026.

**Credit netting** ([I-GSTR3B-ISD-211](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-211), [I-GSTR3B-ISD-230](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-230)). Purchase credit IGST 1,000; an ineligible share of 200 (not place-of-supply). Available OTH +1,000, reversed RUL +200: net IGST 800.

**Reclaim** ([I-GSTR3B-ISD-232](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-232)). Reclaim journal CGST 90: available OTH +90, ineligible/reclaim disclosure RUL +90; net rises by 90 once.

**Advance, local** ([I-GSTR3B-ISD-242](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-242), [I-GSTR3B-ISD-243](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-243)). Base paid 11,800 with 1,800 included tax: base 10,000; tax 1,800 gives CGST 900 and SGST 900, rate 18.00. Tax 100.01 would give halves of 50.01 and 50.01 (legacy rounding), total 100.02.

**Interstate list** ([I-GSTR3B-ISD-209](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-209), [I-GSTR3B-ISD-240](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-240)). Two sales to unregistered buyers in state 27 (10,000 + 1,800 IGST and 5,000 + 0 IGST): the list shows txval 10,000, iamt 1,800.
