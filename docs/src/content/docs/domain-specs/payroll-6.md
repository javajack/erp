---
title: "Payroll (part 6: further requirements for payroll runs, income tax, benefits, gratuity and reports)"
description: "Additional payroll requirements for entry defaults, rounding, days, leave snapshot, tax on the slip, benefits, loans, slip delivery and tax reports."
sidebar:
  order: 75
---

This part completes the earlier parts for payroll runs, income tax, benefits, gratuity and payroll reports. It adds only behaviour that parts 1 to 5 (payroll.md to payroll-5.md) do not state completely, and it uses their terms. Its requirement ids start at PAY-R-401 because PAY-R-201 to PAY-R-364 are already used by parts 3 and 4.

## Requirements

### Entry defaults that change stored data

### PAY-R-401 Refreshing benefit application rows

When the employee is selected or the date changes on a benefit application, and both have values, the system must replace the component rows and the currency with freshly fetched ones. Otherwise it must clear the rows ([H-PAY-RUN-TAX-016](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-016)). In the source, clearing only the employee does not run the employee handler ([H-PAY-RUN-TAX-016](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-016)). Design decision: clear the rows in that case too, so that rows of one employee cannot stay on a document with none.

### PAY-R-402 Refreshing a benefit claim

On a benefit claim the system must ([H-PAY-RUN-TAX-026](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-026)):

- search components using the employee, payroll date and company;
- on a change of employee, clear the component and, for a selected employee, take the employee's currency when one is returned;
- when the component is empty, clear the eligible amount and the claimed amount;
- on selecting a component, refresh the benefit figures; on clearing it, reset the eligible amount and yearly benefit.

Currency retrieval needs an employee; benefit retrieval needs a component ([H-PAY-RUN-TAX-026](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-026)).

### PAY-R-403 Incentive and retention bonus choices

| Document | Choices and defaults | Rules |
|---|---|---|
| Incentive | Active employees. On selection take the employee's currency and company when returned. With a company, only earning components of that company are offered. Clearing the employee clears the company | [H-PAY-RUN-TAX-037](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-037) |
| Retention bonus | Active employees of the selected company; warn when the company is missing. Earning components. On selection take the employee's currency when returned | [H-PAY-RUN-TAX-043](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-043) |

### PAY-R-404 Exemption declaration and proof choices

For declarations and proofs the system must offer active employees and active subcategories and take the currency from the selected employee. Payroll periods are limited to the company once both employee and company are set; before that, a declaration asks separately for each missing value and a proof asks for the employee. Only a submitted declaration offers creation of a proof. A change of currency refreshes the proof's amount fields ([H-PAY-RUN-TAX-060](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-060)).

### PAY-R-405 Slip password policy text

On saving payroll settings with a non-empty password policy, the system must warn about spaces or adjacent hyphens, then split the text on spaces and hyphens, drop empty pieces and join the rest with single hyphens. Leading and trailing hyphens therefore disappear, and saving continues after the warning ([H-PAY-RUN-TAX-080](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-080)). Switching encryption on or off changes whether the policy is required ([H-PAY-RUN-TAX-080](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-080)). Only outgoing email accounts are offered as sender ([H-PAY-RUN-TAX-080](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-080)).

### PAY-R-406 Entering gratuity bands

Each added band after the first must start, by default, at the previous band's end. Entering an end that is numerically zero and at most the start must be refused with a lower-bound warning ([H-PAY-RUN-TAX-084](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-084)). A positive end below the start passes this entry check ([H-PAY-RUN-TAX-084](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-084)); it is refused at validation by the band checks of PAY-R-350 ([H-PAY-RUN-TAX-081](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-081)).

### PAY-R-407 Gratuity document actions

- Accounting fields offer earning components and the company's expense or liability leaf accounts ([H-PAY-RUN-TAX-100](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-100)).
- When the employee or rule changes and both are set, the system must fetch experience and amount ([H-PAY-RUN-TAX-100](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-100)).
- A payment draft for the employee may be requested only for a submitted gratuity with status Unpaid that is not paid through payroll ([H-PAY-RUN-TAX-100](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-100)).

### Numbers and rounding

These add to PAY-R-151.

### PAY-R-408 Conversion, precision and where rounding applies

- Conversion to a number: null gives zero; commas are removed from text; a conversion error gives zero. Rounding happens only when a precision is given. An unknown rounding method is not swallowed: the error propagates ([H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230)).
- Rounding called directly defaults to whole units and takes the method from the call, else the system setting, else legacy banker rounding ([H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230)).
- Conversion to an integer tries integer conversion, then truncation through a decimal number, and gives zero when both fail ([H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230)).
- A benefit application is refused when its sum rounded to 2 places exceeds the maximum; the message gives the unrounded sum and the maximum ([H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230)).
- When the tax report's rounding switch is set, tax and charges are each rounded to whole units ([H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230)).
- Setting: system rounding method, one of legacy banker, banker, commercial ([H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230)).

### PAY-R-409 Banker and commercial rounding steps

Banker rounding ([H-PAY-RUN-TAX-232](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-232)):

1. scale = 10 to the power of the precision; scaled = absolute value times scale, rounded to 12 places. A zero input or zero intermediate gives zero.
2. tolerance = 2 to the power of (base-2 logarithm of scaled minus 52).
3. If the tolerance is below one half and the fraction differs from one half by less than the tolerance, take the even neighbour. Otherwise round to the nearest whole, ties to even.
4. Restore the sign and divide by the scale.

Commercial rounding ([H-PAY-RUN-TAX-233](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-233)):

1. Zero gives zero.
2. step = 10 to the power of minus the precision.
3. If the value is finite and the spacing between adjacent binary numbers at that value is at least a quarter of the step, quantize the exact binary value in decimal at the precision, ties away from zero.
4. Otherwise move one spacing away from zero and round to the precision, ties to even.

Design decision: a new system that uses exact decimal amounts may replace these steps with exact ties-to-even and ties-away-from-zero, but must then expect differences from the source at half-way values.

### Holidays, working days and payment days

### PAY-R-410 Holiday ranges for many employees at once

The attendance check of a pay run must resolve holidays for all employees together ([H-PAY-RUN-TAX-228](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-228)):

1. Take submitted calendar assignments of the employees and their companies. Each applies from its start date to the day before the same holder's next one, clipped to the period.
2. Employee ranges take priority; company ranges fill gaps.
3. A day still uncovered takes the latest assignment starting on or before the first uncovered day (employee, then company), else the earliest employee assignment, else the earliest company assignment.
4. Merge adjacent ranges with the same calendar, then clip to the employment window.
5. Count every holiday row in each range, ends included, weekly days off included, without removing duplicate dates.

An employee with no calendar gets no holidays; this path raises no refusal ([H-PAY-RUN-TAX-228](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-228)). The single-employee calculation does refuse (PAY-R-411).

### PAY-R-411 Holidays and working days on a slip

A preview writes the inclusive calendar day count to working and payment days and stops ([H-PAY-RUN-TAX-523](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-523)). Any other slip calculation must, in this order ([H-PAY-RUN-TAX-523](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-523)):

1. Resolve holidays from the employee's submitted calendar assignments with company fallback and gap filling, even when holidays are included in working days.
2. Check that the payroll basis setting has a value.
3. When holidays are included, keep every date as a working date and treat every listed holiday as a full holiday for attendance. When they are excluded (the default), fetch half holidays separately, remove only full holidays from the list of dates, and subtract 1 per full holiday and 0.5 per half holiday from the count.

working days = inclusive days - full holidays - 0.5 x half holidays. A result of zero is accepted ([H-PAY-RUN-TAX-523](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-523)).

- Refusals: no calendar for employee or company, naming employee, company and date; a negative result; an empty payroll basis ([H-PAY-RUN-TAX-523](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-523), [H-PAY-RUN-TAX-516](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-516)).
- The company used for the calendar lookup is the one on the employee record ([H-PAY-RUN-TAX-516](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-516)).
- Setting: include holidays in working days, default off ([H-PAY-RUN-TAX-523](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-523)).

### PAY-R-412 Applying attendance to payment days

This fixes the stored fields and the order around PAY-R-116 to PAY-R-119 ([H-PAY-RUN-TAX-524](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-524)). Outside preview:

1. In Attendance mode store the calculated absent days. Take unpaid leave from attendance in that mode, else from leave applications.
2. An empty or zero stored unpaid leave is replaced by the calculated value. A different non-zero value is kept, with a warning. Write unpaid leave and working days.
3. If preliminary days are at most unpaid leave, set payment days to 0 and skip every absence deduction. Otherwise subtract unpaid leave.
4. In Attendance mode only (this also governs step 5), subtract recorded absences. When unmarked days count as Absent (an empty setting means Present), add them to absent days and subtract them.
5. Count submitted Half Day records whose other half is Absent within employment. Unless holidays are both included and counted for attendance, exclude only full holidays. When holidays are excluded from working days, half holidays therefore still qualify; when they are included, every listed holiday counts as a full holiday and is excluded here. Add count x half-day wage share (0.5 when empty or zero) to absent days and subtract it. There is no floor.
6. Last, even after the zero case of step 3, add a positive number of reversed days, only if it equals exactly the sum of submitted payroll corrections for the employee on slips with the same two dates (zero when none).

- Refusal: the sums differ; the message gives proposed days, actual days, employee and dates ([H-PAY-RUN-TAX-524](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-524)).
- Settings: half-day wage share; unmarked attendance counts as; count marked attendance on holidays (needs holidays included) ([H-PAY-RUN-TAX-524](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-524)).

### PAY-R-413 Working days of a whole payroll period

Where a whole-period count is needed, the system must use the first company period containing both supplied dates, count it inclusively and, when holidays are excluded, subtract every holiday row (half days and weekly days off each count 1, duplicates not removed). The company defaults from the employee. It returns the period name, working days and calendar days, or three empty values when no period contains the dates ([H-PAY-RUN-TAX-074](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-074)).

- working days = end - start + 1 - holiday count ([H-PAY-RUN-TAX-074](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-074)).
- Holidays follow the employee-first resolution; with no earlier history the earliest employee assignment, else the earliest company assignment, is used ([H-PAY-RUN-TAX-074](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-074)).
- Refusal: no calendar for employee or company. This is an error, not the empty result ([H-PAY-RUN-TAX-074](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-074)).
- No caller was found for this calculation; see "Open questions" ([H-PAY-RUN-TAX-074](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-074)).

### Component amounts on the slip

### PAY-R-414 Loading hourly pay

This completes PAY-R-108 ([H-PAY-RUN-TAX-606](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-606)). When the first structure lookup succeeds and the assigned structure is hourly:

1. Copy the hourly flag and wage component. Replace the slip's timesheet list with every timesheet of the employee that starts inside the slip period with status Submitted, Billed or Partially Billed, recording its total hours. End date, company and document state are not tested separately.
2. wage = hourly rate x total hours, where missing hours count as 0. The hourly rate is also multiplied by the exchange rate, unrounded at this point.
3. Replace the amount of the first earning row of the wage component, or add one with the wage as both amount and default.
4. Skip that component in the later structure pass.
5. A non-zero hourly rate later gets a base value rounded at the base hourly rate precision.

A missing structure configuration gives a zero flag and rate ([H-PAY-RUN-TAX-606](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-606)).

### PAY-R-415 Order of payment-day proration

For gross pay, component rows and the payment-day tax pass, the system must apply PAY-R-137 in this order ([H-PAY-RUN-TAX-585](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-585)):

1. Start with the stored amount and incremental amount.
2. If the row has neither an additional-pay link nor a default amount, skip proration and substitution.
3. Otherwise prorate only when there is a structure, the component depends on payment days, whole working days are not zero and the row is not both linked and with a default. An hourly wage also needs a slip that starts before joining or ends after relief. ratio = payment days / integer working days. Round the incremental share and the default share separately at their own precisions, then add them.
4. When not prorated: a payment-day row other than the hourly wage component gets zero in both values when there are no paid days, on hourly slips too ([H-PAY-SLIP-293](/kb/rules/h-pay-slip-3/#h-pay-slip-293)). Otherwise a non-zero incremental replaces a zero amount unless both link and default exist.
5. Finally, also for rows that skipped proration at step 2, round each output to whole units when the component asks, using zero for an empty value and the method of PAY-R-408.

### PAY-R-416 What a written row records

When a value is written to a matched or new row ([H-PAY-RUN-TAX-591](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-591)):

| Source | Values | Also stored |
|---|---|---|
| Overwriting additional pay | incremental = round(amount - existing default) at the incremental precision | Recurrence, link, full-tax choice of the item |
| Additive additional pay | default 0; the whole amount is incremental | Recurrence, link, full-tax choice of the item |
| No additional pay | default = supplied default, or the amount when that is empty or zero; incremental 0 | Full-tax flag from the component data |

The amount is then written. Accrual components and items referring to an arrear, payroll correction or benefit claim are not adjusted for payment days. Every other amount is replaced by the adjusted amount of PAY-R-415. A result of exactly zero is removed only when removal is requested, and the final amount is written under the abbreviation for later formulas ([H-PAY-RUN-TAX-591](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-591)).

### Leave balance snapshot

These add detail to PAY-R-153.

### PAY-R-417 Access, approver and precision

The slip's leave rows must be cleared on every validation, also when display is off (the default) ([H-PAY-RUN-TAX-522](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-522)). When it is on, the slip end is both the balance date and the cut-off for taken and pending leave. The approver used for the access check is the employee's leave approver, else the first leave approver of the department. The caller must be the employee's user, that approver, or a user who can read the employee; otherwise refuse before reading allocations ([H-PAY-RUN-TAX-522](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-522)).

- Each allocated type gets allocated, expired, used, pending and available days. Precision is the system float precision, or 2 when empty or zero. expired = max(allocated - remaining - used, 0), taken before rounding ([H-PAY-RUN-TAX-522](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-522)).
- Settings: show leave balances on the slip (default off); float precision ([H-PAY-RUN-TAX-522](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-522)).

### PAY-R-418 Which allocations count

The system must group the employee's submitted, unexpired leave ledger entries of paid types by employee and type ([H-PAY-RUN-TAX-578](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-578)):

- the allocation or adjustment behind the entry starts on or before the slip end;
- new leave ends on or after the slip end;
- for carried leave, the ledger entry ends inside the dates of its allocation or adjustment, and those dates cover the slip end;
- the group takes the earliest start and latest end, and allocated days = new days + carried days.

### PAY-R-419 Pending and used leave

- pending = sum of the full requested days of the employee's Open applications of the type with either end between the allocation start and the slip end ([H-PAY-RUN-TAX-579](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-579)).
- used = minus the signed sum of submitted ledger entries of the employee and type that overlap that window and are negative or flagged expired. Encashments and applications inside the window count at their signed amount; expired allocation movements are skipped ([H-PAY-RUN-TAX-579](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-579)).
- An application that crosses a window edge is clipped and its days recounted. Only a fractional ledger amount leads to a half-day lookup: subtract 0.5 from the clipped inclusive days for a fractional single day, or when the half-day date lies in the clipped range. If the type excludes holidays, subtract the holiday rows in the clipped range ([H-PAY-RUN-TAX-579](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-579)).
- Refusal: failed leave access check ([H-PAY-RUN-TAX-579](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-579)).

### PAY-R-420 Available leave and carry expiry

available is the display balance without the cap on consumption ([H-PAY-RUN-TAX-580](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-580)):

1. Take one signed expiry entry of non-carried leave for the employee and type that starts inside the allocation and ends strictly before the cut-off (the slip end), else 0.
2. Normally available = allocated + signed usage up to the cut-off + that entry.
3. If a submitted carry allocation of the type ends between the allocation start and the cut-off, that end is the carry expiry.
4. When carried days exist and there is a carry expiry, split usage into the part up to the expiry and the part from the next day to the allocation end. Usage beyond the carried days moves to new leave. Unused carried leave counts only up to and including the expiry day. available = new allocation + signed new usage + unexpired carry balance + the entry of step 1.

The source takes the first matching entry of steps 1 and 3 without sorting ([H-PAY-RUN-TAX-580](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-580)).

### Housing rent relief [India]

### PAY-R-421 Stored housing fields [India]

These add to PAY-R-330 and PAY-R-331.

| Document | Before calculation | Calculation runs when | On a result | Rules |
|---|---|---|---|---|
| Declaration | Structure house rent allowance, annual and monthly relief set to 0 | Monthly rent is non-zero | total exemption = prior total + annual relief, at the total's precision; the three fields written at their own precisions | [H-PAY-RUN-TAX-050](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-050) |
| Proof | Monthly relief, monthly rent and eligible total set to 0 | Rent paid is non-zero | exemption = prior exemption + eligible relief; the three fields written at their own precisions | [H-PAY-RUN-TAX-051](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-051) |

With no regional provider, or an empty result, the fields stay 0 and totals are unchanged ([H-PAY-RUN-TAX-050](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-050), [H-PAY-RUN-TAX-051](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-051)). [India]

### PAY-R-422 Periods covered by one assignment [India]

Each preview amount is multiplied by a factor for the assignment's frequency over its date range ([H-PAY-RUN-TAX-054](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-054)):

| Frequency | Factor |
|---|---|
| Daily | end - start + 1 |
| Weekly | floor(days / 7) |
| Fortnightly | floor(days / 14) |
| Monthly | (year difference x 12) + month difference + 1, day numbers ignored |
| Bimonthly | the monthly count / 2, not rounded down |

Another frequency has no factor ([H-PAY-RUN-TAX-054](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-054)). Design decision: refuse it with a message, because the source returns no value. [India]

### PAY-R-423 Overlapping rent on proofs [India]

After the date checks of PAY-R-331 and only when rent is paid, the system must search submitted proofs of the same employee and period for a rental start or end date inside the new interval, ends included, and refuse naming the first one found. The current document is not excluded by name and the order of matches is not defined. This check runs before the one-proof-per-period check, so it decides which message the user sees ([H-PAY-RUN-TAX-057](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-057)). Design decision: detect any overlapping interval, including an enclosing one, and exclude the document itself. [India]

### Income tax on the slip

These add to PAY-R-303 to PAY-R-312.

### PAY-R-424 Inputs of the annual calculation

The annual calculation needs a tax component, a payroll period and a salary structure. In order ([H-PAY-RUN-TAX-527](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-527)):

1. When the slip ends on or after the period end, switch to submitted proofs before computing exemptions. In every case, not only at period end, unclaimed taxable benefits are set to zero ([H-PAY-SLIP-319](/kb/rules/h-pay-slip-3/#h-pay-slip-319), [H-PAY-SLIP-322](/kb/rules/h-pay-slip-3/#h-pay-slip-322)).
2. Sum taxable non-flexible earnings of the employee's submitted slips whose two dates lie between the period start and this slip's start, inclusive. Add assignment opening earnings only for an assignment starting on or after the period start. When the slab allows exemptions, deduct non-flexible exempt deductions of the same range.
3. Keep the prior, current and projected structured amounts as they were before exemptions, by adding back their exempt deductions.
4. future structured = full-cycle structured taxable pay x (remaining periods rounded to the nearest whole, ties to even, minus 1). Current structured and supplemental pay use payment-day values, including future recurring supplements and permitted deductions.
5. total taxable = prior + current + future structured + supplements + other income (submitted records of the employee, period and company, else 0) + unclaimed benefits - exemptions.
6. structured basis = total taxable - current additions marked for immediate tax.

Offsets by exempt deductions need the slab's permission. A recurring projection needs a non-zero current additional amount and the recurring flag ([H-PAY-RUN-TAX-527](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-527)).

### PAY-R-425 Tax already withheld

prior withholding = sum of non-flexible variable tax rows of the component on the employee's submitted slips with both dates between the period start and the current slip start, inclusive, plus the assignment's opening tax when the assignment starts on or after the period start. Missing values are 0. Company, pay run and total-exclusion flags are not filtered. When no component is supplied, all qualifying components are summed ([H-PAY-RUN-TAX-528](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-528)).

### PAY-R-426 Splitting a row into structured and extra income

- Only taxable earnings count. In the full-cycle pass a row uses its default amount, unless it has an additional amount, in which case it uses the row amount; empty earning amounts are 0 ([H-PAY-RUN-TAX-583](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-583)).
- Permitted exempt deductions use the row amount in the full-cycle pass. In the payment-day pass both earnings and deductions use PAY-R-415 ([H-PAY-RUN-TAX-583](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-583)).
- structured part of a row = amount - additional amount. Structured income is structured earnings minus structured exempt deductions; extra income is taxable supplements minus exempt supplements, including future recurring ones ([H-PAY-RUN-TAX-583](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-583)).
- Only current taxable additions marked for full tax go into the immediate-tax total. The exemption subtotal adds each structured deduction as a number ([H-PAY-RUN-TAX-583](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-583)).

### PAY-R-427 Projecting a recurring supplement

The end of the projection is the relieving date if there is one, else the supplement's end date (today when missing), capped at the period end. n = year difference x 12 + end month - slip start month; when n is positive and the two month numbers are equal, subtract 1. Project n x the original full monthly supplement when n is positive, even in the payment-day pass; otherwise 0. This applies only to a recurring row with a non-zero current additional amount ([H-PAY-RUN-TAX-584](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-584)).

### PAY-R-428 Spreading annual tax

This adds to PAY-R-310 ([H-PAY-RUN-TAX-529](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-529)).

- Annual structured tax is computed with the slip's actual evaluation data; tax and charges are zero up to the relief limit.
- The remaining-period factor runs from the slip start to the earlier of relief and period end (PAY-R-304).
- With a manual override the override amount is the current structured amount and the share is 1.
- Otherwise the payment-day flag is read from the first matching deduction row without a supplement, else from the component. share = numeric payment days / integer working days only when that flag is set and integer working days are not zero; else 1.
- Without an override, current structured tax = (annual structured tax - prior withholding) / (remaining periods - 1 + share) when the divisor is above 0, else 0.

### PAY-R-429 Immediate tax and the stored tax figures

- When there is a non-zero full-tax addition, difference = tax on the whole basis - annual structured tax; else 0. The difference is not added under a manual override, although the recalculation still runs ([H-PAY-RUN-TAX-530](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-530)).
- current tax = max(0, current structured amount + applicable difference). weighted tax = current tax x share ([H-PAY-RUN-TAX-530](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-530)).
- Per component the system must keep prior tax, annual tax, current structured tax, immediate additional tax, current tax and weighted tax, without precision rounding ([H-PAY-RUN-TAX-530](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-530)).

### PAY-R-430 Processing the first linked tax supplement

This adds to PAY-R-311 ([H-PAY-RUN-TAX-588](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-588)).

1. Look for the first variable deduction row linked to an additional pay record. This check runs even when the annual calculation could not. Read the record without a status filter and take its amount and the row's component.
2. If it overwrites: compute the tax figures for that component with the override and stop. The deduction row is not rewritten and no other tax component is processed.
3. If it does not: remove the row and continue with the selected components.
4. For each selected component keep a figures entry. Without a payroll period, report invalid dates and skip the calculation. Otherwise compute per PAY-R-425, PAY-R-428 and PAY-R-429 and update the deduction row (PAY-R-416).

Only the first matching record can override ([H-PAY-RUN-TAX-588](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-588)). Design decision: refuse a missing linked record or a missing payroll period on the override path with a clear message; the source fails with an internal error.

### PAY-R-431 Annual non-taxable earnings

With a payroll period and a requested breakdown ([H-PAY-RUN-TAX-607](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-607)):

non-taxable = A + B + C + D, where

- A and B are, separately, the sum of amounts and the sum of additional amounts of non-flexible non-taxable earning rows on submitted slips with both dates between the period start and the current start, inclusive. A row with both contributes to both. Company and total exclusion are not checked.
- C is, per current non-taxable row, its additional amount alone when non-zero (plus its future projection when linked and recurring), else its amount.
- D is the sum of non-taxable earnings without supplement links on a copy of the slip recalculated with paid days equal to working days, multiplied by (ceiling of remaining periods - 1). There is no floor.

Empty sums are 0.

### PAY-R-432 Annual pre-tax deductions

Only for a slip with a period and a slab permitting exemptions ([H-PAY-RUN-TAX-608](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-608)):

total = prior + current + future, where prior is the sum of non-flexible exempt deduction amounts on submitted slips with both dates between the period start and the current start, inclusive; current is every exempt deduction on this slip; and future is computed per exempt deduction of the structure:

- fixed amount: amount x (ceiling of remaining periods - 1);
- formula mode: evaluate the row once for each offset from 1 up to but excluding that ceiling, on a fresh copy of the context with the shifted start, end and posting date, taking 0 when the condition fails.

| Frequency | Date shift per offset |
|---|---|
| Monthly | start, end and posting date each moved by the offset in calendar months |
| Weekly | start and end moved by 6 days x offset; posting date = shifted start |
| Fortnightly | start and end moved by 13 days x offset; posting date = shifted start |
| Bimonthly | no shift; posting date = start |
| Daily | fails on the first offset |

- Refusals: unknown name, syntax error or other formula failure; a daily slip that needs a formula projection ([H-PAY-RUN-TAX-608](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-608)).

### PAY-R-433 Annual taxable amount kept for the breakdown and reports

This completes PAY-R-312 ([H-PAY-RUN-TAX-609](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-609)). No breakdown is made without a payroll period. Otherwise:

1. Zero the standard exemption, declaration and pre-tax fields.
2. With an exemption-permitting slab, set the standard field and compute pre-tax deductions (PAY-R-432).
3. With any attached slab, declaration = total exemption of PAY-R-307 - the populated standard field. When personal exemptions are off, a standard amount therefore appears in the declaration field.
4. cost to company = structured prior, current and projected amounts before exemptions + current supplemental income + unclaimed taxable benefits + annual non-taxable earnings. It is 0 when prior taxable earnings were never computed.
5. annual taxable = cost to company + other income - non-taxable - pre-tax deductions - declaration - standard, with no rounding and no floor.

### PAY-R-434 Tax paid and outstanding

When a breakdown is requested for a slip with a period: paid to date = sum over variable tax components of prior tax plus current payment-day tax (0 when there are none). Only when both annual and current structured tax were computed: future tax = annual structured tax + immediate additional tax (0 if none) - paid to date; total tax = paid to date + future tax; current month tax = the slip's payment-day tax (0 if none), not added again. Otherwise those fields are left untouched. Future tax can be negative ([H-PAY-RUN-TAX-610](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-610)).

### PAY-R-435 Year and month balances on validation

After net pay the system must store year-to-date and month-to-date figures as in PAY-R-152, with these points: each is the numeric historical sum (or 0) plus the current slip amount; no company or currency restriction applies and no exchange conversion is made; a payroll period takes precedence over the fiscal year ([H-PAY-RUN-TAX-611](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-611)). Refusal: no fiscal year for the slip start when the fallback is needed, naming the date ([H-PAY-RUN-TAX-611](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-611)). Design decision: hold balances in one currency (company currency) or per currency, so that unlike currencies are never added.

### Flexible benefits

### PAY-R-436 Selecting periodic benefit rows

This adds to PAY-R-142 and PAY-R-143 ([H-PAY-RUN-TAX-532](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-532)).

- The pass runs after additional pay and stops without a payroll period or without a source (submitted application, or the assignment when applications are optional).
- It takes the source's rows whose component is flagged both flexible and accrual. Disabled components are not excluded, rows are not deduplicated and no order is set.
- Ledger totals are filtered by employee, component, period and type, not by company or date.
- The calculated amount and the accrual flag are written back to the row before staging.
- Refusal: none is defined for zero whole working days on a payment-day component; the division fails. Design decision: refuse with a message.

### PAY-R-437 Components offered for a claim

The claim's component list must be built as follows:

1. The employee and date must be present and the effective assignment found. The supplied company is passed through without a default. Take the first company payroll period containing the date; if none exists the source logs an error and offers nothing ([H-PAY-RUN-TAX-554](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-554)).
2. Use the rows of the submitted benefit application of the employee and period. Without one, offer nothing when applications are mandatory, else use the benefit rows of the assignment ([H-PAY-RUN-TAX-555](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-555)).
3. Offer only components whose payout method is accrue-and-claim or claim-for-full-amount. Enabled status, flexibility and accrual flags are not filtered; duplicates and order are kept as returned; search text and paging are ignored ([H-PAY-RUN-TAX-556](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-556)).

Setting: benefit application mandatory, default off ([H-PAY-RUN-TAX-555](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-555)). Design decision: validate the same eligibility on the server when the claim is saved.

### PAY-R-438 Writing benefit ledger entries

On slip submission each staged movement must be inserted at once, with the normal create permission, link checks and validation. Refusals: create permission missing; invalid link; component missing or not an earning; negative yearly benefit; negative amount (zero is allowed for both). Any failure stops processing of the later components ([H-PAY-RUN-TAX-558](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-558)). The whole submission must then fail together, as PAY-R-160 requires. Because no role is granted create on the ledger, the create-permission refusal describes the source only: under the design decision of PAY-R-342 the new system writes these rows itself ([H-PAY-RUN-TAX-283](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-283)).

### Loans through payroll

These add to PAY-R-145 and PAY-R-146.

### PAY-R-439 Accrual when the slip is loaded

With lending installed, the initial loader clears any loan rows, finds the employee's submitted loans of the slip company flagged for salary repayment and not Closed, and for each term loan processes interest up to the slip end: when the lending module has a demand record type it runs the general accrual and then demand processing, else only the term loan accrual. This is reached even when no structure was found. Validating a slip that already has earnings or deductions does not run the loader ([H-PAY-RUN-TAX-544](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-544)).

### PAY-R-440 Loan rows and totals

With lending installed, each calculation resets the repayment, principal and interest totals. Rows are loaded only when the slip has none: loans with a payable amount at slip end, each with interest, principal and accounts. Every row's payable amount is recomputed at slip end. Totals are the separate sums of total payment, interest and principal as they stand on the rows. Refusal: a total payment above the payable amount, compared without rounding, naming row, loan, proposed and payable amounts ([H-PAY-RUN-TAX-545](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-545)). Lowering a row's total payment does not recompute its interest and principal ([H-PAY-RUN-TAX-545](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-545)). Design decision: recompute the split when the total is edited.

### PAY-R-441 Repayment creation and posting

On submission each row with a non-zero payment must create, save and submit a normal repayment with employee, company, product, loan, interest, principal and total, using the slip posting date, the slip end as value date, and the run's payable account (company default without a run). Its id is stored on the row; cancelling the slip cancels each linked repayment ([H-PAY-RUN-TAX-546](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-546)).

- With employee-wise payroll accounting off, the party requirement is waived for the submission and restored afterwards ([H-PAY-RUN-TAX-546](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-546)).
- Posting, when loan accounting is on: debit payroll payable separately for principal and for interest, each only when positive at currency precision (2 by default); credit principal to the loan account and interest to interest receivable. The employee is the party on the credit, and on the debit only with employee accounting ([H-PAY-RUN-TAX-547](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-547)).
- Reversal: reverse the repayment voucher dated today ([H-PAY-RUN-TAX-547](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-547)).
- Refusal: positive interest with no interest receivable account ([H-PAY-RUN-TAX-547](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-547)).

### Slip delivery

These add to PAY-R-163 and PAY-R-161.

### PAY-R-442 Preparing and queueing a slip email

1. Address the preferred email of the employee. Default subject names the period; default message announces the attachment. A configured template replaces both, rendered with slip fields ([H-PAY-RUN-TAX-518](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-518)).
2. With encryption on, fill the password policy from employee fields, showing dates and date-times in the system format. The policy hint is added only to the default message. The password is built even when the employee has no email, so an unfillable policy fails then too ([H-PAY-RUN-TAX-518](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-518)).
3. With an address, attach the slip print, named after the document, with the password if any; use the configured sender; reference the slip; hold until the posting date when it is in the future; queue asynchronously (300-second limit). Without an address, warn and skip ([H-PAY-RUN-TAX-519](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-519)).

Settings: email template, encrypt slip attachments, password policy, sender email ([H-PAY-RUN-TAX-518](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-518), [H-PAY-RUN-TAX-519](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-519)).

### PAY-R-443 Removing queued email

On cancellation or deletion of a slip the system must delete only unsent mail (status Not Sent) that references exactly that slip, removing recipients before the queue entries ([H-PAY-RUN-TAX-520](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-520)). On deletion the last sequence number is reclaimed only for the default naming series; a custom series skips this ([H-PAY-RUN-TAX-520](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-520)).

### Tax computation report figures

These add to PAY-R-362.

### PAY-R-444 Component exemptions from previews

When the slab allows exemptions, the report must add, for each preview, every earning that is not tax applicable and every deduction marked exempt into a figure per component, then set the total exemption to the sum of actual and future figures. Missing values count 0. Rows excluded from totals are not filtered and component master membership is not rechecked ([H-PAY-RUN-TAX-203](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-203)).

### PAY-R-445 Total taxable amount

1. Take the latest submitted slip of the period by start date if it ends exactly on the period end; else the first preview.
2. If its annual taxable amount is non-zero: total = annual taxable + declaration + standard exemption + pre-tax deductions - the report's total exemption. Store it unrounded; it may be negative.
3. Otherwise 0. Other income is not added again, because the slip figure already includes it.

([H-PAY-RUN-TAX-207](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-207))

### PAY-R-446 Tax already deducted

Use enabled deduction components marked income tax or variable on taxable salary; if there are none, omit the column, and payable tax then equals applicable tax. Otherwise sum their raw row amounts on submitted slips inside the period per employee and add the opening tax deducted, but only for employees with such a sum. No company or total-exclusion filter applies, and an existing value is kept ([H-PAY-RUN-TAX-210](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-210)). Design decision: add the opening amount for every employee and convert to one currency.

### PAY-R-447 Loading a slab for a report

An empty slab reference gives zero tax and charges. A named slab that does not exist, or a failure while building the slip context, must stop the report with that error; it does not fall back to zero ([H-PAY-RUN-TAX-564](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-564)).

## Do not copy without a decision

| Behaviour | Why doubtful | Rules |
|---|---|---|
| Positive gratuity band end below the start passes entry | Late, confusing refusal | [H-PAY-RUN-TAX-084](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-084) |
| Leading and trailing hyphens silently removed from the password policy | Changes the user's text | [H-PAY-RUN-TAX-080](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-080) |
| Overlap search misses an enclosing rent interval and does not exclude the document itself | Overlaps pass; a document can match itself | [H-PAY-RUN-TAX-057](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-057) |
| Twice-monthly housing factor may be a half; unknown frequency returns nothing | Odd factor; failure | [H-PAY-RUN-TAX-054](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-054) |
| Holiday rows counted without removing duplicate dates | A date can be subtracted twice | [H-PAY-RUN-TAX-074](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-074), [H-PAY-RUN-TAX-228](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-228) |
| Non-taxable history adds amounts and additional amounts | Possible double count | [H-PAY-RUN-TAX-607](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-607) |
| Future periods use the ceiling for non-taxable and deductions but nearest whole for pay, with no floor | Inconsistent annual figures; use one count | [H-PAY-RUN-TAX-607](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-607), [H-PAY-RUN-TAX-608](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-608) |
| Weekly and fortnightly formula projection steps 6 and 13 days | Not a full cycle | [H-PAY-RUN-TAX-608](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-608) |
| Daily formula projection fails | Crash | [H-PAY-RUN-TAX-608](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-608) |
| Manual tax override skips the missing-period warning | Internal error | [H-PAY-RUN-TAX-588](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-588) |
| Benefit rows from disabled or duplicate entries accrue; no zero-day guard | Over-accrual or crash | [H-PAY-RUN-TAX-532](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-532) |
| Claim choices ignore enabled state and search text | Disabled items offered | [H-PAY-RUN-TAX-556](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-556) |
| Party waiver is not reset if repayment submission fails | State leaks to later work | [H-PAY-RUN-TAX-546](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-546) |
| Loan interest and principal totals ignore an edited payment | Totals disagree | [H-PAY-RUN-TAX-545](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-545) |
| Leave expiry entries picked without sorting | Result can vary | [H-PAY-RUN-TAX-580](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-580) |
| Report taxable amount is zero for an employee with no closing slip and no preview | Earlier slips ignored | [H-PAY-RUN-TAX-207](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-207) |
| Opening tax lost in the report when no deduction matches; foreign-currency rows unconverted | Understated or mixed totals | [H-PAY-RUN-TAX-210](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-210) |

## Open questions

1. PAY-R-146 says the repayment posting date is the slip end. The rules say the slip posting date is passed and the slip end is the value date, and that the lending module then replaces the posting date with the current time ([H-PAY-RUN-TAX-546](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-546), [H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271)). Which date should the ledger carry?
2. Is a missing holiday calendar refused when holidays are included in working days? One rule states the refusal for the excluded case; another resolves holidays in both cases ([H-PAY-RUN-TAX-516](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-516), [H-PAY-RUN-TAX-523](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-523)).
3. Is the whole-period working-day count needed? No caller was found ([H-PAY-RUN-TAX-074](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-074)).
4. Should the first linked tax supplement be read when it is cancelled or a draft? No status filter is applied ([H-PAY-RUN-TAX-588](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-588)).
5. Should the loan accrual run when a slip is loaded with no structure ([H-PAY-RUN-TAX-544](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-544))?

## Traceability

| Requirement | Rules | Test hint |
|---|---|---|
| PAY-R-401 | [H-PAY-RUN-TAX-016](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-016) | Change the date; rows and currency are replaced |
| PAY-R-402 | [H-PAY-RUN-TAX-026](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-026) | Clear the component; eligible and claimed amounts are cleared |
| PAY-R-403 | [H-PAY-RUN-TAX-037](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-037), [H-PAY-RUN-TAX-043](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-043) | Retention bonus without company warns |
| PAY-R-404 | [H-PAY-RUN-TAX-060](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-060) | Declaration without company asks for it |
| PAY-R-405 | [H-PAY-RUN-TAX-080](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-080) | "a  -b-" is saved as "a-b" |
| PAY-R-406 | [H-PAY-RUN-TAX-084](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-084) | Second band starts at the first band end |
| PAY-R-407 | [H-PAY-RUN-TAX-100](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-100) | Payroll-paid gratuity offers no payment draft |
| PAY-R-408 | [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230) | Sum above maximum by 0.004 passes the benefit check |
| PAY-R-409 | [H-PAY-RUN-TAX-232](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-232), [H-PAY-RUN-TAX-233](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-233) | 2.5 at precision 0: banker 2, commercial 3 |
| PAY-R-410 | [H-PAY-RUN-TAX-228](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-228) | No calendar gives no holidays in the run check |
| PAY-R-411 | [H-PAY-RUN-TAX-523](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-523), [H-PAY-RUN-TAX-516](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-516) | Holidays exceeding the period are refused |
| PAY-R-412 | [H-PAY-RUN-TAX-524](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-524) | Matching reversed days are added after a zero result |
| PAY-R-413 | [H-PAY-RUN-TAX-074](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-074) | Half holiday subtracts 1 in the period count |
| PAY-R-414 | [H-PAY-RUN-TAX-606](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-606) | No hours gives wage 0 |
| PAY-R-415 | [H-PAY-RUN-TAX-585](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-585) | Row with no link and no default is not prorated |
| PAY-R-416 | [H-PAY-RUN-TAX-591](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-591) | Overwrite 1,200 over default 1,000 gives incremental 200 |
| PAY-R-417 | [H-PAY-RUN-TAX-522](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-522) | Unrelated user is refused; display off leaves no rows |
| PAY-R-418 | [H-PAY-RUN-TAX-578](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-578) | Allocation ending before slip end is left out for new leave |
| PAY-R-419 | [H-PAY-RUN-TAX-579](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-579) | Half day inside a clipped application subtracts 0.5 |
| PAY-R-420 | [H-PAY-RUN-TAX-580](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-580) | Unused carry disappears after its expiry day |
| PAY-R-421 | [H-PAY-RUN-TAX-050](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-050), [H-PAY-RUN-TAX-051](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-051) | No rent leaves housing fields zero |
| PAY-R-422 | [H-PAY-RUN-TAX-054](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-054) | 20 days weekly gives factor 2 |
| PAY-R-423 | [H-PAY-RUN-TAX-057](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-057) | Proof starting inside another is refused |
| PAY-R-424 | [H-PAY-RUN-TAX-527](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-527) | Slip at period end uses proofs |
| PAY-R-425 | [H-PAY-RUN-TAX-528](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-528) | Opening tax ignored for an earlier assignment |
| PAY-R-426 | [H-PAY-RUN-TAX-583](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-583) | Full-tax bonus enters immediate total |
| PAY-R-427 | [H-PAY-RUN-TAX-584](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-584) | Same month number subtracts one |
| PAY-R-428 | [H-PAY-RUN-TAX-529](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-529) | Zero working days uses share 1 |
| PAY-R-429 | [H-PAY-RUN-TAX-530](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-530) | Negative structured share plus no bonus gives 0 |
| PAY-R-430 | [H-PAY-RUN-TAX-588](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-588) | Overwriting supplement leaves other tax components alone |
| PAY-R-431 | [H-PAY-RUN-TAX-607](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-607) | Prior row with amount and additional counts both |
| PAY-R-432 | [H-PAY-RUN-TAX-608](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-608) | Fixed deduction with 1 period left projects 0 |
| PAY-R-433 | [H-PAY-RUN-TAX-609](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-609) | Exemptions off: standard amount shows as declaration |
| PAY-R-434 | [H-PAY-RUN-TAX-610](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-610) | No tax components: paid to date 0 |
| PAY-R-435 | [H-PAY-RUN-TAX-611](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-611) | Missing fiscal year is refused |
| PAY-R-436 | [H-PAY-RUN-TAX-532](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-532) | Component listed twice is processed twice |
| PAY-R-437 | [H-PAY-RUN-TAX-554](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-554), [H-PAY-RUN-TAX-555](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-555), [H-PAY-RUN-TAX-556](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-556) | Mandatory application with none offers nothing |
| PAY-R-438 | [H-PAY-RUN-TAX-558](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-558) | Negative amount is refused |
| PAY-R-439 | [H-PAY-RUN-TAX-544](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-544) | Closed loan is not accrued |
| PAY-R-440 | [H-PAY-RUN-TAX-545](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-545) | Payment 0.01 above payable is refused |
| PAY-R-441 | [H-PAY-RUN-TAX-546](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-546), [H-PAY-RUN-TAX-547](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-547) | Zero interest needs no interest account |
| PAY-R-442 | [H-PAY-RUN-TAX-518](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-518), [H-PAY-RUN-TAX-519](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-519) | No email address: warning, nothing queued |
| PAY-R-443 | [H-PAY-RUN-TAX-520](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-520) | Sent mail survives cancellation |
| PAY-R-444 | [H-PAY-RUN-TAX-203](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-203) | Non-taxable earning adds to total exemption |
| PAY-R-445 | [H-PAY-RUN-TAX-207](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-207) | No closing slip uses the first preview |
| PAY-R-446 | [H-PAY-RUN-TAX-210](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-210) | No qualifying component: no column |
| PAY-R-447 | [H-PAY-RUN-TAX-564](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-564) | Unknown slab name stops the report |
