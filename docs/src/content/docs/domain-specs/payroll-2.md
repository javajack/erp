---
title: "Payroll (part 2): salary slip calculation"
description: "How one employee's pay slip is built: dates, payable days, component evaluation, proration, extra pay, benefits, loans, totals and lifecycle effects."
sidebar:
  order: 71
---

This is part 2 of 5 of the payroll specification. Part 1 (payroll.md) lists the parts and defines the records and terms used here.

## Scope

This part covers one pay slip from creation to submission, cancellation and delivery. Income tax on the slip is in part 4. Pay runs, journals, withholding, arrears and corrections are in part 3.

## Requirements

### Creating and checking a slip

### PAY-R-101 Period dates

The system must derive the slip period from the pay frequency when a frequency is set and no end date is supplied. A supplied end date leaves both dates untouched ([H-PAY-SLIP-227](/kb/rules/h-pay-slip-2/#h-pay-slip-227)).

- Input date: the start date, else the posting date. Both dates are then replaced ([H-PAY-SLIP-227](/kb/rules/h-pay-slip-2/#h-pay-slip-227)).

| Frequency | Derived period |
|---|---|
| Monthly | The calendar month of the input date, placed through the fiscal year: fiscal start plus (input month minus fiscal start month, adding 12 if negative) months. A mid-month start is replaced by the month start ([H-PAY-SLIP-227](/kb/rules/h-pay-slip-2/#h-pay-slip-227)) |
| Bimonthly (twice a month) | Days 1 to 15 when the input day is 15 or earlier, else day 16 to month end ([H-PAY-SLIP-227](/kb/rules/h-pay-slip-2/#h-pay-slip-227)) |
| Fortnightly | Start plus 13 days ([H-PAY-SLIP-227](/kb/rules/h-pay-slip-2/#h-pay-slip-227)) |
| Weekly | Start plus 6 days ([H-PAY-SLIP-227](/kb/rules/h-pay-slip-2/#h-pay-slip-227)) |
| Daily | The same day ([H-PAY-SLIP-227](/kb/rules/h-pay-slip-2/#h-pay-slip-227)) |

- Refusal: a month-based frequency with no fiscal year start date ([H-PAY-SLIP-227](/kb/rules/h-pay-slip-2/#h-pay-slip-227)).

### PAY-R-102 Order of validation

Every save and every submission must run these steps in order: resolve withholding and status; reject an inactive employee; check dates; check duplicates; derive dates; load employee details when both the earning and deduction tables are empty, otherwise recalculate days while keeping the stored unpaid-leave figure; resolve the assignment and calculate net pay; calculate year, month and component totals; clear the leave balances and, when Payroll Settings shows them, rebuild them; warn on excess timesheet hours; fill an empty payroll period link ([H-PAY-SLIP-220](/kb/rules/h-pay-slip-2/#h-pay-slip-220)).

- The whole sequence, pay calculation included, runs again on submission ([H-PAY-SLIP-220](/kb/rules/h-pay-slip-2/#h-pay-slip-220)).
- When either pay table already has rows, the salary structure is not reloaded ([H-PAY-SLIP-220](/kb/rules/h-pay-slip-2/#h-pay-slip-220)).

### PAY-R-103 Employment and date checks

The system must require a joining date and must refuse a slip that lies wholly outside employment ([H-PAY-SLIP-224](/kb/rules/h-pay-slip-2/#h-pay-slip-224)).

| Refusal | Boundary |
|---|---|
| End before start | Checked only when both dates are supplied. Equal dates pass ([H-PAY-SLIP-224](/kb/rules/h-pay-slip-2/#h-pay-slip-224)) |
| No joining date on the employee | Always ([H-PAY-SLIP-224](/kb/rules/h-pay-slip-2/#h-pay-slip-224)) |
| Joining after the slip end | A joining date equal to the slip end passes ([H-PAY-SLIP-224](/kb/rules/h-pay-slip-2/#h-pay-slip-224)) |
| Relief before the slip start | Only when a relieving date is known. Relief equal to the start passes ([H-PAY-SLIP-224](/kb/rules/h-pay-slip-2/#h-pay-slip-224)) |
| Inactive employee | Always ([H-PAY-SLIP-220](/kb/rules/h-pay-slip-2/#h-pay-slip-220)) |

A date still missing at this check is treated as today ([H-PAY-SLIP-224](/kb/rules/h-pay-slip-2/#h-pay-slip-224)).

### PAY-R-104 One slip per employee and period

Outside hourly (timesheet) mode, the system must refuse a second non-cancelled slip for the same employee with the same start and end dates. A draft counts. A slip that belongs to a pay run is compared only with slips of that run; a slip outside a run is compared with all ([H-PAY-SLIP-225](/kb/rules/h-pay-slip-2/#h-pay-slip-225)). This lets two slips exist for one period under different runs; see part 5, "Do not copy".

In hourly mode there is no period check. The only guard refuses a listed timesheet whose status is "Payrolled", a status that nothing in the source produces ([H-PAY-SLIP-226](/kb/rules/h-pay-slip-2/#h-pay-slip-226)). Design decision: the new system must refuse a timesheet that is already linked to a live slip, because the source guard never fires.

### PAY-R-105 Choosing the structure and assignment

The system must choose the salary structure in two steps.

1. Among submitted assignments joined to submitted structures marked active, take those whose effective date is on or before the slip start, or the slip end, or the joining date (any one is enough). Outside hourly mode, when the slip has a frequency, the structure frequency must match. The latest effective date wins. No match clears the structure and shows a message ([H-PAY-SLIP-230](/kb/rules/h-pay-slip-2/#h-pay-slip-230)).
2. Then bind the latest submitted assignment for this employee and that structure effective on or before the actual service start (PAY-R-110). If none exists, refuse ([H-PAY-SLIP-231](/kb/rules/h-pay-slip-2/#h-pay-slip-231), [H-PAY-SLIP-218](/kb/rules/h-pay-slip-2/#h-pay-slip-218)). A first assignment that starts mid-period for an existing employee is therefore refused ([H-PAY-SLIP-231](/kb/rules/h-pay-slip-2/#h-pay-slip-231)).

Company and currency are not filtered ([H-PAY-SLIP-230](/kb/rules/h-pay-slip-2/#h-pay-slip-230)).

### PAY-R-106 Payroll period attachment

The system must link the slip to the first payroll period of the company that contains both slip dates, and must not replace a link already set ([H-PAY-SLIP-219](/kb/rules/h-pay-slip-2/#h-pay-slip-219)).

### PAY-R-107 Loading a slip for an employee

When the employee, end date or hourly flag changes, the system must empty the earnings, deductions, employer contribution and loan tables, derive and check dates, recount days without any manual unpaid-leave figure, choose the structure, load hourly pay when the assignment's structure is hourly, map the structure and compute pay, and then ask the lending module to accrue loan interest and demands ([H-PAY-SLIP-388](/kb/rules/h-pay-slip-4/#h-pay-slip-388), [H-PAY-SLIP-228](/kb/rules/h-pay-slip-2/#h-pay-slip-228), [H-PAY-SLIP-357](/kb/rules/h-pay-slip-3/#h-pay-slip-357)).

A preview or mapped slip must derive dates, copy the employee's salary mode, bank name and account (overwriting with blanks when the employee record has none), count days and compute pay ([H-PAY-SLIP-342](/kb/rules/h-pay-slip-3/#h-pay-slip-342), [H-PAY-SLIP-159](/kb/rules/h-pay-slip-2/#h-pay-slip-159)).

- Refusals for mapping: no read access to the employee; without an internal bypass, no read access to the structure, and no create access to slips unless strict user permissions are on ([H-PAY-SLIP-157](/kb/rules/h-pay-slip-2/#h-pay-slip-157)).
- The preview employee list shows employees of submitted assignments of the structure that the caller may see; an empty list is refused ([H-PAY-SLIP-396](/kb/rules/h-pay-slip-4/#h-pay-slip-396)).

### PAY-R-108 Hourly (timesheet) pay

For an hourly structure the system must list the employee's timesheets whose start date lies inside the slip period and whose status is Submitted, Billed or Partially Billed, and take their total hours without clipping by end date ([H-PAY-SLIP-229](/kb/rules/h-pay-slip-2/#h-pay-slip-229)).

- Calculation: wage = hourly rate × total hours, not rounded explicitly. Base-currency hourly rate = hourly rate × exchange rate ([H-PAY-SLIP-232](/kb/rules/h-pay-slip-2/#h-pay-slip-232)).
- The amount goes to the structure's wage component: replace the amount of the first matching earning (its default amount is not changed and no proration is applied), else add a row whose amount and default are rate × hours ([H-PAY-SLIP-233](/kb/rules/h-pay-slip-2/#h-pay-slip-233)).
- Starting a slip from one timesheet: require read access to the sheet; take the structure of the employee's latest-dated assignment to an active submitted structure and refuse when there is none; require it to be hourly and to name a wage component; then run full loading, which can pull in other sheets of the period ([H-PAY-SLIP-260](/kb/rules/h-pay-slip-3/#h-pay-slip-260), [H-PAY-SLIP-261](/kb/rules/h-pay-slip-3/#h-pay-slip-261)).
- Warn, without blocking, when total hours are strictly above the integer value of the maximum-hours setting ([H-PAY-SLIP-221](/kb/rules/h-pay-slip-2/#h-pay-slip-221)).

### Payable days

The terms used below: **working days** is the denominator; **payment days** is the number of days paid; **preliminary days** is the count of days in actual service before leave and attendance are applied.

### PAY-R-110 Actual service interval

The system must replace the slip start with the joining date only when joining is after the start and not after the end, and the slip end with the relieving date only when relief is on or after the start and before the end ([H-PAY-SLIP-218](/kb/rules/h-pay-slip-2/#h-pay-slip-218)).

### PAY-R-111 Holiday calendar over a period

The system must resolve holidays from submitted employee and company calendar assignments ordered by effective date: each assignment ends before the next one; employee coverage is preferred and company assignments fill the gaps. For a remaining gap take the latest applicable employee then company assignment, or the earliest of each when neither yet applies. Adjacent identical calendars are merged ([H-PAY-SLIP-244](/kb/rules/h-pay-slip-2/#h-pay-slip-244)). Weekly offs are holidays; half-day holidays are identified separately ([H-PAY-SLIP-245](/kb/rules/h-pay-slip-2/#h-pay-slip-245), [H-PAY-SLIP-246](/kb/rules/h-pay-slip-2/#h-pay-slip-246)).

- Refusal: no calendar resolvable for the employee or company ([H-PAY-SLIP-244](/kb/rules/h-pay-slip-2/#h-pay-slip-244)).

### PAY-R-112 Preview days

A preview calculation must set working days and payment days to the inclusive count of calendar days and skip holiday, leave, attendance and correction processing ([H-PAY-SLIP-234](/kb/rules/h-pay-slip-2/#h-pay-slip-234)).

### PAY-R-113 Working days

Outside preview, working days start as the inclusive calendar day count. When "include holidays in working days" is off, subtract 1 for each full holiday and 0.5 for each half-day holiday. When it is on, nothing is subtracted and every listed holiday is treated as a full holiday in later steps ([H-PAY-SLIP-235](/kb/rules/h-pay-slip-2/#h-pay-slip-235)).

- Refusal: a negative result ([H-PAY-SLIP-235](/kb/rules/h-pay-slip-2/#h-pay-slip-235)).

### PAY-R-114 Preliminary payment days

Outside preview, preliminary days = actual end − actual start + 1; when holidays are excluded, subtract all holidays of that interval and add back 0.5 for each half-day holiday. The result is 0 when joining is after the slip end. Relief before the slip start requires the employee to have the status Left ([H-PAY-SLIP-243](/kb/rules/h-pay-slip-2/#h-pay-slip-243)).

### PAY-R-115 Unpaid days from leave applications

When the payroll basis is anything other than Attendance (the declared default is Leave), the system must count unpaid days from leave ([H-PAY-SLIP-236](/kb/rules/h-pay-slip-2/#h-pay-slip-236), [H-PAY-SLIP-247](/kb/rules/h-pay-slip-2/#h-pay-slip-247), [H-PAY-SLIP-403](/kb/rules/h-pay-slip-4/#h-pay-slip-403)).

1. Take the employee's submitted, approved applications of an unpaid or partly paid leave type that are not already linked to a slip and overlap the slip period. Map each date of each application; when two cover one date, the last one returned wins ([H-PAY-SLIP-247](/kb/rules/h-pay-slip-2/#h-pay-slip-247), [H-PAY-SLIP-248](/kb/rules/h-pay-slip-2/#h-pay-slip-248)).
2. Walk the working dates. Stop after the relieving date. Skip dates without leave and full holidays when the leave type excludes holidays ([H-PAY-SLIP-248](/kb/rules/h-pay-slip-2/#h-pay-slip-248)).
3. Weight of a date: 1 minus the half-day wage share for the designated half day or for a single-date half-day application, else 1 ([H-PAY-SLIP-248](/kb/rules/h-pay-slip-2/#h-pay-slip-248)).
4. For a partly paid type multiply by (1 − paid fraction); a zero or missing fraction gives 1 ([H-PAY-SLIP-248](/kb/rules/h-pay-slip-2/#h-pay-slip-248)).
5. Halve the result on a half-day holiday that the leave type excludes. Sum without rounding ([H-PAY-SLIP-248](/kb/rules/h-pay-slip-2/#h-pay-slip-248)).

The half-day wage share defaults to 0.5 ([H-PAY-SLIP-234](/kb/rules/h-pay-slip-2/#h-pay-slip-234), [H-PAY-SLIP-248](/kb/rules/h-pay-slip-2/#h-pay-slip-248)). Dates before joining are not skipped ([H-PAY-SLIP-248](/kb/rules/h-pay-slip-2/#h-pay-slip-248)).

- Refusal: the payroll basis setting is empty ([H-PAY-SLIP-236](/kb/rules/h-pay-slip-2/#h-pay-slip-236), [H-PAY-SLIP-247](/kb/rules/h-pay-slip-2/#h-pay-slip-247)).

### PAY-R-116 Unpaid and absent days from attendance

When the basis is Attendance, the system must read submitted Absent, Half Day and On Leave attendance from the slip start through the actual end ([H-PAY-SLIP-249](/kb/rules/h-pay-slip-2/#h-pay-slip-249), [H-PAY-SLIP-251](/kb/rules/h-pay-slip-3/#h-pay-slip-251)).

- Skip half days and leave whose named leave type is not unpaid or partly paid. Unless both holiday switches are on (include holidays, and consider marked attendance on holidays), ignore on full holidays: absences, half days, and leave whose type excludes holidays ([H-PAY-SLIP-251](/kb/rules/h-pay-slip-3/#h-pay-slip-251)).
- A qualifying half-day leave adds (1 − half-day wage share) to unpaid days, with no holiday reduction. Qualifying full-day leave adds 1, or 0.5 on a half-day holiday. Partly paid leave is multiplied by (1 − paid fraction) ([H-PAY-SLIP-251](/kb/rules/h-pay-slip-3/#h-pay-slip-251)).
- An absence adds 1 absent day, or 0.5 on a half-day holiday. Half-day holidays are told apart only when holidays are excluded ([H-PAY-SLIP-251](/kb/rules/h-pay-slip-3/#h-pay-slip-251)).
- Refusal: an absence row carrying a leave type that is not in the unpaid or partly paid set fails a direct lookup ([H-PAY-SLIP-251](/kb/rules/h-pay-slip-3/#h-pay-slip-251)).

### PAY-R-117 Half absences and unmarked days

These counts apply only outside preview, in Attendance mode, when preliminary days exceed unpaid days ([H-PAY-SLIP-237](/kb/rules/h-pay-slip-2/#h-pay-slip-237), [H-PAY-SLIP-240](/kb/rules/h-pay-slip-2/#h-pay-slip-240)).

- Half absences: the number of submitted Half Day records in the actual interval whose other half is Absent. Full holidays are excluded only when marked holiday attendance is disregarded ([H-PAY-SLIP-240](/kb/rules/h-pay-slip-2/#h-pay-slip-240)).
- Unmarked days, computed only when unmarked days are treated as Absent: working days − days outside employment − marked days − (when holidays are included) the number of holiday dates inside service. The result can be negative ([H-PAY-SLIP-239](/kb/rules/h-pay-slip-2/#h-pay-slip-239)).
- Days outside employment: slip start to the day before joining, plus the day after relief to slip end. With holidays included count all of them; else full holidays count 0, half holidays 0.5 ([H-PAY-SLIP-241](/kb/rules/h-pay-slip-2/#h-pay-slip-241)).
- Marked days: the number of submitted attendance records (not distinct dates) in the actual interval, excluding full holidays, minus 0.5 for each record on a half-day holiday ([H-PAY-SLIP-242](/kb/rules/h-pay-slip-2/#h-pay-slip-242)).

### PAY-R-118 Payment days

The system must compute payment days in this order ([H-PAY-SLIP-237](/kb/rules/h-pay-slip-2/#h-pay-slip-237)):

1. If preliminary days are less than or equal to unpaid days, payment days = 0 and no attendance deduction applies.
2. Otherwise subtract unpaid days.
3. In Attendance mode only, subtract recorded absences; if unmarked days are treated as Absent, add them to absent days and subtract them; add half absences × half-day wage share to absent days and subtract the same. The half-absence step applies under either unmarked policy.

There is no floor after step 3, so payment days can be negative ([H-PAY-SLIP-237](/kb/rules/h-pay-slip-2/#h-pay-slip-237)).

- Settings: unmarked days default to Present; half-day wage share defaults to 0.5 ([H-PAY-SLIP-237](/kb/rules/h-pay-slip-2/#h-pay-slip-237)).

### PAY-R-119 Manual unpaid days and reversed days

- A manually entered unpaid-leave value that differs from the computed one must be kept, with a warning. A value of zero or empty is replaced by the computed one, so a user cannot force zero ([H-PAY-SLIP-236](/kb/rules/h-pay-slip-2/#h-pay-slip-236), [H-PAY-SLIP-392](/kb/rules/h-pay-slip-4/#h-pay-slip-392)).
- Editing unpaid days recalculates days and net pay without saving and without refreshing year, month or leave figures ([H-PAY-SLIP-343](/kb/rules/h-pay-slip-3/#h-pay-slip-343), [H-PAY-SLIP-392](/kb/rules/h-pay-slip-4/#h-pay-slip-392)).
- A strictly positive number of reversed unpaid days passed in by an arrear preview must equal exactly the sum of submitted payroll corrections for the employee on slips with the same start and end dates; otherwise refuse. It is then added to payment days, with no cap at working days ([H-PAY-SLIP-390](/kb/rules/h-pay-slip-4/#h-pay-slip-390)).

### Evaluating components

### PAY-R-130 Evaluation context

For each table (earnings, deductions, employer contributions) the system must build a context in this order, later values overriding earlier ones: zero for every component abbreviation; new-slip field defaults (numeric fields without a default are 0); assignment fields; employee fields; the slip's own fields except cost to company ([H-PAY-SLIP-280](/kb/rules/h-pay-slip-3/#h-pay-slip-280), [H-PAY-SLIP-112](/kb/rules/h-pay-slip-1/#h-pay-slip-112), [H-PAY-SLIP-113](/kb/rules/h-pay-slip-1/#h-pay-slip-113), [H-PAY-SLIP-114](/kb/rules/h-pay-slip-1/#h-pay-slip-114)).

- It must keep two contexts: the **actual** context, where each abbreviation holds the row's amount, and the **default** context, where it holds the full-cycle default amount. A formula that refers to an earlier component therefore inherits that component's proration in the actual context only ([H-PAY-SLIP-280](/kb/rules/h-pay-slip-3/#h-pay-slip-280), [H-PAY-SLIP-285](/kb/rules/h-pay-slip-3/#h-pay-slip-285)).

### PAY-R-131 Evaluating one row

A row whose condition is false yields no amount. Otherwise the fixed amount is used unless formula mode is on and a formula exists; a formula result is rounded to the row precision with the system rounding method (not rounded when the row carries none). An empty or non-numeric result becomes 0. A non-zero result is stored under the row abbreviation for later rows; zero is returned but not stored ([H-PAY-SLIP-281](/kb/rules/h-pay-slip-3/#h-pay-slip-281)).

- Refusals: unknown name, syntax error or other evaluation failure, each naming the parent record, row number and error ([H-PAY-SLIP-282](/kb/rules/h-pay-slip-3/#h-pay-slip-282), [H-PAY-SLIP-281](/kb/rules/h-pay-slip-3/#h-pay-slip-281)).

### PAY-R-132 Table order

The system must evaluate, in this order ([H-PAY-SLIP-273](/kb/rules/h-pay-slip-3/#h-pay-slip-273), [H-PAY-SLIP-279](/kb/rules/h-pay-slip-3/#h-pay-slip-279)):

1. Earnings: structure rows, then additional pay, then flexible benefits.
2. Gross pay.
3. Deductions: structure rows, then additional pay, then income tax; then loan repayments; then regional deductions.
4. Employer contributions: structure rows, then the regional hook. These never change gross, deductions or net pay.
5. Row precision, net pay, then the annual tax display.

Regional hooks do nothing unless a region supplies one ([H-PAY-SLIP-273](/kb/rules/h-pay-slip-3/#h-pay-slip-273)).

### PAY-R-133 Statistical and accrual rows

A statistical or accrual row must not create a pay row. Its full-cycle result (0 when the condition fails) is stored under its abbreviation in the default context, and a non-zero result is stored in the actual context as well, with or without day dependence. When it depends on payment days it is scaled by payment days ÷ whole working days (0 when the original count is zero or empty) and the value rounded to row precision is stored in the actual context ([H-PAY-SLIP-283](/kb/rules/h-pay-slip-3/#h-pay-slip-283)).

- For an accrual component in earnings whose condition did not fail, record an accrued-benefit row and stage an Accrual movement for the benefit ledger, even when the amount is 0 ([H-PAY-SLIP-284](/kb/rules/h-pay-slip-3/#h-pay-slip-284)).
- In hourly mode the wage component is skipped here ([H-PAY-SLIP-283](/kb/rules/h-pay-slip-3/#h-pay-slip-283)).

### PAY-R-134 Which ordinary rows appear

A row is admitted when the result is non-zero, or is a non-empty formula-mode result, or is a non-empty result while "remove if zero" is off and the abbreviation has no value. The default amount comes from the assignment evaluation unless its condition failed, in which case it is re-evaluated in the default context ([H-PAY-SLIP-285](/kb/rules/h-pay-slip-3/#h-pay-slip-285)). A new row with amount and default both 0 is not added when "remove if zero" is on ([H-PAY-SLIP-289](/kb/rules/h-pay-slip-3/#h-pay-slip-289)). A row already on the slip is left unchanged when the result is not admitted ([H-PAY-SLIP-285](/kb/rules/h-pay-slip-3/#h-pay-slip-285)).

### PAY-R-135 Row merging

- A structure row updates the first unlinked row of the same component in that table. An additional-pay row matches a row already linked to the same item, or, only when it overwrites, an unlinked row; otherwise it gets its own row ([H-PAY-SLIP-287](/kb/rules/h-pay-slip-3/#h-pay-slip-287)).
- An overwriting item must remove every other row of that component except unlinked-or-own match and rows linked to other items, including when the overwrite amount is zero ([H-PAY-SLIP-288](/kb/rules/h-pay-slip-3/#h-pay-slip-288)).
- A new row copies payment-day dependence, both exclusion flags, accrual, taxable, flexible, variable-tax and exemption flags from the component ([H-PAY-SLIP-289](/kb/rules/h-pay-slip-3/#h-pay-slip-289), [H-PAY-SLIP-286](/kb/rules/h-pay-slip-3/#h-pay-slip-286)). Rows not taken from the structure get no immediate-tax choice from the component; an additional-pay row takes the item's ([H-PAY-SLIP-286](/kb/rules/h-pay-slip-3/#h-pay-slip-286), [H-PAY-SLIP-290](/kb/rules/h-pay-slip-3/#h-pay-slip-290)).

### PAY-R-136 Default and incremental amounts

Each row must hold a default amount (the structure's share) and an incremental amount (the part added by additional pay) ([H-PAY-SLIP-290](/kb/rules/h-pay-slip-3/#h-pay-slip-290)).

| Source | Default | Incremental |
|---|---|---|
| Structure | The full-cycle default, or the amount when the default is zero | Cleared |
| Additive additional pay | 0 | The whole amount |
| Overwriting additional pay | Prior default kept | round(amount − prior default) at the incremental field precision |

### PAY-R-137 Payment-day proration

The system must prorate a row only when it has a structure, the component depends on payment days, the whole-number working days are not zero, and the row is not an additional-pay row with a non-zero default (an overwrite). The hourly wage component is prorated only when the employee joined after the start or left before the end ([H-PAY-SLIP-292](/kb/rules/h-pay-slip-3/#h-pay-slip-292)).

- ratio = payment days ÷ integer(working days), truncating fractions ([H-PAY-SLIP-292](/kb/rules/h-pay-slip-3/#h-pay-slip-292), [H-PAY-SLIP-364](/kb/rules/h-pay-slip-3/#h-pay-slip-364)).
- amount = round(default × ratio) + round(incremental × ratio), each rounded at its own precision before adding ([H-PAY-SLIP-292](/kb/rules/h-pay-slip-3/#h-pay-slip-292)).
- An unlinked row with a zero default keeps both stored amounts ([H-PAY-SLIP-292](/kb/rules/h-pay-slip-3/#h-pay-slip-292)). An additive item on a payment-day component has a zero default but is linked, so it is prorated ([H-PAY-SLIP-290](/kb/rules/h-pay-slip-3/#h-pay-slip-290), [H-PAY-SLIP-292](/kb/rules/h-pay-slip-3/#h-pay-slip-292)).
- If the row depends on payment days and payment days are zero, both amounts are 0, overwrites included (the hourly wage component excepted). Otherwise, if the amount is zero and the incremental is not, the amount becomes the incremental unless both a link and a default exist ([H-PAY-SLIP-293](/kb/rules/h-pay-slip-3/#h-pay-slip-293)).
- "Round to nearest whole number" then rounds both values, using the system rounding method ([H-PAY-SLIP-293](/kb/rules/h-pay-slip-3/#h-pay-slip-293)).
- Accrual rows and additional pay created from arrears, payroll corrections or benefit claims are not prorated when the row is applied ([H-PAY-SLIP-291](/kb/rules/h-pay-slip-3/#h-pay-slip-291)), but the gross total calculation applies the proration again to every included earning ([H-PAY-SLIP-274](/kb/rules/h-pay-slip-3/#h-pay-slip-274)). See part 5, "Do not copy".

A row that ends at zero with "remove if zero" on is removed; the abbreviation still receives the value ([H-PAY-SLIP-291](/kb/rules/h-pay-slip-3/#h-pay-slip-291)).

### PAY-R-138 Refusing double proration

A structure must be refused when a payment-day-dependent row's formula mentions the abbreviation of any payment-day-dependent row (itself included), even when formula mode is off ([H-PAY-SLIP-149](/kb/rules/h-pay-slip-2/#h-pay-slip-149)).

### Extra pay, benefits and loans

### PAY-R-140 Selecting additional pay

The system must merge submitted, not disabled additional pay items of the employee: type Earning into earnings and type Deduction into deductions ([H-PAY-SLIP-295](/kb/rules/h-pay-slip-3/#h-pay-slip-295), [H-PAY-SLIP-078](/kb/rules/h-pay-slip-1/#h-pay-slip-078)).

- One-off: the pay date is inside the slip period, both ends included. Recurring: the start is on or before the slip end and the end is on or after the slip end. A recurrence that ends inside the period is not paid at all on that slip; one that starts inside it is paid in full ([H-PAY-SLIP-078](/kb/rules/h-pay-slip-1/#h-pay-slip-078), [H-PAY-SLIP-295](/kb/rules/h-pay-slip-3/#h-pay-slip-295)).
- No proration, company or currency filter at selection ([H-PAY-SLIP-078](/kb/rules/h-pay-slip-1/#h-pay-slip-078), [H-PAY-SLIP-295](/kb/rules/h-pay-slip-3/#h-pay-slip-295)).
- Refusal: two overwriting items for one component in the period ([H-PAY-SLIP-079](/kb/rules/h-pay-slip-1/#h-pay-slip-079), [H-PAY-SLIP-295](/kb/rules/h-pay-slip-3/#h-pay-slip-295)).
- A zero amount is skipped only when "remove if zero" applies and the item does not overwrite; for a variable-tax component "remove if zero" is ignored ([H-PAY-SLIP-295](/kb/rules/h-pay-slip-3/#h-pay-slip-295)).

### PAY-R-141 Benefit payout staging

After applying an earning from additional pay, the system must stage a Payout movement when the amount is not zero and either the item comes from a benefit claim on a flexible component, or the component is an accrual component. The staged amount is the item's stored amount, not the prorated row amount ([H-PAY-SLIP-296](/kb/rules/h-pay-slip-3/#h-pay-slip-296)). Deductions stage nothing ([H-PAY-SLIP-296](/kb/rules/h-pay-slip-3/#h-pay-slip-296)).

### PAY-R-142 Source of flexible benefits

The system must take the employee's submitted benefit application for the payroll period; if none exists and an application is not mandatory, the benefit rows of the assignment; otherwise nothing ([H-PAY-SLIP-297](/kb/rules/h-pay-slip-3/#h-pay-slip-297)). In the earnings pass, and only when the slip has a payroll period, it selects rows whose component is both a flexible benefit and an accrual component ([H-PAY-SLIP-298](/kb/rules/h-pay-slip-3/#h-pay-slip-298)).

### PAY-R-143 Flexible benefit amount per cycle

The system must calculate each selected benefit as follows ([H-PAY-SLIP-300](/kb/rules/h-pay-slip-3/#h-pay-slip-300)).

1. total periods = number of pay periods in the whole payroll period (PAY-R-304 in part 4, joining and relief not applied).
2. share = yearly amount ÷ total periods (0 when total periods is 0).
3. If the component depends on payment days: share × payment days ÷ integer(working days). There is no zero guard.
4. Ledger totals for this employee, component and period, by type Accrual and Payout, over all entries with no date cut-off, the current slip included ([H-PAY-SLIP-299](/kb/rules/h-pay-slip-3/#h-pay-slip-299)).
5. Apply the payout method (PAY-R-144).
6. Round at the benefit detail amount precision, then to whole units if the component asks.

A cycle is **final** when the slip end is on or after the payroll period end ([H-PAY-SLIP-300](/kb/rules/h-pay-slip-3/#h-pay-slip-300)). Amounts at or below zero are not staged ([H-PAY-SLIP-304](/kb/rules/h-pay-slip-3/#h-pay-slip-304)).

### PAY-R-144 Payout methods

| Method | Calculation | Result type |
|---|---|---|
| Accrue and pay at end of period | If 0 &lt; yearly − accrued &lt; share, share = that remainder. Not final: accrue the share. Final: payout = max(accrued + share − paid − current linked claims, 0) ([H-PAY-SLIP-302](/kb/rules/h-pay-slip-3/#h-pay-slip-302)) | Accrual, or Payout on the final cycle |
| Accrue each cycle, pay only on claim | paid = ledger payouts + this slip's linked additional earnings of the component. If paid > accrued, share = share − (paid − accrued). If 0 &lt; yearly − accrued &lt; share, share = remainder. Final only when the "final cycle accrual payout" switch is on: payout = max(accrued + share − paid, 0) ([H-PAY-SLIP-303](/kb/rules/h-pay-slip-3/#h-pay-slip-303)) | Accrual, or Payout |
| Allow claim for full amount, or none | The share and the accrual flag are left as supplied, default accrual ([H-PAY-SLIP-301](/kb/rules/h-pay-slip-3/#h-pay-slip-301)) | See part 5, "Open questions" |

An accrual is listed in accrued benefits; a payout updates the earnings row. Each accepted movement is staged with the flexible flag on ([H-PAY-SLIP-304](/kb/rules/h-pay-slip-3/#h-pay-slip-304)).

### PAY-R-145 Loan repayment

With the lending module installed, the system must deduct repayments of the employee's submitted loans in the slip's company that are flagged for salary repayment and not Closed ([H-PAY-SLIP-265](/kb/rules/h-pay-slip-3/#h-pay-slip-265), [H-PAY-SLIP-266](/kb/rules/h-pay-slip-3/#h-pay-slip-266)).

- On each calculation reset the three loan totals. Generate rows only when the slip has none: dues at slip end, one row per loan with a non-zero payable amount ([H-PAY-SLIP-267](/kb/rules/h-pay-slip-3/#h-pay-slip-267)).
- For every row recalculate dues at slip end and refuse a row whose total payment exceeds the payable amount. Existing amounts are checked, not refreshed; a new loan is not added while rows exist ([H-PAY-SLIP-268](/kb/rules/h-pay-slip-3/#h-pay-slip-268)).
- Loan deduction = sum of row total payments. It is subtracted from net pay separately from deductions ([H-PAY-SLIP-268](/kb/rules/h-pay-slip-3/#h-pay-slip-268), [H-PAY-SLIP-275](/kb/rules/h-pay-slip-3/#h-pay-slip-275)).
- For term loans, loading a slip for an employee also accrues interest and raises demands up to slip end; this runs after the loan amounts are first read ([H-PAY-SLIP-269](/kb/rules/h-pay-slip-3/#h-pay-slip-269), [H-PAY-SLIP-388](/kb/rules/h-pay-slip-4/#h-pay-slip-388)).

### PAY-R-146 Loan repayment posting

On submission of a slip with net pay not below zero, and with the lending module installed, each row with a non-zero total payment must create a submitted normal repayment with principal, interest and total, no currency conversion, the slip posting date as posting date and the slip end as value date (today when the end date is missing), debited to the run's payroll payable account (the company default only when the slip has no run). The repayment is linked on the row and cancelled with the slip ([H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271), [H-PAY-SLIP-270](/kb/rules/h-pay-slip-3/#h-pay-slip-270)).

- The lending module replaces the posting date with the current time and allocates at the value date ([H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271)).
- Ledger effect: debit payroll payable; credit the loan account for principal and interest receivable for interest, each line only when loan accounting is enabled and the rounded amount is positive ([H-PAY-SLIP-366](/kb/rules/h-pay-slip-3/#h-pay-slip-366)). A salary repayment without a payroll payable account is refused ([H-PAY-SLIP-365](/kb/rules/h-pay-slip-3/#h-pay-slip-365), [H-PAY-SLIP-371](/kb/rules/h-pay-slip-3/#h-pay-slip-371)).
- Lending refuses a zero repayment, and one above the payable amount when the loan product validates repayments ([H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271)). A negative net pay is refused before any repayment is created ([H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271)).

### Totals

### PAY-R-150 Gross, deductions and net

The system must compute ([H-PAY-SLIP-274](/kb/rules/h-pay-slip-3/#h-pay-slip-274), [H-PAY-SLIP-275](/kb/rules/h-pay-slip-3/#h-pay-slip-275), [H-PAY-SLIP-273](/kb/rules/h-pay-slip-3/#h-pay-slip-273)):

1. gross pay = sum of earnings not excluded from totals, each passed through proration (the first value of the pair).
2. total deduction = sum of deductions not excluded from totals, each rounded at its row precision.
3. net pay = gross − total deduction − loan repayment. Net pay is not itself rounded.
4. rounded total = net rounded to whole units.
5. base gross = round(gross × exchange rate) at base gross precision; base deduction likewise.
6. base net = round(net × rate) at base net precision; base rounded total = round(round to whole units(base net)) at base net precision.
7. Amounts in words use net when rounded totals are disabled, else the rounded total, in slip and company currency ([H-PAY-SLIP-276](/kb/rules/h-pay-slip-3/#h-pay-slip-276)).

Each row amount is rounded at its own precision; default and incremental fields are not ([H-PAY-SLIP-294](/kb/rules/h-pay-slip-3/#h-pay-slip-294)). Employer contributions never enter these totals ([H-PAY-SLIP-273](/kb/rules/h-pay-slip-3/#h-pay-slip-273)). A negative net is allowed on a draft and refused at submission ([H-PAY-SLIP-275](/kb/rules/h-pay-slip-3/#h-pay-slip-275), [H-PAY-SLIP-252](/kb/rules/h-pay-slip-3/#h-pay-slip-252)).

### PAY-R-151 Numeric rules

- Float conversion strips commas and returns 0 for null or bad text ([H-PAY-SLIP-277](/kb/rules/h-pay-slip-3/#h-pay-slip-277)).
- Rounding method: the explicit argument, else the system setting, else legacy banker rounding. An unknown method is an error ([H-PAY-SLIP-277](/kb/rules/h-pay-slip-3/#h-pay-slip-277)).
- Legacy banker: scale by 10^precision, round to 8 decimals, then round an exact half to even at precision 0 and toward positive infinity at other precisions. Banker: ties to even on the magnitude. Commercial: ties away from zero ([H-PAY-SLIP-278](/kb/rules/h-pay-slip-3/#h-pay-slip-278)).
- Field precision: an explicit field precision, else the configured currency precision for currency fields, else the number format precision; other float fields use the float precision or 3 ([H-PAY-SLIP-363](/kb/rules/h-pay-slip-3/#h-pay-slip-363)).

### PAY-R-152 Year-to-date, month-to-date and component totals

| Figure | Definition |
|---|---|
| Window | The payroll period containing both slip dates, else the fiscal year containing the slip start. Refused when neither exists ([H-PAY-SLIP-347](/kb/rules/h-pay-slip-3/#h-pay-slip-347)) |
| Year-to-date net and gross | Other submitted slips of the employee that the caller may list, starting on or after the window start and ending strictly before the window end, plus this slip ([H-PAY-SLIP-348](/kb/rules/h-pay-slip-3/#h-pay-slip-348)) |
| Month-to-date net | Other submitted visible slips starting on or after the first of the month and ending strictly before this slip starts, plus this slip ([H-PAY-SLIP-349](/kb/rules/h-pay-slip-3/#h-pay-slip-349)) |
| Component year-to-date | Per earning, deduction and employer contribution row: the same component on other submitted slips in the window, without permission filtering, plus this row ([H-PAY-SLIP-350](/kb/rules/h-pay-slip-3/#h-pay-slip-350)) |

The year figures can include later slips, and a slip ending exactly on the window end is never counted ([H-PAY-SLIP-348](/kb/rules/h-pay-slip-3/#h-pay-slip-348)). Design decision: the new system must compute these as of the slip period (earlier periods only, window end included) and independently of the viewer's permissions, because a stored pay figure must not depend on who saved it.

### PAY-R-153 Leave balance snapshot

Each validation must clear the slip's leave rows and, only when the setting is on, store per leave type with an allocation, as of slip end: allocated, used, pending, expired and available ([H-PAY-SLIP-351](/kb/rules/h-pay-slip-3/#h-pay-slip-351)).

- available = allocated plus (negative) days taken and manually expired; carried days with an unused expiry count only up to that date. expired = max(allocated − available − used, 0). pending = total days of open applications with either end inside the interval. Round at float precision, or 2 if unset ([H-PAY-SLIP-351](/kb/rules/h-pay-slip-3/#h-pay-slip-351)).
- Refusal: the caller is not the employee, the leave approver or a user who can read the employee ([H-PAY-SLIP-351](/kb/rules/h-pay-slip-3/#h-pay-slip-351)).

### Submission, cancellation and delivery

### PAY-R-160 Submit

Submission must refuse a net pay below zero (zero is allowed) and then, in order: store the status; link each timesheet to the slip and recompute its status; create loan repayments; email the slip; mark linked awards paid; write staged benefit movements ([H-PAY-SLIP-252](/kb/rules/h-pay-slip-3/#h-pay-slip-252), [H-PAY-SLIP-253](/kb/rules/h-pay-slip-3/#h-pay-slip-253), [H-PAY-SLIP-254](/kb/rules/h-pay-slip-3/#h-pay-slip-254), [H-PAY-SLIP-255](/kb/rules/h-pay-slip-3/#h-pay-slip-255)).

- Status precedence: cancelled gives Cancelled; else a withholding link gives Withheld, for drafts too; else Draft or Submitted ([H-PAY-SLIP-223](/kb/rules/h-pay-slip-2/#h-pay-slip-223), [H-PAY-SLIP-341](/kb/rules/h-pay-slip-3/#h-pay-slip-341)).
- Timesheet status: a slip link gives Payslip; with a sales invoice as well, Completed ([H-PAY-SLIP-340](/kb/rules/h-pay-slip-3/#h-pay-slip-340)).
- Awards: for submitted additional pay of this employee dated inside the slip, referencing a gratuity or leave encashment and linked from an earning, set the source to Paid ([H-PAY-SLIP-254](/kb/rules/h-pay-slip-3/#h-pay-slip-254)). A recurring item is not found by this search ([H-PAY-SLIP-254](/kb/rules/h-pay-slip-3/#h-pay-slip-254)).
- Benefit ledger: one entry per staged component with employee, company, posting date, slip, period, component, amount, type, remarks, yearly amount and flexible flag. For flexible entries link the assignment or application and fill a missing yearly amount from it ([H-PAY-SLIP-255](/kb/rules/h-pay-slip-3/#h-pay-slip-255)). A ledger entry for a component that is not an Earning is refused ([H-PAY-SLIP-255](/kb/rules/h-pay-slip-3/#h-pay-slip-255)).
- Architecture-neutral requirement: submission, benefit entries, loan repayments and source status changes must commit or fail together ([H-PAY-SLIP-252](/kb/rules/h-pay-slip-3/#h-pay-slip-252), [H-PAY-SLIP-255](/kb/rules/h-pay-slip-3/#h-pay-slip-255), [H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271)). In the source the benefit ledger grants create to no role, so only the Administrator passes the insert unless a site adds a custom permission ([H-PAY-SLIP-255](/kb/rules/h-pay-slip-3/#h-pay-slip-255)).

### PAY-R-161 Cancel and delete

Cancellation must, in order: store Cancelled; clear the timesheet links; set linked gratuity or encashment to Unpaid; delete this slip's benefit entries; cancel linked loan repayments; remove unsent emails; publish the change. It must be refused, with everything rolled back, while a submitted record still links to the slip, such as a payroll correction ([H-PAY-SLIP-256](/kb/rules/h-pay-slip-3/#h-pay-slip-256), [H-PAY-SLIP-254](/kb/rules/h-pay-slip-3/#h-pay-slip-254)).

- Discarding a draft stores Cancelled ([H-PAY-SLIP-341](/kb/rules/h-pay-slip-3/#h-pay-slip-341)).
- Deleting a slip removes its benefit entries and unsent emails and gives back the sequence number only if it was the last ([H-PAY-SLIP-259](/kb/rules/h-pay-slip-3/#h-pay-slip-259), [H-PAY-SLIP-257](/kb/rules/h-pay-slip-3/#h-pay-slip-257)). Sent emails remain ([H-PAY-SLIP-257](/kb/rules/h-pay-slip-3/#h-pay-slip-257)).
- Cancelling the accrual journal clears the journal link on non-cancelled slips ([H-PAY-SLIP-352](/kb/rules/h-pay-slip-3/#h-pay-slip-352)).

### PAY-R-162 Naming, roles and notification

- Name: a per-employee five-digit sequence unless the site overrides naming ([H-PAY-SLIP-217](/kb/rules/h-pay-slip-2/#h-pay-slip-217)). An amendment gets a numeric suffix when amendment naming is set to do so ([H-PAY-SLIP-362](/kb/rules/h-pay-slip-3/#h-pay-slip-362)).
- Roles: HR User creates, edits and submits; HR Manager also cancels, amends and deletes; Employee reads and prints ([H-PAY-SLIP-030](/kb/rules/h-pay-slip-1/#h-pay-slip-030)).
- After insert, save, submit and cancel, send the employee's user a realtime notice after commit ([H-PAY-SLIP-258](/kb/rules/h-pay-slip-3/#h-pay-slip-258)).

### PAY-R-163 Email delivery

- Automatic on submission only when the setting is on and the slip is not being submitted by a pay run or a data patch ([H-PAY-SLIP-253](/kb/rules/h-pay-slip-3/#h-pay-slip-253)).
- Recipient: the employee's preferred email. Subject and body from the configured template, else a default. With encryption on, the PDF password is the password policy filled from employee fields; an unknown placeholder fails. With encryption on and no template, append the password format to the body ([H-PAY-SLIP-337](/kb/rules/h-pay-slip-3/#h-pay-slip-337), [H-PAY-SLIP-338](/kb/rules/h-pay-slip-3/#h-pay-slip-338)).
- A posting date after today defers sending. No address: show a message and skip ([H-PAY-SLIP-339](/kb/rules/h-pay-slip-3/#h-pay-slip-339)).
- Bulk send: POST only, names de-duplicated, at most 2,500, read permission checked on every slip before anything is queued; document state is not checked, and one failure stops the rest ([H-PAY-SLIP-391](/kb/rules/h-pay-slip-4/#h-pay-slip-391), [H-PAY-SLIP-264](/kb/rules/h-pay-slip-3/#h-pay-slip-264)).

## Calculations in full

The figures are invented inputs. The method follows the rules named. All amounts use precision 2.

### Example 1: monthly slip with unpaid leave

Inputs: period 1 to 30 June (30 calendar days); the employee served the whole month; the calendar has 5 full holidays in June; holidays are excluded from working days; basis Leave; approved unpaid leave of 1 full day and 1 half day on working dates; half-day wage share 0.5; base 60,000.

| Step | Calculation | Result | Rules |
|---|---|---|---|
| Working days | 30 − 5 | 25 | [H-PAY-SLIP-235](/kb/rules/h-pay-slip-2/#h-pay-slip-235) |
| Preliminary days | 30 − 5 | 25 | [H-PAY-SLIP-243](/kb/rules/h-pay-slip-2/#h-pay-slip-243) |
| Unpaid days | 1 + (1 − 0.5) | 1.5 | [H-PAY-SLIP-248](/kb/rules/h-pay-slip-2/#h-pay-slip-248) |
| Payment days | 25 − 1.5 | 23.5 | [H-PAY-SLIP-237](/kb/rules/h-pay-slip-2/#h-pay-slip-237) |
| Ratio | 23.5 ÷ integer(25) | 0.94 | [H-PAY-SLIP-292](/kb/rules/h-pay-slip-3/#h-pay-slip-292) |

| Row | Setup | Calculation | Amount |
|---|---|---|---|
| Basic (B) | formula base × 0.5, payment-day | 30,000 × 0.94 | 28,200.00 |
| House rent allowance | formula base × 0.2, payment-day | 12,000 × 0.94 | 11,280.00 |
| Special allowance | fixed 8,000, payment-day | 8,000 × 0.94 | 7,520.00 |
| Bonus | one-off additive 5,000, component not payment-day | unchanged | 5,000.00 |
| Retirement deduction | formula B × 0.12, not payment-day | 28,200 × 0.12 | 3,384.00 |
| Fixed deduction | 200, not payment-day | | 200.00 |
| Employer contribution | formula B × 0.12 | 28,200 × 0.12 | 3,384.00 |
| Loan repayment | one loan row | | 2,000.00 |

The formulas of B-dependent rows see the prorated 28,200 because the actual context holds row amounts ([H-PAY-SLIP-280](/kb/rules/h-pay-slip-3/#h-pay-slip-280), [H-PAY-SLIP-281](/kb/rules/h-pay-slip-3/#h-pay-slip-281)).

- gross = 28,200 + 11,280 + 7,520 + 5,000 = 52,000.00 ([H-PAY-SLIP-274](/kb/rules/h-pay-slip-3/#h-pay-slip-274))
- total deduction = 3,384 + 200 = 3,584.00 ([H-PAY-SLIP-274](/kb/rules/h-pay-slip-3/#h-pay-slip-274))
- net = 52,000 − 3,584 − 2,000 = 46,416.00; rounded total 46,416 ([H-PAY-SLIP-275](/kb/rules/h-pay-slip-3/#h-pay-slip-275))
- The employer contribution does not change net pay ([H-PAY-SLIP-273](/kb/rules/h-pay-slip-3/#h-pay-slip-273)).

If the bonus component depended on payment days, the additive row (default 0, incremental 5,000) would become round(0 × 0.94) + round(5,000 × 0.94) = 4,700.00 ([H-PAY-SLIP-290](/kb/rules/h-pay-slip-3/#h-pay-slip-290), [H-PAY-SLIP-292](/kb/rules/h-pay-slip-3/#h-pay-slip-292)).

No income tax row is included here; see part 4 for tax.

### Example 2: attendance basis

Same month, working days 25, preliminary days 25. Basis Attendance, unmarked days treated as Absent, share 0.5. Records on working days: 1 half day of unpaid leave; 1 Absent; 1 Half Day with no leave type whose other half is Absent; 2 working days with no record.

| Step | Calculation | Result | Rules |
|---|---|---|---|
| Unpaid days | 1 − 0.5 | 0.5 | [H-PAY-SLIP-251](/kb/rules/h-pay-slip-3/#h-pay-slip-251) |
| Recorded absences | 1 | 1 | [H-PAY-SLIP-251](/kb/rules/h-pay-slip-3/#h-pay-slip-251) |
| Unmarked days | 2 working days without a record | 2 | [H-PAY-SLIP-239](/kb/rules/h-pay-slip-2/#h-pay-slip-239), [H-PAY-SLIP-242](/kb/rules/h-pay-slip-2/#h-pay-slip-242) |
| Half absences | 1 record × 0.5 | 0.5 | [H-PAY-SLIP-240](/kb/rules/h-pay-slip-2/#h-pay-slip-240), [H-PAY-SLIP-237](/kb/rules/h-pay-slip-2/#h-pay-slip-237) |
| Absent days | 1 + 2 + 0.5 | 3.5 | [H-PAY-SLIP-237](/kb/rules/h-pay-slip-2/#h-pay-slip-237) |
| Payment days | 25 − 0.5 − 3.5 | 21 | [H-PAY-SLIP-237](/kb/rules/h-pay-slip-2/#h-pay-slip-237) |
