---
title: "Fixed assets and projects (part 5)"
description: "Worked examples, settings, architecture-neutral requirements, India, defects, open questions and traceability."
sidebar:
  order: 114
---

Part 5 holds worked examples, settings, architecture-neutral requirements, India, competitors, defects not to copy, open questions and traceability. Amounts in examples are rupees with precision 2.

## Calculations in full

### Example 1: straight line with a partial first month

Inputs: net 120,000; salvage percentage 10, so salvage 12,000 (E-ASSETS-019); 12 monthly depreciations; available 16 January 2026; start date 31 January 2026; no opening balance; no daily or shift flags.

1. First-period bound: 31 January less one month is 31 December 2025; availability is not earlier (E-ASSETS-026).
2. First period: used days 16 to 31 January = 16; full days = 31; partial (E-ASSETS-174).
3. Rows = 12 + 1 = 13. Final boundary 16 January 2027 is not later than 31 January 2027, so no further rows (E-ASSETS-173).
4. Ordinary charge = (120,000 − 12,000) / 12 = 9,000 (E-ASSETS-188).
5. Row 1 = 9,000 × 16 / 31 = 4,645.16 (E-ASSETS-181, E-ASSETS-171).
6. Rows 2 to 12 (month ends February to December) = 9,000 each (E-ASSETS-179).
7. Row 13 = 9,000 − 4,645.16 = 4,354.84, at the boundary 16 January 2027 (E-ASSETS-182).

| Row | Date | Charge | Accumulated | Carrying value |
|---|---|---|---|---|
| 1 | 31-01-2026 | 4,645.16 | 4,645.16 | 115,354.84 |
| 2 | 28-02-2026 | 9,000.00 | 13,645.16 | 106,354.84 |
| 5 | 31-05-2026 | 9,000.00 | 40,645.16 | 79,354.84 |
| 12 | 31-12-2026 | 9,000.00 | 103,645.16 | 16,354.84 |
| 13 | 16-01-2027 | 4,354.84 | 108,000.00 | 12,000.00 |

The pending value after row 13 equals salvage, so no correction is needed (E-ASSETS-171). Accumulated amounts are stored rounded from an unrounded running sum (E-ASSETS-184). Each row posts Dr depreciation expense, Cr accumulated depreciation (E-ASSETS-088).

### Example 2: written down value with residual correction

Cost 100,000; residual 5,000; 5 yearly depreciations; available 1 April 2026; fiscal year April to March; start 31 March 2027. Rate = round(100 × (1 − (5,000 / 100,000)^(1/5)), 2) = 45.07 (E-ASSETS-053). The first year is full (365 of 365 days) (E-ASSETS-174). Each year: pending × 45.07 / 100 × 12 / 12 (E-ASSETS-191).

| Year ending | Charge | Pending after |
|---|---|---|
| 31-03-2027 | 45,070.00 | 54,930.00 |
| 31-03-2028 | 24,756.95 | 30,173.05 |
| 31-03-2029 | 13,598.99 | 16,574.06 |
| 31-03-2030 | 7,469.93 | 9,104.13 |
| 31-03-2031 | 4,104.13 (computed 4,103.23, corrected by 0.90) | 5,000.00 |

The correction is rule (E-ASSETS-171). For double declining over 5 years the rate is round(200 / 5, 2) = 40 (E-ASSETS-052).

### Example 3: income tax book half rate [India]

Cost 100,000; rate 15; annual; available 10 October 2026; fiscal year April to March. Days to 1 April 2027 = 173, at most 180, so rate 7.5. Year 1 = 7,500. Year 2 = 92,500 × 15 / 100 = 13,875 (E-ASSETS-193). No first-row proration applies without an opening balance (E-ASSETS-181). An asset available on 3 October 2026 has 180 days and is halved; on 2 October it has 181 and is not (E-ASSETS-193).

### Example 4: scrap and sale during the schedule

Take example 1 with rows 1 to 5 booked and disposal on 15 June 2026.

1. Stub = 9,000 × 15 / 30 = 4,500.00, dated 15 June (E-ASSETS-180, E-ASSETS-175).
2. Accumulated = 45,145.16; carrying value = 74,854.84; gross = 120,000 (E-ASSETS-104).
3. Scrap journal (E-ASSETS-103): Cr fixed asset 120,000.00; Dr accumulated depreciation 45,145.16; Dr disposal account (loss) 74,854.84.
4. A sale for 80,000 gives a gain of 5,145.16: Cr fixed asset 120,000.00; Dr accumulated 45,145.16; Cr disposal account 5,145.16. These balance only together with the 80,000 receivable debit of the sales document, which is outside these packages (E-ASSETS-103, E-ASSETS-058).

### Example 5: value adjustment

Take example 1 after row 5 and adjust on 31 May 2026 to 60,000. Current value = 79,354.84 (no unbooked row is due) (E-ASSETS-250). Difference = 60,000 − 79,354.84 = −19,354.84 (E-ASSETS-251). Journal: Dr difference account, Cr fixed asset, 19,354.84 (E-ASSETS-253). Carrying value becomes 60,000; residual moves by −19,354.84 × 10 / 100 = −1,935.484, to 10,064.516 (the rule states no rounding) (E-ASSETS-255). A new schedule replaces the old (E-ASSETS-252, E-ASSETS-163).

### Example 6: split

Example 1 asset held as quantity 10, rows 1 to 5 booked; split 4. Factor 0.4 (E-ASSETS-075). New asset: net 48,000; original 72,000. Row 1: new round(4,645.16 × 0.4) = 1,858.06; original round(4,645.16 × 0.6) = 2,787.10; other rows 3,600 and 5,400 (E-ASSETS-077). The booked journal line of 4,645.16 is reduced by 1,858.06 and a line of 1,858.06 is added for the new asset (E-ASSETS-078). Each side is rounded independently, so a total can differ from the original by one rounding unit.

### Example 7: shift rebalancing

12 monthly rows, depreciable 108,000, no proration; shift factors Half 0.5, Single 1 (default), Double 1.5. All Single gives 9,000 a month (E-ASSETS-190). Change month 3 to Double: difference +0.5 (E-ASSETS-240). From the last row backwards, factor 1 does not fit in 0.5, so row 12 is replaced by factor 0.5 (Half) (E-ASSETS-241). Weighted sum is 12 again: month 3 = 13,500, month 12 = 4,500, the others 9,000.

### Example 8: capitalisation

Stock 10 × 150 = 1,500; a consumed asset of cost 50,000 with accumulated depreciation 20,000, value 30,000; service 2 × 2,500 = 5,000. Total = 36,500 (E-ASSETS-126).

| Line | Debit | Credit | Rules |
|---|---|---|---|
| Inventory | | 1,500 | (E-ASSETS-130) |
| Consumed fixed asset | | 50,000 | (E-ASSETS-131) |
| Its accumulated depreciation | 20,000 | | (E-ASSETS-131) |
| Services expense | | 5,000 | (E-ASSETS-132) |
| Target asset or work-in-progress account | 36,500 | | (E-ASSETS-133) |

Grouped stock rate: two rows of 5 of one item and warehouse, rate 100 for 5 and 110 for 10. Row 1 = 100; row 2 = (10 × 110 − 500) / 5 = 120 (E-ASSETS-116).

### Example 9: capitalised repair

Spares 2 units at valuation 1,500 = 3,000; allocated service invoice 5,000; total 8,000 (E-ASSETS-223, E-ASSETS-228). Asset total and additional cost rise by 8,000, every book's carrying value by 8,000 (E-ASSETS-226); with a life increase of 6, each book gains 6 months (E-ASSETS-232). Posting: Dr fixed asset 5,000, Cr invoice expense account; Dr fixed asset 3,000, Cr stock entry expense account (E-ASSETS-230, E-ASSETS-231).

### Example 10: timesheet and billing

Currency USD, exchange rate 80. Row A: billable, 09:00 to 12:30, billing rate 100, costing rate 40. Row B: not billable, 2 hours, costing rate 40.

- Hours 3.5 and 2 (E-PROJECTS-286); billing hours 3.5 and 0 (E-PROJECTS-287).
- Row A billing 350 (base 28,000), costing 140 (base 11,200). Row B costing 80 (base 6,400) (E-PROJECTS-306, E-PROJECTS-085).
- Header: hours 5.5; billable hours 3.5; billable 350; costing 220 (E-PROJECTS-288).
- Invoice rate = (350 − 0) / (3.5 − 0) = 100 (E-PROJECTS-312). After row A is invoiced, billed 350, percent billed 100, status Billed (E-PROJECTS-289, E-PROJECTS-290).

### Example 11: percent complete

Three tasks: A Completed weight 2; B progress 50 weight 3; C progress 0 weight 5. Task Completion: 1 / 3 = 33.33. Task Weight: (2 × 100 + 3 × 50 + 5 × 0) / 10 = 35.00. Task Progress: (100 + 50 + 0) / 3 = 50.00 (E-PROJECTS-164, E-PROJECTS-165).

### Example 12: costing headline

Estimate 500,000; contract 400,000; cost 240,000; billed 300,000; 40 percent complete; status Open. Used 48.0; billed 75.0; forecast 600,000; variance 100,000 (E-PROJECTS-133, E-PROJECTS-134). Health risk, since 600,000 > 525,000 (E-PROJECTS-135). Margin 60,000 (20.0 percent); planned margin −100,000 (E-PROJECTS-136).

### Example 13: budget status

Annual 100,000; expense and purchase order checked with annual Stop and monthly Ignore; distribution to date 50,000; spent 90,000 (all to date); ordered 15,000. Available = −5,000 (E-PROJECTS-113). Order check 15,000 and expense check 90,000 are within the annual limit; the monthly expense check is exceeded; status is over to date, not blocked (E-PROJECTS-115, E-PROJECTS-116, E-PROJECTS-118).

### Example 14: dates

Template task offset 2, duration 3, project start Friday 1 January 2027, Sunday 3 January a holiday: start 4 January, end 7 January (E-PROJECTS-155). A predecessor's end moves to 10 January; a dependent running 8 January 09:00 to 12 January moves to start 11 January 09:00 and end 15 January (E-PROJECTS-260, E-PROJECTS-262). Logs 10:00 to 11:00 and 11:00 to 12:00 do not overlap; 10:30 to 11:30 against the first does (E-PROJECTS-304).

## Settings

| Setting (ERPNext name) | Values and default | Effect | Rules |
|---|---|---|---|
| Rounding method (`rounding_method`) | legacy banker's (fallback), modern banker's, commercial | all rounding | (E-ASSETS-001) |
| Float precision (`float_precision`) | number; 2 for rate calculation when unset | derived rates | (E-ASSETS-052, E-ASSETS-053) |
| Automatic depreciation booking (`book_asset_depreciation_entry_automatically`) | on (default) or off | daily job; when off, adjustment needs booked rows | (E-ASSETS-079, E-ASSETS-248) |
| Failure mail role (`role_to_notify_on_depreciation_failure`) | role | failure recipients | (E-ASSETS-091) |
| Total days method (`calculate_depr_using_total_days`) | off (default) | daily divisor | (E-ASSETS-178, E-ASSETS-189) |
| Frozen date and exempt role (`accounts_frozen_till_date`, `role_allowed_for_frozen_entries`) | date, role | rows skipped by automatic booking | (E-ASSETS-082) |
| Default finance book (`default_finance_book`) | book | header value and report | (E-ASSETS-046, E-ASSETS-268) |
| Depreciation cost center, series (`depreciation_cost_center`) | | journals, assets without cost center | (E-ASSETS-015, E-ASSETS-083, E-ASSETS-106) |
| Company disposal, depreciation, expense accounts | | posting fallbacks | (E-ASSETS-066, E-ASSETS-105, E-ASSETS-106, E-ASSETS-231) |
| Category work in progress (`enable_cwip_accounting`) | on or off | purchase checks, target account, delayed posting | (E-ASSETS-010, E-ASSETS-055, E-ASSETS-129, E-ASSETS-152) |
| Category non-depreciable | on or off | no depreciation accounts; blocked while assets depreciate | (E-ASSETS-105, E-ASSETS-148) |
| Tax book flag (`for_income_tax`) [India] | on or off | tax calculation, and cancellation of disposal-year depreciation journals on disposal | (E-ASSETS-098, E-ASSETS-193) |
| Workflow on journals | present or not | depreciation and scrap journals left as drafts; restore reversal refused | (E-ASSETS-086, E-ASSETS-095, E-ASSETS-100) |
| Project progress method (`percent_complete_method`) | Manual, Task Completion (default), Task Progress, Task Weight | percent and status | (E-PROJECTS-018, E-PROJECTS-163, E-PROJECTS-164) |
| Project progress collection (`collect_progress`) and times | off (default) | request mails | (E-PROJECTS-021, E-PROJECTS-178) |
| Project holiday list; company default holiday list | list | task dates, reminder suppression | (E-PROJECTS-155, E-PROJECTS-182, E-PROJECTS-195) |
| Ignore user or employee overlap (`ignore_user_time_overlap`, `ignore_employee_time_overlap`) | off (default) | overlap checks | (E-PROJECTS-015, E-PROJECTS-303) |
| Invoice fetches timesheets (`fetch_timesheet_in_sales_invoice`) | off (default) | behaviour lives in the invoice | (E-PROJECTS-015) |
| Sales update frequency (`sales_update_frequency`) | each transaction, monthly, other | daily project refresh | (E-PROJECTS-187) |
| Purchase update frequency (`project_update_frequency`) | each transaction or other | immediate purchase cost refresh | (E-PROJECTS-196) |
| Report include drafts (`include_draft_timesheets`) | off or on | billing summary | (E-PROJECTS-328) |

## Architecture-neutral requirements

| Property | Requirement | Rules |
|---|---|---|
| Atomicity | Architecture-neutral requirement: asset submit, scrap, restore, split, capitalisation, repair submit and cancel, and value adjustment must each succeed or fail as a whole across asset values, schedules, stock and ledger. | (E-ASSETS-034, E-ASSETS-092, E-ASSETS-096, E-ASSETS-074, E-ASSETS-113, E-ASSETS-224, E-ASSETS-252) |
| Isolation of batches | Architecture-neutral requirement: depreciation per schedule and delayed posting per asset commit independently. | (E-ASSETS-056, E-ASSETS-080) |
| Idempotency | Architecture-neutral requirement: a retried or repeated job must not book a row, capitalise an asset or reverse a journal twice. | (E-ASSETS-050, E-ASSETS-055, E-ASSETS-086, E-ASSETS-100) |
| Ordering | Architecture-neutral requirement: movements apply in timestamp order; disposal and adjustment must not precede booked depreciation; capitalisation steps run in the fixed order. | (E-ASSETS-212, E-ASSETS-093, E-ASSETS-246, E-ASSETS-113) |
| Derived state | Architecture-neutral requirement: location, custodian, status, booked counts and project totals must be recomputable from source documents. | (E-ASSETS-215, E-ASSETS-043, E-ASSETS-031, E-PROJECTS-169) |
| Back-dating | Architecture-neutral requirement: a stock repost must update capitalisation totals (or refuse for a submitted target) and project material cost. | (E-ASSETS-135, E-PROJECTS-197) |
| Concurrency | Architecture-neutral requirement: serialise purchase quantity allocation, repair expense allocation, asset status recomputation and project total refresh. | (E-ASSETS-006, E-ASSETS-237, E-ASSETS-222, E-PROJECTS-196, E-PROJECTS-197) |
| Versioning | Architecture-neutral requirement: active schedules are immutable and replaced; booked rows survive replacement. | (E-ASSETS-163, E-ASSETS-169, E-ASSETS-243) |
| Audit trail | Architecture-neutral requirement: every asset event keeps user and time; schedule replacements carry a note. | (E-ASSETS-109, E-ASSETS-163, E-ASSETS-255) |

## India

| Topic | Source behaviour | What the research says | Gap or difference |
|---|---|---|---|
| Income tax unit | each asset has its own tax book schedule (E-ASSETS-193) | blocks of assets at prescribed written-down-value rates (claim 02-141) | no block pooling in the code |
| Half rate | halved when used at most 180 days in the first year (E-ASSETS-193, E-ASSETS-194) | limited to half when acquired in the year and used under 180 days (claim 02-141) | the boundary differs at exactly 180 days; confirm against the Act |
| Additional depreciation | none found | 20 percent additional allowance for qualifying plant, split 10 and 10 on short use (claim 02-141) | code silent |
| Tax rates | rate is entered on the category or asset (E-ASSETS-065) | buildings 5, 10, 40; furniture 10; plant 15; computers 40; cars 15; hire vehicles 30 percent, with special cases (claim 02-142) (claim 02-143) | no built-in rate table |
| Component accounting | composite assets and components exist as asset types; no rule requires significant parts to have own lives | significant parts with different lives need separate determination (claim 02-343); AS 10 and Ind AS 16 depreciate significant parts separately (claim 04-062) (claim 04-093) | code does not enforce |
| Start of depreciation | first period prorated from availability (E-ASSETS-174) | begins when available for use (claim 04-063) (claim 04-092) | consistent |
| Cost of an asset | net purchase plus additional cost, capitalisation, repair (E-ASSETS-003, E-ASSETS-126, E-ASSETS-226) | directly attributable costs (claim 04-061); probable benefit and reliable cost (claim 04-370) (claim 04-371) | recognition test not in code |
| Borrowing costs | none | qualifying borrowing costs capitalise, suspended on extended interruption (claim 04-070) (claim 04-097) (claim 04-098) (claim 04-235) | code silent |
| Disposal | gain or loss = proceeds less carrying value (E-ASSETS-103) | same comparison under AS 10 (claim 04-064) (claim 04-289) | consistent |
| Capital work in progress | account postings (E-ASSETS-050, E-ASSETS-129) | Schedule III shows it with ageing and completion disclosures (claim 04-031) (claim 02-167) | no ageing or completion data in these packages |
| GST on capital goods | not in these packages | no input credit on tax on which depreciation is claimed (claim 04-141) | the asset module must not let both happen |
| Construction and service projects | project module has billing and cost totals but no revenue recognition (E-PROJECTS-171) | AS 7 stage of completion, immediate loss provision, retentions (claim 04-055) (claim 04-056) (claim 04-057); Ind AS 115 over-time tests (claim 04-110) (claim 04-111) (claim 04-112) (claim 04-382) | code silent |

The research also has claims on Schedule II useful lives and residual value limits, extra-shift rates and the accounting-software audit trail, but only at medium confidence, so this page does not rely on them; verify them against the primary text before design. The presumptive-tax written-down-value roll (claim 02-129) is not covered by the code.

## What competing products do, and user pain points

The two research files say almost nothing about competitors in this domain. TallyPrime has a Fixed Assets primary group in the balance sheet (claim 04-323), and Zoho's default account types include Fixed Asset (claim 04-341). Neither file records fixed-asset registers, depreciation engines, project or timesheet features of competitors, or user complaints about them.

## Do not copy without a decision

| What the code does | Why it is doubtful | Rules |
|---|---|---|
| Scrap passes the date where sale proceeds are expected, which converts to zero | correct only by accident | (E-ASSETS-095, E-ASSETS-103) |
| Capitalisation's inventory dimension check skips stock rows | mandatory dimensions can be missed | (E-ASSETS-112) |
| A draft schedule helper passes arguments in an order its target does not expect | broken or dead code | (E-ASSETS-161) |
| Rate and straight line formulas have no zero guard; preview has no empty guard | crashes | (E-ASSETS-053, E-ASSETS-188, E-ASSETS-108) |
| No lock on purchase quantity ceiling or invoice allocation | over-allocation | (E-ASSETS-006, E-ASSETS-236, E-ASSETS-237) |
| Cancelled purchase documents pass the linked-draft test | asset can rest on a cancelled purchase | (E-ASSETS-005) |
| Composite may have zero amount and negative amounts are not rejected | negative cost | (E-ASSETS-009) |
| Invoice allocation has no positive check; available amount not clamped | negative allocation | (E-ASSETS-221, E-ASSETS-236) |
| Same-day negative downtime is stored | wrong data | (E-ASSETS-219) |
| Split rewrites posted journal lines and reposts | breaks an immutable ledger | (E-ASSETS-078) |
| Posting eligibility searches ledger rows including cancelled ones | a cancelled posting can suppress or allow posting | (E-ASSETS-048, E-ASSETS-051) |
| Status and header value use the default or first book; unmatched shift book uses the last row | arbitrary book | (E-ASSETS-044, E-ASSETS-239) |
| A supplied status is stored unchecked | status can contradict data | (E-ASSETS-042) |
| Dimension projection has no document permission check; a lookup ignores its company argument | information exposure | (E-ASSETS-256, E-ASSETS-138) |
| Immediate transfer commits explicitly | breaks the caller's transaction | (E-ASSETS-063) |
| Register status filter matches substrings of "In Location" | fragile | (E-ASSETS-267) |
| Purchase cost subtracts capitalised landed cost before the goods are consumed | understated or negative cost | (E-PROJECTS-143) |
| Stored margin excludes expense claims; costing view includes them | two margins for one project | (E-PROJECTS-171, E-PROJECTS-127, E-PROJECTS-210) |
| Project summary counts and stock tracking report ignore permissions | exposure | (E-PROJECTS-322, E-PROJECTS-324) |
| Cycle check expands only 15 entries each way; a cycle then breaks bulk status ordering | cycles accepted | (E-PROJECTS-258, E-PROJECTS-194) |
| Dependency text skips names contained in earlier ones | lost names | (E-PROJECTS-254) |
| Reminder mail stops on any holiday record today and ignores status and frequency | wrong recipients or silence | (E-PROJECTS-227, E-PROJECTS-228) |
| Browser naming series for project updates differs from the definition | two numbering schemes | (E-PROJECTS-069, E-PROJECTS-012) |
| Billable figures read an amount the query does not return | wrong amount | (E-PROJECTS-311) |
| Task date check against project dates is skipped during tests | untested behaviour | (E-PROJECTS-239) |
| Browser resets billing hours to worked hours on any hours change, losing a manual reduction; the server rule differs | inconsistent | (E-PROJECTS-084, E-PROJECTS-287) |

## Open questions

1. When the depreciation expense account has root type Income, the posting swaps sides (E-ASSETS-088), but write-back acts only on a debit to an expense-root account (E-ASSETS-089). Read together, such a row would neither lower the value nor be linked, so it could be posted again. Confirm, and decide whether to support this case.
2. Answered: the last prorated row is dated on the final schedule date, which without a life increase is the available-for-use date plus (last index plus opening count) periods, moved to month end when availability is a month end. Without an opening balance or life increase its charge is the normal charge less the first row of the stored schedule, whatever the method (E-ASSETS-182).
3. Answered: the split copy keeps the booked flag (`booked_fixed_asset`), so an already booked asset posts no capital entries again on submission, but the new asset does get its own receipt movement (E-ASSETS-074, E-ASSETS-034).
4. Further defaults added by the sales invoice to a sale draft, and the sale posting itself, are outside these packages (E-ASSETS-058).
5. Inherited time and bundle restrictions on capitalisation and stock valuation on equal timestamps are unknown (E-ASSETS-112, E-ASSETS-143). Answered for locations: adding one drops only the command name from the form fields, converts the root text to a flag and copies the chosen parent (E-ASSETS-263).
6. Answered: the project and task checks compare only when both dates of a pair are set and refuse an end date before the start date; the same day is accepted, and for a task even an earlier time on that day (E-PROJECTS-151, E-PROJECTS-234).
7. Which naming series applies to project updates created outside the browser (E-PROJECTS-069).
8. Rounding: server time-log base amounts are rounded to field precision, the browser computes unrounded (E-PROJECTS-306, E-PROJECTS-085). The currency basis of percent billed (document or company) is not stated (E-PROJECTS-289).
9. The order-stage budget check compares ordered amounts, which the account view limits to the current fiscal year, while the budget may span several (E-PROJECTS-115, E-PROJECTS-101). Confirm the intended basis.
10. A value adjustment cannot be cancelled once the asset is disposed of, or was split after the adjustment was last modified. Nothing stops cancelling an older adjustment while later adjustments or later depreciation exist (E-ASSETS-247). Confirm whether ours should.
11. Under the India override, tax-book cancellation on disposal has no upper date and reads the fiscal year without a company (E-ASSETS-098, E-ASSETS-193).
12. Whether scrap and sale should cancel maintenance plans, movements or open repairs is not covered by any rule.

## Traceability

| Requirement | Rules | Test hint |
|---|---|---|
| AST-R-001 | E-ASSETS-001 | round 2.5 and 3.5 at precision 0 under each method. |
| AST-R-002 | E-ASSETS-148, E-ASSETS-149, E-ASSETS-150, E-ASSETS-151, E-ASSETS-152, E-ASSETS-153 | try to change the fixed asset account while a submitted asset exists. (source test TestAssetCategory.test_non_depreciable_check_includes_assets_under_repair) |
| AST-R-003 | E-ASSETS-066, E-ASSETS-105, E-ASSETS-154, E-ASSETS-049 | depreciable category with no company depreciation accounts. (source test TestAsset.test_asset_cwip_toggling_cases) |
| AST-R-004 | E-ASSETS-002, E-ASSETS-003 | save with a missing category and a disabled item; the category check reports first. |
| AST-R-005 | E-ASSETS-004, E-ASSETS-016, E-ASSETS-065, E-ASSETS-064 | new asset from an item whose category has two books. (source test TestAsset.test_asset_category_with_other_company_accounts_is_usable) |
| AST-R-006 | E-ASSETS-014, E-ASSETS-015, E-ASSETS-013 | group cost center; stock item. (source test TestAsset.test_item_exists) |
| AST-R-007 | E-ASSETS-005, E-ASSETS-006 | buy 5, register 3, then try 3. (source test TestAsset.test_pr_or_pi_mandatory_if_not_existing_asset) |
| AST-R-008 | E-ASSETS-007, E-ASSETS-008, E-ASSETS-072, E-ASSETS-071 | two rows of one item at different rates. (source test TestAsset.test_purchase_row_is_preserved_when_saving_assets) |
| AST-R-009 | E-ASSETS-009, E-ASSETS-017, E-ASSETS-010 | work-in-progress category, invoice that does not update stock. (source test TestAsset.test_asset_category_is_fetched) |
| AST-R-010 | E-ASSETS-011, E-ASSETS-012 | existing asset with opening balance above cost. (source test TestAsset.test_available_for_use_date_is_after_purchase_date) |
| AST-R-011 | E-ASSETS-018 | two rows with one book name. |
| AST-R-012 | E-ASSETS-019 | change only the value, then only the net amount. (source test TestAsset.test_salvage_percentage_and_value_stay_in_step) |
| AST-R-013 | E-ASSETS-052, E-ASSETS-053 | cost 100,000, residual 5,000, 5 yearly periods gives 45.07. (source test TestDepreciationMethods.test_schedule_for_double_declining_method) |
| AST-R-014 | E-ASSETS-024, E-ASSETS-023 | change salvage with a derived rate (rate follows) and with a typed rate (rate stays). (source test TestAsset.test_typed_rate_saved_before_the_entered_flag_existed_is_kept) |
| AST-R-015 | E-ASSETS-025, E-ASSETS-030, E-ASSETS-029, E-ASSETS-027, E-ASSETS-028, E-ASSETS-026 | start date two months after availability with monthly frequency. (source test TestDepreciationBasics.test_expected_value_after_useful_life_greater_than_purchase_amount) |
| AST-R-016 | E-ASSETS-032 | manual schedule that depreciates less than cost minus residual. (source test TestDepreciationBasics.test_asset_expected_value_after_useful_life) |
| AST-R-017 | E-ASSETS-022, E-ASSETS-031 | draft asset stores carrying value before submission. (source test TestAsset.test_value_after_depreciation_is_stored_for_draft) |
| AST-R-018 | E-ASSETS-020, E-ASSETS-021 | edit a manual row, save the asset, row survives. (source test TestDepreciationBasics.test_make_depr_schedule) |
| AST-R-019 | E-ASSETS-034, E-ASSETS-035, E-ASSETS-033 | submit a composite without capitalisation. (source test TestAsset.test_purchase_asset) |
| AST-R-020 | E-ASSETS-036 | movement date equals receipt posting time. (source test TestAsset.test_accounts_user_can_submit_and_cancel_asset_with_receipt_movement) |
| AST-R-021 | E-ASSETS-048, E-ASSETS-051 | receipt that did not book to work in progress. (source test TestAsset.test_cwip_accounting) |
| AST-R-022 | E-ASSETS-050, E-ASSETS-037 | availability today posts; tomorrow does not. (source test TestAsset.test_cwip_accounting) |
| AST-R-023 | E-ASSETS-055, E-ASSETS-056 | one failing asset does not stop the others. (source test TestAsset.test_cwip_asset_is_capitalised_after_a_missed_daily_run) |
| AST-R-024 | E-ASSETS-038, E-ASSETS-037, E-ASSETS-039, E-ASSETS-040 | cancel a partly depreciated asset; journals reversed. (source test TestAsset.test_accounts_user_can_submit_and_cancel_asset_with_receipt_movement) |
| AST-R-025 | E-ASSETS-041 | delete draft, no orphan schedule. (source test TestAssetActivity.test_deleting_draft_asset_removes_its_activity_and_schedule) |
| AST-R-026 | E-ASSETS-043, E-ASSETS-044, E-ASSETS-042, E-ASSETS-054 | sold status survives a recompute. (source test TestAsset.test_sold_status_survives_status_recompute) |
| AST-R-027 | E-ASSETS-045, E-ASSETS-046, E-ASSETS-069, E-ASSETS-070, E-ASSETS-047 | asset with two books and a company default book. (source test TestAssetDepreciationSchedule.test_asset_value_follows_default_finance_book) |
| AST-R-028 | E-ASSETS-109, E-ASSETS-110, E-ASSETS-111 | restricted user cannot read another company's asset activity. (source test TestAssetActivity.test_deleting_draft_asset_removes_its_activity_and_schedule) |
| AST-R-029 | E-ASSETS-059, E-ASSETS-060, E-ASSETS-061, E-ASSETS-062, E-ASSETS-058, E-ASSETS-067, E-ASSETS-068, E-ASSETS-063, E-ASSETS-057 | batch movement with one inaccessible asset is refused. (source test TestAsset.test_partial_asset_sale) |
| AST-R-030 | E-ASSETS-155, E-ASSETS-160 | duplicate schedule for one book is refused. (source test TestAssetDepreciationSchedule.test_throw_error_if_another_asset_depr_schedule_exist) |
| AST-R-031 | E-ASSETS-158, E-ASSETS-162, E-ASSETS-159 | cancel schedule of a submitted asset is refused. (source test TestDepreciationBasics.test_depreciation_schedules_are_set_up_for_multiple_finance_books) |
| AST-R-032 | E-ASSETS-156, E-ASSETS-157 | manual rows that do not total the depreciable amount. (source test TestAssetDepreciationSchedule.test_manual_schedule_rows_are_validated) |
| AST-R-033 | E-ASSETS-169, E-ASSETS-172 | book rows 1, 2 and 4, then reschedule. (source test TestDepreciationBasics.test_clear_depr_schedule) |
| AST-R-034 | E-ASSETS-173 | repair adds six months of life; rows extend. (source test TestAssetRepair.test_increase_in_asset_life) |
| AST-R-035 | E-ASSETS-174, E-ASSETS-175 | availability mid month. (source test TestDepreciationBasics.test_check_is_pro_rata) |
| AST-R-036 | E-ASSETS-179, E-ASSETS-185, E-ASSETS-186, E-ASSETS-168, E-ASSETS-187 | non-calendar fiscal year. (source test TestAssetDepreciationSchedule.test_wdv_schedule_uses_asset_company_fiscal_year) |
| AST-R-037 | E-ASSETS-176, E-ASSETS-177, E-ASSETS-178 | reschedule after half the life is booked. (source test TestAssetDepreciationSchedule.test_reschedule_counts_booked_months_by_period) |
| AST-R-038 | E-ASSETS-170 | every method with a disposal mid-life. (source test TestAssetDepreciationSchedule.test_reschedule_of_fully_booked_schedule_adds_no_rows) |
| AST-R-039 | E-ASSETS-188, E-ASSETS-189 | daily straight line over a leap year. (source test TestDepreciationMethods.test_schedule_for_straight_line_method) |
| AST-R-040 | E-ASSETS-191, E-ASSETS-192 | monthly written down value: equal charges inside a year. (source test TestDepreciationMethods.test_schedule_for_double_declining_method) |
| AST-R-041 | E-ASSETS-181, E-ASSETS-182 | first plus last charge equal one ordinary charge. (source test TestDepreciationMethods.test_schedule_for_prorated_straight_line_method) |
| AST-R-042 | E-ASSETS-171, E-ASSETS-184 | written down value lands exactly on residual. (source test TestDepreciationBasics.test_asset_expected_value_after_useful_life) |
| AST-R-043 | E-ASSETS-180 | sell mid month. (source test TestAssetDepreciationSchedule.test_asset_sale_in_final_partial_period) |
| AST-R-044 | E-ASSETS-163, E-ASSETS-164, E-ASSETS-165, E-ASSETS-167, E-ASSETS-161 | value adjustment leaves old journals untouched. (source test TestAssetDepreciationSchedule.test_reschedule_keeps_rows_booked_after_a_cancelled_entry) |
| AST-R-045 | E-ASSETS-193 | asset used 180 and 181 days. |
| AST-R-046 | E-ASSETS-194 | monthly tax book from mid year. |
| AST-R-047 | E-ASSETS-245, E-ASSETS-166 | second default refused. (source test TestAssetShiftFactor.test_default_factor_can_be_edited_but_not_duplicated) |
| AST-R-048 | E-ASSETS-183 | shift schedule with no default factor. (source test TestAssetShiftFactor.test_shift_based_depreciation_needs_a_default_factor) |
| AST-R-049 | E-ASSETS-190 | one month double shift. (source test TestAssetShiftAllocation.test_asset_shift_allocation) |
| AST-R-050 | E-ASSETS-238 | allocation on a non-shift schedule. (source test TestAssetShiftAllocation.test_asset_shift_allocation) |
| AST-R-051 | E-ASSETS-239, E-ASSETS-240, E-ASSETS-241, E-ASSETS-242 | increase one month; the last row shrinks or disappears. (source test TestAssetShiftAllocation.test_submit_uses_entries_posted_after_save) |
| AST-R-052 | E-ASSETS-243, E-ASSETS-244 | book a row after submission, then cancel: refused. (source test TestAssetShiftAllocation.test_asset_shift_allocation) |
| AST-R-053 | E-ASSETS-079, E-ASSETS-081, E-ASSETS-082 | asset under due maintenance keeps depreciating. (source test TestDepreciationBasics.test_post_depreciation_entries) |
| AST-R-054 | E-ASSETS-080, E-ASSETS-091 | one bad account does not block other assets. (source test TestDepreciationBasics.test_post_depreciation_entries) |
| AST-R-055 | E-ASSETS-085, E-ASSETS-084 | index range posting. (source test TestAssetDepreciationSchedule.test_index_range_does_not_repost_booked_or_future_rows) |
| AST-R-056 | E-ASSETS-086, E-ASSETS-083, E-ASSETS-087, E-ASSETS-088 | expense-root posting. (source test TestDepreciationBasics.test_post_depreciation_entries) |
| AST-R-057 | E-ASSETS-089, E-ASSETS-090 | cancel a depreciation journal; row becomes unbooked. (source test TestDepreciationBasics.test_depr_schedule_link_matches_at_currency_precision) |
| AST-R-058 | E-ASSETS-092, E-ASSETS-093, E-ASSETS-094 | future date and date before last depreciation are refused. (source test TestAsset.test_scrap_asset) |
| AST-R-059 | E-ASSETS-095, E-ASSETS-103 | scrap asset. (source test TestAsset.test_scrap_asset) |
| AST-R-060 | E-ASSETS-104, E-ASSETS-103, E-ASSETS-106 | sale at a gain, at a loss, at book value. (source test TestAsset.test_disposal_credits_revalued_asset_value) |
| AST-R-061 | E-ASSETS-102 | sale return restores asset accounts. (source test TestAsset.test_sale_return_reverses_sale_gl) |
| AST-R-062 | E-ASSETS-107, E-ASSETS-108 | preview equals the value at scrap. |
| AST-R-063 | E-ASSETS-097 | sale books the stub month. (source test TestAssetDepreciationSchedule.test_depreciation_schedule_after_sale_of_asset) |
| AST-R-064 | E-ASSETS-096, E-ASSETS-099, E-ASSETS-100, E-ASSETS-101 | restore then depreciation resumes. (source test TestAsset.test_invoice_paid_after_asset_restore) |
| AST-R-065 | E-ASSETS-097, E-ASSETS-098 | disposal of an asset that has a tax book. |
| AST-R-066 | E-ASSETS-073 | split 0, split full quantity. (source test TestAsset.test_split_asset_validations) |
| AST-R-067 | E-ASSETS-074, E-ASSETS-075 | split 10 into 4 and 6. (source test TestAsset.test_asset_splitting) |
| AST-R-068 | E-ASSETS-076, E-ASSETS-077, E-ASSETS-078 | per-asset accumulated depreciation sums to the original. (source test TestAssetDepreciationSchedule.test_manual_asset_split_with_rounded_rows) |
| AST-R-069 | E-ASSETS-119, E-ASSETS-118 | submitted target refused. (source test TestAssetCapitalization.test_target_asset_is_mandatory) |
| AST-R-070 | E-ASSETS-113, E-ASSETS-120, E-ASSETS-121, E-ASSETS-122, E-ASSETS-123, E-ASSETS-112 | consume the target; repeated asset. (source test TestAssetCapitalization.test_capitalize_only_service_item) |
| AST-R-071 | E-ASSETS-115, E-ASSETS-139, E-ASSETS-140, E-ASSETS-142, E-ASSETS-144, E-ASSETS-145, E-ASSETS-124, E-ASSETS-125, E-ASSETS-143, E-ASSETS-138, E-ASSETS-141 | refresh after a backdated receipt. (source test TestAssetCapitalization.test_stock_lookups_still_need_stock_ledger_access) |
| AST-R-072 | E-ASSETS-117, E-ASSETS-116 | two rows that cross a price layer. (source test TestAssetCapitalization.test_grouped_serial_no_rows_split_fifo_rate_without_serial_no_wise_valuation) |
| AST-R-073 | E-ASSETS-126 | see worked example in part 5. (source test TestAssetCapitalization.test_capitalization_with_perpetual_inventory) |
| AST-R-074 | E-ASSETS-113, E-ASSETS-127, E-ASSETS-136, E-ASSETS-134 | capitalise stock, asset and service together. (source test TestAssetCapitalization.test_capitalize_only_service_item) |
| AST-R-075 | E-ASSETS-129, E-ASSETS-128, E-ASSETS-130, E-ASSETS-131, E-ASSETS-132, E-ASSETS-133 | rebuilding ledger entries does not dispose assets twice. (source test TestAssetCapitalization.test_capitalization_with_wip_composite_asset) |
| AST-R-076 | E-ASSETS-114, E-ASSETS-134, E-ASSETS-137 | cancel restores consumed assets. (source test TestAssetCapitalization.test_capitalization_and_submitted_target_asset_are_cancelled_together) |
| AST-R-077 | E-ASSETS-135 | backdated receipt after capitalisation. (source test TestAssetCapitalization.test_backdated_receipt_revalues_consumed_stock_on_repost) |
| AST-R-078 | E-ASSETS-146, E-ASSETS-147 | import twice. (source test TestAssetCapitalization.test_items_tagged_to_wip_composite_asset) |
| AST-R-079 | E-ASSETS-217, E-ASSETS-218, E-ASSETS-219 | completion before failure. (source test TestAssetRepair.test_draft_asset_cannot_be_repaired) |
| AST-R-080 | E-ASSETS-220, E-ASSETS-221, E-ASSETS-236, E-ASSETS-237, E-ASSETS-234, E-ASSETS-235, E-ASSETS-233 | allocate exactly the remaining amount. (source test TestAssetRepair.test_purchase_invoice) |
| AST-R-081 | E-ASSETS-223, E-ASSETS-228 | backdated stock changes the actual rate. (source test TestAssetRepair.test_stock_item_total_value) |
| AST-R-082 | E-ASSETS-227, E-ASSETS-229 | serialised spare without serials refused. (source test TestAssetRepair.test_decrease_stock_quantity) |
| AST-R-083 | E-ASSETS-224, E-ASSETS-226, E-ASSETS-232, E-ASSETS-230, E-ASSETS-231 | see worked example. (source test TestAssetRepair.test_no_increase_in_asset_value_when_not_capitalized) |
| AST-R-084 | E-ASSETS-225, E-ASSETS-226 | cancel returns stock and value. (source test TestAssetRepair.test_stock_entry_is_cancelled_only_with_its_repair) |
| AST-R-085 | E-ASSETS-222 | pending repair shows Out of Order. (source test TestAssetRepair.test_resaving_pending_repair_does_not_log_again) |
| AST-R-086 | E-ASSETS-211, E-ASSETS-213, E-ASSETS-214, E-ASSETS-212 | backdated movement refused. (source test TestAssetMovement.test_movement_of_disposed_asset_is_refused) |
| AST-R-087 | E-ASSETS-215, E-ASSETS-216 | cancel the last movement restores the prior location. (source test TestAssetMovement.test_last_movement_cancellation) |
| AST-R-088 | E-ASSETS-257, E-ASSETS-258, E-ASSETS-259, E-ASSETS-260, E-ASSETS-261, E-ASSETS-262, E-ASSETS-263, E-ASSETS-264 | area rolls up on move. (source test TestLocation.test_coordinates_out_of_range_are_refused) |
| AST-R-089 | E-ASSETS-195, E-ASSETS-196 | start after end. (source test TestAssetMaintenance.test_next_due_date_follows_a_changed_periodicity) |
| AST-R-090 | E-ASSETS-200 | next date past the end. (source test TestAssetMaintenance.test_next_due_date_within_end_date) |
| AST-R-091 | E-ASSETS-197, E-ASSETS-201, E-ASSETS-199, E-ASSETS-198 | remove a task, its open log is cancelled. (source test TestAssetMaintenance.test_todo_of_an_unassigned_user_is_closed) |
| AST-R-092 | E-ASSETS-204, E-ASSETS-205, E-ASSETS-206 | cancel the latest completion. (source test TestAssetMaintenanceLog.test_task_and_completion_date_validations) |
| AST-R-093 | E-ASSETS-207, E-ASSETS-209, E-ASSETS-210, E-ASSETS-202, E-ASSETS-208, E-ASSETS-203 | remove an assigned member. (source test TestAssetMaintenanceLog.test_overdue_status_follows_the_due_date) |
| AST-R-094 | E-ASSETS-246, E-ASSETS-249, E-ASSETS-248 | unbooked due depreciation. (source test TestAssetValueAdjustment.test_asset_must_be_submitted) |
| AST-R-095 | E-ASSETS-250, E-ASSETS-251 | adjustment dated after an unbooked row. (source test TestAssetValueAdjustment.test_current_asset_value_is_recomputed_on_submit) |
| AST-R-096 | E-ASSETS-253, E-ASSETS-254, E-ASSETS-256 | up and down. (source test TestAssetValueAdjustment.test_asset_depreciation_value_adjustment) |
| AST-R-097 | E-ASSETS-252, E-ASSETS-255, E-ASSETS-247 | adjust, split, cancel: refused. (source test TestAssetValueAdjustment.test_asset_depreciation_value_adjustment) |
| AST-R-098 | E-ASSETS-267, E-ASSETS-266, E-ASSETS-276 | fiscal year not starting in January. |
| AST-R-099 | E-ASSETS-268, E-ASSETS-269 | asset with only a named book. (source test TestFixedAssetRegister.test_asset_with_only_named_finance_books_is_valued_on_its_first_book) |
| AST-R-100 | E-ASSETS-270, E-ASSETS-271, E-ASSETS-272, E-ASSETS-265, E-ASSETS-274, E-ASSETS-273, E-ASSETS-275 | reversed depreciation not counted. (source test TestFixedAssetRegister.test_reversed_depreciation_is_not_counted) |
| AST-R-101 | E-PROJECTS-004, E-PROJECTS-070, E-PROJECTS-001, E-PROJECTS-002, E-PROJECTS-231 | duplicate activity cost. (source test TestActivityCost.test_duplication) |
| AST-R-102 | E-PROJECTS-016, E-PROJECTS-017, E-PROJECTS-018, E-PROJECTS-019, E-PROJECTS-020, E-PROJECTS-021, E-PROJECTS-014, E-PROJECTS-007, E-PROJECTS-009, E-PROJECTS-010, E-PROJECTS-024, E-PROJECTS-025, E-PROJECTS-026, E-PROJECTS-027, E-PROJECTS-028, E-PROJECTS-030, E-PROJECTS-031, E-PROJECTS-006, E-PROJECTS-033, E-PROJECTS-034, E-PROJECTS-035, E-PROJECTS-036, E-PROJECTS-038, E-PROJECTS-039, E-PROJECTS-040, E-PROJECTS-012, E-PROJECTS-015, E-PROJECTS-022 | create each record with defaults. |
| AST-R-103 | E-PROJECTS-003, E-PROJECTS-005, E-PROJECTS-023, E-PROJECTS-008, E-PROJECTS-011, E-PROJECTS-013, E-PROJECTS-029, E-PROJECTS-032, E-PROJECTS-037 | employee cannot submit a timesheet. |
| AST-R-104 | E-PROJECTS-314, E-PROJECTS-313, E-PROJECTS-088, E-PROJECTS-087 | employee rate converted to USD. (source test TestTimesheet.test_employee_activity_cost_is_converted_to_the_timesheet_currency) |
| AST-R-105 | E-PROJECTS-151, E-PROJECTS-152, E-PROJECTS-225 | disabled template. (source test TestProjectTemplate.test_disabled_template_is_refused_for_projects) |
| AST-R-106 | E-PROJECTS-164, E-PROJECTS-165 | 2 of 3 tasks done gives 66.67. (source test TestProject.test_unfinished_task_does_not_round_project_to_completed) |
| AST-R-107 | E-PROJECTS-163, E-PROJECTS-167, E-PROJECTS-166 | on hold project keeps status at 100. (source test TestProject.test_completed_status_is_refused_until_tasks_are_done) |
| AST-R-108 | E-PROJECTS-153, E-PROJECTS-154, E-PROJECTS-155, E-PROJECTS-156, E-PROJECTS-157, E-PROJECTS-158, E-PROJECTS-159, E-PROJECTS-195 | template task falling on a holiday. (source test TestProject.test_holiday_under_child_task_extends_its_groups) |
| AST-R-109 | E-PROJECTS-226, E-PROJECTS-224, E-PROJECTS-245, E-PROJECTS-068 | missing dependency refused. (source test TestProjectTemplate.test_template_tasks_are_validated) |
| AST-R-110 | E-PROJECTS-160, E-PROJECTS-172, E-PROJECTS-173, E-PROJECTS-161 | add and remove a project user. (source test TestProject.test_adding_and_removing_project_user_updates_access) |
| AST-R-111 | E-PROJECTS-193, E-PROJECTS-194, E-PROJECTS-062 | complete a project whose tasks depend on each other. (source test TestProject.test_set_project_status_completes_tasks_in_dependency_order) |
| AST-R-112 | E-PROJECTS-188, E-PROJECTS-189, E-PROJECTS-162 | duplicate keeps dependencies among copies. (source test TestProject.test_create_duplicate_project_links_tasks_to_their_copies) |
| AST-R-113 | E-PROJECTS-168, E-PROJECTS-198, E-PROJECTS-187 | daily job on day 2 with monthly setting does nothing. |
| AST-R-114 | E-PROJECTS-169, E-PROJECTS-170, E-PROJECTS-171, E-PROJECTS-196, E-PROJECTS-197 | margin after a purchase invoice. |
| AST-R-115 | E-PROJECTS-142, E-PROJECTS-143, E-PROJECTS-047, E-PROJECTS-144, E-PROJECTS-145, E-PROJECTS-146, E-PROJECTS-147, E-PROJECTS-148, E-PROJECTS-149 | returned goods reduce material cost. |
| AST-R-116 | E-PROJECTS-125, E-PROJECTS-126, E-PROJECTS-127, E-PROJECTS-128, E-PROJECTS-129, E-PROJECTS-150, E-PROJECTS-133 | see worked example. (source test TestProjectCosting.test_monthly_rows_fill_the_months_between) |
| AST-R-117 | E-PROJECTS-134, E-PROJECTS-135, E-PROJECTS-046, E-PROJECTS-136 | running project at 40 percent with cost over the pace. (source test TestProjectCosting.test_summary_health_forecast_and_margins) |
| AST-R-118 | E-PROJECTS-138, E-PROJECTS-139, E-PROJECTS-137, E-PROJECTS-140, E-PROJECTS-137 | 10 percent of hours without cost rate. (source test TestProjectCosting.test_rate_gaps_flag_understated_labour) |
| AST-R-119 | E-PROJECTS-141, E-PROJECTS-131, E-PROJECTS-132, E-PROJECTS-130 | user without costing-rate access sees hours only. (source test TestProjectCosting.test_reports_come_from_the_dashboard_and_keep_to_those_that_open) |
| AST-R-120 | E-PROJECTS-108, E-PROJECTS-109, E-PROJECTS-110, E-PROJECTS-108, E-PROJECTS-112, E-PROJECTS-111 | mixed header and row projects. (source test TestProjectCosting.test_invoice_filter_finds_the_counted_invoices) |
| AST-R-121 | E-PROJECTS-094, E-PROJECTS-100, E-PROJECTS-095, E-PROJECTS-041, E-PROJECTS-096 | user without ledger read refused. (source test TestProjectAccounts.test_ledger_entries_filter_by_root_type) |
| AST-R-122 | E-PROJECTS-097, E-PROJECTS-099, E-PROJECTS-098, E-PROJECTS-101, E-PROJECTS-102, E-PROJECTS-103, E-PROJECTS-104 | order partly billed. (source test TestProjectAccounts.test_accounts_join_ledger_commitments_and_budget) |
| AST-R-123 | E-PROJECTS-105, E-PROJECTS-106, E-PROJECTS-107 | two-year budget. (source test TestProjectAccounts.test_expense_counts_the_budgets_whole_period) |
| AST-R-124 | E-PROJECTS-043, E-PROJECTS-114, E-PROJECTS-113, E-PROJECTS-115, E-PROJECTS-116 | order amount alone under the limit while total spend is over. (source test TestProjectAccounts.test_status_matches_what_erpnext_enforces) |
| AST-R-125 | E-PROJECTS-044, E-PROJECTS-117, E-PROJECTS-118, E-PROJECTS-119, E-PROJECTS-120 | budget with its own split. (source test TestProjectAccounts.test_budget_added_from_the_tab) |
| AST-R-126 | E-PROJECTS-122, E-PROJECTS-121, E-PROJECTS-123, E-PROJECTS-124, E-PROJECTS-064, E-PROJECTS-065, E-PROJECTS-066 | 100,000 over three quarters. (source test TestProjectAccounts.test_budget_years_follow_the_project_dates) |
| AST-R-127 | E-PROJECTS-199, E-PROJECTS-200, E-PROJECTS-201, E-PROJECTS-049, E-PROJECTS-202, E-PROJECTS-210 | restricted user. |
| AST-R-128 | E-PROJECTS-203, E-PROJECTS-049, E-PROJECTS-204, E-PROJECTS-205, E-PROJECTS-206, E-PROJECTS-207 | pending review with future date not overdue. |
| AST-R-129 | E-PROJECTS-208, E-PROJECTS-209, E-PROJECTS-212, E-PROJECTS-050, E-PROJECTS-213, E-PROJECTS-214, E-PROJECTS-215, E-PROJECTS-211 | completed project with late tasks. |
| AST-R-130 | E-PROJECTS-216, E-PROJECTS-218, E-PROJECTS-219, E-PROJECTS-220, E-PROJECTS-217, E-PROJECTS-221 | chart for half-dated tasks. |
| AST-R-131 | E-PROJECTS-222, E-PROJECTS-223 | billed rows excluded. |
| AST-R-132 | E-PROJECTS-233 | order of refusals. |
| AST-R-133 | E-PROJECTS-250, E-PROJECTS-247, E-PROJECTS-248, E-PROJECTS-072, E-PROJECTS-270, E-PROJECTS-252, E-PROJECTS-253, E-PROJECTS-267 | move group with children. (source test TestTask.test_parent_task_must_be_in_the_same_project) |
| AST-R-134 | E-PROJECTS-236, E-PROJECTS-234, E-PROJECTS-235, E-PROJECTS-243, E-PROJECTS-246 | type change updates weight. (source test TestTaskType.test_type_change_fetches_weight_unless_weight_changes) |
| AST-R-135 | E-PROJECTS-237, E-PROJECTS-238, E-PROJECTS-239, E-PROJECTS-240 | reschedule past project end warns. (source test TestTask.test_group_cannot_end_before_its_child) |
| AST-R-136 | E-PROJECTS-241, E-PROJECTS-242, E-PROJECTS-244, E-PROJECTS-256 | complete with open predecessor. (source test TestTask.test_completing_sets_completed_on) |
| AST-R-137 | E-PROJECTS-268, E-PROJECTS-269 | overdue after the date. (source test TestTask.test_overdue) |
| AST-R-138 | E-PROJECTS-255, E-PROJECTS-265, E-PROJECTS-266, E-PROJECTS-254, E-PROJECTS-258, E-PROJECTS-257 | three-task cycle. (source test TestTask.test_circular_reference) |
| AST-R-139 | E-PROJECTS-259, E-PROJECTS-260, E-PROJECTS-261, E-PROJECTS-262 | push and pull a chain. (source test TestTask.test_reschedule_dependent_task) |
| AST-R-140 | E-PROJECTS-263, E-PROJECTS-295 | cancel the completing timesheet. (source test TestTimesheet.test_task_status_follows_its_remaining_time_logs) |
| AST-R-141 | E-PROJECTS-251, E-PROJECTS-264, E-PROJECTS-272 | web user in a foreign project. |
| AST-R-142 | E-PROJECTS-191, E-PROJECTS-192, E-PROJECTS-057, E-PROJECTS-274, E-PROJECTS-275, E-PROJECTS-276, E-PROJECTS-075, E-PROJECTS-331, E-PROJECTS-271, E-PROJECTS-273, E-PROJECTS-071, E-PROJECTS-073, E-PROJECTS-074, E-PROJECTS-058, E-PROJECTS-059, E-PROJECTS-060, E-PROJECTS-190, E-PROJECTS-232, E-PROJECTS-249 | concurrent edit refused. (source test TestProject.test_tasks_tab_sorts_priority_and_status_by_their_options) |
| AST-R-143 | E-PROJECTS-178, E-PROJECTS-179, E-PROJECTS-180, E-PROJECTS-181 | twice daily after second time. (source test TestProject.test_hourly_reminder_is_sent_only_within_the_time_window) |
| AST-R-144 | E-PROJECTS-182, E-PROJECTS-183, E-PROJECTS-184, E-PROJECTS-185, E-PROJECTS-186 | reply from another address ignored. (source test TestProjectUpdate.test_replies_are_collected_once) |
| AST-R-145 | E-PROJECTS-227, E-PROJECTS-228 | holiday suppresses. (source test TestProjectUpdate.test_daily_reminder_runs_and_finds_yesterdays_update) |
| AST-R-146 | E-PROJECTS-278 | order. |
| AST-R-147 | E-PROJECTS-296, E-PROJECTS-297, E-PROJECTS-299, E-PROJECTS-286, E-PROJECTS-287, E-PROJECTS-291, E-PROJECTS-082 | edit hours, billing hours follow. |
| AST-R-148 | E-PROJECTS-298, E-PROJECTS-300, E-PROJECTS-301, E-PROJECTS-302, E-PROJECTS-281, E-PROJECTS-076, E-PROJECTS-083 | task of another project. (source test TestTask.test_timesheet_on_cancelled_task) |
| AST-R-149 | E-PROJECTS-303, E-PROJECTS-304 | back-to-back logs accepted. (source test TestTimesheet.test_user_time_overlap) |
| AST-R-150 | E-PROJECTS-279, E-PROJECTS-280, E-PROJECTS-089, E-PROJECTS-077 | foreign currency without rate cannot be submitted. (source test TestTimesheet.test_exchange_rate_follows_a_changed_currency) |
| AST-R-151 | E-PROJECTS-306, E-PROJECTS-305, E-PROJECTS-085, E-PROJECTS-084 | see worked example. |
| AST-R-152 | E-PROJECTS-288, E-PROJECTS-086, E-PROJECTS-289, E-PROJECTS-290, E-PROJECTS-067, E-PROJECTS-090 | per cent billed by hours when amounts are zero. (source test TestTimesheet.test_per_billed_hours) |
| AST-R-153 | E-PROJECTS-293, E-PROJECTS-294, E-PROJECTS-283, E-PROJECTS-284, E-PROJECTS-292, E-PROJECTS-282 | change after submit updates task totals. (source test TestTimesheet.test_task_completed_by_a_time_log_is_completed_on_the_log_date) |
| AST-R-154 | E-PROJECTS-285 | hidden project. |
| AST-R-155 | E-PROJECTS-312, E-PROJECTS-078, E-PROJECTS-308, E-PROJECTS-309, E-PROJECTS-310, E-PROJECTS-311, E-PROJECTS-307 | invoice then cancel. (source test TestTimesheet.test_sales_invoice_from_timesheet) |
| AST-R-156 | E-PROJECTS-079, E-PROJECTS-080, E-PROJECTS-081, E-PROJECTS-053, E-PROJECTS-054, E-PROJECTS-055, E-PROJECTS-056, E-PROJECTS-061, E-PROJECTS-063, E-PROJECTS-064, E-PROJECTS-315, E-PROJECTS-090, E-PROJECTS-175, E-PROJECTS-316, E-PROJECTS-048, E-PROJECTS-332, E-PROJECTS-176, E-PROJECTS-177, E-PROJECTS-069, E-PROJECTS-068 | portal user sees own customer only. |
| AST-R-157 | E-PROJECTS-091, E-PROJECTS-317, E-PROJECTS-318, E-PROJECTS-319, E-PROJECTS-320, E-PROJECTS-321, E-PROJECTS-092, E-PROJECTS-322, E-PROJECTS-323, E-PROJECTS-324, E-PROJECTS-325, E-PROJECTS-326, E-PROJECTS-327, E-PROJECTS-093, E-PROJECTS-328, E-PROJECTS-329, E-PROJECTS-330, E-PROJECTS-052, E-PROJECTS-174, E-PROJECTS-229, E-PROJECTS-230, E-PROJECTS-277 | delayed task report days. (source test TestDelayedTasksSummary.test_delayed_tasks_summary) |
