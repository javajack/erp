# GST returns page: author notes

## Coverage (rules cited out of total)

| Package | Cited |
|---|---|
| I-GSTR1 | 308 of 308 |
| I-GSTR2-RECO | 286 of 286 |
| I-GSTR3B-ISD | 394 of 394 |
| I-RPT | 160 of 170 |
| I-REST | 69 of 252 |

In I-GSTR1, I-GSTR2-RECO and I-GSTR3B-ISD every rule is cited. The count comes from matching full rule ids in parts 1 to 9 (the traceability part is excluded from the count). A citation does not mean the rule's full detail is restated: screen behaviour, workbook layout, field-correspondence tables and several report screens are carried as grouped id lists with a short summary.

## Uncited calculation, posting, validation, state and automation rules

All are in the single-pass packages.

| Rules | Reason outside the page |
|---|---|
| I-REST-005, I-REST-006, I-REST-008, I-REST-009, I-REST-014, I-REST-015, I-REST-029, I-REST-030, I-REST-031, I-REST-032, I-REST-033 | audit-trail administration and application prompts (platform behaviour; the lock itself is in GSTR-R-633) |
| I-REST-042, I-REST-043, I-REST-044, I-REST-045, I-REST-046, I-REST-047, I-REST-048 | C-Form (central sales tax form, not a GST return) |
| I-REST-049, I-REST-051, I-REST-052, I-REST-053, I-REST-054, I-REST-056, I-REST-057, I-REST-058, I-REST-059 | generic bulk update, history and field-definition utilities |
| I-REST-060, I-REST-064, I-REST-065, I-REST-066, I-REST-067, I-REST-071, I-REST-073, I-REST-074, I-REST-075, I-REST-077, I-REST-078 | installation, setup wizard, patches and company onboarding |
| I-REST-081, I-REST-082, I-REST-084, I-REST-085, I-REST-086, I-REST-089, I-REST-090, I-REST-091, I-REST-093, I-REST-094, I-REST-095, I-REST-096, I-REST-097, I-REST-098, I-REST-099, I-REST-100, I-REST-101, I-REST-102, I-REST-103, I-REST-105 | income-tax withholding and depreciation |
| I-REST-170, I-REST-171, I-REST-173 | PAN and GSTIN party-master validation (party master and GST transactions) |
| I-REST-179, I-REST-182, I-REST-193, I-REST-194, I-REST-195, I-REST-198, I-REST-200, I-REST-202, I-REST-203, I-REST-204, I-REST-205 | transaction form behaviour, waybill gates, invoice naming and tax calculation (GST transactions page) |
| I-REST-222 | generic editable-grid control (screen behaviour only) |
| I-REST-237, I-REST-238, I-REST-241, I-REST-243, I-REST-244, I-REST-246, I-REST-248, I-REST-249, I-REST-250, I-REST-251 | address display, confirmations, account enrolment, credits and payments of the API provider |
| I-RPT-011, I-RPT-012, I-RPT-013, I-RPT-018 | e-Invoice Summary report and dashboard (GST transactions page) |

Other uncited rules in I-RPT and I-REST are of other kinds: electronic invoice report filters and columns, withholding, income-tax and C-Form reports and defaults, installation metadata, account and payment screens, and generic utilities.

## What was read

- Chapters read in full: I-GSTR1, I-GSTR2-RECO, I-GSTR3B-ISD, I-RPT, I-REST.
- Rule files: all records of the five packages, in a condensed view with statement, conditions, steps, formula, settings, errors, ledger effects, edge cases, porting notes, open questions and confidence. Source references were not opened. The tests field was used only to make the traceability hints from test names; the tests themselves were not read.
- Research: the claim ledgers 01 and 13 filtered to confirmed or high-confidence claims and searched by keyword, plus selected sections of the two notes. The notes were not read end to end.
- Nothing under sources/ was opened or run, and the web was not used.

## Checks

- check_synthesis.py was run on every part.
- Re-read against rule records after writing: GSTR-R-004, 125, 204, 305, 306, 318, 409, 413, 505, 549, 604 and 615. One worked example in part 7 was rewritten. The other requirements did not get a second reading.
- Part 9 first cited three medium-confidence claims; they were removed.

## Unsure

- Worked examples are computed by hand from the rules; none was run.
- The legacy rounding examples assume the decimal values are represented well enough to be exact halves after rounding to 8 places.
- Part 8 names report requirements [single pass]; where they also cite I-GSTR3B-ISD rules (GSTR-R-601 to 605) they are not single pass.
- Part 9 competitor section is thin: the research holds reported issues and vendor limits, not a comparison of products.

## Contradictions and likely errors in the knowledge base

| Point | Rules |
|---|---|
| distribute_expense_with_isd_credit: "no default, so off" against "defaults on" | I-GSTR3B-ISD-172; I-REST-213, I-REST-219 |
| Legacy rounding: server sends negative exact halves toward positive infinity, browser rounds the magnitude up | I-GSTR3B-ISD-361; I-REST-202 |
| Interstate preview rounds once, server rounds each head then the sum | I-GSTR3B-ISD-179, I-GSTR3B-ISD-102, I-REST-219 |
| Inward HSN summary reads a cess key the query does not supply | I-RPT-108 |
| eco_sup is initialised but its category updates only eco_reg_sup | I-GSTR3B-ISD-368 |
| Branch turnover read and written under different years | I-GSTR3B-ISD-390, I-GSTR3B-ISD-124, I-GSTR3B-ISD-116 |
| Claim-month filing protection does not stop an IMS period that is itself filed | I-GSTR2-RECO-029 |
