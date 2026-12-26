# Payroll runs, income tax, benefits, gratuity and payroll reports

## Purpose and scope

This chapter describes HRMS at commit `e1cfb4c16c6370ef857a32c7898effe4c5387c2d` as reviewed on 26 December 2026. The unit of payroll processing is a company run with a date interval, currency and payable account. Each employee receives a separate Salary Slip. A run can be submitted while its slips are still drafts, and a submitted slip can still need accrual. Treat document state, processing status, slip flags, journal links and payment status as separate facts.

The companion rule file records server actions, form behavior, data definitions and eight reports. References such as H-PAY-RUN-TAX-001 identify one rule. A range includes both endpoints. The field rules specify the stored names, types, choices, defaults, required values, visibility and copying behavior. Permissions in document definitions are the initial role grants. Reports and methods can apply additional checks.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags and rules |
|---|---|---|---|---|
| Bulk Salary Structure Assignment | Assignment tool | Effective date, structure, grade and organizational filters | Creates assignments for selected employees | Singleton, H-PAY-RUN-TAX-234–H-PAY-RUN-TAX-246 |
| Employee Benefit Application | Employee selection of flexible benefits | Date, maximum, requested and remaining amounts, currency | Employee, company, period and application rows | Submittable, H-PAY-RUN-TAX-247–H-PAY-RUN-TAX-260 |
| Employee Benefit Application Detail | Requested allocation | Component, maximum and request | Application and Salary Component | Child, H-PAY-RUN-TAX-261–H-PAY-RUN-TAX-264 |
| Employee Benefit Claim | Request for payment | Payroll date, claimed and eligible amounts, attachment | Employee, earning component and Additional Salary | Submittable, H-PAY-RUN-TAX-265–H-PAY-RUN-TAX-278 |
| Employee Benefit Detail | Assigned allowance | Flexible earning and amount | Salary Structure Assignment | Child, H-PAY-RUN-TAX-279–H-PAY-RUN-TAX-281 |
| Employee Benefit Ledger | Accrual or payout movement | Posting date, amount, yearly benefit and flexibility | Employee, period, slip and optional source reference | Inserted record with read-oriented rights, H-PAY-RUN-TAX-282–H-PAY-RUN-TAX-297 |
| Employee Cost Center | Expense allocation | Integer percentage and cost center | Salary Structure Assignment | Child editable after submission, H-PAY-RUN-TAX-298–H-PAY-RUN-TAX-300 |
| Employee Incentive | Supplemental cash earning | Amount, currency and payroll date | Employee, component and Additional Salary | Submittable, H-PAY-RUN-TAX-301–H-PAY-RUN-TAX-311 |
| Employee Other Income | Income outside payroll | Source and company currency amount | Employee, company and period | Submittable, H-PAY-RUN-TAX-312–H-PAY-RUN-TAX-320 |
| Employee Tax Exemption Category | Group relief ceiling | Maximum and active flag | Groups subcategories | Named by user, H-PAY-RUN-TAX-321–H-PAY-RUN-TAX-325 |
| Employee Tax Exemption Declaration | Planned exemption | Gross declared and allowable totals | Employee, period, declaration categories | Submittable, H-PAY-RUN-TAX-326–H-PAY-RUN-TAX-337 |
| Employee Tax Exemption Declaration Category | One declared expense | Amount, fetched category and maximum | Declaration and subcategory | Child, H-PAY-RUN-TAX-338–H-PAY-RUN-TAX-342 |
| Employee Tax Exemption Proof Submission | Actual expense evidence | Submission date, actual and eligible totals, attachment | Employee, period and proof details | Submittable, H-PAY-RUN-TAX-343–H-PAY-RUN-TAX-356 |
| Employee Tax Exemption Proof Submission Detail | Supporting item | Evidence type, file, amount and maximum | Proof header and subcategory | Child, H-PAY-RUN-TAX-357–H-PAY-RUN-TAX-363 |
| Employee Tax Exemption Sub Category | Individual relief ceiling | Maximum and active flag | Parent category | Named by user, H-PAY-RUN-TAX-364–H-PAY-RUN-TAX-369 |
| Gratuity | Service award | Service, amount, paid amount and payment route | Employee, rule, accounts or payroll component | Submittable, H-PAY-RUN-TAX-370–H-PAY-RUN-TAX-390 |
| Gratuity Applicable Component | Eligible earning | Salary component | Gratuity Rule | Child, H-PAY-RUN-TAX-391–H-PAY-RUN-TAX-392 |
| Gratuity Rule | Service and rate policy | Minimum, method, days per year and band mode | Earnings and bands | Named by user, H-PAY-RUN-TAX-393–H-PAY-RUN-TAX-401 |
| Gratuity Rule Slab | Service interval | Start, end and fraction | Gratuity Rule | Ordered child, H-PAY-RUN-TAX-402–H-PAY-RUN-TAX-405 |
| Income Tax Slab | Tax schedule | Effective date, currency, relief limit and switches | Company, tax bands and additional charges | Submittable, can disable after submission, H-PAY-RUN-TAX-406–H-PAY-RUN-TAX-417 |
| Income Tax Slab Other Charges | Supplementary tax | Percentage and optional income limits | Income Tax Slab | Child, H-PAY-RUN-TAX-418–H-PAY-RUN-TAX-422 |
| Payroll Employee Detail | Run membership | Employee, organizational snapshot and withholding flag | Payroll Entry | Read-only child definition, H-PAY-RUN-TAX-423–H-PAY-RUN-TAX-428 |
| Payroll Entry | Salary processing batch | Dates, filters, accounts, exchange rate, flags and error | Employee rows, overtime and salary slips, journals | Submittable, payment account editable after submission, H-PAY-RUN-TAX-429–H-PAY-RUN-TAX-458 |
| Payroll Period | Company calculation window | Start and end | Company and optional periods table | Named by user, H-PAY-RUN-TAX-459–H-PAY-RUN-TAX-464 |
| Payroll Period Date | Stored interval | Required start and end | Payroll Period | Child, H-PAY-RUN-TAX-465–H-PAY-RUN-TAX-467 |
| Payroll Settings | Site payroll switches | Attendance, mail, accounting and benefits | Consumers across payroll | Singleton, H-PAY-RUN-TAX-468–H-PAY-RUN-TAX-487 |
| Retention Bonus | Dated bonus commitment | Payment date, component, currency and amount | Company, employee and Additional Salary | Submittable, H-PAY-RUN-TAX-488–H-PAY-RUN-TAX-499 |
| Taxable Salary Slab | Progressive tax interval | Lower and upper bounds, rate and condition | Income Tax Slab | Child, H-PAY-RUN-TAX-500–H-PAY-RUN-TAX-504 |

## Lifecycle and states

A new run starts in Draft. Validation recounts employee rows and derives status from document status. Before submission, duplicate, account and attendance checks execute in that order. Submission writes Submitted and immediately requests slip creation. Queued and Failed can replace the processing status independently of document submission. Successful creation sets `salary_slips_created`. A later batch with at least one successfully submitted or manually accrued slip sets `salary_slips_submitted`, even when other drafts failed. If all attempts fail locally, the completion write is skipped. The Failure Details tab appears for Failed status. Its error-message dependency does not control section collapse (H-PAY-RUN-TAX-454). Use the failed-slip links and actual slip states to reconcile the result (H-PAY-RUN-TAX-101–H-PAY-RUN-TAX-126).

On reload, an unflagged submitted run can proceed to payment only if submitted slip count equals employee count and no eligible submitted slip still lacks a journal. Submitted journals matter for cancellation, whereas the bank button checks for journals of any status. A cancelled or draft payment journal can therefore affect which button appears (H-PAY-RUN-TAX-102, H-PAY-RUN-TAX-148, H-PAY-RUN-TAX-168).

Run cancellation first cancels submitted slips and deletes all linked slips. It cancels submitted journal payment ledger entries before their journals and then remaining submitted payment ledger entries against the run. It clears flags and error text. Discard only writes Cancelled (H-PAY-RUN-TAX-127–H-PAY-RUN-TAX-130). Slip cancellation or deletion removes benefit movements and pending outgoing mail (H-PAY-RUN-TAX-030, H-PAY-RUN-TAX-520). Journal cancellation clears its link on surviving noncancelled slips (H-PAY-RUN-TAX-147).

Gratuity has independent settlement states. A submitted award is Unpaid until positive payment equals its amount at paid amount precision. Partial payment stays Unpaid. A payroll slip referencing the supplement can write Paid directly and restores Unpaid on reversal. Discard and cancellation produce Cancelled (H-PAY-RUN-TAX-094–H-PAY-RUN-TAX-099).

Submittable records have a read-only `amended_from` link excluded from copying and printing. Naming normally follows the before-insert event. A retained import name, amendment name, document naming rule or controller can take precedence over the configured series. Child properties such as quick entry and dynamic row layout are metadata. Print visibility is independent of form visibility, including for incentive currency (H-PAY-RUN-TAX-256, H-PAY-RUN-TAX-261, H-PAY-RUN-TAX-310, H-PAY-RUN-TAX-343). Check each role grant separately. For example, the Payroll Entry definition gives HR Manager submit and cancel rights without an amend grant (H-PAY-RUN-TAX-430). No package-specific return flow or amendment recalculation separate from ordinary validation was found.

## Main flows

### Assign compensation and select the run population

1. Select the structure and date. Combine populated quick filters with advanced filters and enforce Employee permissions. Start with active staff who joined by the effective date and have no relief on or before it. Remove same-day submitted assignments. Default base from grade and variable to zero (H-PAY-RUN-TAX-001, H-PAY-RUN-TAX-005–H-PAY-RUN-TAX-007, H-PAY-RUN-TAX-513–H-PAY-RUN-TAX-514).
2. Collect employee, base and variable pay from checked rows. Check mandatory controls before rejecting an empty selection. Require acceptance of any warning about missing or zero bases before confirming the count. Submit assignments one employee at a time under savepoints. Each success carries an assignment link, each failure an employee identifier (H-PAY-RUN-TAX-002–H-PAY-RUN-TAX-004).
3. For payroll, choose active submitted structures matching company, currency and timesheet mode, plus frequency for ordinary payroll. Any qualifying submitted assignment effective by period end can match. The employee must overlap the run inclusively and cannot be Inactive. Exact-date submitted slips remove candidates after pagination (H-PAY-RUN-TAX-104–H-PAY-RUN-TAX-108).
4. Manual search applies Employee permissions. Bulk filling checks Company selection and bypasses employee match conditions. It replaces rows, counts them, marks unreleased exact-date withholding cycles and returns attendance gaps (H-PAY-RUN-TAX-109–H-PAY-RUN-TAX-113).
5. The form clears staff after changes to company, frequency, department, grade, designation, branch, start or project. Recheck the table after editing other filters because the same clearing action is absent there. A populated run currency different from company currency triggers a rate request for today. Stored direct and reverse rates precede any permitted peg or provider fallback (H-PAY-RUN-TAX-165–H-PAY-RUN-TAX-171, H-PAY-RUN-TAX-597–H-PAY-RUN-TAX-599).

### Process and pay

1. Resolve overtime before salary creation when enabled. Existing draft overtime takes priority over creating more. Cap each positive attendance duration at a positive type maximum. On submission combine amounts by component using the applicable hourly rate and holiday multiplier. Submit only positive totals as additive supplements dated at slip end (H-PAY-RUN-TAX-593–H-PAY-RUN-TAX-596). Eligibility requires submitted Present attendance with overtime type and no overlapping live overtime slip (H-PAY-RUN-TAX-101, H-PAY-RUN-TAX-159–H-PAY-RUN-TAX-164).
2. Submit the run. Creation subtracts existing contained slips for this run and company and inserts drafts for distinct remaining employees. For a blank slip, select an active submitted structure through the latest qualifying assignment. Recheck assignment eligibility at the actual start. Timesheet pay uses hours from qualifying timesheets starting within the interval (H-PAY-RUN-TAX-605–H-PAY-RUN-TAX-606). Creation failure rolls back the batch outside tests (H-PAY-RUN-TAX-114–H-PAY-RUN-TAX-120, H-PAY-RUN-TAX-126).
3. On confirmed submission lock unaccrued submitted slips. Skip negative net pay and isolate validation failures with per-slip savepoints. Accrue successes and manual submissions together, then email only new successes (H-PAY-RUN-TAX-121–H-PAY-RUN-TAX-125, H-PAY-RUN-TAX-172).
4. Save a payment account before requesting payment. Select submitted slips contained within the run, separating withheld pay. Subtract deductions and loan repayments, excluding statistical components. Only a positive total creates a draft voucher (H-PAY-RUN-TAX-148–H-PAY-RUN-TAX-154, H-PAY-RUN-TAX-173).
5. With lending installed, calculate loan balances at slip end. A nonzero loan payment creates a normal repayment with the slip posting date and a value date equal to slip end, even when that end is in the future. Retain the repayment reference so cancellation can undo it. For payment use the last returned detail per employee, with no specified ordering. Its repayment can come from a different structure than the first one retained for employee allocation (H-PAY-RUN-TAX-152, H-PAY-RUN-TAX-544–H-PAY-RUN-TAX-547).
6. For withheld pay attach the draft journal to cycles. Journal submission clears withholding and reversal restores it. The parent is Released only when every cycle has been released (H-PAY-RUN-TAX-155, H-PAY-RUN-TAX-517).

### Benefits, incentives and retention

1. Populate benefits from the latest submitted assignment effective by the application date. Validate row eligibility, individual maxima and the overall ceiling. A submitted period application takes precedence over assignment benefits (H-PAY-RUN-TAX-008–H-PAY-RUN-TAX-019).
2. Claim search requires Employee read access and a submitted assignment effective by the date, even with an application. It uses the supplied company without a fallback. A missing period or assignment gives a logged empty result. Use the submitted period application first, falling back to assignment details only when applications are optional. The search preserves duplicate component identifiers and ignores text and pagination (H-PAY-RUN-TAX-553–H-PAY-RUN-TAX-556). For pay on claim include a preview of the current cycle’s accrual. Check date, amount and uniqueness before submitting a linked, additive Additional Salary (H-PAY-RUN-TAX-020–H-PAY-RUN-TAX-026).
3. Keep structure and flexible accruals separate from paid earnings. Stage payouts for qualifying supplements and preserve each movement’s remarks. Claim formatting requests the source name, but the standard query omits it, so the remark shows `None` in its place (H-PAY-RUN-TAX-535, H-PAY-RUN-TAX-603–H-PAY-RUN-TAX-604). Insert each movement on slip submission. Only flexible movements get a parent reference. A falsy annual benefit then takes one matching detail amount or zero. An insertion failure interrupts the loop (H-PAY-RUN-TAX-027–H-PAY-RUN-TAX-034, H-PAY-RUN-TAX-532–H-PAY-RUN-TAX-535, H-PAY-RUN-TAX-557–H-PAY-RUN-TAX-558, H-PAY-RUN-TAX-589–H-PAY-RUN-TAX-591).
4. An incentive submits a new additive supplement. A retention bonus searches by exact reference, employee, company, component and date. If found, submission increments its amount directly and cancellation subtracts the bonus, cancelling the supplement only when the result equals zero (H-PAY-RUN-TAX-035–H-PAY-RUN-TAX-044).

### Tax documents and gratuity

1. Collect declared amounts by subcategory. Rebuild authoritative limits, cap exemptions and add applicable housing relief. Map a declaration to a proof without copying monthly rent and monthly housing relief. Populate proof children only when the target table is empty (H-PAY-RUN-TAX-045–H-PAY-RUN-TAX-061).
2. For a slip permitting personal relief, use either submitted declaration or submitted proof. Force proof mode at period close. Always add a configured standard exemption. Compute structured tax, then any additional immediate tax (H-PAY-RUN-TAX-064–H-PAY-RUN-TAX-070, H-PAY-RUN-TAX-526–H-PAY-RUN-TAX-531).
3. For gratuity, choose the service method and salary components. Reject an empty component list before looking for the latest submitted employee slip by start date across companies. Apply the selected bands. By default submit a linked additive supplement. Otherwise accrue directly. Cancellation requests ledger reversal for either route (H-PAY-RUN-TAX-081–H-PAY-RUN-TAX-100).

## Calculations

**Dates and employment.** A period must contain the requested range. Its working-day helper counts the entire period and, unless holidays are included, subtracts every holiday row, counting half holidays and weekly days off as whole rows. No period gives three false values. A required holiday lookup without employee or company coverage stops calculation. A new period defaults to the day after the latest visible end across companies, else the default year start, and ends twelve months later less one day (H-PAY-RUN-TAX-071–H-PAY-RUN-TAX-077, H-PAY-RUN-TAX-516).

Run boundary calculation uses the fiscal opening date shifted to the requested month. Bimonthly divides a month after day 15. The separate arbitrary-start end calculator returns an empty end for bimonthly. Weekly and fortnightly cover seven and fourteen inclusive days. The bounds helper requires exact frequency case. The document supplies start or posting date and company. Direct calls can omit both. Missing dates leave fixed-length starts null and can break fiscal lookup. The separate end helper requires both arguments, lowercases the frequency and defaults a supplied falsy frequency to monthly. Unknown names fail in both helpers (H-PAY-RUN-TAX-156–H-PAY-RUN-TAX-158, H-PAY-RUN-TAX-559–H-PAY-RUN-TAX-562).

For monthly pay independent of payment days, count calendar month offsets plus one if end day is at least start day. Otherwise divide inclusive days by inclusive slip days. The total uses the original period and remaining uses slip start through the earlier of relief and period close. Adjusting the joining start has no effect on these returned factors (H-PAY-RUN-TAX-075–H-PAY-RUN-TAX-076).

**Attendance.** Run gaps equal inclusive employment days minus holiday rows minus submitted attendance records across the whole run. Only positive gaps appear. Employee holiday assignments override company ranges and weekly days off count. Missing coverage contributes no holidays in this bulk check. Slip preview uses all interval days. Outside preview the slip requires holiday coverage even when holidays count as working days. With inclusion off subtract a full day per full holiday and half per half holiday (H-PAY-RUN-TAX-112–H-PAY-RUN-TAX-113, H-PAY-RUN-TAX-228, H-PAY-RUN-TAX-523–H-PAY-RUN-TAX-525, H-PAY-RUN-TAX-551).

When initial pay days exceed unpaid leave, Attendance payroll subtracts recorded absence. Unmarked days reduce pay only under Absent treatment. Independently, each eligible Half Day with an absent remainder increases absence and reduces pay by the wage fraction, default 0.5. Unless both holiday switches are on, exclude only the passed full holidays from this last count. A half holiday can therefore still incur the deduction when holidays are excluded. If initial days do not exceed unpaid leave, start from zero and skip absence deductions. In either case a positive correction must equal submitted reversals for the employee and exact slip dates before addition (H-PAY-RUN-TAX-524–H-PAY-RUN-TAX-525, H-PAY-RUN-TAX-581–H-PAY-RUN-TAX-582).

Validation clears the leave table. When display is enabled the employee login, leave approver or a user with Employee read access can obtain the slip-end snapshot. Floor expired days at zero before rounding. Use the system float precision or two places if falsy (H-PAY-RUN-TAX-522, H-PAY-RUN-TAX-578–H-PAY-RUN-TAX-580).

**Benefits.** Compare the two-place rounded application sum with the assignment ceiling. The browser sums full amounts only if integer conversion is positive. For accrual claims round accrued and paid totals separately at benefit detail amount precision. Add the current preview to accrued, reject a deficit and round the difference. Full allowance claims use annual amount minus rounded payouts without a floor (H-PAY-RUN-TAX-013–H-PAY-RUN-TAX-017, H-PAY-RUN-TAX-031–H-PAY-RUN-TAX-033).

Periodic flexible earnings require a period and a submitted application or, when applications are optional, a fallback assignment. Divide annual entitlement by the full period factor, using zero for a zero factor. Day-dependent amounts then multiply by paid days over integer working days without a zero guard. Round after applying the payout method, first at detail precision and then to whole units if configured. A positive remaining annual amount below the computed amount caps it. At period close deferred payouts equal prior accrual plus current accrual less payments including current supplemental earnings, floored at zero. Claim-based accrual first subtracts payments above prior accrual and converts to final payout only under the final-cycle switch (H-PAY-RUN-TAX-532–H-PAY-RUN-TAX-535).

**Tax.** Cap each expense at a truthy subcategory maximum and each running category total at a truthy category maximum. The report instead groups raw rows by category. The two paths can differ (H-PAY-RUN-TAX-049, H-PAY-RUN-TAX-204). At or below relief limit both tax outputs are zero. Otherwise evaluate conditions in ascending lower-bound order. An accepted band starting one unit above the prior accepted upper bound begins at that bound. Apply the rate to the lesser of income and upper bound minus adjusted start only when income exceeds start. An empty or zero upper bound uses income. Sequential charges compound on tax including earlier charges (H-PAY-RUN-TAX-064–H-PAY-RUN-TAX-070).

The slip selects variable deductions after supplements. If necessary it checks existing rows and, only on a new slip, the component master. The assignment slab must be enabled and effective by period opening. Use actual payment-day amounts for this cycle and full-cycle structured amounts for future cycles, multiplying by the remaining factor rounded to nearest with even ties, less one. Include future recurring supplements and eligible deduction offsets in supplemental income. Preserve the amounts before exemptions. Reaching or passing period close forces proof mode (H-PAY-RUN-TAX-526–H-PAY-RUN-TAX-527, H-PAY-RUN-TAX-583–H-PAY-RUN-TAX-587).

Prior withholding uses submitted employee slips whose two dates each fall between period opening and current slip start inclusive. Sum nonflexible variable deductions, restricting the component only when supplied. Include assignment opening amounts only for assignments effective on or after period opening. For ordinary variable withholding divide structured annual tax less prior withholding by remaining cycles minus one plus the current paid-day share. A nonpositive denominator gives zero. The first linked variable deduction supplies an override only when overwrite is enabled. Use its amount with a share of one and skip the ordinary loop. Otherwise remove the linked row and continue (H-PAY-RUN-TAX-588). Without override add the difference caused by fully taxed additional earnings. Floor at zero before recording the payment-day weighted amount (H-PAY-RUN-TAX-527–H-PAY-RUN-TAX-530).

**Gratuity.** Automatic years use elapsed days without an inclusive increment, less qualifying attendance, divided by annual days or one. Round to nearest even on ties or use field precision before testing minimum years. Manual mode bypasses automatic qualification. Sum matching default earnings, preserving the base when payment days change. Current band applies one fraction to all years. Cumulative mode applies completed widths and then remaining years. Round once to the gratuity amount precision (H-PAY-RUN-TAX-085–H-PAY-RUN-TAX-093).

**Slip totals.** Calculate gross from eligible payment-day earnings. Subtract eligible deductions and loan repayment, excluding employer contributions. Convert gross, deductions and net independently at each base field’s precision. Round net and base net separately to whole units. Disabling rounded totals changes the amounts in words (H-PAY-RUN-TAX-552, H-PAY-RUN-TAX-592, H-PAY-RUN-TAX-602).

The slip’s annual breakdown projects nontaxable earnings and exempt deductions using the ceiling of remaining cycles. This differs from the nearest-integer projection for withholding. For future deduction formulas Weekly advances by six days per offset, Fortnightly by thirteen and Daily fails on an uninitialized date. The breakdown feeds the tax report (H-PAY-RUN-TAX-607–H-PAY-RUN-TAX-610).

Validation adds current amounts to historical balances. Month-to-date excludes slips ending on or after this slip’s start. Year-to-date uses an exclusive period end and can include later slips. Component balances use a direct query by component across child fields (H-PAY-RUN-TAX-611–H-PAY-RUN-TAX-612).

**Precision.** Numeric conversion strips commas from strings and returns zero on conversion failure. An invalid rounding method propagates an error. Prefer the explicit method, then the system setting, then legacy banker rounding. After scaling and rounding to eight places, legacy exact halves go to even at integer precision and toward positive infinity at other precisions. Modern banker rounding uses even ties and commercial rounding targets ties away from zero. Keep that separate from ordinary ties-to-even service rounding (H-PAY-RUN-TAX-230–H-PAY-RUN-TAX-233).

## Ledger postings

| Event | Debit | Credit | Amount, timing and reversal | Rules |
|---|---|---|---|---|
| Salary accrual | Earnings accounts split by center | Deductions, recovered advances and residual payroll payable | Require earnings or ordinary deductions. Advances alone do not trigger posting. Submit with period remark and link slips. Payable can be split by employee. | H-PAY-RUN-TAX-132–H-PAY-RUN-TAX-142 |
| Advance recovery | Included in the salary accrual | Employee advance account with employee, advance reference and advance flag | Keep each center split separate. Reverse through journal cancellation. | H-PAY-RUN-TAX-135–H-PAY-RUN-TAX-139 |
| Employer contribution | Contribution expense by center | Contribution liability at run center, optionally by employee | Submit separately without slip links only for a nonzero expense bucket. The last center absorbs rounding. | H-PAY-RUN-TAX-143–H-PAY-RUN-TAX-147 |
| Salary payment | Payroll payable with run reference | Selected payment account | Save a draft cash or bank voucher only for a positive run total. Keep negative employee nets and skip zero nets. | H-PAY-RUN-TAX-149–H-PAY-RUN-TAX-155 |
| Salary loan repayment | Payroll payable | Loan account for principal and interest receivable for interest | Separate linked repayment. Cancel on slip cancellation. | H-PAY-RUN-TAX-544–H-PAY-RUN-TAX-547 |
| Direct gratuity | Expense | Payable with Employee party and award reference | Use the same nominal amount in both currency fields. Every cancellation requires a truthy amount and rebuilds the rows, including for payroll awards. | H-PAY-RUN-TAX-097–H-PAY-RUN-TAX-098 |
| Benefit movement | Accrual increases the available balance | Payout reduces it | The benefit ledger stores a type and amount. Delete by slip on cancellation or deletion. | H-PAY-RUN-TAX-028–H-PAY-RUN-TAX-033, H-PAY-RUN-TAX-535 |

On run cancellation, process distinct submitted journals referenced by run. Cancel each journal’s submitted payment ledger entries before cancelling that journal. Both actions bypass permissions (H-PAY-RUN-TAX-129, H-PAY-RUN-TAX-139, H-PAY-RUN-TAX-145, H-PAY-RUN-TAX-153–H-PAY-RUN-TAX-154).

For ordinary expense splits use the latest matching assignment by run end, then employee, department or run center. Convert company currency accounts by multiplying payroll amounts by run rate and giving the row rate one. Other accounts keep original amounts and carry run rate. Compute the accrual residual from separately rounded payroll amounts at journal debit precision. Round converted amounts independently. Omit accrual rows only for a zero conversion before rounding. Independently round employee payment shares without correcting the residual. Employee payment debits use the payment account for conversion, even if the payable has a different currency. Aggregate debits use the payable itself. The journal is multi-currency when more than one distinct currency has been registered (H-PAY-RUN-TAX-134, H-PAY-RUN-TAX-141–H-PAY-RUN-TAX-146, H-PAY-RUN-TAX-153–H-PAY-RUN-TAX-154).

## Validations by document

| Document | Refusals and boundaries | Rules |
|---|---|---|
| Bulk Salary Structure Assignment | Missing structure, date, company or selection stops dispatch. Missing or incompatible payable fails that employee. | H-PAY-RUN-TAX-002–H-PAY-RUN-TAX-003, H-PAY-RUN-TAX-514 |
| Employee Benefit Application | Inactive employee, prior submitted application, empty selection, unassigned component, nonpositive amount or either ceiling exceeded. | H-PAY-RUN-TAX-008–H-PAY-RUN-TAX-015 |
| Employee Benefit Claim | Missing assignment, past date, nonpositive or excessive request, duplicate submitted employee/component in the calendar month, or excess prior payouts for accrual claims. | H-PAY-RUN-TAX-011, H-PAY-RUN-TAX-018–H-PAY-RUN-TAX-024, H-PAY-RUN-TAX-032 |
| Employee Benefit Ledger | Require an earning, nonnegative annual and movement amounts, valid links and create access. | H-PAY-RUN-TAX-027, H-PAY-RUN-TAX-558 |
| Employee Incentive and Retention Bonus | Both check inactive status. Incentive requires any assignment, even without submission. Bonus prohibits a past payment date. | H-PAY-RUN-TAX-008, H-PAY-RUN-TAX-035, H-PAY-RUN-TAX-039 |
| Tax declarations and proofs | Reject inactive employees, repeated subcategories and another live same-type document for employee and period. For a truthy rent payment Indian proofs require qualifying dates and no matching overlapping endpoint. | H-PAY-RUN-TAX-008, H-PAY-RUN-TAX-046–H-PAY-RUN-TAX-047, H-PAY-RUN-TAX-056–H-PAY-RUN-TAX-057 |
| Employee Tax Exemption Sub Category | Numeric maximum cannot exceed the parent maximum. | H-PAY-RUN-TAX-045 |
| Income Tax Slab | Expression evaluation distinguishes missing names, syntax and other failures. | H-PAY-RUN-TAX-067 |
| Gratuity Rule and Gratuity | Reject descending bounded intervals or mixed unrestricted bands. Enforce relief date and minimum for automatic experience, component and slip availability, a recognized band, a truthy amount for direct posting and all cancellations, and no excess payment. | H-PAY-RUN-TAX-081–H-PAY-RUN-TAX-098 |
| Payroll Period and Payroll Settings | Reject reversed dates or same-company overlap including endpoints. Encrypted slip email requires a password policy. | H-PAY-RUN-TAX-071–H-PAY-RUN-TAX-072, H-PAY-RUN-TAX-078 |
| Payroll Entry | Block duplicate exact-date live slips, wrong payable type and positive attendance gaps. Accounting needs component mappings and payment needs an account. | H-PAY-RUN-TAX-114–H-PAY-RUN-TAX-116, H-PAY-RUN-TAX-132, H-PAY-RUN-TAX-143, H-PAY-RUN-TAX-149 |
| Salary Slip | Recheck employment dates and live duplicates during insertion. Timesheet slips check for already payrolled timesheets. Withholding overrides draft or submitted display. | H-PAY-RUN-TAX-548–H-PAY-RUN-TAX-550 |
| Employee CTC Break-up and Income Tax Computation | Check employee, assignment, access and cost for the former. The latter needs a qualifying employee. | H-PAY-RUN-TAX-183–H-PAY-RUN-TAX-185, H-PAY-RUN-TAX-196 |

## Configuration switches

The first rows describe Payroll Settings. The field rules give defaults and conditions for showing dependent controls.

| Setting | Effect | Rule IDs |
|---|---|---|
| `payroll_based_on` | Leave uses leave records and gratuity unpaid leave attendance. Attendance uses recorded absence. | H-PAY-RUN-TAX-086, H-PAY-RUN-TAX-470, H-PAY-RUN-TAX-523–H-PAY-RUN-TAX-524 |
| `max_working_hours_against_timesheet` | Warn above the integer limit when enabled. | H-PAY-RUN-TAX-471, H-PAY-RUN-TAX-521 |
| `include_holidays_in_total_working_days` | Keep holidays in the denominator. | H-PAY-RUN-TAX-074, H-PAY-RUN-TAX-472, H-PAY-RUN-TAX-523 |
| `consider_marked_attendance_on_holidays` | Allow attendance on holidays to affect absence when holidays are included. | H-PAY-RUN-TAX-481, H-PAY-RUN-TAX-524 |
| `consider_unmarked_attendance_as` | Default to Present. Absent reduces payable days. | H-PAY-RUN-TAX-478, H-PAY-RUN-TAX-524–H-PAY-RUN-TAX-525 |
| `daily_wages_fraction_for_half_day` | Replace a falsy fraction with 0.5 and use it for half absence. | H-PAY-RUN-TAX-078, H-PAY-RUN-TAX-474, H-PAY-RUN-TAX-524 |
| `disable_rounded_total` | Toggle screen and print hiding for rounded total and invalidate cache. Use net amounts for amount wording when disabled. | H-PAY-RUN-TAX-079, H-PAY-RUN-TAX-473, H-PAY-RUN-TAX-552 |
| `show_leave_balances_in_salary_slip` | Default off. Check access before adding the slip-end snapshot. | H-PAY-RUN-TAX-479, H-PAY-RUN-TAX-522 |
| `email_salary_slip_to_employee` | Enable delivery for new successes. | H-PAY-RUN-TAX-124, H-PAY-RUN-TAX-475 |
| `encrypt_salary_slips_in_emails`, `password_policy` | Protect attachments by interpolating employee fields. The form normalizes separators. | H-PAY-RUN-TAX-078–H-PAY-RUN-TAX-080, H-PAY-RUN-TAX-476–H-PAY-RUN-TAX-477, H-PAY-RUN-TAX-518 |
| `sender`, `sender_email`, `sender_copy`, `email_template` | Fetch sender address, optionally replace subject and body. The inspected send arguments omit the copy field. | H-PAY-RUN-TAX-482–H-PAY-RUN-TAX-484, H-PAY-RUN-TAX-486, H-PAY-RUN-TAX-518–H-PAY-RUN-TAX-519 |
| `process_payroll_accounting_entry_based_on_employee` | Default off. Split payable and contribution liabilities by employee and allocate payment debits by center. | H-PAY-RUN-TAX-138–H-PAY-RUN-TAX-145, H-PAY-RUN-TAX-154, H-PAY-RUN-TAX-480 |
| `create_overtime_slip` | Enable the eligibility and draft probe. The action methods independently check write access. | H-PAY-RUN-TAX-101, H-PAY-RUN-TAX-160–H-PAY-RUN-TAX-162, H-PAY-RUN-TAX-485 |
| `mandatory_benefit_application` | Default off. When enabled require a submitted application for claim choices and periodic flexible accrual. | H-PAY-RUN-TAX-019, H-PAY-RUN-TAX-487 |
| Payroll Entry `validate_attendance` | Block submission on positive attendance gaps. | H-PAY-RUN-TAX-112–H-PAY-RUN-TAX-116 |
| Payroll Entry `salary_slip_based_on_timesheet` | Remove the frequency match in structure selection. Manual employee search still requires frequency. | H-PAY-RUN-TAX-104, H-PAY-RUN-TAX-109, H-PAY-RUN-TAX-169 |
| Payroll Entry `deduct_tax_for_unsubmitted_tax_exemption_proof` | Switch to submitted proof, forced on the closing slip. | H-PAY-RUN-TAX-526 |
| Income Tax Slab `allow_tax_exemption`, `tax_relief_limit`, `standard_tax_exemption_amount` | Permit individual exemptions, set the zero-tax ceiling and supply independent standard relief. | H-PAY-RUN-TAX-064, H-PAY-RUN-TAX-206, H-PAY-RUN-TAX-526 |
| Company `basic_component` and `hra_component` | Select the Indian housing relief earnings. | H-PAY-RUN-TAX-052–H-PAY-RUN-TAX-055, H-PAY-RUN-TAX-538 |
| Salary Component `final_cycle_accrual_payout` and `round_to_the_nearest_integer` | Control residual claim payout and optional whole-unit rounding. The tax report reads one enabled variable component’s rounding choice. | H-PAY-RUN-TAX-209, H-PAY-RUN-TAX-532–H-PAY-RUN-TAX-534 |
| Gratuity `pay_via_salary_slip` | Default to a supplement. Switching off selects direct accrual and changes required fields. | H-PAY-RUN-TAX-095–H-PAY-RUN-TAX-100, H-PAY-RUN-TAX-370–H-PAY-RUN-TAX-390 |
| Accounts Settings `allow_stale`, `stale_days` and `allow_pegged_currencies_exchange_rates` | Default to accepting old rates, a one-day window if restricted and no implicit peg conversion. | H-PAY-RUN-TAX-597–H-PAY-RUN-TAX-599 |
| System Settings `rounding_method` | Select the tie and floating-point treatment for precision conversions. | H-PAY-RUN-TAX-230–H-PAY-RUN-TAX-233 |

## Scheduled and background work

Bulk assignments, slip creation, slip submission and the two overtime actions run inline through 30 items and queue above that count with a timeout of 3000 seconds. The payroll queue flag can force salary and overtime jobs. Empty salary submission can still accrue previously submitted slips. Overtime dispatch skips empty lists. Completion events reload the run. Bulk assignment results are published after commit (H-PAY-RUN-TAX-002–H-PAY-RUN-TAX-004, H-PAY-RUN-TAX-118–H-PAY-RUN-TAX-126, H-PAY-RUN-TAX-161–H-PAY-RUN-TAX-165).

Above 50 linked slips, run cancellation locks the document and schedules the internal action after commit. The worker unlocks before execution and records a failure comment after rollback (H-PAY-RUN-TAX-127, H-PAY-RUN-TAX-515). Salary mail uses the short queue with timeout 300 seconds outside tests, can wait for future posting dates, and skips missing recipients with a warning (H-PAY-RUN-TAX-518–H-PAY-RUN-TAX-520). The enabled retention notification addresses HR Manager 14 days before payment for a submitted bonus (H-PAY-RUN-TAX-044).

The application hook inventory has no periodic job targeting a package controller. Payroll Entry submission additionally records telemetry (H-PAY-RUN-TAX-117). Journal submission and cancellation update withholding, and journal cancellation unlinks salary slips (H-PAY-RUN-TAX-147, H-PAY-RUN-TAX-155, H-PAY-RUN-TAX-517). Regional overrides select Indian housing and tax computations. Period closing, audit, dimension and payment registrations and the dashboard link fields are summarized in H-PAY-RUN-TAX-536–H-PAY-RUN-TAX-537.

## Callable methods

The following table uses qualified controller names for document calls. Module functions use their exported names. POST marks an explicit method restriction in the package.

| Method | Purpose | Rule IDs |
|---|---|---|
| `BulkSalaryStructureAssignment.get_employees` | Find permitted employees and starting pay. | H-PAY-RUN-TAX-001 |
| `BulkSalaryStructureAssignment.bulk_assign_structure` | POST selected compensation for assignment. | H-PAY-RUN-TAX-002–H-PAY-RUN-TAX-004 |
| `EmployeeBenefitApplication.set_benefit_components_and_currency` | Rebuild application rows and currency. | H-PAY-RUN-TAX-015 |
| `EmployeeBenefitClaim.get_benefit_details` | Refresh yearly benefit and eligibility. | H-PAY-RUN-TAX-018–H-PAY-RUN-TAX-020, H-PAY-RUN-TAX-031–H-PAY-RUN-TAX-033 |
| `get_benefit_components` | Search claimable components. | H-PAY-RUN-TAX-021, H-PAY-RUN-TAX-553–H-PAY-RUN-TAX-556 |
| `make_proof_submission` | Map declaration data into proof. | H-PAY-RUN-TAX-059 |
| `Gratuity.calculate_work_experience_and_amount` | Return service and award preview. | H-PAY-RUN-TAX-085–H-PAY-RUN-TAX-093 |
| `PayrollEntry.fill_employee_details` | Replace run employees and return gaps. | H-PAY-RUN-TAX-110–H-PAY-RUN-TAX-113 |
| `PayrollEntry.get_employees_with_unmarked_attendance` | Compute employee attendance gaps. | H-PAY-RUN-TAX-112–H-PAY-RUN-TAX-113, H-PAY-RUN-TAX-228 |
| `PayrollEntry.create_salary_slips` | POST draft creation or retry. | H-PAY-RUN-TAX-118–H-PAY-RUN-TAX-120 |
| `PayrollEntry.submit_salary_slips` | POST submission and accrual. | H-PAY-RUN-TAX-121–H-PAY-RUN-TAX-126 |
| `PayrollEntry.has_bank_entries` | Return journal and withholding indicators. | H-PAY-RUN-TAX-148 |
| `PayrollEntry.make_bank_entry` | POST regular or withheld payment creation. | H-PAY-RUN-TAX-149–H-PAY-RUN-TAX-155 |
| `PayrollEntry.get_unsubmitted_overtime_slips` | Return draft names with optional limit. | H-PAY-RUN-TAX-159 |
| `PayrollEntry.get_overtime_slip_details` | Return eligibility and draft booleans. | H-PAY-RUN-TAX-101, H-PAY-RUN-TAX-160 |
| `PayrollEntry.create_overtime_slips` | POST eligible overtime creation. | H-PAY-RUN-TAX-161, H-PAY-RUN-TAX-163 |
| `PayrollEntry.submit_overtime_slips` | POST linked overtime submission. | H-PAY-RUN-TAX-162, H-PAY-RUN-TAX-164 |
| `get_start_end_dates` | Resolve fiscal or fixed-length payroll bounds. | H-PAY-RUN-TAX-156–H-PAY-RUN-TAX-157, H-PAY-RUN-TAX-559–H-PAY-RUN-TAX-562 |
| `get_end_date` | Derive end from an arbitrary start. | H-PAY-RUN-TAX-158 |
| `get_payroll_entries_for_jv` | Search permitted submitted runs without journal references. | H-PAY-RUN-TAX-131 |
| `employee_query` | Search employees by permitted fields. | H-PAY-RUN-TAX-109 |

## India-specific behaviour

The regional setup installs the rent inputs and output fields, company component links and employee routing and tax identifiers. It shows the marginal threshold only for INR with a positive relief limit. It adds a custom role record for Income Tax Deductions only when none exists. If the rule type exists and the Indian standard gratuity rule is missing, setup inserts a current-band rule with five minimum years, unrestricted bounds and a fraction of 15/26. It bypasses mandatory checks, so applicable components still need attention (H-PAY-RUN-TAX-538–H-PAY-RUN-TAX-543).

For housing relief, project basic and housing earnings for each qualifying assignment through the day before the next assignment. Use inclusive days, complete weeks or fortnights, inclusive calendar months or half the inclusive month count for bimonthly. This last multiplier differs from payroll’s half-month window. Annual relief is the positive part of the least of housing earnings, twelve months of rent less 10% of basic, and 50% of basic in a metro or 40% elsewhere. Divide by twelve. Only a truthy rent payment triggers the proof check. Require both dates and at least fifteen inclusive days. Reject a submitted proof for the employee and period with either endpoint in the new inclusive range. A strictly enclosing interval escapes this test. Round inclusive days divided by thirty to the nearest half month. Divide payment by that factor for monthly rent and multiply monthly relief by it for eligible relief (H-PAY-RUN-TAX-052–H-PAY-RUN-TAX-058).

Between the relief limit and the marginal limit, strictly excluding both, reduce tax to income above the lower limit if that is smaller. The package’s surcharge extension returns zero. Configured extra charges compound separately (H-PAY-RUN-TAX-068–H-PAY-RUN-TAX-070). PAN depends on company region in the deduction report, ECS uses region without company, and remittance checks for the employee database column (H-PAY-RUN-TAX-180, H-PAY-RUN-TAX-214, H-PAY-RUN-TAX-219).

## Reports

Report definitions and registered roles are in H-PAY-RUN-TAX-505–H-PAY-RUN-TAX-512. The shared monthly controls default to the user company, current month and latest distinct slip end year, falling back to current year. Filtering then uses slip **start** month and year. Department and branch are optional (H-PAY-RUN-TAX-212).

### Accrued Earnings Report

This shows unpaid earnings by employee, stored employee name, period, component and flexibility. Require company and period on the form. Optionally select employee, department, branch, component and flexibility. Only accrual components qualify. Display employee and name, component, first yearly amount, accrual sum, payout sum, difference, flexibility and action. Only positive nonflexible balances offer an unsaved additive, nonrecurring earning for today (H-PAY-RUN-TAX-174–H-PAY-RUN-TAX-177).

### Bank Remittance

This lists transfer instructions for permitted payroll and slips. Select company and optional exclusive posting-date limits. Runs need positive headcount and a bank payment account. Submitted or Paid slips need both account numbers and employee bank. Display run, hidden debit account, slip modification date, employee identifier and name, bank, account, optional IFSC, company currency and raw net pay. No rate is applied (H-PAY-RUN-TAX-178–H-PAY-RUN-TAX-181).

### Employee CTC Break-up

This compares cycle compensation with annual cost. The browser requires company, employee and assignment, offers submitted assignments and suggests the latest one. The server checks the employee and assignment pair without filtering by company or submission status. Access combines own-record or privileged-role checks with both document read checks. Show component, fixed or formula source, amount or expression, cycle amount, annual amount, cost percentage and hidden currency. The profile summarizes the employee, assignment, structure, slab, annual cost and cycle cost, gross and net (H-PAY-RUN-TAX-182–H-PAY-RUN-TAX-193).

Map structure total earnings to gross, name to the structure link and currency to slip currency without copying children. Check Employee read access and process the preview. Use its earnings and deductions and qualifying evaluated employer defaults. If the evaluation map is absent, evaluate the cached assignment using full-cycle paid days and zero absence (H-PAY-RUN-TAX-186–H-PAY-RUN-TAX-188, H-PAY-RUN-TAX-600–H-PAY-RUN-TAX-601). Annualize monthly by 12, fortnightly by 24, bimonthly by 6, weekly by 52 and daily by 365. Round component annual figures and percentages independently to two places. Section percentages use summed displayed annual amounts. Show earnings, ordinary deductions, tax, employer contributions, net and gross in sequence. Even empty sections receive totals.

### Income Tax Computation

This forecasts period liability. Select company, period, employee, department, status and whether declarations count. Employee replaces company filtering. Otherwise department takes precedence over status. Require employment overlap and the latest qualifying assignment with an enabled slab. Show employee, name, department, designation, joining date, slab and gross, then other income, dynamic component and category exemptions, optional housing, standard and total exemption, taxable amount, slab tax, extras, inclusive tax, deducted tax when components exist, and payable (H-PAY-RUN-TAX-194–H-PAY-RUN-TAX-211).

1. Take the last submitted slip by start date within the period. If it ends at period close, skip projection. Otherwise resume the next day using its structure and frequency. Without a slip start at period opening with the selected structure and Monthly frequency. Stop before a start equal to period close or relief. A preview processing exception ends that employee’s forecast silently. An error deriving dates occurs outside that handler. Gross includes opening earnings and actual and preview base gross. Show submitted other income separately.
2. For employees permitting exemptions combine actual eligible component sums with preview relief. Proof groups prevent declaration fallback for that employee across categories. Housing uses a separate precedence check. Add standard relief independently.
3. Use the closing slip or first preview. If annual taxable amount is truthy restore its declaration, standard exemption and pre-tax deductions and subtract report exemptions. Otherwise use zero. The report derives this basis independently of its displayed gross and other income columns.
4. Use actual evaluation data from the latest submitted slip starting in the period. If none exists, process a slip from the later of joining and period opening at structure frequency. A missing slab identifier gives zero tax and charges. An invalid named slab or context failure interrupts the report. One enabled variable component controls whole-unit rounding for the report. Round inclusive tax and charges independently when enabled, then subtract charges to display slab tax (H-PAY-RUN-TAX-563–H-PAY-RUN-TAX-566). Include opening deductions only with a matching actual deduction group. Payable is the positive part of inclusive tax less deducted tax.

### Income Tax Deductions

Using the shared monthly controls, show one row per flagged income tax deduction on a permitted submitted slip. Display employee, name, optional Indian PAN, component, detail amount, full slip gross and posting date. Gross repeats across multiple matching details. Both amount columns reference a currency key absent from the rows. Translated column definitions remain when no deductions qualify (H-PAY-RUN-TAX-567–H-PAY-RUN-TAX-574). A variable component lacking the income tax flag alone does not qualify (H-PAY-RUN-TAX-212–H-PAY-RUN-TAX-214).

### Salary Payments Based On Payment Mode

This compares branch net pay across payment modes. Use monthly controls and optionally a supplied payment mode. All submitted slips determine mode columns. Permitted filtered slips determine branch rows. Each cell sums net pay by branch and mode with zero cells omitted. Show row and column totals and a bar chart by mode. With branches, summary cards and final lines give gross, gross less net as deductions and net. The cards label raw sums with company currency. No exchange conversion occurs. Modes can still produce zero bars without branches (H-PAY-RUN-TAX-215–H-PAY-RUN-TAX-217).

### Salary Payments via ECS

Use monthly controls plus blank, Bank, Cash or Cheque. Show current employee branch, slip name of employee, employee identifier, gross, net, bank and account number. For Bank, display account information and Indian routing codes where applicable. Otherwise the account column contains the salary mode. Employee details come from a permission-aware list while the slip query directly selects submitted slips. A missing employee can fail before mode filtering. The currency key for the amount columns is absent (H-PAY-RUN-TAX-218–H-PAY-RUN-TAX-219).

### Salary Register

This presents one row per slip. Default to the last month through today, user company, default company currency, submitted status and hidden contributions. Filter by containment, employee, branch, department, designation, document status and optional foreign currency. Display slip and staff identifiers, joining and organizational details, interval, unpaid leave, absences, payment days, earning columns, gross, deduction columns, optional loans, combined deductions, net, optional employer columns and total, and hidden currency (H-PAY-RUN-TAX-220–H-PAY-RUN-TAX-227).

The selector reads full slip records directly without a separate permission filter, ordering or pagination. Only exact Draft, Submitted and Cancelled names map to statuses. Numeric zero skips the filter and unknown truthy values fail. An empty slip list yields empty report columns and rows (H-PAY-RUN-TAX-575–H-PAY-RUN-TAX-577).

Discover nonzero components, prioritize earnings over deductions of the same name and keep contributions independent. Normalize names, prefix contribution keys and suffix collisions. Sum each component per slip and child field. Company currency selection multiplies details by rate or one and headers by numeric rate without that fallback. A blank selection can show raw values under a company currency label. These conversions apply no explicit rounding. The deduction total includes loans, while the separate loan value stays raw. Contributions leave net unchanged.

## Porting notes

- Preserve direct status writes, event order, after-commit callbacks and worker transaction boundaries. Per-employee savepoints differ from rolling back an entire failed job. The payroll worker’s global flag suppresses duplicate email. Locking pending manual slips addresses competing accruals. Duplicate application checks and retention read-modify-write operations have no comparable lock in these routines (H-PAY-RUN-TAX-010, H-PAY-RUN-TAX-041–H-PAY-RUN-TAX-042, H-PAY-RUN-TAX-123–H-PAY-RUN-TAX-126, H-PAY-RUN-TAX-515).
- Preserve permission boundaries per query. An unrestricted query and a permission-filtered list can return different populations. In particular ECS assumes every slip employee has a visible master row. Registration alone does not imply row filtering (H-PAY-RUN-TAX-107–H-PAY-RUN-TAX-110, H-PAY-RUN-TAX-184, H-PAY-RUN-TAX-218).
- Transfer the effective precision metadata, naming expressions, field dependencies and system rounding policy. Maintain the period lookup cache invalidation. A run caches centers by employee alone. The last center receiving the contribution residual depends on iteration order (H-PAY-RUN-TAX-073, H-PAY-RUN-TAX-134, H-PAY-RUN-TAX-144, H-PAY-RUN-TAX-230–H-PAY-RUN-TAX-233).
- Projection repeatedly constructs slips per employee and cycle and performs individual lookups. Keep the exception boundary if batching. The report’s assignment selection has no upper date bound. Gross is in base currency while detail exemptions are raw amounts (H-PAY-RUN-TAX-197–H-PAY-RUN-TAX-203).
- The withholding hook updates employee flags across runs without restricting the parent. The gratuity constructor and Indian installer use a method property different from the field read by the calculation. The browser’s zero-end validation also differs from the server’s open-band semantics (H-PAY-RUN-TAX-083–H-PAY-RUN-TAX-085, H-PAY-RUN-TAX-155, H-PAY-RUN-TAX-542).
- The inspected controllers do not define a separate statutory return process. Salary Slip, Additional Salary, journal posting and framework permissions remain integration boundaries. Reproduce the inputs and downstream effects documented here alongside the corresponding controllers.

## Open questions

1. The neighboring proof test expects a validation exception on an above-limit proof. The shared exemption calculation caps amounts and the test does not isolate the failing validation. Which additional check supplies that exception (H-PAY-RUN-TAX-049)?
2. The retention controller writes `additional_salary` on the existing-supplement branch. The shipped bonus field list omits it. Does a deployment supply that field, or does that branch fail (H-PAY-RUN-TAX-041, H-PAY-RUN-TAX-488–H-PAY-RUN-TAX-499)?
3. The Gratuity definition enables submission, but its listed HR Manager and HR User grants omit submission and cancellation. Which additional roles or site overrides provide those actions outside privileged execution (H-PAY-RUN-TAX-371)?

