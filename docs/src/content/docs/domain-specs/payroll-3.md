---
title: "Payroll (part 3): pay runs, accounting, payment, overtime and corrections"
description: "Bulk assignment, pay runs, salary journals, bank payment, overtime pay, salary withholding, arrears and unpaid-leave reversals."
sidebar:
  order: 72
---

This is part 3 of 5 of the payroll specification. Part 1 (payroll.md) lists the parts and defines the records and terms used here.

## Scope

This part covers processing many employees together and everything that follows the slips: the pay run, the salary and employer-contribution journals, the payment draft, overtime paid through payroll, salary withholding, arrears after a backdated structure change, and reversals of unpaid leave. The calculation of one slip is in part 2.

## Requirements

### Pay run setup

### PAY-R-201 Pay run record

The system must keep a pay run that names the company, the pay frequency, the period, the currency and exchange rate, the payable account, the cost centre, and the employees covered.

| Data | Rule |
|---|---|
| Posting date | Required, default today ([H-PAY-RUN-TAX-431](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-431)) |
| Pay frequency | Monthly, Fortnightly, Bimonthly, Weekly or Daily; required unless the run is timesheet based ([H-PAY-RUN-TAX-432](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-432)) |
| Company, start date, end date | Required ([H-PAY-RUN-TAX-433](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-433), [H-PAY-RUN-TAX-441](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-441), [H-PAY-RUN-TAX-442](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-442)) |
| Filters: branch, department, designation, grade, project | Optional ([H-PAY-RUN-TAX-434](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-434), [H-PAY-RUN-TAX-435](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-435), [H-PAY-RUN-TAX-436](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-436), [H-PAY-RUN-TAX-445](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-445), [H-PAY-RUN-TAX-457](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-457)) |
| Currency, exchange rate (9 decimal places), payable account | Required ([H-PAY-RUN-TAX-451](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-451), [H-PAY-RUN-TAX-452](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-452), [H-PAY-RUN-TAX-453](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-453)) |
| Cost centre | Required, default from the company ([H-PAY-RUN-TAX-444](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-444)) |
| Payment account | Optional, filled from the chosen bank account, changeable after submission ([H-PAY-RUN-TAX-446](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-446), [H-PAY-RUN-TAX-450](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-450)) |
| Check attendance; timesheet based; tax on unsubmitted exemption proofs | Switches, all default off ([H-PAY-RUN-TAX-439](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-439), [H-PAY-RUN-TAX-440](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-440), [H-PAY-RUN-TAX-443](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-443)) |
| Employee list and count | Count is read only ([H-PAY-RUN-TAX-437](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-437), [H-PAY-RUN-TAX-438](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-438)) |
| Status | Draft, Submitted, Cancelled, Queued, Failed; read only, with an error text shown when Failed ([H-PAY-RUN-TAX-455](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-455), [H-PAY-RUN-TAX-456](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-456)) |
| Flags: slips created, slips submitted | Hidden, read only, not copied ([H-PAY-RUN-TAX-448](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-448), [H-PAY-RUN-TAX-449](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-449)) |
| Overtime stage | Empty, Create or Submit ([H-PAY-RUN-TAX-458](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-458)) |

- Calculation: employee count is the number of employee rows, set on validation. Status follows the document state (draft, submitted, cancelled) unless a status is supplied ([H-PAY-RUN-TAX-103](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-103)).
- Effects: changing frequency, company, department, grade, designation, branch, start date or project in the form clears the employee list; a company change also refreshes accounting dimensions, currency and payable account ([H-PAY-RUN-TAX-170](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-170)).
- Roles: HR Manager may create, read, write, submit, cancel and delete; no amend right is granted ([H-PAY-RUN-TAX-430](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-430)).

### PAY-R-202 Period dates of a run

The system must derive the run period from the frequency. The steps are in the table ([H-PAY-RUN-TAX-156](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-156), [H-PAY-RUN-TAX-157](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-157), [H-PAY-RUN-TAX-158](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-158)).

| Frequency | Period |
|---|---|
| Monthly or empty | First to last day of the month of the supplied date, anchored on the fiscal year: shift the fiscal year start forward by (target month minus fiscal start month) modulo 12 ([H-PAY-RUN-TAX-156](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-156), [H-PAY-RUN-TAX-157](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-157)) |
| Bimonthly | Day 1 to 15 when the day is 15 or earlier, else 16 to month end ([H-PAY-RUN-TAX-156](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-156)) |
| Weekly / Fortnightly | Given date plus 6 / 13 days ([H-PAY-RUN-TAX-156](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-156)) |
| Daily | The same day ([H-PAY-RUN-TAX-156](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-156)) |

- Changing a populated start date recalculates only the end: start plus one calendar month (monthly and bimonthly), 14, 7 or 1 days, minus one day; a month addition onto a missing day is clamped to the month end. For a bimonthly run this returns an empty end ([H-PAY-RUN-TAX-158](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-158), [H-PAY-RUN-TAX-170](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-170)).
- Refusals: for a monthly, empty or bimonthly frequency, no fiscal year for the date, naming date and company ([H-PAY-RUN-TAX-560](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-560)); unknown or mis-cased frequency fails ([H-PAY-RUN-TAX-562](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-562)). Behaviour with a missing date is defective, see part 5 ([H-PAY-RUN-TAX-559](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-559), [H-PAY-RUN-TAX-561](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-561)).
- Note: the month anchor keeps the fiscal year start's day of month, so with a mid-month fiscal year the "month start" is not day 1 ([H-PAY-RUN-TAX-157](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-157)).

### PAY-R-203 Run exchange rate

When the run currency differs from the company currency the system must fetch a rate into company currency; when equal the rate is 1 ([H-PAY-RUN-TAX-171](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-171)).

- The lookup date is today, not the posting date, and no buying or selling purpose is given ([H-PAY-RUN-TAX-597](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-597)).
- Order: (1) latest stored rate for the pair dated through today (sorted by date, then name, newest first); when stale rates are forbidden the rate date must be strictly later than today less the allowed days; a stored direct rate of zero is accepted; (2) reciprocal of the reverse pair, only if non-zero ([H-PAY-RUN-TAX-597](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-597)). (3) If the exchange service is disabled the result is 0; else, if pegged conversion is enabled, the pegged ratios are applied ([H-PAY-RUN-TAX-598](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-598)). (4) Else a six-hour cached or external provider rate; only a system user may trigger the external call, other failures give 0 with a request to enter a rate by hand ([H-PAY-RUN-TAX-599](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-599)).
- Settings: allow stale rates (default on), stale days (default 1), pegged rates (default off), service disabled (default off) ([H-PAY-RUN-TAX-597](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-597), [H-PAY-RUN-TAX-598](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-598)).
- Refusals: unknown currency; no date; non-system user needing the provider ([H-PAY-RUN-TAX-597](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-597), [H-PAY-RUN-TAX-599](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-599)).

### PAY-R-204 Select the employees of a run

The system must fill the run with eligible employees in this order.

1. Eligible structures: submitted, active, same company and currency, same timesheet mode, and the same frequency when not timesheet based. With none, the list is empty and nothing else is queried ([H-PAY-RUN-TAX-620](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-620)).
2. Eligible employees: a submitted salary structure assignment to one of those structures whose payable account equals the run payable account and whose effective date is on or before the run end (it need not be the latest assignment, and assignment currency is not compared); employee of the company, not Inactive, joined on or before the run end (or no joining date), and not relieved before the run start ([H-PAY-RUN-TAX-105](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-105)).
3. Apply branch, department, designation and grade filters and, unless the caller bypasses them, the user's record restrictions on Employee. Rows are distinct; no order is defined ([H-PAY-RUN-TAX-106](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-106), [H-PAY-RUN-TAX-107](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-107)).
4. Remove anyone with a submitted slip for exactly the same start and end dates, whatever its company or run. Drafts and overlapping periods do not remove anyone ([H-PAY-RUN-TAX-621](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-621)).
5. Replace the employee table, set the count, mark withheld employees (PAY-R-231) and return attendance gaps (PAY-R-207) ([H-PAY-RUN-TAX-110](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-110), [H-PAY-RUN-TAX-630](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-630)).

- The bulk fetch needs Company select permission and bypasses Employee restrictions ([H-PAY-RUN-TAX-110](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-110)). The one-at-a-time employee picker needs Employee select permission and a frequency, keeps restrictions, and may show fewer rows than a page because step 4 runs after paging ([H-PAY-RUN-TAX-629](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-629), [H-PAY-RUN-TAX-621](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-621)).
- Refusals: no eligible employee, listing the criteria used ([H-PAY-RUN-TAX-110](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-110)); manual search without company, frequency and both dates ([H-PAY-RUN-TAX-169](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-169)); picker without frequency ([H-PAY-RUN-TAX-629](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-629)).

### PAY-R-205 Bulk assignment of structures

The system must let an authorised user assign one salary structure to many employees at once.

- Candidates: active employees who joined on or before the chosen effective date and have no relieving date or a later one, excluding anyone who already has a submitted assignment starting that day (any structure). Default base is the grade's default base or 0; variable 0 ([H-PAY-RUN-TAX-001](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-001), [H-PAY-RUN-TAX-005](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-005)).
- Choices are limited to submitted active structures of the company, enabled submitted tax slabs of the company in the chosen currency, and liability leaf accounts in company or structure currency ([H-PAY-RUN-TAX-005](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-005)).
- Base and variable are editable per row (not below 0) and can be filled into all checked rows ([H-PAY-RUN-TAX-006](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-006)). Zero or empty filter values are ignored ([H-PAY-RUN-TAX-513](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-513)).
- Order: check structure, effective date, company, then a non-empty selection. Up to 30 rows run at once, more are queued with a 3,000-second limit ([H-PAY-RUN-TAX-002](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-002)).
- Per row: create and submit an assignment with that employee's base and variable and the chosen structure, company, currency, payable account (company default if none), date and tax slab. Each row is isolated: a failed row is rolled back, logged and listed; others continue. Progress is processed rows times 100 divided by the selection; at the end the user gets the successful and failed employees ([H-PAY-RUN-TAX-003](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-003), [H-PAY-RUN-TAX-004](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-004)).
- Refusals: missing value or empty selection ([H-PAY-RUN-TAX-002](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-002)); per row, no payable account, or a payable account whose currency is neither the assignment nor the company currency ([H-PAY-RUN-TAX-003](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-003)).
- Form: all missing required fields are reported together; rows with no base raise a warning that must be accepted; a confirmation states the number of employees ([H-PAY-RUN-TAX-514](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-514)).
- Permissions and field checks of the assignment itself are in part 1 (PAY-R-016).

### Creating and submitting slips

### PAY-R-206 Saved run and its actions

A saved draft run must offer employee retrieval; with employees, no workflow and no slips created it offers the overtime action if one is pending, else submission, which creates the slips. A queued run hides the action. A submitted run offers, in order of precedence: the payment actions once slips are submitted; submit slips if created and not queued; create slips if none and Failed ([H-PAY-RUN-TAX-166](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-166), [H-PAY-RUN-TAX-168](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-168)).

- Defaults: posting date today when missing; departments, payable accounts and payment accounts are limited to the company ([H-PAY-RUN-TAX-165](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-165)).

### PAY-R-207 Attendance check

When the run has the attendance switch on, the system must report employees with days that have neither attendance nor holiday ([H-PAY-RUN-TAX-112](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-112), [H-PAY-RUN-TAX-113](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-113)).

- Window per employee: from the later of run start and joining date to the earlier of run end and relieving date.
- unmarked days = (window end minus window start plus 1) minus holiday rows in the window minus attendance count. Report only positive values ([H-PAY-RUN-TAX-113](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-113)).
- Attendance count is every submitted record in the whole run period, not clipped to the window. Holiday rows include weekly days off and half-day holidays, each counting one whole day ([H-PAY-RUN-TAX-112](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-112), [H-PAY-RUN-TAX-113](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-113)).
- Example: window 1 to 30 June (30 days), 4 weekly-off rows, 24 attendance records: 30 minus 4 minus 24 = 2 unmarked days.
- It runs after fetching employees, when the switch is turned on (form), and at submission, where any gap refuses ([H-PAY-RUN-TAX-112](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-112), [H-PAY-RUN-TAX-167](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-167)). An employee without a joining date fails ([H-PAY-RUN-TAX-112](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-112)). An employee without a holiday list gets no holidays ([H-PAY-RUN-TAX-112](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-112)).
- The known inaccuracies (double subtraction, attendance outside employment) are in part 5 ([H-PAY-RUN-TAX-113](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-113)).

### PAY-R-208 Checks before a run is submitted

The system must check, in this order, and refuse on the first failure ([H-PAY-RUN-TAX-116](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-116)):

1. No selected employee has a draft or submitted slip with exactly the same start and end dates, in any company or run; the refusal links the slips ([H-PAY-RUN-TAX-114](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-114)).
2. The payable account is of type Payable ([H-PAY-RUN-TAX-115](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-115)).
3. No unmarked attendance, when checking is on ([H-PAY-RUN-TAX-116](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-116)).

A submitted run stores status Submitted and starts slip creation; telemetry records frequency, employee count, the two switches and the period length ([H-PAY-RUN-TAX-117](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-117)).

### PAY-R-209 Create the slips

The system must create one draft slip per run employee who does not already have a non-cancelled slip of this company and run inside the run dates ([H-PAY-RUN-TAX-119](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-119)).

- Caller needs write permission on the run ([H-PAY-RUN-TAX-118](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-118), [H-PAY-RUN-TAX-618](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-618)).
- Up to 30 employees run at once; more, or the force-queue flag, set status Queued and run in the background with a 3,000-second limit ([H-PAY-RUN-TAX-118](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-118)).
- Each slip takes the run's dates, timesheet mode, frequency, company, posting date, exchange rate, currency and the unsubmitted-proof tax switch; the slip itself is computed as in part 2 ([H-PAY-RUN-TAX-118](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-118), [H-PAY-RUN-TAX-605](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-605)).
- The batch is all or nothing: a failure on any slip rolls back every draft of the batch and marks the run Failed ([H-PAY-RUN-TAX-119](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-119)).
- On success: status Submitted, slips-created flag set, error cleared, even if everyone was excluded; a warning lists excluded employees ([H-PAY-RUN-TAX-120](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-120)).
- Effects: no accounting entry at this stage ([H-PAY-RUN-TAX-119](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-119)).
- The method checks neither the run document state nor its status, so a second call can queue again ([H-PAY-RUN-TAX-618](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-618)), see part 5.

### PAY-R-210 Submit the slips

The system must submit the run's draft slips and isolate failures.

1. Select slips of this run within its dates, with no salary journal reference and the run's timesheet mode ([H-PAY-RUN-TAX-121](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-121), [H-PAY-RUN-TAX-619](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-619)).
2. Lock the slips already submitted by hand that are still waiting for accounting ([H-PAY-RUN-TAX-123](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-123)).
3. For each draft: leave a negative-net slip in draft; otherwise submit it behind a save point so that a validation failure undoes only that slip ([H-PAY-RUN-TAX-123](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-123)).
4. If any slip was submitted now or earlier by hand, book the salary journals for them together (PAY-R-214, PAY-R-216), then email only the newly submitted slips when emailing is on, then set the slips-submitted flag and status Submitted and clear errors, even when others failed. With nothing to process, write nothing ([H-PAY-RUN-TAX-124](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-124), [H-PAY-RUN-TAX-627](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-627)).
5. Report: rejected slips are listed and take priority over the success message ([H-PAY-RUN-TAX-125](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-125)).

- Permission: write on the run; over 30 drafts or the force-queue flag runs in the background, 3,000-second limit ([H-PAY-RUN-TAX-619](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-619)). The browser asks for confirmation ([H-PAY-RUN-TAX-172](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-172)).
- An error outside one slip (for example an email or journal failure) rolls back the whole operation, records the message and error log link on the run and sets status Failed ([H-PAY-RUN-TAX-126](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-126), [H-PAY-RUN-TAX-627](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-627)).
- Slips submitted by hand: if their count equals the employee rows and none awaits accounting, the run treats submission as complete ([H-PAY-RUN-TAX-102](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-102)).
- Submission does not re-check run status or whether slips were created ([H-PAY-RUN-TAX-619](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-619)).
- Effects: per slip, the submission effects in part 2 (PAY-R-160), including loan repayment entries ([H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271)). Withheld slips are accrued like any other ([H-PAY-RUN-TAX-133](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-133)).

### PAY-R-211 Cancel a run

The system must cancel a run and everything it produced, in this order.

1. Above 50 linked slips (any status) queue the work (3,000-second limit), locking the run; a failure rolls back and leaves a comment on the run ([H-PAY-RUN-TAX-127](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-127), [H-PAY-RUN-TAX-515](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-515)).
2. For every linked slip: cancel it if submitted, then delete it, whatever its status ([H-PAY-RUN-TAX-128](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-128)).
3. For each submitted journal with a row referencing the run: cancel its submitted payment-ledger entries, then the journal; then cancel remaining payment-ledger entries against the run, with permissions bypassed. Draft journals are not touched ([H-PAY-RUN-TAX-129](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-129)).
4. Clear both processing flags and the error text; status Cancelled. Discarding a draft run sets Cancelled ([H-PAY-RUN-TAX-130](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-130)).

- Cancelling a journal clears the salary journal reference on draft or submitted slips pointing to it ([H-PAY-RUN-TAX-147](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-147)).

### Salary journals

### PAY-R-212 Component accounts

The system must post each component to the account defined for that component and the run company. There is no company-level fallback. A missing account refuses the whole accounting step and links the first component found without one ([H-PAY-RUN-TAX-132](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-132)). Advance recoveries do not need a component account (PAY-R-215).

- Which slip rows count: rows included in the slip total, plus rows excluded from the total but not from accounts. Withheld slips are included. Statistical components are not filtered here because slips do not carry rows for them ([H-PAY-RUN-TAX-133](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-133)).
- Source set: all submitted slips of the run, inside its dates and of its timesheet mode, not yet linked to a journal ([H-PAY-RUN-TAX-138](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-138), [H-PAY-RUN-TAX-121](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-121)).

### PAY-R-213 Split by cost centre

The system must split each employee's amounts across cost centres before posting.

- Source of shares, first that yields a result: the cost-centre rows of the latest submitted assignment for the structure effective on or before the run end; else 100 percent to the employee's payroll cost centre; else the department's; else the run's ([H-PAY-RUN-TAX-134](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-134)).
- Assignment rows must belong to the assignment company and total exactly 100 percent ([H-PAY-RUN-TAX-134](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-134), rule enforced in part 1).
- share = amount times percentage divided by 100, without rounding; shares are summed by component and cost centre, then components sharing an account are merged ([H-PAY-RUN-TAX-135](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-135)).
- The shares are resolved once per employee and reused for any other structure of that employee in the same run ([H-PAY-RUN-TAX-134](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-134)).

### PAY-R-214 Salary accrual journal

The system must book a salary journal when the run has earnings or ordinary deductions ([H-PAY-RUN-TAX-138](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-138)).

| Line | Side | Amount |
|---|---|---|
| Component expense account per cost centre | Debit | Earnings bucket ([H-PAY-RUN-TAX-139](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-139)) |
| Component account per cost centre | Credit | Deductions bucket ([H-PAY-RUN-TAX-139](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-139)) |
| Employee advance account, party employee, referencing the advance | Credit | Each advance recovery share ([H-PAY-RUN-TAX-136](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-136), [H-PAY-RUN-TAX-139](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-139)) |
| Payroll payable, run cost centre, referencing the run | Credit | Residual, or per employee (PAY-R-215) ([H-PAY-RUN-TAX-139](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-139)) |

- Residual = sum of rounded earning debits minus rounded deduction credits minus rounded advance credits, in payroll currency ([H-PAY-RUN-TAX-139](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-139)).
- Rounding: each amount is converted and rounded at the journal line precision separately. No round-off line is added ([H-PAY-RUN-TAX-139](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-139), [H-PAY-RUN-TAX-141](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-141)).
- Currency: a company-currency account gets amount times run rate with row rate 1; any other account gets the unchanged payroll amount with the run rate ([H-PAY-RUN-TAX-142](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-142)).
- Rows carry the run project and every enabled accounting dimension. A row whose converted amount before rounding is zero is left out ([H-PAY-RUN-TAX-141](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-141)).
- Voucher: a Journal Entry dated the run posting date, titled with the payable account, remark naming the period, saved and submitted with permissions bypassed; the slips are then linked to it ([H-PAY-RUN-TAX-139](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-139), [H-PAY-RUN-TAX-146](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-146), [H-PAY-RUN-TAX-147](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-147)).
- Above 100 rows the submission may only be queued, while the slips are linked at once ([H-PAY-RUN-TAX-624](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-624)), see part 5.
- Refusals: no write permission ([H-PAY-RUN-TAX-138](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-138)); missing component account ([H-PAY-RUN-TAX-132](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-132)); a row that rounds to zero; unequal debit and credit ([H-PAY-RUN-TAX-623](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-623)). A linking or submission failure is logged and raised ([H-PAY-RUN-TAX-147](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-147)).
- If the only deductions are advance recoveries and there are no earnings, no journal is made and they are not booked ([H-PAY-RUN-TAX-139](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-139)).

### PAY-R-215 Employee-wise payable and advance recovery

With the employee-wise accounting setting on (default off), the single payable line must be replaced by one payable line per employee with the employee as party: employee earnings minus employee deductions (including advance shares), converted and rounded per employee. A zero net gives no line; a negative net is kept ([H-PAY-RUN-TAX-137](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-137), [H-PAY-RUN-TAX-140](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-140)). Employer contributions are not part of it ([H-PAY-RUN-TAX-140](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-140)).

- Setting: Payroll Settings, book payroll accounting per employee ([H-PAY-RUN-TAX-138](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-138)).
- With it off, the journal relaxes the party requirement on the payable line; with it on, lines carry the party ([H-PAY-RUN-TAX-146](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-146), [H-PAY-RUN-TAX-626](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-626)).
- A deduction row is an advance recovery only if it names an additional pay record that references an Employee Advance; its shares are posted unmerged to the advance account ([H-PAY-RUN-TAX-136](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-136)).

### PAY-R-216 Employer contribution journal

The system must book employer contributions in a separate journal that never touches the payroll payable ([H-PAY-RUN-TAX-144](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-144), [H-PAY-RUN-TAX-145](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-145)).

1. Every contribution component must have both an expense and a liability account for the company, even if its rows are zero ([H-PAY-RUN-TAX-143](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-143), [H-PAY-RUN-TAX-144](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-144)).
2. Round each row amount to journal line precision. For each cost centre except the last: share = round(amount times percentage divided by 100). The last centre gets round(amount minus the earlier shares) ([H-PAY-RUN-TAX-144](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-144)).
3. Debit expense account per cost centre; credit the liability account for the whole amount, split by employee only when employee-wise accounting is on ([H-PAY-RUN-TAX-144](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-144), [H-PAY-RUN-TAX-145](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-145)).
4. If every expense bucket is zero no journal is made. Otherwise submit a separate Journal Entry with a fixed contribution title and period remark; it sets no slip reference ([H-PAY-RUN-TAX-145](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-145)).

- If no salary journal was made, slips stay unlinked and a later submission reads their contributions again ([H-PAY-RUN-TAX-145](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-145)).

### Payment

### PAY-R-217 Which actions appear

The system must offer a payment draft only when no bank or cash journal of any status references the run; once one does, it must offer release of withheld pay when at least one run employee is flagged withheld ([H-PAY-RUN-TAX-148](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-148), [H-PAY-RUN-TAX-168](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-168)). Payment Entry vouchers are not considered ([H-PAY-RUN-TAX-148](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-148)). When no payment account is set the user is prompted and it is saved first ([H-PAY-RUN-TAX-173](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-173)).

### PAY-R-218 Payment population and amount

The system must compute the amount from the slip detail rows, not from stored net pay ([H-PAY-RUN-TAX-150](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-150), [H-PAY-RUN-TAX-151](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-151)).

- Rows: submitted slips of the run with dates inside the run; only Withheld slips for a release, all others for regular pay; rows included in the total or excluded from the total but not from accounts ([H-PAY-RUN-TAX-150](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-150)).
- amount = earnings minus deductions (statistical components skipped) minus loan repayments, without rounding; slip-level rounding is therefore not paid ([H-PAY-RUN-TAX-151](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-151)).
- Loan repayments: one row per employee, the last one read, is kept, so with two slips only one repayment is subtracted ([H-PAY-RUN-TAX-152](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-152)).
- A journal is drafted only if the overall amount is above 0; individual negative employees do not stop it ([H-PAY-RUN-TAX-151](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-151)).
- Preconditions: write permission on the run and a payment account ([H-PAY-RUN-TAX-622](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-622)). No duplicate check exists on the server; see part 5 ([H-PAY-RUN-TAX-622](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-622)).

### PAY-R-219 Payment draft journal

The system must draft, not submit, a Cash Entry when the payment account type is Cash and a Bank Entry otherwise ([H-PAY-RUN-TAX-153](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-153)).

- Aggregate accounting: credit payment account (with bank account) and debit payroll payable once for the total at the run cost centre, referencing the run ([H-PAY-RUN-TAX-153](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-153)).
- Employee-wise: one credit for the total; per employee, net = earnings minus deductions minus loans (zero skipped, negative kept), converted using the payment account currency, split by cost centre shares, each share rounded separately with no remainder correction, debited to payroll payable with the employee as party ([H-PAY-RUN-TAX-154](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-154)).
- In the aggregate form each side is converted by its own account currency (the employee-wise debits use the payment account currency), and amounts are rounded at journal precision; accounting dimensions apply; the project does not in the aggregate form ([H-PAY-RUN-TAX-153](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-153)).
- Effects: no ledger entry until a user submits the draft ([H-PAY-RUN-TAX-153](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-153)). A Bank Entry needs a reference number and date before submission ([H-PAY-RUN-TAX-625](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-625)). Rounding differences or a zero share make the journal refuse ([H-PAY-RUN-TAX-154](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-154), [H-PAY-RUN-TAX-623](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-623)).

### Overtime paid through payroll

### PAY-R-220 Overtime stage of a run

When overtime slip creation is switched on (default off), a draft run with employees and no slips must show the stage: Submit if a draft overtime slip is linked, else Create if anyone qualifies, else none ([H-PAY-RUN-TAX-101](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-101), [H-PAY-RUN-TAX-160](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-160)).

- Qualifies: a submitted Present attendance in the run dates with an overtime type, and no non-cancelled overtime slip overlapping the run dates (a shared end date counts) ([H-PAY-RUN-TAX-160](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-160)).
- Setting: Payroll Settings, create overtime slips ([H-PAY-RUN-TAX-101](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-101)).

### PAY-R-221 Create and submit overtime slips from a run

- Creation and submission need write permission; over 30 items or the force-queue flag runs in the background with status Queued ([H-PAY-RUN-TAX-161](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-161), [H-PAY-RUN-TAX-162](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-162)).
- Creation shortens the end to an earlier relieving date, processes each employee separately, and finishes with status Failed if any failed, else Draft ([H-PAY-RUN-TAX-163](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-163)). Submission likewise processes each draft overtime slip separately, with the same final status ([H-PAY-RUN-TAX-159](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-159), [H-PAY-RUN-TAX-164](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-164)).
- A relieving date before the run start gives a reversed period that validation refuses ([H-PAY-RUN-TAX-163](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-163)).

### PAY-R-222 Overtime slip details and checks

- Details come from submitted Present attendance with an overtime type in the period: duration is the attendance overtime hours, capped at the type maximum when that is above 0; only positive rows are kept ([H-PAY-RUN-TAX-593](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-593)).
- When both dates are missing, they are taken from the frequency of the latest assignment at posting date ([H-PAY-RUN-TAX-594](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-594)).
- Refusals: no matching attendance; reversed dates; overlap with another non-cancelled overtime slip; repeated date; a manual (not attendance-linked) duration above the type maximum; no assignment to date the slip ([H-PAY-RUN-TAX-593](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-593), [H-PAY-RUN-TAX-594](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-594)).

### PAY-R-223 Overtime pay

On submission the system must create pay from the hours ([H-PAY-RUN-TAX-595](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-595), [H-PAY-RUN-TAX-596](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-596)).

- Hourly rate: fixed rate type uses the fixed rate; component type = sum of the selected earnings (excluding additional pay) of a salary slip built for the latest assignment at the overtime start, divided by max(payment days, 1), divided by standard hours; other methods give 0 ([H-PAY-RUN-TAX-595](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-595)).
- Multiplier: standard; on a weekly day off the weekend multiplier if the type applies to weekends; on another holiday the public holiday multiplier if it applies ([H-PAY-RUN-TAX-596](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-596)).
- component amount = sum over rows of duration times rate times multiplier; a rate of 0 or less or unknown type adds 0 ([H-PAY-RUN-TAX-596](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-596)).
- For each component with a total above 0: round to the system currency precision (2 if unset), create and submit an additive additional pay record dated the overtime slip end ([H-PAY-RUN-TAX-596](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-596)).
- Refusals: no holiday list for employee or company ([H-PAY-RUN-TAX-596](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-596)); no Employee read right for a component-based rate ([H-PAY-RUN-TAX-595](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-595)). No guard against zero standard hours ([H-PAY-RUN-TAX-595](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-595)).

### Salary withholding

### PAY-R-230 Withholding record and schedule

The system must let HR withhold an employee's salary for a number of pay cycles ([H-PAY-SLIP-058](/kb/rules/h-pay-slip-1/#h-pay-slip-058), [H-PAY-SLIP-060](/kb/rules/h-pay-slip-1/#h-pay-slip-060), [H-PAY-SLIP-061](/kb/rules/h-pay-slip-1/#h-pay-slip-061), [H-PAY-SLIP-063](/kb/rules/h-pay-slip-1/#h-pay-slip-063)).

- Data: employee, company, frequency (from the structure of the latest assignment at the start, else at posting date in the form), number of cycles, posting date (default today), from date, to date (computed), reason, cycle rows (from, to, released flag, release journal), status ([H-PAY-SLIP-060](/kb/rules/h-pay-slip-1/#h-pay-slip-060), [H-PAY-SLIP-061](/kb/rules/h-pay-slip-1/#h-pay-slip-061), [H-PAY-SLIP-206](/kb/rules/h-pay-slip-2/#h-pay-slip-206), [H-PAY-SLIP-211](/kb/rules/h-pay-slip-2/#h-pay-slip-211), [H-PAY-SLIP-216](/kb/rules/h-pay-slip-2/#h-pay-slip-216)).
- Roles: HR Manager creates, submits and cancels; System Manager creates and submits but has no cancel right; Employee reads ([H-PAY-SLIP-059](/kb/rules/h-pay-slip-1/#h-pay-slip-059)).
- Validation order: resolve frequency, check the cycle limit, rebuild the end and rows, check overlap, set status ([H-PAY-SLIP-206](/kb/rules/h-pay-slip-2/#h-pay-slip-206)).
- End = start plus (count times one step) minus 1 day; step = 1 month (Monthly), 2 months (Bimonthly), 14 days (Fortnightly), 7 (Weekly), 1 (Daily). A count of 0 or empty counts as 1 ([H-PAY-SLIP-209](/kb/rules/h-pay-slip-2/#h-pay-slip-209)).
- Rows: starting at the from date, each row runs one step minus a day; the next starts the following day; rows continue while the last row end is before the to date; rows are not clipped ([H-PAY-SLIP-210](/kb/rules/h-pay-slip-2/#h-pay-slip-210)).
- Refusals: more than 366 cycles; no assignment on the date; unsupported frequency; no Employee read right when the frequency has to be looked up; overlap with another non-cancelled withholding of the employee, including shared endpoints and drafts ([H-PAY-SLIP-206](/kb/rules/h-pay-slip-2/#h-pay-slip-206), [H-PAY-SLIP-207](/kb/rules/h-pay-slip-2/#h-pay-slip-207), [H-PAY-SLIP-209](/kb/rules/h-pay-slip-2/#h-pay-slip-209)).
- Caveats: negative count, one-day periods and month-end starts give odd rows ([H-PAY-SLIP-209](/kb/rules/h-pay-slip-2/#h-pay-slip-209), [H-PAY-SLIP-210](/kb/rules/h-pay-slip-2/#h-pay-slip-210)), see part 5.

### PAY-R-231 Effect on runs and slips

The system must hold back pay for a slip whose period equals an unreleased submitted cycle exactly.

- The slip records the withholding and cycle and takes status Withheld; cancellation takes priority; with no match the withholding link is cleared ([H-PAY-SLIP-222](/kb/rules/h-pay-slip-2/#h-pay-slip-222), [H-PAY-RUN-TAX-548](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-548)).
- A run marks matching employees as withheld when filling its list (never clearing other rows) ([H-PAY-RUN-TAX-630](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-630)).
- Withheld slips are still submitted and accrued; only payment skips them ([H-PAY-RUN-TAX-133](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-133), [H-PAY-RUN-TAX-150](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-150)).
- A cycle that only overlaps does not match ([H-PAY-RUN-TAX-630](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-630)).

### PAY-R-232 Release withheld pay

The system must release pay through a payment journal.

1. Draft the payment from Withheld slips only, as in PAY-R-218 and PAY-R-219, when the total after loans is above 0; write the journal name to every cycle named by the selected rows. Nothing is released yet ([H-PAY-SLIP-212](/kb/rules/h-pay-slip-2/#h-pay-slip-212), [H-PAY-SLIP-372](/kb/rules/h-pay-slip-3/#h-pay-slip-372), [H-PAY-RUN-TAX-155](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-155)).
2. When the journal is submitted: set slips of those cycles to Submitted, clear the employee's withheld flag on run rows, mark cycles released and recompute the record status. Cancelling the journal sets the slips back to Withheld, sets the employee's withheld flag again, marks the cycles not released, clears their journal link and recomputes the record status ([H-PAY-SLIP-213](/kb/rules/h-pay-slip-2/#h-pay-slip-213), [H-PAY-SLIP-214](/kb/rules/h-pay-slip-2/#h-pay-slip-214), [H-PAY-SLIP-215](/kb/rules/h-pay-slip-2/#h-pay-slip-215)).
3. Status: Draft or Cancelled by document state; submitted is Released when all cycles are released (also when there are none), else Withheld ([H-PAY-SLIP-208](/kb/rules/h-pay-slip-2/#h-pay-slip-208), [H-PAY-RUN-TAX-517](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-517)). Cancelling a submitted withholding leaves the stored status unchanged ([H-PAY-SLIP-208](/kb/rules/h-pay-slip-2/#h-pay-slip-208)).

- The flag update touches every run of the employee, and slip status is written directly regardless of state ([H-PAY-SLIP-214](/kb/rules/h-pay-slip-2/#h-pay-slip-214)), see part 5.

### Arrears

### PAY-R-240 Arrear record

The system must let HR pay arrears after a new salary structure takes effect in the past ([H-PAY-SLIP-006](/kb/rules/h-pay-slip-1/#h-pay-slip-006), [H-PAY-SLIP-008](/kb/rules/h-pay-slip-1/#h-pay-slip-008), [H-PAY-SLIP-009](/kb/rules/h-pay-slip-1/#h-pay-slip-009)).

- Data: employee, company, payroll period, pay date, arrear start date, new structure, currency, earning, deduction and accrual rows ([H-PAY-SLIP-008](/kb/rules/h-pay-slip-1/#h-pay-slip-008), [H-PAY-SLIP-009](/kb/rules/h-pay-slip-1/#h-pay-slip-009)). Roles: HR Manager cancels; System Manager and HR Manager create and submit ([H-PAY-SLIP-007](/kb/rules/h-pay-slip-1/#h-pay-slip-007)).
- Validation order: dates, assignment, duplicates, recalculate ([H-PAY-SLIP-082](/kb/rules/h-pay-slip-1/#h-pay-slip-082)).
- Refusals: start outside the payroll period (inclusive) ([H-PAY-SLIP-082](/kb/rules/h-pay-slip-1/#h-pay-slip-082)); no submitted assignment for employee and structure effective on or after the start ([H-PAY-SLIP-083](/kb/rules/h-pay-slip-1/#h-pay-slip-083)); a submitted arrear for the same employee, structure and period (drafts do not block) ([H-PAY-SLIP-084](/kb/rules/h-pay-slip-1/#h-pay-slip-084)); no submitted slip starting on or after the arrear start ([H-PAY-SLIP-085](/kb/rules/h-pay-slip-1/#h-pay-slip-085)); no usable arrear component history ([H-PAY-SLIP-089](/kb/rules/h-pay-slip-1/#h-pay-slip-089)); no positive difference ([H-PAY-SLIP-092](/kb/rules/h-pay-slip-1/#h-pay-slip-092)).

### PAY-R-241 Arrear calculation

1. Take all submitted slips of the employee starting on or after the arrear start, with no upper date ([H-PAY-SLIP-085](/kb/rules/h-pay-slip-1/#h-pay-slip-085)).
2. Historical total per component: slip earning and deduction rows of components flagged for arrears, excluding rows from additional pay and variable tax rows ([H-PAY-SLIP-086](/kb/rules/h-pay-slip-1/#h-pay-slip-086)); benefit accrual rows of those slips ([H-PAY-SLIP-087](/kb/rules/h-pay-slip-1/#h-pay-slip-087)); plus submitted payroll corrections of those slips ([H-PAY-SLIP-088](/kb/rules/h-pay-slip-1/#h-pay-slip-088), [H-PAY-SLIP-089](/kb/rules/h-pay-slip-1/#h-pay-slip-089)).
3. Reprice each historical slip with the new structure, its original dates and the days reversed by submitted corrections; attendance, leave and settings are read as they are now ([H-PAY-SLIP-090](/kb/rules/h-pay-slip-1/#h-pay-slip-090), [H-PAY-SLIP-390](/kb/rules/h-pay-slip-4/#h-pay-slip-390)).
4. Sum the new amounts per component (arrear-flagged only) over all slips: additional-pay rows are excluded from earnings and deductions, variable tax rows from deductions only ([H-PAY-SLIP-091](/kb/rules/h-pay-slip-1/#h-pay-slip-091)).
5. difference = new total minus historical total, per component in each of earnings, deductions, accruals; keep strictly positive values only, unrounded ([H-PAY-SLIP-092](/kb/rules/h-pay-slip-1/#h-pay-slip-092)).

- Reductions are never recovered and components present only in history are ignored ([H-PAY-SLIP-092](/kb/rules/h-pay-slip-1/#h-pay-slip-092)).
- Refusals: no submitted slip found (including a blank employee or arrear start date), no usable arrear component history, no positive difference ([H-PAY-SLIP-085](/kb/rules/h-pay-slip-1/#h-pay-slip-085), [H-PAY-SLIP-089](/kb/rules/h-pay-slip-1/#h-pay-slip-089), [H-PAY-SLIP-092](/kb/rules/h-pay-slip-1/#h-pay-slip-092)).
- Every validation, including submission, rebuilds the rows, so manual edits are lost ([H-PAY-SLIP-093](/kb/rules/h-pay-slip-1/#h-pay-slip-093)).
- A submitted correction tied to a cancelled slip with the same dates makes the reversed-days check fail and refuses the arrear ([H-PAY-SLIP-090](/kb/rules/h-pay-slip-1/#h-pay-slip-090)), see part 5.

### PAY-R-242 Arrear submission and cancellation

- Needs at least one row ([H-PAY-SLIP-094](/kb/rules/h-pay-slip-1/#h-pay-slip-094)).
- Each earning then deduction row (skipping zero) becomes its own submitted additive additional pay record on the pay date, referencing the arrear; a refusal there fails the submission ([H-PAY-SLIP-095](/kb/rules/h-pay-slip-1/#h-pay-slip-095)).
- Each non-zero accrual row becomes a benefit ledger accrual dated today, referencing the arrear ([H-PAY-SLIP-096](/kb/rules/h-pay-slip-1/#h-pay-slip-096)). A ledger component other than Earning is refused ([H-PAY-SLIP-096](/kb/rules/h-pay-slip-1/#h-pay-slip-096)). Design decision: the new system must let authorised payroll users record these entries, because in the source no role may create them ([H-PAY-SLIP-096](/kb/rules/h-pay-slip-1/#h-pay-slip-096)).
- Cancel is refused while generated additional pay records are still submitted; cancelling deletes the ledger entries ([H-PAY-SLIP-387](/kb/rules/h-pay-slip-4/#h-pay-slip-387), [H-PAY-SLIP-096](/kb/rules/h-pay-slip-1/#h-pay-slip-096)).

### Unpaid-leave reversal (payroll correction)

### PAY-R-250 Correction record

The system must let a user reverse unpaid days of a past slip ([H-PAY-SLIP-010](/kb/rules/h-pay-slip-1/#h-pay-slip-010), [H-PAY-SLIP-012](/kb/rules/h-pay-slip-1/#h-pay-slip-012), [H-PAY-SLIP-013](/kb/rules/h-pay-slip-1/#h-pay-slip-013), [H-PAY-SLIP-014](/kb/rules/h-pay-slip-1/#h-pay-slip-014)).

- Data: employee, company, currency (company default), payroll period, month, slip, working days, payment days, unpaid days, days to reverse, pay date, three row tables ([H-PAY-SLIP-012](/kb/rules/h-pay-slip-1/#h-pay-slip-012), [H-PAY-SLIP-013](/kb/rules/h-pay-slip-1/#h-pay-slip-013), [H-PAY-SLIP-014](/kb/rules/h-pay-slip-1/#h-pay-slip-014)).
- Month list: submitted slips of the employee and company in the period with leave without pay above 0, distinct month names alphabetically; two slips in a month resolve to the first ([H-PAY-SLIP-101](/kb/rules/h-pay-slip-1/#h-pay-slip-101), [H-PAY-SLIP-108](/kb/rules/h-pay-slip-1/#h-pay-slip-108), [H-PAY-SLIP-109](/kb/rules/h-pay-slip-1/#h-pay-slip-109)).
- Roles: System Manager, HR Manager and HR User create and submit; Employee may create and write but not submit ([H-PAY-SLIP-011](/kb/rules/h-pay-slip-1/#h-pay-slip-011)). Design decision: an employee request must still be approved by HR before it takes effect, which the submit restriction already provides ([H-PAY-SLIP-011](/kb/rules/h-pay-slip-1/#h-pay-slip-011)).

### PAY-R-251 Correction calculation and checks

1. Reversal days must be above 0 ([H-PAY-SLIP-098](/kb/rules/h-pay-slip-1/#h-pay-slip-098)).
2. unpaid days = max(total working days minus payment days, 0). Reversal days plus those on other submitted corrections for the same period, slip and employee must not exceed it; equality is allowed ([H-PAY-SLIP-099](/kb/rules/h-pay-slip-1/#h-pay-slip-099)).
3. Basis per component: unlinked earning and deduction rows at default amount, accrued benefits at actual amount; later entries replace earlier ones ([H-PAY-SLIP-102](/kb/rules/h-pay-slip-1/#h-pay-slip-102)).
4. Keep only enabled components flagged for arrears and not variable tax, within the user's access ([H-PAY-SLIP-103](/kb/rules/h-pay-slip-1/#h-pay-slip-103)).
5. amount = round(basis divided by days times reversal days); days = payment days for accruals, total working days otherwise; precision = slip gross precision, else currency precision, else 2; zero results are kept ([H-PAY-SLIP-102](/kb/rules/h-pay-slip-1/#h-pay-slip-102), [H-PAY-SLIP-104](/kb/rules/h-pay-slip-1/#h-pay-slip-104)).

- Refusals: days not positive or above capacity (with totals) ([H-PAY-SLIP-098](/kb/rules/h-pay-slip-1/#h-pay-slip-098), [H-PAY-SLIP-099](/kb/rules/h-pay-slip-1/#h-pay-slip-099)); a zero divisor ([H-PAY-SLIP-104](/kb/rules/h-pay-slip-1/#h-pay-slip-104)); access or missing slip ([H-PAY-SLIP-102](/kb/rules/h-pay-slip-1/#h-pay-slip-102), [H-PAY-SLIP-103](/kb/rules/h-pay-slip-1/#h-pay-slip-103)).
- The slip's submitted state and ownership are not checked, and capacity counts every non-paid day, not only leave without pay ([H-PAY-SLIP-099](/kb/rules/h-pay-slip-1/#h-pay-slip-099)), see part 5.

### PAY-R-252 Correction submission and cancellation

- Needs at least one row ([H-PAY-SLIP-105](/kb/rules/h-pay-slip-1/#h-pay-slip-105)).
- Each earning then deduction row becomes a submitted additive additional pay record, including zero rows ([H-PAY-SLIP-106](/kb/rules/h-pay-slip-1/#h-pay-slip-106)). Non-zero accrual rows become benefit ledger accruals that record the original slip and reference the correction ([H-PAY-SLIP-107](/kb/rules/h-pay-slip-1/#h-pay-slip-107)). A ledger component other than Earning is refused, and in the source only the Administrator passes this insert unless a site adds a custom permission ([H-PAY-SLIP-107](/kb/rules/h-pay-slip-1/#h-pay-slip-107)).
- Cancel is refused while those records are submitted; cancel deletes the ledger rows ([H-PAY-SLIP-107](/kb/rules/h-pay-slip-1/#h-pay-slip-107), [H-PAY-SLIP-387](/kb/rules/h-pay-slip-4/#h-pay-slip-387)).
- A later slip computation or arrear that passes reversal days must equal the submitted correction total for that period, else refuse ([H-PAY-SLIP-390](/kb/rules/h-pay-slip-4/#h-pay-slip-390)).

## Calculations in full

### Salary accrual and payment

Example. One employee, company currency equals payroll currency, rate 1, aggregate accounting. The slip from the part 2 example: earnings 52,000; deductions 3,584; loan repayment 2,000; employer contribution 3,384. Cost centres 70 percent A and 30 percent B.

Accrual journal ([H-PAY-RUN-TAX-135](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-135), [H-PAY-RUN-TAX-139](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-139)):

| Line | Debit | Credit |
|---|---|---|
| Salary expense, A (70% of 52,000) | 36,400.00 | |
| Salary expense, B (30%) | 15,600.00 | |
| Deduction liability, A (70% of 3,584) | | 2,508.80 |
| Deduction liability, B (30%) | | 1,075.20 |
| Payroll payable (residual) | | 48,416.00 |

Totals: 52,000.00 each side. The payable residual is 52,000 minus 3,584 = 48,416.

Contribution journal ([H-PAY-RUN-TAX-144](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-144), [H-PAY-RUN-TAX-145](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-145)): share A = round(3,384 times 70 / 100) = 2,368.80; share B = 3,384 minus 2,368.80 = 1,015.20. Debit expense A 2,368.80 and B 1,015.20; credit liability 3,384.00.

Payment draft ([H-PAY-RUN-TAX-151](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-151), [H-PAY-RUN-TAX-153](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-153)): 52,000 minus 3,584 minus 2,000 = 46,416. Credit bank 46,416; debit payroll payable 46,416.

The 2,000 still on payroll payable is cleared by the loan repayment the slip submission raises, which debits payroll payable and credits the loan ([H-PAY-SLIP-271](/kb/rules/h-pay-slip-3/#h-pay-slip-271), [H-PAY-SLIP-366](/kb/rules/h-pay-slip-3/#h-pay-slip-366)).

Employee-wise alternative: the accrual credits payable 48,416 to the employee party; the payment debits 46,416 split 70/30 into 32,491.20 and 13,924.80 ([H-PAY-RUN-TAX-140](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-140), [H-PAY-RUN-TAX-154](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-154)).

### Last-centre remainder

A contribution of 100.00 across three centres at 33.33, 33.33 and 33.34 percent: shares 33.33 and 33.33, last = 100.00 minus 66.66 = 33.34. The last percentage is never used ([H-PAY-RUN-TAX-144](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-144)).

### Foreign-currency payroll

Run rate 83. An earning of 1,000 posted to a company-currency account becomes 83,000 with row rate 1; posted to an account in the payroll currency it stays 1,000 with rate 83 ([H-PAY-RUN-TAX-142](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-142)).

### Attendance gap

See PAY-R-207: 30 days, 4 holiday rows, 24 attendance records give 2 unmarked days ([H-PAY-RUN-TAX-113](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-113)).

### Overtime pay

Component-based type: selected earnings 30,000, payment days 30, standard hours 8, so hourly rate = 30,000 / 30 / 8 = 125 ([H-PAY-RUN-TAX-595](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-595)). Four hours at multiplier 1.5 = 750; two hours on a weekly day off at multiplier 2 = 500. Component amount 1,250.00, one additional pay record dated the overtime slip end ([H-PAY-RUN-TAX-596](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-596)).

### Withholding schedule

Monthly, 2 cycles from 1 April 2026: end = 1 April plus 2 months minus 1 day = 31 May; rows 1 to 30 April and 1 to 31 May ([H-PAY-SLIP-209](/kb/rules/h-pay-slip-2/#h-pay-slip-209), [H-PAY-SLIP-210](/kb/rules/h-pay-slip-2/#h-pay-slip-210)).

Month-end start: Monthly, 3 cycles from 31 January 2026, month additions clamped to the month end. End = 29 April. Rows: 31 Jan to 27 Feb, 28 Feb to 27 Mar, 28 Mar to 27 Apr, 28 Apr to 27 May: four rows, the last ending after the record end ([H-PAY-SLIP-209](/kb/rules/h-pay-slip-2/#h-pay-slip-209), [H-PAY-SLIP-210](/kb/rules/h-pay-slip-2/#h-pay-slip-210)).

### Arrears

New structure effective 1 April, arrear raised in June over April (basic paid 30,000) and May (basic paid 28,200, ratio 0.94). The new basic is 33,000.

| Component | Paid (April + May) | Repriced | Difference |
|---|---|---|---|
| Basic | 30,000 + 28,200 = 58,200 | 33,000 + 31,020 = 64,020 | 5,820 |
| House rent allowance | 12,000 + 11,280 = 23,280 | 13,200 + 12,408 = 25,608 | 2,328 |
| Special allowance | 15,520 | 14,000 | dropped (negative) |
| Fund deduction (12% of basic) | 3,600 + 3,384 = 6,984 | 3,960 + 3,722.40 = 7,682.40 | 698.40 (deduction arrear) |

Result: two earning records 5,820 and 2,328 and one deduction record 698.40; the lower special allowance is not recovered ([H-PAY-SLIP-090](/kb/rules/h-pay-slip-1/#h-pay-slip-090), [H-PAY-SLIP-092](/kb/rules/h-pay-slip-1/#h-pay-slip-092), [H-PAY-SLIP-095](/kb/rules/h-pay-slip-1/#h-pay-slip-095)).

### Unpaid-leave reversal

Slip: working days 25, payment days 23.5, unpaid 1.5. Reverse 1 day (capacity 1.5). Basic default 30,000: 30,000 / 25 times 1 = 1,200.00. House rent allowance 12,000: 480.00. Special 8,000: 320.00. Fund deduction default 3,600: 144.00 ([H-PAY-SLIP-099](/kb/rules/h-pay-slip-1/#h-pay-slip-099), [H-PAY-SLIP-104](/kb/rules/h-pay-slip-1/#h-pay-slip-104), [H-PAY-SLIP-106](/kb/rules/h-pay-slip-1/#h-pay-slip-106)). A second reversal of 1 day is refused because only 0.5 remains ([H-PAY-SLIP-099](/kb/rules/h-pay-slip-1/#h-pay-slip-099)).
