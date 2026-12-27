---
title: "GST returns (part 2): GSTR-1 books"
description: "How the outward return GSTR-1 is derived from the books: selection, rounding, sections, HSN, advances, document series and the summary."
sidebar:
  order: 96
---

This part covers how GSTR-1 is computed from the books. Part 3 covers the portal format, comparison, filing and exports. Everything on this part is [India].

## Requirements: selecting and settling the lines

### GSTR-R-001 Lines that enter the outward books

The system must build the outward books from the item lines of submitted sales invoices that are within GST scope. Draft, cancelled and out-of-scope invoices are excluded; an amendment enters only once it is submitted. An invoice with no item line does not appear. Opening-entry invoices are not excluded from these sales figures ([I-GSTR1-001](/kb/rules/i-gstr1-1/#i-gstr1-001)).

- Filters: company, company GSTIN, from date and to date, each applied only when given. The date test uses the date part of the posting date, inclusive at both ends. No company-address filter applies to sales lines even if one is passed. For a quarterly filer in the closing month the range starts two months earlier ([I-GSTR1-002](/kb/rules/i-gstr1-1/#i-gstr1-002), [I-GSTR1-169](/kb/rules/i-gstr1-2/#i-gstr1-169)).
- Each line carries quantity, HSN, unit, buyer and seller data, invoice number and date, supply place, note, reverse-charge, export and shipping fields and GST treatment. A missing item code falls back to the item name; a missing treatment is marked "not defined". The invoice's grouped refund taxes and, for a note, its original invoice are joined when present ([I-GSTR1-001](/kb/rules/i-gstr1-1/#i-gstr1-001), [I-GSTR1-004](/kb/rules/i-gstr1-1/#i-gstr1-004)).
- Order: posting date, invoice number and item code, all descending. This order decides which line absorbs a rounding remainder, so it must be kept ([I-GSTR1-001](/kb/rules/i-gstr1-1/#i-gstr1-001), [I-GSTR1-008](/kb/rules/i-gstr1-1/#i-gstr1-008)).

### GSTR-R-002 Unrounded line values and the comparison total

For each line the system must compute, without currency conversion or rounding ([I-GSTR1-003](/kb/rules/i-gstr1-1/#i-gstr1-003)):

~~~text
rate  = CGST rate + SGST rate + IGST rate
tax   = CGST + SGST + IGST + cess (ad valorem) + cess (non ad valorem)
gross = taxable value + tax
~~~

For the large-consumer test the system must use a comparison total in company currency: the invoice's rounded total if it is not zero, otherwise its grand total, less the sum of refund-type GST tax rows (null counts as zero). The same is done for the original invoice of a note, but the refund amount subtracted from the original is the one joined to the current invoice, so a missing original can give a negative comparison total ([I-GSTR1-004](/kb/rules/i-gstr1-1/#i-gstr1-004)).

### GSTR-R-003 The rounding primitive

Money in the return must be converted to two decimals with one system-wide tie rule. Conversion removes thousands separators and yields zero for null or unconvertible input. Selected blank values are skipped by in-place rounding; a row or column sum counts blank values as zero and rounds once after adding ([I-GSTR1-005](/kb/rules/i-gstr1-1/#i-gstr1-005)).

| Method | Behaviour | Rules |
|---|---|---|
| Legacy banker's (default) | Scale, round to 8 decimals; an exact half goes to the even integer at precision 0, toward positive infinity at any other precision | [I-GSTR1-006](/kb/rules/i-gstr1-1/#i-gstr1-006) |
| Banker's | Work on the magnitude, round the scaled value to 12 decimals, take the even neighbour when the fraction is within a binary tolerance of one half, restore the sign | [I-GSTR1-006](/kb/rules/i-gstr1-1/#i-gstr1-006) |
| Commercial | Move one floating-point spacing away from zero, then round; for large magnitudes instead quantise as an exact decimal with ties away from zero | [I-GSTR1-006](/kb/rules/i-gstr1-1/#i-gstr1-006) |

Refusal: an unknown method name stops the operation ([I-GSTR1-005](/kb/rules/i-gstr1-1/#i-gstr1-005)).

### GSTR-R-004 Allocate a rounded total across lines

The system must settle amounts per group of lines sharing invoice number and numeric GST rate, separately for taxable value, IGST, CGST, SGST and combined cess ([I-GSTR1-008](/kb/rules/i-gstr1-1/#i-gstr1-008)). For each column ([I-GSTR1-007](/kb/rules/i-gstr1-1/#i-gstr1-007)):

1. Target = the raw signed sum rounded to 2 decimals. Loss = raw sum less target.
2. Find the last line with a non-zero weight; if all are zero use the last line.
3. Walk the lines in order. Round the cumulative signed sum to 2 decimals; at the chosen line use the target instead.
4. Each line gets the difference (rounded as a whole) between this cumulative value and the previous one, starting from zero. Later lines get zero.

Lines of different GST treatment at the same rate share one pool, and a credit note keeps negative pieces. After allocation each line's tax is the sum of its settled tax amounts rounded to 2, and its gross is taxable value plus that tax rounded to 2 ([I-GSTR1-008](/kb/rules/i-gstr1-1/#i-gstr1-008), [I-GSTR1-009](/kb/rules/i-gstr1-1/#i-gstr1-009)). The signed sum of the losses per column is kept as the rounding difference of the run ([I-GSTR1-008](/kb/rules/i-gstr1-1/#i-gstr1-008), [I-GSTR1-049](/kb/rules/i-gstr1-1/#i-gstr1-049)).

### GSTR-R-005 Rounding difference reported

The system must report the losses under the document total names (taxable, IGST, CGST, SGST, cess), rounded to the currency precision, default 2, keeping zeros. The losses cover all queried sales lines, including those later set aside by quarterly handling, and exclude advances ([I-GSTR1-049](/kb/rules/i-gstr1-1/#i-gstr1-049)).

## Requirements: classification

### GSTR-R-006 Predicates

| Term | Definition | Rules |
|---|---|---|
| Export | GST category Overseas and place of supply "96-Other Countries" | [I-GSTR1-012](/kb/rules/i-gstr1-1/#i-gstr1-012) |
| Registered buyer | Has a billing GSTIN and is not an export | [I-GSTR1-012](/kb/rules/i-gstr1-1/#i-gstr1-012) |
| Interstate | Place of supply is present and its first two characters differ from the seller GSTIN's | [I-GSTR1-012](/kb/rules/i-gstr1-1/#i-gstr1-012) |
| Note | Return flag or debit flag set | [I-GSTR1-012](/kb/rules/i-gstr1-1/#i-gstr1-012) |
| Nil family | Treatment nil-rated, exempted or non-GST, on a non-export. "Not defined" counts as taxable | [I-GSTR1-012](/kb/rules/i-gstr1-1/#i-gstr1-012) |
| Operator reverse charge | Operator GSTIN present and reverse charge set | [I-GSTR1-012](/kb/rules/i-gstr1-1/#i-gstr1-012) |

An Overseas-category invoice supplied to an Indian state is not an export; it is classified by its billing GSTIN as a domestic supply ([I-GSTR1-012](/kb/rules/i-gstr1-1/#i-gstr1-012)). Predicate results must be evaluated fresh for every line ([I-GSTR1-011](/kb/rules/i-gstr1-1/#i-gstr1-011)).

### GSTR-R-007 Large consumer test

A supply is large when it is interstate and the absolute comparison amount is strictly greater than 250,000 for posting dates up to 31 July 2024, or 100,000 after that date (the last limit is held for all later dates). For a note with an original invoice use the larger absolute value of the note's and the original's totals; otherwise the note's own. A note takes the limit of its own posting date ([I-GSTR1-013](/kb/rules/i-gstr1-1/#i-gstr1-013)).

### GSTR-R-008 One primary category per line

Unless a subcategory is already set, the system must test the categories in this order and take the first that matches. Classification is per line, so one invoice can be split across sections ([I-GSTR1-014](/kb/rules/i-gstr1-1/#i-gstr1-014)).

| Order | Category (portal key) | Condition | Subtype and document type | Rules |
|---|---|---|---|---|
| 1 | Operator reverse charge (supeco) | Operator GSTIN and reverse charge | none | [I-GSTR1-012](/kb/rules/i-gstr1-1/#i-gstr1-012), [I-GSTR1-014](/kb/rules/i-gstr1-1/#i-gstr1-014) |
| 2 | Registered invoice (b2b) | Registered buyer, not a note, not nil family | See GSTR-R-009 | [I-GSTR1-015](/kb/rules/i-gstr1-1/#i-gstr1-015) |
| 3 | Large consumer (b2cl) | Unregistered, not export, not a note, not nil family, large | No document type | [I-GSTR1-017](/kb/rules/i-gstr1-1/#i-gstr1-017) |
| 4 | Export (exp) | Export, not a note | With payment flag: EXPWP, type WPAY; else EXPWOP, type WOPAY | [I-GSTR1-016](/kb/rules/i-gstr1-1/#i-gstr1-016) |
| 5 | Other consumer (b2cs) | Unregistered, not export, not nil family, both size tests fail; notes included | none | [I-GSTR1-017](/kb/rules/i-gstr1-1/#i-gstr1-017) |
| 6 | Nil, exempt, non-GST (nil) | Treatment nil-rated, exempted or non-GST (no export or note exclusion here), not operator reverse charge | Inter/intra-state by registered/unregistered; missing place is intrastate | [I-GSTR1-019](/kb/rules/i-gstr1-1/#i-gstr1-019) |
| 7 | Registered note (cdnr) | Note to a registered buyer, not nil family | Subtype "registered note", document type as in GSTR-R-009 | [I-GSTR1-015](/kb/rules/i-gstr1-1/#i-gstr1-015) |
| 8 | Unregistered note (cdnur) | Note, not registered, export or large | Export: EXPWP or EXPWOP; else B2CL | [I-GSTR1-018](/kb/rules/i-gstr1-1/#i-gstr1-018) |
| 9 | Operator sales (supeco) | Operator GSTIN | see GSTR-R-010 | [I-GSTR1-014](/kb/rules/i-gstr1-1/#i-gstr1-014) |

Effects to note: a smaller unregistered domestic note nets inside other consumer totals ([I-GSTR1-017](/kb/rules/i-gstr1-1/#i-gstr1-017), [I-GSTR1-018](/kb/rules/i-gstr1-1/#i-gstr1-018)). The nil category is tried before both note categories, so a note on a nil, exempt or non-GST item (including an export note) is reported there, not as a note ([I-GSTR1-019](/kb/rules/i-gstr1-1/#i-gstr1-019)).

### GSTR-R-009 Registered invoice type

The registered subtype and document type are chosen in this order ([I-GSTR1-015](/kb/rules/i-gstr1-1/#i-gstr1-015)):

| Condition | Document type | Subtype |
|---|---|---|
| Customer category Deemed Export | Deemed export | Deemed exports |
| SEZ, with-payment flag | SEZ with payment | SEZ with payment |
| SEZ, no flag | SEZ without payment | SEZ without payment |
| Otherwise, reverse charge | Regular B2B | B2B reverse charge |
| Otherwise | Regular B2B | B2B regular |

A reverse-charge deemed-export or SEZ invoice stays in its deemed-export or SEZ subtype. A SEZ or deemed-export customer without billing GSTIN is treated as unregistered. A registered note keeps the document type but its subtype becomes "registered note" ([I-GSTR1-015](/kb/rules/i-gstr1-1/#i-gstr1-015)).

### GSTR-R-010 Operator classification

Independently of the primary category, a line with an operator GSTIN and no operator supply type must get "operator pays" (section 9(5)) when reverse charge is set, otherwise "operator collects" (section 52) ([I-GSTR1-014](/kb/rules/i-gstr1-1/#i-gstr1-014)).

### GSTR-R-011 Drill-down is not classification

A drill-down into one category must apply only that category's test to every line, without the priority order, and return only matching lines. The nil test therefore also lists export lines with nil-family treatment. An unknown category name is an error. The operator (e-commerce) drill-down is different: its test only fills the operator supply type, so the kept rows carry their normal primary category and subtype ([I-GSTR1-022](/kb/rules/i-gstr1-1/#i-gstr1-022)).

## Requirements: section contents

### GSTR-R-012 Build order and routing

The books build must: fetch and settle lines, classify, collect HSN inputs, then build invoice, nil, other-consumer and operator records, then advances received, advances adjusted and document ranges, then the HSN summary, then quarterly handling, and last record the rounding difference. Empty advance, document and HSN sections are not added ([I-GSTR1-037](/kb/rules/i-gstr1-1/#i-gstr1-037)).

- A line whose taxable value, three GST amounts and cess are all zero feeds only the HSN summary. A line with tax but zero taxable value survives ([I-GSTR1-037](/kb/rules/i-gstr1-1/#i-gstr1-037), [I-GSTR1-038](/kb/rules/i-gstr1-1/#i-gstr1-038)).
- Registered invoices, exports, large consumer invoices and both note sections share one pool keyed by subtype, invoice and rate. Nil and other consumer have their own pools. Operator items are additionally grouped by operator supply type and invoice ([I-GSTR1-038](/kb/rules/i-gstr1-1/#i-gstr1-038)).
- Operator reverse-charge lines enter only operator records and get no HSN subtype ([I-GSTR1-037](/kb/rules/i-gstr1-1/#i-gstr1-037), [I-GSTR1-038](/kb/rules/i-gstr1-1/#i-gstr1-038)).

### GSTR-R-013 Document-level records

For registered, export, large consumer and note sections one record exists per subtype and invoice number. Header from the first line: transaction label (debit note if flagged debit, else credit note if return, else invoice), buyer GSTIN and name, date, number, invoice total, place of supply, reverse charge Y or N, document type, shipping fields, differential percentage zero ([I-GSTR1-036](/kb/rules/i-gstr1-1/#i-gstr1-036), [I-GSTR1-039](/kb/rules/i-gstr1-1/#i-gstr1-039)). One tax item per rate; each rate amount is the column sum rounded to 2 and each invoice amount the sum of the items rounded to 2. The invoice face value is independent of these sums ([I-GSTR1-040](/kb/rules/i-gstr1-1/#i-gstr1-040)).

### GSTR-R-014 Nil and other consumer records

- Nil: one record per invoice and subtype with identity, face value, and four taxable sums (total, nil-rated, exempted, non-GST) each rounded to 2; no tax or cess fields ([I-GSTR1-041](/kb/rules/i-gstr1-1/#i-gstr1-041)).
- Other consumer: one record per invoice and rate, kept under the key "place - rate", type OE, with header from the first line (including operator GSTIN) and the five money sums rounded to 2. Records under one key are appended, not merged ([I-GSTR1-042](/kb/rules/i-gstr1-1/#i-gstr1-042)).

### GSTR-R-015 Operator records

The system must total the five amounts per operator supply type and operator GSTIN. Each invoice's column sum is rounded to 2, added to the running total and rounded again. The operator name comes from the supplier holding the GSTIN, else a supplier linked to an address with it, else blank. Refusal: once there is an operator line to total, a user without read access to suppliers stops the whole books build. No document count or HSN detail is stored ([I-GSTR1-045](/kb/rules/i-gstr1-1/#i-gstr1-045), [I-GSTR1-044](/kb/rules/i-gstr1-1/#i-gstr1-044)).

### GSTR-R-016 Party names

Names by GSTIN need read access to the party type even when the GSTIN is blank; a direct party match is preferred to an address link; results are cached per GSTIN. Operator records fall back to blank, buyers read from the portal to "Unknown" ([I-GSTR1-044](/kb/rules/i-gstr1-1/#i-gstr1-044)).

### GSTR-R-017 HSN summary and the business/consumer split

- From 1 May 2025 (inclusive) lines of registered non-export buyers must go to a business bucket and all others to a consumer bucket; earlier periods have one bucket. The date tested is the first day of the selected month (or the from date, or today), unless the caller forces the choice, so the whole run uses one choice; a quarterly closing month decides for all three months ([I-GSTR1-020](/kb/rules/i-gstr1-1/#i-gstr1-020)).
- Rows are keyed by HSN, unit and rate within a subtype ([I-GSTR1-037](/kb/rules/i-gstr1-1/#i-gstr1-037)). The books summary does not first combine lines per invoice. That step belongs to the HSN-wise view of the GST Sales Register, which combines by invoice, HSN, rate, treatment and unit (quantity re-rounded to 9 places and money to 2 after every addition; the separate cess columns keep the first line's values while total cess is the sum) ([I-GSTR1-010](/kb/rules/i-gstr1-1/#i-gstr1-010)).
- Each HSN row: quantity and five money sums rounded to 2; document value = rounded sum of taxable value, IGST, CGST, SGST and cess; description from the HSN master, else blank ([I-GSTR1-043](/kb/rules/i-gstr1-1/#i-gstr1-043)).

### GSTR-R-018 Service quantities and units

An HSN starting 99 must give quantity 0 and unit "OTH-OTHERS". Otherwise the unit is mapped by the configured unit map first, then a recognised code, then a matching description, else OTH, and written as "code-description". A configured code absent from the built-in unit table gives a label ending in "None", and a null unit with no matching map row fails ([I-GSTR1-021](/kb/rules/i-gstr1-1/#i-gstr1-021)).

### GSTR-R-019 Advances received and adjusted

Advances must be computed on every books build from ledger rows of payments on the company's output tax accounts ([I-GSTR1-033](/kb/rules/i-gstr1-1/#i-gstr1-033), [I-GSTR1-047](/kb/rules/i-gstr1-1/#i-gstr1-047)).

1. Rows: not cancelled, voucher type payment, company, configured account, posting date inside the period, company GSTIN if filtered. Receipts use positive credits, adjustments positive debits, in account currency. The configured cess account is cess; every other configured account, including non-ad-valorem cess, is tax. No rounding ([I-GSTR1-033](/kb/rules/i-gstr1-1/#i-gstr1-033)).
2. Taxable value of a receipt = base paid amount less the base tax rows on the configured GST accounts marked "included in paid amount" (all of them, not apportioned to the period) ([I-GSTR1-034](/kb/rules/i-gstr1-1/#i-gstr1-034)).
3. Taxable value of an adjustment = allocated amount of the payment reference times the source exchange rate (receive payments) or target rate (others). No included tax is subtracted and nothing is rounded; unmatched references drop out ([I-GSTR1-035](/kb/rules/i-gstr1-1/#i-gstr1-035)).
4. Rate = 100 x tax / taxable, rounded to a whole number, ties to even. A zero taxable value fails the build. Sign +1 for receipts, -1 for adjustments. Same state prefix: CGST = SGST = signed tax / 2, IGST 0; else all IGST. No rounding ([I-GSTR1-048](/kb/rules/i-gstr1-1/#i-gstr1-048)).
5. Records are kept under "place - rate" with party, payment number and date and any referenced document ([I-GSTR1-048](/kb/rules/i-gstr1-1/#i-gstr1-048)).

Refusals: missing company, or no Output account row for the company, stops books generation entirely ([I-GSTR1-047](/kb/rules/i-gstr1-1/#i-gstr1-047)).

### GSTR-R-020 Document ranges (documents issued)

The system must report serial ranges from four sources, in this order: sales invoices, purchase invoices with reverse charge and no supplier GSTIN, job-work stock dispatches (purpose Send to Subcontractor, with a subcontracting order) and subcontracting return receipts. No status filter applies; company, and company GSTIN when supplied, with the period inclusive ([I-GSTR1-026](/kb/rules/i-gstr1-1/#i-gstr1-026), [I-GSTR1-027](/kb/rules/i-gstr1-1/#i-gstr1-027), [I-GSTR1-028](/kb/rules/i-gstr1-1/#i-gstr1-028)).

- Sales invoices without items are left out ([I-GSTR1-027](/kb/rules/i-gstr1-1/#i-gstr1-027)).
- Same-registration documents are marked from party GSTIN equals own GSTIN; the address filter uses the company address (dispatch address for stock entries) ([I-GSTR1-026](/kb/rules/i-gstr1-1/#i-gstr1-026), [I-GSTR1-027](/kb/rules/i-gstr1-1/#i-gstr1-027), [I-GSTR1-028](/kb/rules/i-gstr1-1/#i-gstr1-028)).
- Within a source order by name; an amendment whose name length differs from its predecessor's, and any amendment of a moved one, goes after the others ([I-GSTR1-029](/kb/rules/i-gstr1-1/#i-gstr1-029)). Documents are then divided by nature and by naming series, so one range never spans two series ([I-GSTR1-026](/kb/rules/i-gstr1-1/#i-gstr1-026)).
- Each document takes one nature, tested in order: invalid number; opening entry; same-GSTIN billing; outside GST scope (these four are excluded natures); else purchase = inward supply from unregistered person, stock or subcontracting = job-work challan, else credit note if return, else debit note, else outward invoice. A valid number has at most 16 characters, starts with a letter or digit and continues with ASCII letters, digits, hyphen or slash ([I-GSTR1-030](/kb/rules/i-gstr1-1/#i-gstr1-030)). Subcontracting receipts have no opening flag and job-work sources no out-of-scope flag ([I-GSTR1-028](/kb/rules/i-gstr1-1/#i-gstr1-028)).
- Two adjacent names belong to one range only if their letter runs are equal, their digit runs have equal length, and, after removing common trailing digits (keeping at least one), the second integer exceeds the first by exactly 1 ([I-GSTR1-031](/kb/rules/i-gstr1-1/#i-gstr1-031)).
- A range records series, nature, first and last name, submitted, cancelled, draft and total (all three added) ([I-GSTR1-032](/kb/rules/i-gstr1-1/#i-gstr1-032)). Ranges are keyed by nature and first serial; a later collision is ignored; net issue = submitted count ([I-GSTR1-046](/kb/rules/i-gstr1-1/#i-gstr1-046)).

### GSTR-R-021 Drafts are filed as cancellations

For filing, cancelled must be cancelled plus drafts and net issue total less that figure. The stored books are not changed, so a repeat export does not double count ([I-GSTR1-083](/kb/rules/i-gstr1-1/#i-gstr1-083)).

### GSTR-R-022 Quarterly filers

Only for filing preference Quarterly. The interim sections are registered invoices (regular and reverse charge), both SEZ subtypes, deemed exports and registered notes ([I-GSTR1-050](/kb/rules/i-gstr1-1/#i-gstr1-050)).

- Months 1 and 2 of a quarter: keep interim sections; delete HSN and document ranges; move every other section into an excluded list, each row tagged with its subtype ([I-GSTR1-051](/kb/rules/i-gstr1-1/#i-gstr1-051)).
- Closing month (divisible by 3): read the filed keys of the two earlier months, creating missing logs and running a full generation for a month with no filed data ([I-GSTR1-052](/kb/rules/i-gstr1-1/#i-gstr1-052)). Keys found in that filed set stay; keys not found are moved to an "already included" list. Only the interim sections are compared, and records in that list are not part of the upload payload ([I-GSTR1-053](/kb/rules/i-gstr1-1/#i-gstr1-053)). This is the opposite of what the list name suggests; see Do not copy (part 9). Low to medium confidence: [I-GSTR1-053](/kb/rules/i-gstr1-1/#i-gstr1-053).

## Requirements: summary and on-screen books

### GSTR-R-023 Books summary

The summary must list, in order: registered (regular, reverse charge, SEZ with and without payment, deemed export), large consumer, exports (with and without payment), other consumer, nil, registered notes, unregistered notes, advances received, advances adjusted, documents issued, HSN and operator supplies. Each category row sums its subtype rows; a category with none is removed; all numbers are rounded to 2; quarterly side lists are appended. When filing with a portal summary present, the portal overview is used instead ([I-GSTR1-130](/kb/rules/i-gstr1-2/#i-gstr1-130)).

- Subtype rows skip rows marked missing in books; add taxable value and four taxes; record count = distinct document numbers, else one per HSN or operator row ([I-GSTR1-131](/kb/rules/i-gstr1-2/#i-gstr1-131)).
- Document ranges count total less cancelled less draft, ignoring the four excluded natures ([I-GSTR1-132](/kb/rules/i-gstr1-2/#i-gstr1-132)).
- Quarterly side lists: no HSN, documents or operator-collection rows; only taxable value for registered reverse charge and operator payment; record count stays zero ([I-GSTR1-133](/kb/rules/i-gstr1-2/#i-gstr1-133)).
- Contribution flags: HSN, documents and operator collection count in neither taxable nor tax totals; registered reverse charge and operator payment count in taxable value only ([I-GSTR1-281](/kb/rules/i-gstr1-3/#i-gstr1-281)). The liability footer adds a column value when the taxable flag (for count and taxable value) or otherwise the tax flag is set ([I-GSTR1-223](/kb/rules/i-gstr1-2/#i-gstr1-223)).

### GSTR-R-024 Invoice overview by subtype

A separate item overview totals settled amounts by invoice subtype and, for operator lines, also by operator type, with distinct invoice counts, no rounding ([I-GSTR1-023](/kb/rules/i-gstr1-1/#i-gstr1-023)). Parents sum their subtypes; operator sales appear only when the operator setting is on ([I-GSTR1-024](/kb/rules/i-gstr1-1/#i-gstr1-024)). When any overlap exists, a final negative count row removes pairwise overlaps between three sets (nil, operator, all others); an invoice in all three is deducted three times, and operator overlaps are deducted even when operator rows are hidden ([I-GSTR1-025](/kb/rules/i-gstr1-1/#i-gstr1-025)).

## Worked examples

All use the rules above.

**Rounding allocation** ([I-GSTR1-007](/kb/rules/i-gstr1-1/#i-gstr1-007), [I-GSTR1-008](/kb/rules/i-gstr1-1/#i-gstr1-008), [I-GSTR1-009](/kb/rules/i-gstr1-1/#i-gstr1-009)). One invoice, three interstate lines at 18%, raw taxable 10.004 each and raw IGST 1.80072 each.

| Step | Taxable | IGST |
|---|---|---|
| Raw sum, target | 30.012 gives 30.01 | 5.40216 gives 5.40 |
| Cumulative rounded | 10.00, 20.01, 30.01 | 1.80, 3.60, 5.40 |
| Line pieces | 10.00, 10.01, 10.00 | 1.80, 1.80, 1.80 |
| Loss | 0.002 | 0.00216 |

Line gross: 11.80, 11.81, 11.80. The invoice record for rate 18 shows taxable 30.01 and IGST 5.40.

**Large consumer** ([I-GSTR1-013](/kb/rules/i-gstr1-1/#i-gstr1-013)). Interstate, unregistered buyer. Posted 31 July 2024, total 200,000: not large (limit 250,000). Posted 1 August 2024, total 100,000.00: not large (not strictly greater). Total 100,000.01: large. A credit note of 40,000 posted today against an original of 150,000 is large, because the larger of the two totals is used.

**Advances** ([I-GSTR1-034](/kb/rules/i-gstr1-1/#i-gstr1-034), [I-GSTR1-035](/kb/rules/i-gstr1-1/#i-gstr1-035), [I-GSTR1-048](/kb/rules/i-gstr1-1/#i-gstr1-048)). Receipt: base paid 11,800 with included tax 1,800, ledger tax credit 1,800. Taxable 10,000, rate 18; same state: CGST 900, SGST 900. Later adjustment: allocated 5,900 at rate 1 with tax debit 900: taxable 5,900 (tax not removed), rate = round(15.25) = 15, amounts negated: taxable -5,900, CGST -450, SGST -450.

**Serial ranges** ([I-GSTR1-031](/kb/rules/i-gstr1-1/#i-gstr1-031)). INV/24/0009 then INV/24/0010: one range (240010 - 240009 = 1). INV-19 then INV-29: common trailing 9 removed, 2 - 1 = 1, so also treated as one range although ten apart. **Drafts** ([I-GSTR1-083](/kb/rules/i-gstr1-1/#i-gstr1-083)): total 10, cancelled 1, draft 2 is filed as cancelled 3, net issued 7.

**Quarterly window** ([I-GSTR1-169](/kb/rules/i-gstr1-2/#i-gstr1-169)). June of a quarterly filer reads 1 April to 30 June and the period code is 06 plus the year. May reads only May.

**HSN combine** ([I-GSTR1-010](/kb/rules/i-gstr1-1/#i-gstr1-010), [I-GSTR1-043](/kb/rules/i-gstr1-1/#i-gstr1-043)). Two lines of one invoice with HSN 8471, rate 18, taxable, unit Nos: quantities 1.5 and 2.25 give 3.75; taxable 100.00 and 50.00 give 150.00; IGST 18.00 and 9.00 give 27.00; document value 177.00.
