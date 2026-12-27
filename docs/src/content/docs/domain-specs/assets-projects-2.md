---
title: "Fixed assets and projects (part 2)"
description: "Depreciation schedules, calculation methods, income tax books, shifts and booking."
sidebar:
  order: 111
---

Part 2 covers how depreciation is planned and booked. Terms (carrying value, finance book) are defined in part 1.

## Requirements: depreciation schedules

### AST-R-030 One schedule per asset and book
There must be at most one non-cancelled schedule per asset and book (one with no book when the book is unnamed); a second is refused. A schedule is generated when it has no book index, and saved shift-based drafts are regenerated. ([E-ASSETS-155](/kb/rules/e-assets-2/#e-assets-155)) A new schedule copies from the book: asset name, opening figures (default 0), net amount, book identity and index, method, count, frequency, rate, carrying value, residual, daily and shift flags, and starts as Draft. ([E-ASSETS-160](/kb/rules/e-assets-2/#e-assets-160))

### AST-R-031 Activation, cancellation and batch lifecycle
A schedule becomes Active only when its asset is submitted and calculates depreciation. ([E-ASSETS-158](/kb/rules/e-assets-2/#e-assets-158)) Asset submission activates each book's draft; asset cancellation cancels each active schedule; books without a match are skipped. ([E-ASSETS-162](/kb/rules/e-assets-2/#e-assets-162)) Cancelling a schedule requires that the asset is not submitted (whatever its status) and no linked draft journal, and cancels each linked journal; a replacement cancels the old schedule while keeping its journals. ([E-ASSETS-159](/kb/rules/e-assets-2/#e-assets-159))

### AST-R-032 Manual schedules
For the Manual method, unless rescheduled, every row (booked ones too) must have a positive amount and a date on or after availability. ([E-ASSETS-156](/kb/rules/e-assets-2/#e-assets-156)) The sum of unbooked rows must equal carrying value less residual, both rounded to carrying precision; then accumulated amounts are recomputed. ([E-ASSETS-157](/kb/rules/e-assets-2/#e-assets-157)) ([E-ASSETS-156](/kb/rules/e-assets-2/#e-assets-156))

- Only Manual schedules let a user edit row dates and amounts, and only shift-based schedules the row shift; other schedules' rows are not editable. ([E-ASSETS-387](/kb/rules/e-assets-4/#e-assets-387))
- Editing a manual amount recomputes every accumulated amount as opening balance plus the running sum, unrounded on entry, and an unbooked row can be booked individually by its date. ([E-ASSETS-388](/kb/rules/e-assets-4/#e-assets-388))

### AST-R-033 Rebuild keeps what is booked
A rebuild must keep the booked rows before the first unbooked row, set aside booked rows that lie after that gap, and generate from the gap, then recompute accumulated amounts. ([E-ASSETS-169](/kb/rules/e-assets-2/#e-assets-169)) A set-aside booked row replaces the calculated row of the same date; any left over are merged back and all rows sorted by date. A reused booked row computes no new charge and does not change the remaining amount. ([E-ASSETS-172](/kb/rules/e-assets-2/#e-assets-172))

### AST-R-034 Number of rows
Count = total number of depreciations − opening count, plus 1 when the first period is partial. Final boundary = availability + total × frequency months + extra life months. If it is later than start + (total − opening) periods (both by plain month addition, without keeping month ends), add floor(inclusive calendar months between them / frequency) + 1 rows, where inclusive months = year difference × 12 + month difference + 1. For declining methods with a frequency other than 12, partiality of the first period is checked again. ([E-ASSETS-173](/kb/rules/e-assets-2/#e-assets-173))

### AST-R-035 Partial first period
- Straight line and Manual: move the start back by the opening count of periods (to month end when the opening count is non-zero); used days count inclusively from availability.
- Other methods: take the start date; used days run from the day after the preceding regular date when the opening count is positive, else from availability.
- Full days = end date minus the date one frequency earlier (month end kept).
- The first period is partial only when used days are fewer than full days; share = used days / full days. Non-positive used days are refused (the start must be moved past the opening periods). ([E-ASSETS-174](/kb/rules/e-assets-2/#e-assets-174))

Any scaled charge is amount × (end − start + 1 day) / full days, where full days are those of the period ending at the original scheduled date when supplied, else at the interval end. ([E-ASSETS-175](/kb/rules/e-assets-2/#e-assets-175))

### AST-R-036 Calendar helpers
| Quantity | Definition | Rules |
|---|---|---|
| Regular date | start + index (from 0) × frequency months; a month-end start stays at month end | ([E-ASSETS-179](/kb/rules/e-assets-2/#e-assets-179)) |
| Fiscal year of a row | fiscal end initialised as the end of the fiscal year containing the depreciation start date and advanced a year each time a row's month end exceeds it; the opening value of the year is reset at each change; above index 1 the previous charge is reread from the prior stored row | ([E-ASSETS-179](/kb/rules/e-assets-2/#e-assets-179)) |
| Period day count | end of interval (start + (index − 1) periods, advanced one period) and its start (month-end starts: both month ends, lower end plus one day); days = upper − lower + 1. Fiscal year days count both ends | ([E-ASSETS-185](/kb/rules/e-assets-2/#e-assets-185)) |
| Company fiscal dates | the asset company's fiscal year; if none, the current fiscal start shifted by floor((inclusive months − 1) / 12) whole years, ending a day before the next anniversary | ([E-ASSETS-186](/kb/rules/e-assets-2/#e-assets-186)) |
| Month opening | a date equal to the first of its month | ([E-ASSETS-168](/kb/rules/e-assets-2/#e-assets-168)) |
| Fractional months | whole periods counted back from the day after the end while not before the start, plus days since start / days back one more period, all × frequency | ([E-ASSETS-187](/kb/rules/e-assets-2/#e-assets-187)) |

### AST-R-037 Remaining life
Pending months = total count × frequency + extra life − months covered by the booked prefix − months covered by later booked rows. A later booked row covers one full frequency when it falls on a regular month offset and it and the previous date are consecutive regular dates; otherwise fractional months from the day after the preceding row. ([E-ASSETS-176](/kb/rules/e-assets-2/#e-assets-176))

Booked prefix coverage: from the last retained date, or the regular date at index −1 when the opening count is positive, else zero. The starting day is the day after the regular date at index (−opening count − 1). If that is exactly availability, the opening count is non-zero and the method is linear or manual without daily or shift, use complete months = inclusive month difference − 1 + frequency from the regular date at index −opening count; otherwise fractional months from the later of the starting day and availability. ([E-ASSETS-177](/kb/rules/e-assets-2/#e-assets-177))

Pending years = pending months / 12. With the total-days setting on, pending days = final boundary − last booked date − 1 day, or final boundary − availability without a booked date. ([E-ASSETS-178](/kb/rules/e-assets-2/#e-assets-178))

### AST-R-038 Generation loop
Initialise the pending value and the year's opening value from the book's carrying value; then for each row from the gap to the final count: refresh the fiscal year, reuse a booked date if one exists, calculate the charge (linear function for Straight Line and Manual, declining function otherwise); if the row date is at or beyond a disposal date apply the disposal stub and stop; else apply first-row proration, or last-row proration on a pro rata schedule; the loop also ends early once rows are being skipped. ([E-ASSETS-170](/kb/rules/e-assets-2/#e-assets-170))

- Inputs are derived before any row in this order: pending months, number of periods (which fixes the final date and the partial first period), the proration recheck for declining methods with a frequency other than 12, then the daily divisor. ([E-ASSETS-422](/kb/rules/e-assets-4/#e-assets-422))

### AST-R-039 Straight line and manual charge
Depreciable value = book carrying value − residual. Shift weighting is used if the schedule is shift based, else daily calculation if flagged, else charge = depreciable value / (pending months / frequency), without intermediate rounding. ([E-ASSETS-188](/kb/rules/e-assets-2/#e-assets-188))

Daily: daily amount = depreciable value / pending days (total-days setting on), or depreciable value / pending years / days in the current fiscal year (off); row charge = daily amount × days in the row's period. ([E-ASSETS-189](/kb/rules/e-assets-2/#e-assets-189))

### AST-R-040 Declining-balance charge
For non-daily declining methods the charge is computed once per fiscal year, when the fiscal start changes: charge = pending value × rate / 100 × frequency / 12; later rows of the year reuse it; from the third row on the reused figure is the preceding stored row's charge, and the second row repeats the full unprorated charge, not the prorated first one. ([E-ASSETS-191](/kb/rules/e-assets-2/#e-assets-191)) Daily: at each new fiscal year, annual amount = pending value × rate / 100; row charge = annual amount / days in the fiscal year × days in the period. ([E-ASSETS-192](/kb/rules/e-assets-2/#e-assets-192))

### AST-R-041 First row, last row
First row: only when the first period is partial, charge = ordinary charge × used days / full days; this applies with no opening balance unless the tax override applies, and with an opening balance (from a modified availability date) even under the override. A rounded result that is not positive (net precision) is refused: cost too small for the number of cycles. ([E-ASSETS-181](/kb/rules/e-assets-2/#e-assets-181))

Last row (when the first period is partial): without extra life, final boundary = availability + (index + opening count) × frequency months (month end kept). With an opening balance the charge is prorated from the scheduled date to the boundary; without one, the first stored charge is subtracted from the ordinary charge (only without extra life). With extra life the boundary is the one computed when the rows were counted. The row is dated by the boundary. ([E-ASSETS-182](/kb/rules/e-assets-2/#e-assets-182))

### AST-R-042 Rounding, residual correction and accumulation
For each row: round the charge at net precision and stop if zero; subtract it and round the pending value at net precision; on the final row if the pending value does not equal the residual, or on any row that undershoots it, set charge = round(charge + (rounded pending − residual)) at carrying precision and skip later rows; append only if positive; always merge the remaining booked rows. ([E-ASSETS-171](/kb/rules/e-assets-2/#e-assets-171)) Stored accumulated amount = round(opening + sum of charges through the row), with the running sum kept unrounded. ([E-ASSETS-184](/kb/rules/e-assets-2/#e-assets-184))

- The correction runs after the charge has been taken off the pending value and after first or last row proration, for every method; the pending value is not restated afterwards. The disposal row and reused booked rows never pass through it. The corrected charge uses the precision of the schedule's carrying value, the rest of the arithmetic that of the net purchase amount. ([E-ASSETS-423](/kb/rules/e-assets-4/#e-assets-423))

### AST-R-043 Disposal stub
The stub starts after the last retained or generated row, else at the modified availability date. Remaining = pending value − residual. In a final partial interval, apply the last-date adjustment and take remaining × min(used days, interval days) / interval days; otherwise prorate the ordinary charge to the disposal date over the original period length. Cap at remaining, round at net precision, append only if positive, dated on the disposal date. ([E-ASSETS-180](/kb/rules/e-assets-2/#e-assets-180))

### AST-R-044 Replacing a live schedule
A change of value, life or disposal must replace the schedule, never edit it: for each book find the current schedule; during disposal skip books at or below residual; copy a submitted schedule (or reuse the draft, or create one), refresh the rate, regenerate (to the disposal date if any), attach a note and mark it rescheduled; cancel the old one keeping its journals; submit the new one. ([E-ASSETS-163](/kb/rules/e-assets-2/#e-assets-163)) For declining methods a typed rate is kept: flagged rates are typed; otherwise the rate is classified against the earliest schedule (by creation, cancelled included) for that asset and book (no history means derived), and a derived rate is recalculated, rounded at book rate precision, and written to book and schedule. ([E-ASSETS-164](/kb/rules/e-assets-2/#e-assets-164)) A temporary unsaved projection of an active schedule, with optional replacement rows and disposal date, must be available; it is refused without an active schedule. ([E-ASSETS-165](/kb/rules/e-assets-2/#e-assets-165)) Public reading of a schedule needs asset read and returns the one non-cancelled schedule of the asset and book. ([E-ASSETS-167](/kb/rules/e-assets-2/#e-assets-167)) The source also has a draft-creation helper whose arguments do not match; do not copy it. ([E-ASSETS-161](/kb/rules/e-assets-2/#e-assets-161))

## Requirements: income tax books [India]

### AST-R-045 Annual written-down-value charge for tax books [India]
For a company in India with the India compliance override, a book flagged for income tax must be computed as follows (other books use the ordinary declining calculation): ([E-ASSETS-193](/kb/rules/e-assets-2/#e-assets-193))

1. Days of use in the first fiscal year = availability to the day after fiscal end (no company filter on the fiscal year).
2. If at most 180 days, halve the rate.
3. Annual frequency: before the next fiscal year, charge = net amount × adjusted rate / 100; later, charge = year's opening value × original rate / 100.
4. With daily proration in a leap posting year, multiply later charges by 366 / 365. A leap year divides by 4, except centuries not divisible by 400.

See part 5 for how this differs from the research.

### AST-R-046 Monthly tax charge [India]
For monthly frequency: basis = net amount and (possibly halved) rate before the next fiscal start, then the year's opening value and original rate; amount = basis × rate / 100 × fraction. With daily proration the fraction = days since the previous scheduled date (day before availability for the first row) / days of initial use, and later / 365. Otherwise the fraction is 1 / inclusive months from availability to fiscal end, later 1/12. A tax book with a frequency other than monthly or annual is refused. ([E-ASSETS-194](/kb/rules/e-assets-2/#e-assets-194))

## Requirements: shift-based depreciation

### AST-R-047 Shift factors
A shift factor must be positive and only one may be the default (the sole default can be edited). ([E-ASSETS-245](/kb/rules/e-assets-3/#e-assets-245)) A shift-to-factor map is built from all shifts, later duplicates winning. ([E-ASSETS-166](/kb/rules/e-assets-2/#e-assets-166))

### AST-R-048 Default shift on rows
Rows carry a shift only on shift-based schedules: the previous row's shift at that position, else the default factor's shift; with no default the generation is refused. ([E-ASSETS-183](/kb/rules/e-assets-2/#e-assets-183))

### AST-R-049 Weighted shift charge
Without previous rows use the ordinary linear charge. Otherwise sum the factors of unlinked rows weighted by period share (1, except a prorated first row without opening balance uses the first share and a prorated last row its complement), using the final count for a draft asset and the old length otherwise, unknown shifts counting 0 (new indices included). Charge = depreciable value / weighted sum × current row's factor (the numerator is not weighted by share). ([E-ASSETS-190](/kb/rules/e-assets-2/#e-assets-190))

### AST-R-050 Start a shift allocation
The allocation must load the active schedule of the asset and book (refused if missing or not shift based) and copy its dates, charges, accumulated amounts, journal links and shifts. ([E-ASSETS-238](/kb/rules/e-assets-2/#e-assets-238))

- On the allocation only the shift of a row can be edited (dates and amounts are locked), and only submitted assets of the company can be chosen. ([E-ASSETS-405](/kb/rules/e-assets-4/#e-assets-405))

### AST-R-051 Edit and rebalance
On each save: refresh journal links by date; refuse a change to the shift of a booked row (compared by position, reported as zero-based position); balance the factors; rebuild a temporary schedule and replace the rows. ([E-ASSETS-239](/kb/rules/e-assets-2/#e-assets-239))

- Difference = sum of proposed factors − sum of active factors (unknown shift = 0); positive reduces later rows, negative appends. ([E-ASSETS-240](/kb/rules/e-assets-2/#e-assets-240))
- Reduce: find the last new or changed row (compared with the prior save or active schedule, default −1); walking backwards strictly after it, remove rows whose factor fits the excess, else replace the row by the factor equal to its factor minus the excess, else stop. Excess left over is refused (not enough later capacity). ([E-ASSETS-241](/kb/rules/e-assets-3/#e-assets-241))
- Append: repeatedly add a row one frequency after the last (month end kept) with the largest factor not above the remaining deficit; if none fits, refuse. ([E-ASSETS-242](/kb/rules/e-assets-3/#e-assets-242))

### AST-R-052 Apply and cancel an allocation
Submission records the active schedule, copies it with the allocation rows and a note, cancels it keeping journals, submits the copy and logs. Unlike other rescheduling, this does not bypass permissions, so the user needs cancel and submit rights on schedules. ([E-ASSETS-243](/kb/rules/e-assets-3/#e-assets-243)) Cancellation restores the recorded predecessor only when the active rows equal the allocation rows in order (date, charge rounded to 2, shift, journal); otherwise it is refused (changed terms or later postings). Without a predecessor nothing changes. ([E-ASSETS-244](/kb/rules/e-assets-3/#e-assets-244))

## Requirements: booking depreciation

### AST-R-053 Automatic booking job
Daily, only when automatic booking is enabled (default on), the system must book due rows through today. ([E-ASSETS-079](/kb/rules/e-assets-1/#e-assets-079)) Due ranges: unbooked rows up to the cutoff, on submitted schedules of submitted calculating assets in status Submitted, Partially Depreciated, In Maintenance, or Fully Depreciated where that book's value still exceeds residual; grouped per schedule, newest asset first. ([E-ASSETS-081](/kb/rules/e-assets-1/#e-assets-081)) Rows dated on or before a company's frozen-until date are skipped unless that company has none, or the user is Administrator or holds the exemption role. ([E-ASSETS-082](/kb/rules/e-assets-1/#e-assets-082))

### AST-R-054 Batch isolation and failure
Each schedule range must be its own transaction: commit on success, roll back and record on failure, continue. ([E-ASSETS-080](/kb/rules/e-assets-1/#e-assets-080)) Afterwards each failed asset is marked Failed and mail goes to the configured role, else Accounts Manager, else System Manager, with asset and error-log links. ([E-ASSETS-091](/kb/rules/e-assets-1/#e-assets-091))

### AST-R-055 Range posting
For rows from index start (inclusive) to end (exclusive; blank means whole schedule) resolve accounts, cost center, series and dimensions once, post each row, continue past row failures keeping the last, reload the asset and refresh status; mark Successful only with no error, else raise the last error. In the automatic run that error rolls back the whole range, including rows that had posted. ([E-ASSETS-085](/kb/rules/e-assets-1/#e-assets-085)) Manual booking needs write on the schedule, write on the asset and submit on journals. ([E-ASSETS-084](/kb/rules/e-assets-1/#e-assets-084))

### AST-R-056 Depreciation journal
Skip rows already linked or later than the cutoff. Otherwise create a journal of type Depreciation Entry dated on the row date, for the asset company and the schedule's book, with a remark naming asset and amount, credit line first then debit, both referencing the asset; submit it unless an approval workflow applies. A journal held by a workflow links to its row only when submitted, so until then a later run treats the row as unbooked. ([E-ASSETS-086](/kb/rules/e-assets-1/#e-assets-086))

- Cost center: the asset's, else the company depreciation cost center; the series is the company's. ([E-ASSETS-083](/kb/rules/e-assets-1/#e-assets-083))
- Dimensions: copy each asset value to both lines; else apply company defaults only where mandatory (balance sheet on the credit line, profit and loss on the debit line). ([E-ASSETS-087](/kb/rules/e-assets-1/#e-assets-087))
- Accounts: if the expense account's root type is Expense, debit it and credit accumulated depreciation; if Income, the roles swap; any other root is refused. Amount = row amount. ([E-ASSETS-088](/kb/rules/e-assets-1/#e-assets-088))

| Effect | Debit | Credit | Reversal |
|---|---|---|---|
| General ledger | Depreciation expense | Accumulated depreciation | Cancel the journal; for lines on an Expense account this unlinks the row and restores carrying value ([E-ASSETS-090](/kb/rules/e-assets-1/#e-assets-090)) |

### AST-R-057 Journal write-back and cancellation
Only journal lines of type depreciation that name an asset, sit on an expense-root account and carry a debit change the asset. For calculating assets, link the first unlinked active row of the journal's book with the same date and amount (debit precision); even without a match subtract the debit from that book's (or first) carrying value; otherwise subtract from the header. Refresh status and counts. ([E-ASSETS-089](/kb/rules/e-assets-1/#e-assets-089)) Cancellation reverses this: add the debit back; clear the first matching journal link across active books and restore that book's value, falling back to the journal's book or the first. ([E-ASSETS-090](/kb/rules/e-assets-1/#e-assets-090))
