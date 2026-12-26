# Salary structures, components and salary slips

## Purpose and scope

A structure defines possible pay items. An assignment gives one employee the terms and effective date. A slip prices those terms for a particular interval. The distinction matters whenever a formula refers to days, another component or gross pay. Keep both the full-cycle amount and the result for the actual dates. They are used for different purposes throughout payroll.

This chapter describes HRMS revision `e1cfb4c16c6370ef857a32c7898effe4c5387c2d` as reviewed on 26 December 2026. References such as **H-PAY-SLIP-064–079** include both endpoints. Rules **H-PAY-SLIP-001–063** give the field types, link targets, flags, expressions, naming directives and role grants. An absent grant in that catalogue means the definition supplies no such grant. Framework permissions, record access, custom fields and explicit server checks still apply.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags and rules |
|---|---|---|---|---|
| Salary Component | A named pay item | Abbreviation, type, calculation, tax, day and inclusion choices | Accounts, structure and slip details | Renameable master, can be disabled. H-PAY-SLIP-017–022 |
| Salary Component Account | Company accounting mapping | Company, account and employer liability account | Child of Salary Component | Child only. H-PAY-SLIP-023–024 |
| Salary Detail | A component occurrence | Actual amount, full default, increment, tax attributes, condition and formula | Earnings, deductions or employer contributions on structure or slip | Child, condition and formula allow submitted edits. H-PAY-SLIP-025–028 |
| Salary Structure | Reusable payment terms | Company, currency, frequency, wage rate, benefits, payment account | Three component tables, assignments, slips and grade defaults | User-named, submittable, active choice. H-PAY-SLIP-047–051, 165 |
| Salary Structure Assignment | An employee’s dated terms | Effective date, base, variable, annual gross, cost to company (CTC), openings | Structure, employee, promotion, tax slab, benefit and cost center rows | Submittable. Allocations and openings support submitted edits. H-PAY-SLIP-052–057 |
| Salary Slip | Pay calculation for one employee | Dates, day counts, hours, rates, components, totals, tax breakdown | Structure, payroll run, journal, holding cycle and child tables | Submittable, cancellable and amendable by HR Manager. H-PAY-SLIP-029–040 |
| Salary Slip Leave | Point-in-time leave balances | Allocation, expiry, usage, pending and available quantities | Slip and leave type | Read-only child excluded from copying. H-PAY-SLIP-041–042 |
| Salary Slip Loan | Repayment instructions | Principal, interest, payment and accounts in company currency | Loan, product and repayment | Optional integration child. Repayment link excluded from copying. H-PAY-SLIP-043–044 |
| Salary Slip Timesheet | Hours reference | Timesheet and fetched total hours | Slip and Timesheet | Child with required link. H-PAY-SLIP-045–046 |
| Additional Salary | One-off or recurring adjustment | Amount, date or interval, overwrite and immediate-tax switches | Employee, component and optional source reference | Submittable. Recurrence can be disabled after submission. H-PAY-SLIP-001–005 |
| Payroll Correction | Reversal of unpaid days | Slip, day counts, reversal quantity and future pay date | Employee, payroll period and breakdown rows | Submittable, generated breakdown read-only. H-PAY-SLIP-010–014 |
| Arrear | Retroactive repricing | Start, replacement structure, pay date, period and currency | Employee, historical slips and breakdown rows | Submittable, renameable. H-PAY-SLIP-006–009 |
| Payroll Correction Child | A component difference | Required component and nonnegative amount | Earning, deduction or accrual rows on either correction document | Child only. H-PAY-SLIP-015–016 |
| Salary Withholding | An employee’s withheld intervals | Effective range, frequency, count and release state | Employee and generated cycles | Submittable. Discard persists cancellation. H-PAY-SLIP-058–061, 208 |
| Salary Withholding Cycle | One interval awaiting payment | Inclusive dates, release flag, bank journal | Withholding parent and linked slips | Child starts unreleased. H-PAY-SLIP-062–063 |

## Lifecycle and states

The framework distinguishes draft (0), submitted (1) and cancelled (2) records from display status. A slip first checks for an unreleased submitted cycle with exactly matching boundaries. It takes the first match. If none exists, it clears the withholding link but can retain the old cycle identifier. Cancellation wins over every display state. Otherwise a linked withholding wins over Draft or Submitted. Discard writes Cancelled. See H-PAY-SLIP-222–223 and H-PAY-SLIP-341.

The slip normally uses a five-digit employee sequence unless a naming property overrides it. The framework checks amendments after the pre-naming hook, normal name reset and any automatic sequence or UUID exit. The document-specific action takes priority over the global default. Default Naming assigns nothing here. Suffix mode appends a hyphen and one to a first predecessor. For a predecessor already amended, replace its last hyphen segment with the integer segment plus one, treating conversion failure as zero. A name present at that point bypasses ordinary naming and final name validation. Deleting a default-series slip decrements the locked counter only if that slip was last. See H-PAY-SLIP-217, 259 and 362.

Submission checks nonnegative net before status, timesheets, repayments, automatic email, awards and benefits. The slip marks Gratuity or Leave Encashment paid only through a submitted Additional Salary dated within the slip for that employee and linked from an earning. It inserts a benefit movement for each staged component, regardless of email settings. Cancellation updates statuses, marks qualifying awards unpaid, deletes slip benefit rows, cancels linked loan repayments, withdraws unsent mail and notifies the employee. Deletion also removes slip benefit entries and unsent mail. Sent messages remain. H-PAY-SLIP-252–259 and H-PAY-SLIP-340 describe these separate operations.

A submitted withholding is Released only when every cycle is released. This is also true for an empty cycle set. Otherwise it is Withheld. A bank journal release directly changes matching slips to Submitted while retaining the cycle relationship. Journal cancellation puts them back into Withheld and clears the cycle’s journal reference. H-PAY-SLIP-206–216 and H-PAY-SLIP-372–374 describe the separate parent, cycle, slip and payroll employee updates.

HRMS setup separately restricts Employee `ctc` at permission level one. HR Manager and HR User receive write rights and a newly created Employee permission defaults to read access. The optional loan table and repayment totals are installed as custom fields when Lending is present and removed on uninstall. See H-PAY-SLIP-369, 371 and 383.

## Main flows

### Configure pay and assign it

1. Establish component type, abbreviation, company accounts, tax behaviour and benefit policy. Abbreviations seed formula variables. Reusing an abbreviation generates a numbered suffix. A component edit clears abbreviation and company tax caches. H-PAY-SLIP-110–118, H-PAY-SLIP-128–134, 136–142 and 386 cover these operations. In India a deduction component can also carry a custom `component_type` (H-PAY-SLIP-384). Condition and formula editors offer suggestions that do not validate anything (H-PAY-SLIP-385).
2. Add rows to the appropriate structure table. The browser copies master attributes. The server refreshes selected flags even on populated rows and only imports formula mode, formula and fixed amount together when both formula and amount are falsy. Validation trims and flattens expressions. The structure restores the trimmed multiline versions on update. Component synchronization instead writes the first matching row directly, creates a version and clears the structure cache. See H-PAY-SLIP-136–151, 386 and H-PAY-SLIP-166–173.
3. Assign to one employee or a permitted set of active employees. Batch assignment takes the supplied account or company default and checks currency. Standalone assignment has an additional named-account fallback. Do not assume a company-wide employee query has unrestricted access. An assignment created by the batch or single helper is saved and submitted with only the listed fields; the structure's benefit rows are not copied by server code. See H-PAY-SLIP-152–155, 393 and H-PAY-SLIP-174–184.
4. Validate the effective date, promotion, company, slab, benefits and cost allocation. Look for a variable-tax deduction with no formula and zero numeric amount. If one exists and both openings are falsy, advise entering taxable earnings and tax deducted to date unless the assignment begins at or before the containing company period’s start. A missing period still permits the warning. Calculate annual values. An employee grade can supply missing structure and base. The form can replace the benefit ceiling with the sum of copied or edited benefit amounts. See H-PAY-SLIP-054–057, H-PAY-SLIP-185–196 and H-PAY-SLIP-198–203.

### Build a slip

1. Check withholding, status, employee, dates and duplicates before deriving a missing end. Order is checked only for two supplied dates. Employment comparisons require joining and use today for a missing slip date. With a truthy frequency and missing end, replace both dates using start or posting date. Only the direct date helper treats empty text as Monthly. If either earnings or deductions exist, recalculate days passing existing unpaid leave. Otherwise reload employee details, clearing the three pay tables and any loan table. H-PAY-SLIP-218–228.
2. Find the latest submitted assignment joined to a submitted active structure, subject to the frequency filter. The first search can accept a start during the slip. The later binding requires an assignment for that structure effective by actual service start. Failure at the second stage blocks calculation. H-PAY-SLIP-230–231.
3. For hourly work reload eligible timesheets by their start dates, total their hours and set the wage row. A slip initiated from one timesheet is subsequently reloaded and may include other sheets. The mapper ignores source child tables, applies a posting override only with a supplied employee, then pulls bank details and computes days and pay. Detail loading empties the pay tables, checks dates, counts days, chooses a structure, loads hourly pay, maps the structure (which computes pay) and finally asks for loan interest processing (H-PAY-SLIP-388). See H-PAY-SLIP-157–159, 396, H-PAY-SLIP-229–233, H-PAY-SLIP-260–261 and H-PAY-SLIP-342.
4. Evaluate structure earnings, additional earnings and benefits before gross. Process deductions, additional deductions and tax, then loans and regional deductions. Process employer contributions separately, including their regional extension. Normalize amounts, compute net and optionally compute the tax display. See H-PAY-SLIP-272–296.
5. Calculate cumulative figures, clear leave details even when display is disabled, repopulate balances through slip end only when enabled, check the hours alert and fill a missing period link. The browser also offers partial recalculations. Those paths can produce different intermediate totals until full validation. See H-PAY-SLIP-219–221 and H-PAY-SLIP-343–360.

### Correct an earlier payment

1. For a day reversal, select submitted slips for the employee, company and current payroll period with positive unpaid leave. The form lists distinct start-month names alphabetically and retains query order for details. Absence and unpaid leave are absent from the selected detail fields. The first matching result supplies the reference. Server capacity uses working days less paid days floored at zero, less earlier submitted reversals for that employee, slip and period. It can differ from the slip’s unpaid-leave field. H-PAY-SLIP-098–099, 101 and H-PAY-SLIP-108–109.
2. Clear all three correction tables. Index unlinked earnings then deductions by component at default amount or zero. Overlay accruals at actual amount or zero. Later rows replace the basis and destination. Use only visible, enabled arrear components without variable tax. Divide by working days for ordinary rows or payment days for accruals, then multiply by restored days. Use the first truthy precision from slip gross, system currency precision and two decimals. Zero divisors block calculation. H-PAY-SLIP-102–104.
3. For a structure arrear instead, compare actual historical totals including submitted corrections with new previews using the original dates and corrected days. The history query has a lower limit only. These previews use normal day processing so verified corrections can change payment days. Keep positive differences independently for each component and group. No offset occurs between earnings and deductions. See H-PAY-SLIP-082–093 and H-PAY-SLIP-390.
4. Submit earning and deduction differences as separate additive Additional Salary documents. Insert accrual differences into Employee Benefit Ledger. Cancellation handlers delete ledger rows by reference name. The ledger inserts (from the slip, the Arrear and the Payroll Correction) do not bypass permissions and the shipped ledger definition grants create to no role, so by code reading only Administrator passes them without a custom permission (H-PAY-SLIP-096, 107, 255). They do not cancel the generated additional pay, so the framework refuses to cancel an Arrear or Payroll Correction while any of those records is still submitted; they must be cancelled first. See H-PAY-SLIP-094–099, 101–107 and 387.

## Calculations

### Time, attendance and leave

Count calendar dates inclusively. Preview assigns the entire interval to working and payment days, bypassing further day adjustments. In normal processing the denominator covers the full slip, while preliminary payment covers actual service. With holiday exclusion, subtract a full day per full holiday and half per half holiday. Split the calendar at holiday list changes, preferring employee assignments and filling gaps with company assignments. H-PAY-SLIP-218, H-PAY-SLIP-234–237, 239–246 and 390.

* **Leave applications** are mapped once for the full slip. Take the employee’s submitted approved unpaid or partly paid applications overlapping either boundary or anywhere inside, with empty or null slip links. The last result for each date wins. Stop after relief and skip unmapped dates and excluded full holidays. Convert flags to integers and the paid fraction to a float, using zero on failure. Only a flagged half day on its designated date or a flagged single-date leave costs one minus the half-day wage share. Other dates cost one day. Multiply by the unpaid share for partial pay and halve again on a half holiday excluded by the type. H-PAY-SLIP-247–248.
* **Attendance** uses qualifying submitted records from nominal start through actual end. A half-day leave already covers the working part of a half holiday and is not halved again. A full absence or full leave on that date weighs half. Full holiday filtering depends on both holiday settings and leave type. H-PAY-SLIP-249 and 251.
* **Unmarked days** equal working days less out-of-service days, marked attendance and included holidays inside service. Marked counts use rows, with half holiday weighting. In attendance mode charge unmarked days only under the absent policy. Separately charge half-absence records times the configured wage share under either policy. H-PAY-SLIP-237 and 239–243.

A zero override requests recalculation. A differing nonzero override survives with a warning. If preliminary days do not exceed unpaid days set payment days to zero. Otherwise deduct unpaid days and applicable attendance losses. There is no further general floor. Apply a positive correction only after exact verification. Editing unpaid days on the form runs the same recalculation through a slip method that does not save. See H-PAY-SLIP-236–237, 390 and 392. The optional snapshot records pending days as the full durations of open applications with either endpoint from allocation start through slip end. H-PAY-SLIP-351.

### Formula evaluation and compensation

Start with all component abbreviations at zero. Overlay new slip field defaults, assignment data and employee fields. Assignment calculations synthesize full days with no absences and posting at cycle end. Slip evaluation overlays actual slip data except CTC, then seeds separate actual and default maps from existing rows. The distinction allows dependent formulas to inherit a prior component’s proration. Preserve expression order and the difference between a false condition and a numeric zero. H-PAY-SLIP-110–118, H-PAY-SLIP-187–195 and H-PAY-SLIP-279–285.

| Frequency | Assignment cycles per year | Withholding increment | Linked CTC report multiplier |
|---|---:|---|---:|
| Monthly | 12 | One month | 12 |
| Bimonthly | 24 | Two months | 6 |
| Fortnightly | 26 | 14 days | 24 |
| Weekly | 52 | 7 days | 52 |
| Daily | 365 | One day | 365 |

Assignment Bimonthly divides the month after day 15. The withholding schedule derives the overall end with one combined increment and generates individual ranges by repeated increments. It does not cap the last range. A single daily interval produces no child. The table preserves the three distinct implementations in H-PAY-SLIP-123, H-PAY-SLIP-193, H-PAY-SLIP-205 and H-PAY-SLIP-209–210.

For assignment annual gross multiply included nonstatistical earnings by annual cycles. For assignment CTC add nonstatistical employer contributions and excluded nonstatistical earnings before multiplying. Round each output at its own precision. Missing base or structure resets both to zero. Promotion and job offer calculations share the inverse solver. For a positive target it probes half and full target-per-cycle base, attempts a line fit and falls back to interval expansion and bisection. Base has two decimals, default tolerance is 0.01, expansion is limited to 20 attempts and bisection to 60. The bisection stops when the base interval is no wider than the tolerance and returns the upper bound even if its cost overshoots the target (H-PAY-SLIP-122 and 399). Flat and declining responses have their own recovery path. H-PAY-SLIP-119–124 and H-PAY-SLIP-189–191.

### Additional amounts, benefits and net

A one-time payment must fall within the slip dates. Recurrence must cover the slip end. The separate inclusive daily allocation helper does not drive that selection. An additive row has zero default and the whole payment as its increment. An overwrite preserves the prior default and records the difference. Only the Additional Salary overwrite path removes duplicate rows. Keep the first eligible match, unrelated components and links to other adjustments. Even a zero overwrite reaches cleanup. A zero variable-tax overwrite survives to set the current tax share while annual slab calculation still runs. H-PAY-SLIP-064–079 and H-PAY-SLIP-287–296.

For ordinary dependent amounts multiply the default and incremental parts separately by paid days divided by integer working days, round each, then add. Retain the unadjusted pair for an unlinked row without a default before optional integer rounding. Check the linked overwrite and hourly exceptions in H-PAY-SLIP-292–293. A skip during row update does not disable the later day-adjusted sum. Statistical rows can change subsequent formulas without appearing as pay.

For flexible accruals prefer a submitted benefit application, falling back to assignment terms only when allowed. Divide yearly amount by the total period factor or use zero if that factor is falsy. Day-dependent benefits multiply by payment days over integer working days without a zero guard. Sum the employee’s period ledger by component and transaction type, treating missing accruals and payouts as zero. Claim-based accrual first absorbs excess payments. Apply the annual cap only for a positive remainder below the share. A closing settlement subtracts earlier payouts and current linked claims from accrued plus adjusted entitlement, floored at zero. Round at benefit detail precision, then optionally to whole units. Replace each input amount and accrual flag and return the same collection. Staging skips nonpositive amounts and components no longer flexible. The calculated tax of each ordinary variable component is written to the deductions table even when zero (H-PAY-SLIP-389). H-PAY-SLIP-297–304.

Ordinary gross excludes flagged rows and applies the day helper. Deductions exclude flagged rows and use stored amounts at row precision. Net is gross less deductions and loan payment. Employer contributions do not enter these sums. Round net to whole units for the slip total. Convert unrounded net at the exchange rate and round to base net precision. Round that base net to whole units, then apply base net precision again. The written amount choice affects wording. The interactive regular path sums all rows, while the interactive timesheet path subtracts existing deductions without a separate loan subtraction. H-PAY-SLIP-273–278, H-PAY-SLIP-344–346 and H-PAY-SLIP-363–364.

### Tax and cumulative figures

1. Resolve variable deductions from evaluated rows, current manual rows or, only for a new slip, company-specific or default masters. Clear the map and prepare annual income only with candidates, a period and a structure. Inspect the first linked variable deduction. Remove it if overwrite is disabled. An overwrite calculates only that component directly and returns. Without a period ordinary candidates warn and skip the update, while an overwrite fails reading period start. H-PAY-SLIP-305–310.
2. Use only non-flexible details on submitted employee slips with both dates between payroll period start and current slip start inclusive. Add the taxable earnings opening to taxable earnings and subtract exempt deductions only when exemptions are allowed. For each component, add the same tax opening to its prior variable deductions. Each opening contributes zero when missing or when the assignment predates period start. The same historical window and flexible-row exclusion govern nontaxable earnings and pre-tax deduction history. H-PAY-SLIP-311–314, 331, 333.
3. With a period, net calculation passes both cached employment dates and keeps the remaining factor from slip start through the earlier of relief and period end. Monthly uses month counts even with day proration. Other frequencies divide inclusive remaining days by inclusive slip days. Split actual taxable earnings and deductions into structured and incremental parts. Forecast structured income using the full-cycle result times ordinary rounded remaining periods less one. Recurring increments use a separate calendar month difference, choosing relief ahead of the additional salary end and capping at period end. H-PAY-SLIP-272 and H-PAY-SLIP-315–319.
4. Add outside income. If exemptions are enabled use a submitted declaration or, when proof is required, a submitted proof. The last cycle forces proof. Deduct a configured standard amount even with exemptions disabled. Both ordinary and overwrite paths calculate annual tax excluding immediate-tax additions, then including them if present. Apply bands, a truthy regional relief result, surcharge and compounding charges in order. H-PAY-SLIP-320–327.
5. Divide the structured tax still owed by remaining periods less one plus current share. For a day-dependent tax, share is paid days divided by integer working days when that divisor is nonzero. Use zero for a nonpositive adjusted period count. Add the immediate difference, floor at zero and apply the share. A manual replacement uses its own amount and unit share and excludes the immediate difference from the current deduction. H-PAY-SLIP-328–329.
6. The slip CTC display combines pre-exemption taxable forecasts, extra income, unclaimed benefits and nontaxable pay when prior taxable data exists. It differs from assignment CTC. Nontaxable forecasts reprice a full-day copy with breakdown suppressed and use the ceiling of remaining periods. The breakdown requires a period. Subtract nontaxable earnings, pre-tax deductions, declaration and displayed standard from total earnings. With exemptions disabled a configured standard amount enters the declaration and the displayed standard stays zero. Cumulative tax sums prior paid and current day-adjusted tax across components. H-PAY-SLIP-330–336.
7. Annual gross, net and component totals look across the entire payroll period or fiscal fallback, using an exclusive end and excluding this slip before adding current values. Later submitted slips can affect a backdated slip. Monthly net begins at month start and stops strictly before the current start. Annual gross and net and monthly net respect the caller’s list permissions. Component totals use a direct join across detail tables. H-PAY-SLIP-347–351.

## Ledger postings

| Event | Debit or consumption | Credit or entitlement | Amount, reversal and evidence |
|---|---|---|---|
| Structure or flexible accrual | No general account is selected here | Employee benefit entitlement | Insert staged Accrual amount. Delete by slip on cancellation or trash. H-PAY-SLIP-255, 259, 284, 304 |
| Claim or accrual payment | Employee benefit entitlement consumed | No general account is selected here | Insert Payout amount, including eligible additional earnings. Delete by slip. H-PAY-SLIP-255, 296, 304 |
| Arrear or correction accrual | No general account is selected here | Employee benefit entitlement | One nonzero component difference per entry. A correction also names the original slip. Cancel deletes by reference name. H-PAY-SLIP-096, 107 |
| Payroll Entry payment or withheld release | Payroll payable, combined or split by employee and cost center | Payment account, once per draft | Require write access and a payment account. Save only for a positive balance after loans. A release links the draft to selected cycles. Submission releases them and cancellation restores the hold. H-PAY-SLIP-212–215, 372–374 |
| Salary loan repayment | Payroll payable for salary-funded normal repayment | Loan for allocated principal and product interest receivable for allocated interest | Pass employee, company, slip posting date and end value date. Lending uses positive allocations at currency precision and the same amount for account currency. Cancel the linked repayment and reverse its voucher at current date. H-PAY-SLIP-265–271, 365–366 |

Benefit entries are typed movements. An earning component is required. The slip controller does not create the payroll accrual journal or the bank release journal. It maintains references and reacts to Journal Entry events. A cancelled journal clears matching noncancelled slip accrual references. See H-PAY-SLIP-212–215 and H-PAY-SLIP-352.

Payroll Entry resets employee totals and selects submitted run slips within its dates. A release takes only Withheld slips. Ordinary payment excludes them. Include nonstatistical earnings and deductions counted in totals or excluded from totals but included in accounts. With Lending, subtract the last selected repayment once per employee. Employee accounting accumulates these categories separately, retaining the first supplied structure. Skip zero employee nets and keep negative ones. Use the latest submitted assignment effective by run end for that structure, falling back to employee, department or run center at 100 percent. H-PAY-SLIP-372–373.

Use payment account currency for the credit and employee debits, and payable account currency for a combined debit. In company currency multiply by the run rate and set the journal rate to one. Otherwise retain amount and run rate. Apply center percentages after conversion and round each line at journal debit precision. Employee debits include party, run reference, dimensions and center. H-PAY-SLIP-373–374.

## Validations by document

| Document | Refusals and nonblocking checks |
|---|---|
| Salary Component | Accrual requires an earning and must agree with flexible payout policy. Variable tax precludes arrears. Missing accounts warn. Synchronization requires write access per structure. H-PAY-SLIP-131–134, 136–137 and 386 |
| Salary Structure | Reject negative hourly net, unconditional duplicates within a group, variable deductions with explicit values, day-dependent formulas referring to day-dependent components, repeated benefits and benefit excesses. Wage collisions and unused formulas warn. Preview, search and batch creation have separate checks. H-PAY-SLIP-146–155, 157–159, 162–165, 393 and 396–397 |
| Salary Structure Assignment | Reject submitted same-day duplicates, employment boundary violations, invalid or reused promotions, conflicting companies, missing required slabs and mismatched slab currency. Nonempty cost allocations must belong to the company and total exactly 100 percent. Both missing openings can trigger the conditional tax warning. H-PAY-SLIP-174–186 |
| Additional Salary | Validate employee, date mode and service dates, effective assignment, overlap, referral, competing replacements, tax and accrual flags, nonnegative amount and advance return capacity. The advance check reserves other submitted schedules including disabled ones. H-PAY-SLIP-064–079 |
| Payroll Correction | Require positive reversals within remaining capacity and usable day denominators. Missing eligible rows warn during calculation and block submission. H-PAY-SLIP-098–099, 101–105 and 387 |
| Arrear | Check inclusive period start bounds, a submitted assignment on or after arrear start, uniqueness, slip history, historical components and a positive difference. Submission needs details. Cancellation is refused while generated Additional Salary is still submitted. H-PAY-SLIP-082–094 and 387 |
| Salary Withholding | Reject overlaps including draft conflicts and counts above 366. Only a missing frequency requires employee read access and the newest submitted employee assignment effective by withholding start. H-PAY-SLIP-206–211 |
| Salary Slip | Require valid employment dates and no duplicate regular period within the applicable payroll-entry scope. Timesheet mode checks sheet status. Require suitable calendar, payroll basis, assignment and tax configuration. Respect loan ceilings, corrected days and nonnegative submission net. An hours overrun only warns. H-PAY-SLIP-220–237, 239–244, 252, 260–262, 264–268, 310 and 390 |

The child tables use the field and link constraints in the entity catalogue. Their parent workflows own component, date, balance and row-level checks. Do not substitute browser filtering for authorization. The slip list email action has a role check, but the server independently checks each slip’s read permission. See H-PAY-SLIP-030 and H-PAY-SLIP-391.

## Configuration switches

| Setting | Effect | Rule IDs |
|---|---|---|
| Payroll Settings `payroll_based_on` | Attendance selects attendance processing. Other configured values select leave applications. | H-PAY-SLIP-236–237, 247–249, 251 and 403 |
| `include_holidays_in_total_working_days`, `consider_marked_attendance_on_holidays` | The first includes holidays. Both must be enabled to recognize marked holiday attendance. | H-PAY-SLIP-234–237, 239–245 and 403 |
| `daily_wages_fraction_for_half_day`, `consider_unmarked_attendance_as` | Default half-day share is 0.5. Missing attendance policy defaults to Present. | H-PAY-SLIP-234, 237, 239–242, 248–249, 251 and 403 |
| `max_working_hours_against_timesheet`, `show_leave_balances_in_salary_slip` | Control hours alerts and inclusion of the end-date leave snapshot. | H-PAY-SLIP-221, 351 |
| `mandatory_benefit_application` | Suppress assignment fallback when an application is required. | H-PAY-SLIP-297–298 |
| `disable_rounded_total` | Select unrounded net values for amount wording. | H-PAY-SLIP-276 |
| `process_payroll_accounting_entry_based_on_employee` | Controls repayment parties, employee payment totals and cost center splits. | H-PAY-SLIP-271, 365–366, 372–374 |
| `email_salary_slip_to_employee`, `email_template`, `sender_email` | Control automatic delivery, rendered content and sender. | H-PAY-SLIP-253, 337–339 |
| `encrypt_salary_slips_in_emails`, `password_policy` | Generate a PDF password from employee attributes with system date formatting. | H-PAY-SLIP-337–338 |
| Salary Component `depends_on_payment_days`, `round_to_the_nearest_integer`, `remove_if_zero_valued` | Control proration, whole-unit rounding and removal of zero results. | H-PAY-SLIP-283–295 |
| `statistical_component`, `do_not_include_in_total`, `do_not_include_in_accounts` | Distinguish formula-only rows, excluded totals and the separate accounting flag. | H-PAY-SLIP-139, 189, 274, 283–289 |
| `accrual_component`, `is_flexible_benefit`, `payout_method`, `final_cycle_accrual_payout` | Select benefit eligibility, entitlement and settlement. | H-PAY-SLIP-132–133, 296–304 |
| `variable_based_on_taxable_salary`, `is_tax_applicable`, `exempted_from_income_tax`, `deduct_full_tax_on_selected_payroll_date` | Choose variable tax, taxable income, deductible amounts and immediate taxation. | H-PAY-SLIP-305–329 |
| Income Tax Slab `allow_tax_exemption`, `standard_tax_exemption_amount`, slip `deduct_tax_for_unsubmitted_tax_exemption_proof` | Gate proof and declaration lookup. A configured standard amount applies independently. | H-PAY-SLIP-319–320, 335 |
| Company `default_payroll_payable_account` | Fills missing payable in the assignment and standalone repayment paths. | H-PAY-SLIP-155, 182, 270 |
| System `rounding_method`, `currency_precision`, `float_precision`, `use_number_format_from_currency` | Select numeric precision, fallback formats and tie handling. | H-PAY-SLIP-104, 277–278, 351, 363–364 |
| Document naming settings and Property Setter | Override amendment suffix handling or default slip series. | H-PAY-SLIP-217, 259, 362 |

## Scheduled and background work

No scheduled job in the extracted application hooks targets these package files. The three incoming event registrations are Journal Entry submission and cancellation for withholding payment status and Journal Entry cancellation for clearing slip journal links. The latter executes before the withholding handler on cancellation. H-PAY-SLIP-213–215 and H-PAY-SLIP-352.

* More than 20 eligible employees queue the assignment batch with timeout 3000. Smaller batches run synchronously. Savepoints permit partial success and progress counts attempted nonexcluded employees. H-PAY-SLIP-152–154.
* Bulk delivery accepts up to 2500 distinct slip names and enqueues a worker. Individual messages normally use the short queue with timeout 300. Future posting dates defer delivery. Test mode calls the mail service directly. The slip’s automatic email skips payroll-entry and patch runs. Payroll Entry separately requests email for newly submitted slips when enabled. H-PAY-SLIP-253, 257, 264, 337–339 and 391.
* Employee-specific realtime updates are deferred until commit. Loan accrual and demand calls originate in employee detail retrieval when Lending is installed. H-PAY-SLIP-258 and H-PAY-SLIP-265–269.

## Callable methods

These are the whitelisted entry points. The JSONL triggers give full paths. Document methods operate on the submitted request’s document context.

| Method | Purpose | Rule IDs |
|---|---|---|
| `PayrollCorrection.fetch_salary_slip_details` | Find unpaid slip choices and month details. | H-PAY-SLIP-101 |
| `SalaryComponent.get_structures_to_be_updated` | Discover noncancelled structures using a component. | H-PAY-SLIP-386 |
| `SalaryComponent.update_salary_structures` | POST selected changes with write checks and version history. | H-PAY-SLIP-136–137 |
| `SalaryStructure.assign_salary_structure` | POST a filtered employee assignment batch. | H-PAY-SLIP-152–155, 393 |
| `make_salary_slip` | Map terms into a target or return rendered preview output. | H-PAY-SLIP-157–159, 342 |
| `get_employees` | Return distinct employees available for preview. | H-PAY-SLIP-396 |
| `get_salary_component` | Return paged component, account and company triples. | H-PAY-SLIP-397 |
| `SalaryStructureAssignment.set_payroll_cost_centers` | Replace allocations with the employee or department default. | H-PAY-SLIP-183 |
| `SalaryStructureAssignment.are_opening_entries_required` | Determine whether to show tax openings. | H-PAY-SLIP-185–186 |
| `get_employee_currency` | Read currency from the newest submitted assignment without a date cutoff. | H-PAY-SLIP-398 |
| `SalaryWithholding.set_withholding_cycles_and_to_date` | Regenerate the inclusive schedule. | H-PAY-SLIP-209–210 |
| `get_payroll_frequency` | Resolve assigned frequency on the supplied date. | H-PAY-SLIP-211 |
| `SalarySlip.get_emp_and_working_day_details` | Reload day counts, structure, hourly earnings and optional loans. | H-PAY-SLIP-228–233, 388 |
| `SalarySlip.process_salary_based_on_working_days` | Recalculate after unpaid-day edits. | H-PAY-SLIP-343, 392 |
| `SalarySlip.set_totals` | Refresh regular or hourly totals and base equivalents. | H-PAY-SLIP-344–346 |
| `make_salary_slip_from_timesheet` | Start a new slip after checking timesheet access and configuration. | H-PAY-SLIP-260–261 |
| `enqueue_email_salary_slips` | POST a deduplicated, permission-checked bulk email request. | H-PAY-SLIP-264, 391 |
| `get_payroll_settings_for_payment_days` | Return the four settings displayed in draft help. | H-PAY-SLIP-358, 403 |
| `get_years` | Return distinct slip end years newest first or the current year. | H-PAY-SLIP-404 |

## India-specific behaviour

The regional tax hook resolves company country from the company flag, then falls back without a company to the country flag or system country. For India, if a marginal relief limit is configured and income lies strictly between the tax relief and marginal relief limits, cap band tax at income minus the tax relief limit. At or below the lower limit the common slab routine already returns zero. The upper endpoint receives no marginal reduction. Apply subsequent charges to the reduced tax. The tax relief test demonstrates a charge after relief. Its rate is fixture data. See H-PAY-SLIP-323–327. The India localisation also adds the Deduction-only `component_type` field to Salary Component, with choices for provident fund, additional provident fund, provident fund loan and professional tax (H-PAY-SLIP-384).

The separate regional CTC, slip deduction and employer contribution hooks default to no action. The presence of these extension points alone specifies no statutory rates. H-PAY-SLIP-190–191 and H-PAY-SLIP-273.

## Reports

Neither report controller below is on the package checklist. They are described because they consume slips and structures and because rules of this package cover them.

**Employee CTC Break-up** shows the relationship between a preview period and assignment cost. The browser requires company, employee and assignment, and filters assignment choices to submitted records. It proposes the current employee and latest submitted assignment. The server checks ownership or privileged role and read access to employee and assignment. It requires a nonzero cost. The preview uses the selected structure and employee. In normal operation the report does not pass assignment date as preview posting date. See H-PAY-SLIP-199, 204–205 and 368.

Columns give component, calculation type, formula or fixed amount, pay-cycle amount, annual amount, percent of CTC and hidden currency. Use slip earnings and deductions, separating variable tax. Use condition-passing nonstatistical employer defaults. Multiply by the report factor above, round annual values to two decimals and compute percentages from the unrounded product times 100 divided by CTC, rounded to two decimals. Group totals sum displayed amounts. Separate net and gross rows annualize preview totals. The profile shows assignment information, annual cost, cost divided by report factor and preview gross and net. The reusable cost break-up used by Job Offer and Employee Promotion has its own row selection, omission, amount and take-home rules (H-PAY-SLIP-123–124 and 400).

**Salary Payments Based On Payment Mode** answers how much net pay falls under each branch and payment mode.

* **Filters.** Department, branch, company, start month and start year, combined with AND; a payment-mode condition applies only when a caller passes it, because the screen offers none. Year choices are the distinct end-date years of all slips, newest first, but they are matched against start dates. H-PAY-SLIP-126 and 404.
* **Columns.** Branch, one currency column per payment mode found on any submitted slip (ignoring filters and permissions) and Total. With no payment mode at all the report is empty. H-PAY-SLIP-367.
* **Figures.** Only permitted submitted slips matching the filters count. Net pay is summed per branch and mode, a zero cell is left out and the row total adds the shown cells. Gross pay is kept only as one report-wide figure. No currency conversion is applied. H-PAY-SLIP-401.
* **Totals, cards and chart.** When there is at least one branch row the report adds a total row, a blank row and rows for total gross pay, total deductions (gross less net) and total net pay, placed in the first mode column, plus three summary cards in the company default currency. A bar chart shows the total per mode. H-PAY-SLIP-402.

## Porting notes

* Preserve event ordering and direct writes. Synchronization bypasses normal structure validation. Release updates payroll employee detail by employee alone, potentially touching other runs. The slip status update filters on cycle alone. H-PAY-SLIP-136–137 and H-PAY-SLIP-213–215.
* Use the promotion lock and locking duplicate read together. Other existence checks and the advance return calculation have no corresponding reservation in the cited routines. Preserve batch savepoints, cache invalidation and after-commit events. H-PAY-SLIP-075, 130, 154, 177–178, 225 and 258.
* Keep cached structures immutable. Formula evaluation requires trusted configuration, Unicode normalization, syntax checks and a controlled namespace. Preserve the separate framework condition evaluator for tax slabs. H-PAY-SLIP-110–118, 187–195, 279–285 and 325.
* Preserve precision at each step. Integer day conversion truncates fractional working days. The ordinary path tests the converted denominator. Statistical rows and benefits use different guards. The framework supports legacy banker, banker and commercial rounding. See H-PAY-SLIP-277–278, 283, 292–293, 300 and 363–364.
* Expect query costs for every historical preview, individual cumulative component and some calendar ranges. Full-day nontaxable projection recalculates a copy and disables recursive breakdown. Keep the employee and date index. H-PAY-SLIP-090, 245–246, 262, 332 and 350.
* Keep browser and server differences visible. Link searches can depend on database case comparison. The employee currency endpoint can see future assignments. A timesheet status check uses Payrolled while the bundled override writes Payslip or Completed. H-PAY-SLIP-167, 226, 340 and 397–398. On refresh, timesheet mode controls hourly fields independently of the employee and currency required for relabeling. Both pay grids hide formula, abbreviation, statistical and variable-tax columns. Slip currency labels cover amount, year-to-date, default, additional and both tax amounts. Base fields and exchange rate appear for foreign currency. The loan section identifier targeted by the browser differs from the installed section names. H-PAY-SLIP-355–356, 383.

## Open questions

* How should a port handle the Daily future deduction branch that reads a local start before assigning it, and the Bimonthly branch with no shift? H-PAY-SLIP-334 records the observed behaviour.
* Does any site-specific status producer use Payrolled for timesheets, or should the guard eventually recognize the statuses written by the installed override? H-PAY-SLIP-226 and 340 preserve the discrepancy.
* Which Lending version and product allocation rules apply to demands, penalties, charges and legacy interest processing? The normal principal and interest path is documented in H-PAY-SLIP-265–271 and 365–366. Product-specific allocation remains external.
* How do carry-forward and expiry policies affect balances returned by the leave service? H-PAY-SLIP-351 specifies the snapshot contract.
* Are the independent range allocation and standalone structure date helper invoked by custom integrations? H-PAY-SLIP-077 and 170 identify them separately.
* What an equality against an empty `payroll_date` matches in the duplicate overwrite query depends on the query builder and database (H-PAY-SLIP-072).
* Whether a framework layer rewrites the withholding status on cancellation, and whether the month-end drift of generated cycles occurs as read, were not executed or traced (H-PAY-SLIP-208–209).
* Whether the expression suggestion list is limited to a first page of components (H-PAY-SLIP-385).
* Filtering the component picker by company happens after paging, and a call without a company filter fails on a company-bearing row; a port should decide the intended behaviour (H-PAY-SLIP-397).
