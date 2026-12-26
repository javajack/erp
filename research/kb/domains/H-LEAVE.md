# Leave management and holidays

## Purpose and scope

This chapter follows an employee’s entitlement from calendar setup to final use, expiry or payment. It describes the HRMS snapshot pinned at `e1cfb4c16c6370ef857a32c7898effe4c5387c2d`, reviewed on 26 December 2026. The rule numbers below refer to the H-LEAVE package. The rules contain the field contracts, exact query boundaries, source locations and supporting test references.

Start by distinguishing three quantities. An allocation describes the grant and its dates. The leave ledger records signed movements in days against that grant. The balance service selects and combines movements for a date, then limits what can still be taken. A positive displayed balance can exceed the remaining calendar days. An open request shows as pending separately. A payroll or accounting payment changes the settlement state of a cash-out independently of the leave day deduction (H-LEAVE-139 to H-LEAVE-152, H-LEAVE-222 to H-LEAVE-228).

The package includes shared HR utilities used by other modules. Employment history, exemptions and benefits, loan deductions, bank matching, location, access and alerts have their own rules in H-LEAVE-254 to H-LEAVE-286. The two reports below are reached from leave forms and live outside the controller directories.

## Entities

The last column points to the complete naming, field, conditional display, mandatory and permission specifications. Child rows belong to their parent and have no independent submission step.

| Entity | What it represents | Key data | Relations | Lifecycle flags and rules |
|---|---|---|---|---|
| Holiday List Assignment | A change of working calendar | Target category, target name, start | Employee or Company and Holiday List | Submittable, only submitted assignments participate in resolution. H-LEAVE-305 to H-LEAVE-309 |
| Leave Period | A company entitlement interval | Bounds, company, active flag | Optional holiday list, assignments | Master, active controls lookup. H-LEAVE-361 to H-LEAVE-364 |
| Leave Type | The unit of entitlement and its restrictions | Pay category, limits, earning, carry and cash-out settings | Salary Component, policies and transactions | Master, flags can change subject to current grants. H-LEAVE-375 to H-LEAVE-382 |
| Leave Block List | Dates with restricted approval | Company, department scope, optional type | Department, dates and exempt users | Master. H-LEAVE-332 to H-LEAVE-335 |
| Leave Block List Date | One restricted day | Date and reason | Leave Block List | Child. H-LEAVE-338 to H-LEAVE-339 |
| Leave Block List Allow | A user exempt from a restriction | User | Leave Block List | Child. H-LEAVE-336 to H-LEAVE-337 |
| Leave Policy | Bundle of annual allowances | Policy details | Assignments and allocations | Submittable and amendable. H-LEAVE-365 to H-LEAVE-367 |
| Leave Policy Detail | Annual quantity for one type | Type and annual days | Leave Type and Leave Policy | Child. H-LEAVE-373 to H-LEAVE-374 |
| Leave Policy Assignment | An employee’s policy for an interval | Basis, effective bounds, carry request, allocation flag | Employee, policy, period and generated grants | Submittable, tracks whether grants were made. H-LEAVE-368 to H-LEAVE-372 |
| Leave Control Panel | Bulk selection and award form | Employee filters, basis, dates, award mode and quantity | Employees, type or policy and period | Single settings form, creates separate transactions. H-LEAVE-340 to H-LEAVE-346 |
| Leave Allocation | Employee entitlement for one type | Bounds, new and unused days, total, transferred and encashed quantities | Employee, type, assignment, policy and schedule | Submittable, amendable, can expire. H-LEAVE-316 to H-LEAVE-323 |
| Earned Leave Schedule | One expected instalment | Date, days, origin, attempt, success and failure information | Leave Allocation | Child, tracks attempted and allocated separately. H-LEAVE-302 to H-LEAVE-304 |
| Leave Adjustment | A dated change to entitlement | Direction, days, posting date and resulting quantity | Employee, type and allocation | Submittable. H-LEAVE-310 to H-LEAVE-315 |
| Compensatory Leave Request | Credit for holiday work | Work interval, partial day, reason and credit link | Employee, Attendance, type and allocation | Submittable, cancellation posts a negative increment. H-LEAVE-297 to H-LEAVE-301 |
| Leave Application | A request and approval decision | Dates, partial day, days, approver, status and posting date | Employee, type, Attendance and Salary Slip | Submittable and amendable, decision state is separate. H-LEAVE-324 to H-LEAVE-331 |
| Leave Encashment | The sale of available days | Eligible and chosen days, amount, currency, paid amount and status | Allocation, Additional Salary or employee payment | Submittable and amendable. H-LEAVE-347 to H-LEAVE-354 |
| Leave Ledger Entry | Time-bounded movement in days | Employee, type, dates, signed amount, carry, expired and unpaid flags | Source transaction type and name, holiday list | Submittable with restricted direct cancellation. H-LEAVE-355 to H-LEAVE-360 |

## Lifecycle and states

Document status distinguishes draft (0), submitted (1) and cancelled (2). A Leave Application starts Open. Its decision can already be Approved or Rejected while still a draft. The list marks those records as drafts. Submission refuses Open and Cancelled. Only approval produces ordinary leave consumption and attendance. Rejection still follows the submission checks and can reach the separate backdated offset. Cancellation sets Cancelled before processing. Discard writes Cancelled directly (H-LEAVE-119 to H-LEAVE-126, H-LEAVE-164, H-LEAVE-329).

Employees can prepare applications. The level-one decision field is readable by All and writable by HR User, HR Manager and Leave Approver. Approver resolution prefers the employee’s direct approver and falls back to the first indexed department approver. The search box has broader candidate logic, including enabled ancestor departments. A readable application for the same employee can establish access to leave data. Updating a request can grant submit sharing to the new approver and remove the old share. Clearing the approver returns before removing the old share (H-LEAVE-115 to H-LEAVE-118, H-LEAVE-273, H-LEAVE-325, H-LEAVE-385 to H-LEAVE-387).

Policy submission makes assignment actions available. Assignment submission sets `leaves_allocated` even when it creates no grants. Cancelling the last visible submitted linked grant clears that flag. Allocation expiry is a separate flag. Cancelling an expiry can clear it without reopening any application. Preserve amendment links independently of the original transaction. HR User and HR Manager have amendment rights for allocations and applications. System Manager joins them for policies and encashments. The controllers use the normal validation and posting paths for replacement documents (H-LEAVE-033, H-LEAVE-043, H-LEAVE-071, H-LEAVE-169, H-LEAVE-317, H-LEAVE-325, H-LEAVE-348, H-LEAVE-366).

A draft cash-out is Draft. On submission an amount greater than the rounded paid amount means Unpaid, otherwise Paid. Salary Slip events can also set the state directly. Cancellation or discard sets Cancelled. A payment draft alone does not settle the obligation (H-LEAVE-225 to H-LEAVE-228, H-LEAVE-237, H-LEAVE-383 to H-LEAVE-384).

## Main flows

### Establish the calendar

1. Submit a Holiday List Assignment for an employee or company. The form copies the selected list start. For a single date, take the latest employee assignment already started, then the latest company assignment already started. If neither has begun, try the earliest employee assignment, then the earliest company assignment. A direct target lookup omits these fallbacks (H-LEAVE-012 to H-LEAVE-015, H-LEAVE-238 to H-LEAVE-242).
2. For a range, end each assignment the day before the next one starts and clip to the request. Fill employee gaps with company coverage. Resolve any remaining gaps at their first day, then coalesce adjacent identical lists. The holiday list’s own end does not terminate the assignment. Missing coverage can raise an error or be suppressed for a caller such as the calendar (H-LEAVE-243 to H-LEAVE-247).
3. Fetch holidays for the resulting windows. The bulk path fetches a common envelope then partitions rows by list and interval. Repeated windows can retain duplicates. The ordinary employee wrapper includes weekly days. Skipping weekly days and selecting a weekly flag are separate choices (H-LEAVE-248 to H-LEAVE-252).
4. Configure optional days on the company leave period. Configure approval restrictions separately with company-wide and department block lists. A user exemption suppresses enforcement for that list. Warnings and calendar blocks still include exempt lists (H-LEAVE-025 to H-LEAVE-031, H-LEAVE-105 to H-LEAVE-111, H-LEAVE-156).

### Grant and maintain entitlement

1. Define Leave Types and annual policy details. On type selection the browser copies the maximum into the policy row. Choose a submitted policy and assign an employee. Period basis copies both dates. Joining basis uses joining as the start. The server fills a missing end with month end twelve months later. The form instead offers the joining date plus twelve months (H-LEAVE-032 to H-LEAVE-041, H-LEAVE-165 to H-LEAVE-168, H-LEAVE-185). The single-assignment endpoint behaves differently on a joining basis: a missing end is turned into today before validation, so the twelve month default is never applied and the assignment ends on the day it is created (H-LEAVE-183, H-LEAVE-404).
2. For each policy row skip unpaid leave, suppress ineligible carry and compute the initial award. A zero ordinary award creates a skip comment. An earned award can begin at zero with a schedule. Compensatory entitlement begins at zero and follows the ordinary zero-skip path. Save and submit retained grants. The test used to populate the grant’s period link compares the basis to `Leave Policy`, whereas date resolution recognizes `Leave Period` (H-LEAVE-169 to H-LEAVE-182).
3. For bulk work, choose a policy or a direct award. Filter visible active employees and remove those with overlapping submitted grants of the relevant types. Refreshing the table clears selections. Validate inputs, confirm the employees and use one savepoint per employee. One failure rolls back that employee’s work and creates a log. The panel publishes results to the initiating user after commit. The separate multiple-assignment endpoint returns successful names and shows failures directly (H-LEAVE-183 to H-LEAVE-196, H-LEAVE-287 to H-LEAVE-289, H-LEAVE-388 to H-LEAVE-389). The browser handler for the bulk call reads a result the server never returns, so its own refresh is skipped and the completion event does the refresh (H-LEAVE-196, H-LEAVE-389).
4. For carry, determine the latest predecessor ending before the new start. Store the transferred amount on it, post the carried and new quantities separately and expire the predecessor. A subsequent edit of new days reconciles against ledger entries. Manual, scheduled and compensatory increments each have different limits and effective dates (H-LEAVE-054 to H-LEAVE-086).
5. For holiday work, check the request against employment, holiday and attendance records. Credit the day after work ends. Increase a covering grant or create one through the covering period end. Cancellation reduces the grant with a zero floor but posts the entire negative work quantity. For a separate Leave Adjustment, preview the result and submit a signed ledger change against a selected allocation (H-LEAVE-002 to H-LEAVE-011, H-LEAVE-016 to H-LEAVE-024). Before a compensatory request changes an existing grant, the complete allocation validation runs, so any allocation refusal blocks the submission or cancellation. The recomputed total, carried days included, is then written into both the new-days and total-days fields (H-LEAVE-008, H-LEAVE-010, H-LEAVE-400).

### Request and decide leave

1. The form resolves the current employee, fetches balances and the approver and restricts the type picker to returned allocations plus visible unpaid types. Editing a reversed interval moves the other endpoint. A zero day-count response does not replace the displayed total. The server recounts on validation (H-LEAVE-087 to H-LEAVE-100, H-LEAVE-159 to H-LEAVE-163).
2. Check conflicts, continuous absence, blocks, payroll, attendance, optional days, service and approval authority. After insertion, notify a distinct approver through the mobile channel. On update handle open-draft email, sharing, refresh events and decision notifications independently (H-LEAVE-101 to H-LEAVE-121).
3. On approval traverse every date. Cancel submitted attendance and force-delete an existing record on an excluded holiday. Else rewrite an existing record or insert and submit one, using On Leave or Half Day with the other half Present. Notify the employee when enabled and post the days. Split first at carry expiry, otherwise at a required grant boundary. Recount each piece with the original half-day inputs (H-LEAVE-122 to H-LEAVE-123, H-LEAVE-127 to H-LEAVE-137).
4. Cancellation requests physical movement deletion, sends the configured notification, then directly cancels all noncancelled On Leave and Half Day attendance for the employee in the interval. This can affect attendance linked to another request. It does not reconstruct overwritten attendance. Publish refresh events afterwards (H-LEAVE-124 to H-LEAVE-126, H-LEAVE-133). For a request posted in two segments, ledger deletion is requested once for each segment that still recounts to a non-zero number. If both now recount to zero, for example after a holiday change, no ledger row is removed (H-LEAVE-402).

### Settle unused days

1. Choose an encashable type, employee and date. Resolve the covering grant, available balance, protected days, ceiling, requested quantity and salary rate in that order. A zero request selects all available eligible days (H-LEAVE-213 to H-LEAVE-221).
2. Submit either a payroll addition or a payable journal. Increase the grant’s encashed count and deduct days. In payment mode a separate form action constructs an employee Payment Entry draft for outstanding value. In payroll mode settlement depends on a matching earning in a Salary Slip (H-LEAVE-222 to H-LEAVE-224, H-LEAVE-227 to H-LEAVE-237).
3. Cancellation cancels a linked Additional Salary when present, reduces the encashed count without a floor, reverses accounting for payment mode, removes leave movements and refreshes status. The cancellation routine depends on a populated salary link and does not search by reference (H-LEAVE-225 to H-LEAVE-226). The payroll route never writes the new Additional Salary name into the encashment, so this step does nothing for it. The framework link check is then expected to refuse cancellation until the salary record is cancelled (H-LEAVE-223).

## Calculations

**Day count.** Count both endpoints. Deduct half a day when the integer flag is one and either the dates coincide or the selected half date is inside the interval. Deduct every employee holiday if the type excludes holidays. A half holiday still costs the full holiday subtraction. The list argument to the day counter is unused. The result has no floor, so validation must reject nonpositive requests. Consecutive absence uses the extended calendar span without half-day inputs (H-LEAVE-096 to H-LEAVE-098, H-LEAVE-103).

**Carry and total.** Sum fully contained predecessor movements that are unexpired or carried, without a document-status filter. Apply a truthy carry cap and round at unused-day precision. Round the sum of that result and new days at total precision. If a truthy type maximum binds, set total to the maximum and unused to maximum less new days without another round. There is no lower clamp on unused days. The separate cumulative check adds only new days to other grants’ totals (H-LEAVE-060 to H-LEAVE-066).

**Policy earning.** Ordinary joining proration multiplies annual days by inclusive service days divided by inclusive period days when joining is later than the start, then rounds to whole days. Earned proration uses system float precision. A regular earned instalment divides annual entitlement by 12, 4, 2 or 1 for monthly, quarterly, half-yearly or yearly accrual. Quarter-day and half-day string options round to the nearest multiple with even ties. Other truthy options use whole days. Blank skips this rounding (H-LEAVE-172 to H-LEAVE-177, H-LEAVE-197 to H-LEAVE-201). The initial award of a policy grant is capped at the annual entitlement, except for yearly earned types, and rounded to the precision of the new-days field (H-LEAVE-172).

Count elapsed periods by subtracting the initial period index from today’s index and including the current period only when its earning condition holds. Half years can be anchored at the effective start. Substitute the prorated joining instalment when eligible. Starting at the effective end, the initial award uses ordinary proration. The schedule can have an already credited opening row. Rows strictly before today are treated as attempted and credited. The first quantity can be replaced for late joining. When trimming nonyearly schedules, include already credited rows in the running sum and reduce or stop future rows at the rounded remaining quota (H-LEAVE-174 to H-LEAVE-182). A grant made exactly on the last day of a period can also gain an unattempted row for that same day, although the opening award already covers the period (H-LEAVE-180).

**Balance reconstruction.** Use the following order when a request appears to have enough days but fails the consumption check (H-LEAVE-099 to H-LEAVE-100, H-LEAVE-138 to H-LEAVE-152).

1. Gather submitted paid, unexpired allocation and adjustment entries starting by the query date. Use the ordinary end for noncarry rows and parent coverage for carry rows. Group by employee and type, separating new and unused quantities and retaining the outer bounds.
2. Use the query date as usage horizon unless the caller requests the full grant. Find a carried end between the grant start and the requested end. Get signed usage and the first ordinary expiry strictly before the horizon. Contained applications and encashments contribute signed days. Recount partially intersecting applications on the clipped interval. Expired allocation rows contribute to usage only when explicitly included.
3. Without both carry expiry and unused days, add signed usage and the early expiry amount to total. With both, count usage through carry expiry separately from later usage through grant end. Apply early use to carry first and transfer any excess to later use. After expiry omit the carry remainder. Through expiry limit only positive consumable carry to the inclusive days left before expiry. Add new days, later signed use and the early expiry amount to each remainder.
4. Cap positive consumption at the inclusive days from the query date through grant end. Preserve the displayed balance independently. Validation compares rounded consumption with requested days. The dashboard separately computes expired days as the positive remainder of allocated less remaining less taken. Pending days sum full Open requests with an endpoint in range, even when part lies outside it.

**Encashment.** Start with grant total less transferred-out days plus signed usage through the sale date. Subtract a configured protected amount with a zero floor, then apply a truthy maximum. Use the latest eligible submitted salary assignment’s rate, falling back to the structure rate and then zero. Multiply chosen days by a positive rate without an explicit rounding step. A nonpositive rate gives zero. Payment reconciliation takes the absolute sum of undelinked advance entries for company and voucher and rejects an excess over the obligation (H-LEAVE-215 to H-LEAVE-221, H-LEAVE-228).

**Precision.** Numeric string conversion removes commas, with failed float conversion yielding zero. Integer coercion can truncate via a float. Preserve the function-specific defaults. For example, adjustment rounding falls back to three places and the application consumption comparison to two. The application total field has one decimal. Increment rounding is separate from system commercial, bankers or legacy bankers rounding. Paid status rounds the paid side using currency-field precision. See H-LEAVE-001, H-LEAVE-099, H-LEAVE-173, H-LEAVE-198, H-LEAVE-226, H-LEAVE-328 and H-LEAVE-383.

## Ledger postings

Leave entries use signed days. A positive quantity increases entitlement. The normal cancellation path deletes rows by transaction name and can also delete a separately selected expiry. It bypasses direct ledger cancellation. Direct cancellation accepts an expiry and clears the allocation expiry flag, or accepts an adjustment without that write. Other direct cancellations fail (H-LEAVE-042 to H-LEAVE-047). When the deleted transaction is an application, encashment or adjustment, the search for a related expiry row has no creation date to match, so it can remove the newest ordinary expiry row of the employee and leave type from any day (H-LEAVE-046).

| Event | Movement or accounts | Date and reversal | Rules |
|---|---|---|---|
| Grant | Post unused days separately when nonzero, then new days even when zero. | Both begin at grant start. Carry ends at the earlier of grant end and start plus configured days less one. Remove movements and reset predecessor transfer on cancellation. | H-LEAVE-068 to H-LEAVE-071 |
| Submitted edit | Post new days minus submitted noncarry grant ledger sum, including expiries, rounded at new-day precision. | Use the entire interval even for a zero difference. | H-LEAVE-074 |
| Extra grant | Post the signed increment as noncarry. Manual posting uses the request even when the stored total is capped. Automatic credit uses the trimmed amount and skips zero. | Effective day through grant end under the grant reference. | H-LEAVE-075 to H-LEAVE-077, H-LEAVE-205 to H-LEAVE-208 |
| Holiday work | Credit inclusive days less any half day. | From the following day. A cancellation adds a negative increment even when the stored reduction was clamped. | H-LEAVE-007 to H-LEAVE-010 |
| Adjustment | Allocate preserves the input sign. Reduce negates it. | Use adjustment dates and unpaid flag. Cancel by deletion. | H-LEAVE-016 to H-LEAVE-021 |
| Application | Deduct approved days with unpaid flag and segment calendar. Omit zero segments on splits. | At most two segments on the chosen path. Delete on cancellation. A past noncarry grant covering the posting date can also receive a positive offset at its end, even after rejection. | H-LEAVE-122 to H-LEAVE-125, H-LEAVE-134 to H-LEAVE-137 |
| Ordinary expiry | Negate the nonzero submitted employee and type sum through grant end, with no lower bound. A deficit produces a credit. | Use supplied date or grant end. Flag the grant even for zero. | H-LEAVE-049 to H-LEAVE-050 |
| Carry expiry | Negate only a positive sum of carry and signed use including expiries. | Post on the carried end, marked carried and expired. Leave allocation status unchanged. | H-LEAVE-051 |
| Cash-out | Deduct chosen days. For an already ended noncarry grant also credit those days at grant end. | Deduct on sale date. Neither offset path tests for an actual expiry. Cancel by deletion. | H-LEAVE-222 to H-LEAVE-225 |
| Payroll | Submit Additional Salary for the full amount in encashment currency using the type’s earning component without overwrite. | Payroll date equals sale date. Cancellation follows the salary link. | H-LEAVE-223, H-LEAVE-225, H-LEAVE-227 |
| General and payment ledgers | Credit employee payable first and debit expense for the full amount with cost center. Supply the same figures in company and account currency. | Use posting date. Reverse payment effects and swap each currency side. Immutable reversals use today and remain active. | H-LEAVE-229 to H-LEAVE-233, H-LEAVE-384 |

For the payable route, check fiscal year and account currencies even though both account amounts are supplied. Foreign accounts require a rate. Transaction currency uses the document currency or company fallback. Matching document and account currencies use the account-side amount. Otherwise divide the base amount by the document conversion rate without explicit precision. The two-place foreign conversion fallback concerns missing account amounts. Do not apply it again to populated sides (H-LEAVE-230 to H-LEAVE-231). Leave Encashment has no `conversion_rate` field, so in the standard definition a payable or expense account in a foreign currency is always refused (H-LEAVE-230).

## Validations by document

| Document | Refusal boundary or exception | Rules |
|---|---|---|
| Holiday List Assignment | Start must lie within the list. A submitted target with identical start conflicts regardless of category or list. | H-LEAVE-012 to H-LEAVE-013 |
| Leave Period | End must be later than start. Company overlaps include equal endpoints, enclosing periods and inactive rows. | H-LEAVE-030, H-LEAVE-264 |
| Leave Block List | Reject the first repeated child date. The weekly tool skips already present dates. | H-LEAVE-025 to H-LEAVE-027 |
| Leave Type | Prevent unpaid conversion with any current grant, simultaneous earned and compensatory flags, or simultaneous unpaid and partial pay. Partial salary fraction must lie in [0, 1]. A reduced earned limit can warn without blocking. | H-LEAVE-035 to H-LEAVE-039 |
| Leave Policy and Leave Policy Assignment | Enforce positive type maxima per detail. Reject submitted employee assignment overlap across policies and repeated allocation. Warn about ineligible carry and disable it per type. | H-LEAVE-032, H-LEAVE-165 to H-LEAVE-170 |
| Leave Control Panel | Required inputs vary by date basis and award mode. Zero direct days, reversed dates and empty selections fail. | H-LEAVE-186 to H-LEAVE-188, H-LEAVE-287 |
| Leave Allocation | Reject reversed dates, submitted employee/type overlap, unpaid type, disallowed predecessor carry, a later carry grant, excess duration unless allowed and cumulative excess. Zero requires earned or compensatory type. Submitted edits protect scheduled awards and compare approved usage to the existing total. | H-LEAVE-054 to H-LEAVE-066, H-LEAVE-072 to H-LEAVE-077 |
| Leave Adjustment | Refuse a second submitted adjustment for employee and allocation, zero after rounding, excess allocation or a reduction beyond balance. The nonzero check alone would permit negative input, but the quantity field requires a nonnegative value. | H-LEAVE-001, H-LEAVE-017 to H-LEAVE-020, H-LEAVE-314 |
| Compensatory Leave Request | Check activity, chronology, start no later than today, employment bounds, half date, overlap and type. Require holiday coverage and enough qualifying attendance rows. Any half attendance requires matching one such date. The day after work needs an active period. | H-LEAVE-002 to H-LEAVE-007, H-LEAVE-260 to H-LEAVE-264, H-LEAVE-275 |
| Attendance Request (shared date guards) | The 366 inclusive day ceiling and the permission to start in the future belong to this document from another package, not to Compensatory Leave Request. | H-LEAVE-261, H-LEAVE-263 |
| Leave Application | Enforce chronology, half date, paid coverage unless negative is allowed, future carry protection, positive duration, balance except rejection, overlap, continuous days, blocks, payroll, attendance, optional calendar, service and approval controls. Refuse a split across two nonadjacent grants on submission. | H-LEAVE-087 to H-LEAVE-113, H-LEAVE-122, H-LEAVE-135 |
| Leave Encashment | Check activity, salary assignment, grant, eligibility, upper quantity bound and positive payout. Payroll needs an earning component. Payment mode requires accounts and cost center. | H-LEAVE-213 to H-LEAVE-223, H-LEAVE-228 to H-LEAVE-232, H-LEAVE-353 to H-LEAVE-354 |
| Leave Ledger Entry | Allow a single date. Reject reversed dates, unsupported direct cancellation and removal of grant movements with contained application movements, regardless of application ledger status. | H-LEAVE-042 to H-LEAVE-047 |

Application overlap spans all leave types and includes Open or Approved requests below cancelled document status. The exception requires matching half dates, both half flags, and either a half-day request or touching endpoints. A full day already accounted for by other halves blocks the exception. Consecutive-day checks instead follow calendar neighbors of the same type. Unpaid payroll protection checks whether a submitted slip covers either request endpoint. A slip strictly inside the request is missed. The attendance test includes submitted Present or Work From Home rows with the half-day status filtered unequal to Absent (H-LEAVE-101 to H-LEAVE-108).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| HR Settings `restrict_backdated_leave_application` and `role_allowed_to_create_backdated_leave_application` | Restriction defaults off. When enabled a past start needs a configured role held by the session user. | H-LEAVE-088 |
| HR Settings `prevent_self_leave_approval` | Off by default. A workflow bypasses the self-approval restriction. | H-LEAVE-112, H-LEAVE-163 |
| HR Settings `leave_approver_mandatory_in_leave_application` | Off by default. When enabled require an approver on noncancelled documents. | H-LEAVE-113 to H-LEAVE-118 |
| HR Settings `send_leave_notification`, `leave_approval_notification_template`, `leave_status_notification_template` and application `follow_via_email` | Both switches default on. Missing templates warn and stop the corresponding email. Mobile notifications have independent guards. | H-LEAVE-119 to H-LEAVE-129, H-LEAVE-330 |
| HR Settings `show_leaves_of_all_department_members_in_calendar` | Off by default. Enables permission bypass for department leave events. | H-LEAVE-153 to H-LEAVE-155 |
| HR Settings `auto_leave_encashment` | Off by default. Enables draft generation after expiry. | H-LEAVE-211 to H-LEAVE-212 |
| Leave Type `is_lwp`, `is_ppl`, `fraction_of_daily_salary_per_leave` | Both flags default off. Unpaid leave skips allocation requirements and has a payroll lock. Partial pay requires a fraction. | H-LEAVE-035 to H-LEAVE-038, H-LEAVE-091 to H-LEAVE-094, H-LEAVE-107, H-LEAVE-381 |
| Leave Type `include_holiday` and `is_optional_leave` | Both default off. Inclusion retains holidays for day count and attendance. Optional leave requires every date on the first applicable period’s optional list. | H-LEAVE-097, H-LEAVE-110 to H-LEAVE-111, H-LEAVE-130 |
| Leave Type `allow_negative` and `allow_over_allocation` | Both default off. The first relaxes grant coverage and changes shortage to a warning. The second changes the duration check to a warning. | H-LEAVE-059, H-LEAVE-073, H-LEAVE-093 to H-LEAVE-100 |
| Leave Type `applicable_after`, `max_continuous_days_allowed`, `max_leaves_allowed` | Positive waiting days exclude insufficient nonnegative service. A truthy continuous limit applies across neighboring requests. The grant maximum affects policy, carry, adjustments and later credits. | H-LEAVE-019, H-LEAVE-032, H-LEAVE-060, H-LEAVE-065, H-LEAVE-095, H-LEAVE-104, H-LEAVE-206 |
| Leave Type `is_carry_forward`, `maximum_carry_forwarded_leaves`, `expire_carry_forwarded_leaves_after_days` | Eligibility defaults off. Truthy caps limit transfer and truthy expiry days shorten validity from the first day. | H-LEAVE-063 to H-LEAVE-069, H-LEAVE-378 to H-LEAVE-381 |
| Leave Type `is_compensatory`, `is_earned_leave`, `earned_leave_frequency`, `allocate_on_day`, `rounding` | Both flags default off. Work or time drives credit. Last Day is the default. The form offers joining day only monthly. | H-LEAVE-036, H-LEAVE-041, H-LEAVE-172 to H-LEAVE-182, H-LEAVE-197 to H-LEAVE-201, H-LEAVE-379 to H-LEAVE-382 |
| Leave Type `allow_encashment`, `non_encashable_leaves`, `max_encashable_leaves`, `earning_component` | Off by default. Protect days before applying the ceiling. The component feeds payroll. | H-LEAVE-217 to H-LEAVE-223, H-LEAVE-379 to H-LEAVE-382 |
| Leave Encashment `pay_via_payment_entry` | Defaults off for payroll. Enabling selects payable accounting. | H-LEAVE-222 to H-LEAVE-233, H-LEAVE-353 |
| System Settings `float_precision`, `rounding_method`, `currency_precision`, `use_number_format_from_currency` | Determine quantity rounding and currency field precision with distinct fallback paths. | H-LEAVE-001, H-LEAVE-099, H-LEAVE-383 |
| Accounts Settings `use_legacy_budget_controller` | Skips the initial nonlegacy budget check when selected. | H-LEAVE-232 |
| HR Settings `allow_geolocation_tracking` | Defaults off. Point generation also requires both coordinates to be truthy. | H-LEAVE-282 |

## Scheduled and background work

The `daily_long` registration lists these three jobs in this order. Keep the selection dates distinct.

1. `process_expired_allocation` scans allocation entries ending before today, without an outer submission or expired filter. Another submitted allocation row with the same reference suppresses a candidate if their carry flags match or the other is noncarry and its type lacks a positive carry expiry period. Dispatch survivors by carry flag. The immediate expiry action runs this whole scan (H-LEAVE-048 to H-LEAVE-051, H-LEAVE-082). Because of that sibling test, an allocation holding more than one noncarried credit, such as after earned accrual or a submitted edit, is never expired on its noncarried side by the scan (H-LEAVE-403).
2. `generate_leave_encashment` checks the automatic setting, then selects encashable allocations ending yesterday without checking status or previous drafts. Skip missing employee, missing end or no eligible salary assignment. Insert drafts without submitting them (H-LEAVE-211 to H-LEAVE-212). Grants made from a policy assignment carry no leave period, which the encashment requires, so their insert is expected to fail. One failed insert stops the rest of the run (H-LEAVE-171, H-LEAVE-212).
3. `allocate_earned_leaves` selects submitted current grants for earned types with both policy links and an employee whose status differs from Left. Use one unattempted schedule row for today or compute the expected date and prorated amount when there is no schedule. Missed days do not catch up. Cap positive nonyearly awards by annual quota, then apply the type maximum to positive awards. A full type ceiling raises an error. Even a zero success completes every matching schedule row. Failures during crediting mark the date attempted and failed, log the error and lead to a combined email to enabled HR Managers. Manual retry uses the stored amount and date (H-LEAVE-080 to H-LEAVE-081, H-LEAVE-202 to H-LEAVE-210). Without a schedule nothing records that today was credited, so a second run on the same day credits again, limited only by the annual and type ceilings (H-LEAVE-203).

The panel publishes separate completion events after commit. The browser replaces existing listeners and distinguishes all-failed, mixed and successful batches. Other HR alerts can enqueue email for enabled HR User and HR Manager recipients with document access, excluding Administrator (H-LEAVE-189 to H-LEAVE-190, H-LEAVE-286, H-LEAVE-389).

**Other hook consumers.** The employee holiday hook resolves the date-specific calendar. Updating or deleting a Holiday List invalidates the salary holiday cache. Leave Type cache clearing invalidates the salary type map. Timesheet validation rejects Inactive employees. Loan validation checks salary deduction prerequisites, currency and term. The bank matching hook can contribute an expense claim query for a positive withdrawal. The app screen allows Administrator and otherwise requires an internal user with Employee read permission. Leave Encashment is a payable advance reference for outstanding updates (H-LEAVE-040, H-LEAVE-240, H-LEAVE-253, H-LEAVE-275 to H-LEAVE-280, H-LEAVE-284, H-LEAVE-384).

## Callable methods

These are the package’s whitelisted methods. A class-qualified method operates on a document. The same short name can identify different endpoints.

| Method | Purpose | Rule IDs |
|---|---|---|
| `hrms.hr.doctype.leave_adjustment.leave_adjustment.get_leave_allocation_for_posting_date` | Find visible submitted grants covering the posting date. | H-LEAVE-022 |
| `hrms.hr.doctype.leave_adjustment.leave_adjustment.get_allocated_leave_types` | Search by employee for type and grant pairs. | H-LEAVE-023 |
| `hrms.hr.doctype.leave_block_list.leave_block_list.LeaveBlockList.set_weekly_off_dates` | Append missing weekly dates and their reason. | H-LEAVE-026 |
| `hrms.hr.doctype.leave_ledger_entry.leave_ledger_entry.expire_allocation` | Expire a single writable grant and mark it expired. | H-LEAVE-049 to H-LEAVE-050 |
| `hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.set_total_leaves_allocated` | Recompute carry and total with grant and employee access checks. | H-LEAVE-067 |
| `hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.allocate_leaves_manually` | Apply a dated manual credit and record an audit comment. Adds no permission or document status check of its own; the framework handler checks read access only. | H-LEAVE-075 to H-LEAVE-077, H-LEAVE-401 |
| `hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.get_monthly_earned_leave` | Preview an instalment using the linked employee, type and policy. | H-LEAVE-078 |
| `hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.create_leave_adjustment` | Create and submit an adjustment for the grant. | H-LEAVE-079 |
| `hrms.hr.doctype.leave_allocation.leave_allocation.LeaveAllocation.retry_failed_allocations` | Retry selected failed schedule dates with write permission. | H-LEAVE-080 to H-LEAVE-081 |
| `hrms.hr.doctype.leave_allocation.leave_allocation.expire_carried_forward_allocation` | Run the complete expiry scan with grant submit permission. | H-LEAVE-082 |
| `hrms.hr.doctype.leave_application.leave_application.get_number_of_leave_days` | Count chargeable days with half-day and holiday inputs. | H-LEAVE-097 |
| `hrms.hr.doctype.leave_application.leave_application.get_holidays` | Count employee holidays in an interval. | H-LEAVE-098 |
| `hrms.hr.doctype.leave_application.leave_application.get_leave_approver` | Resolve a direct or department approver. | H-LEAVE-116 |
| `hrms.hr.doctype.leave_application.leave_application.get_leave_approver_and_mandatory` | Return the approver and requirement flag after an employee read check. | H-LEAVE-117 |
| `hrms.hr.doctype.leave_application.leave_application.get_mandatory_approval` | Return the leave approval setting or the expense setting for other types. | H-LEAVE-118 |
| `hrms.hr.doctype.leave_application.leave_application.get_leave_balance_on` | Return the displayed balance and optionally the consumption limit. | H-LEAVE-141 to H-LEAVE-148 |
| `hrms.hr.doctype.leave_application.leave_application.get_leave_details` | Return the type breakdown, approver and visible unpaid choices. | H-LEAVE-151 to H-LEAVE-152 |
| `hrms.hr.doctype.leave_application.leave_application.get_events` | Build leave, blocked-day and holiday events. | H-LEAVE-153 to H-LEAVE-157 |
| `hrms.hr.doctype.leave_policy_assignment.leave_policy_assignment.create_assignment` | Save a single assignment draft. | H-LEAVE-183 |
| `hrms.hr.doctype.leave_policy_assignment.leave_policy_assignment.create_assignment_for_multiple_employees` | Submit independent assignments and return successful names. | H-LEAVE-184 |
| `hrms.hr.doctype.leave_control_panel.leave_control_panel.LeaveControlPanel.allocate_leave` | Validate and dispatch a direct or policy batch. | H-LEAVE-186 to H-LEAVE-190 |
| `hrms.hr.doctype.leave_control_panel.leave_control_panel.LeaveControlPanel.get_employees` | Return visible eligible candidates after overlap exclusion. | H-LEAVE-191 to H-LEAVE-192 |
| `hrms.hr.doctype.leave_control_panel.leave_control_panel.LeaveControlPanel.get_latest_leave_period` | Find the most recently starting active period, including a future one. | H-LEAVE-193 |
| `hrms.hr.utils.get_monthly_earned_leave` | Calculate the frequency-based instalment with optional proration. | H-LEAVE-197 to H-LEAVE-201 |
| `hrms.hr.doctype.leave_encashment.leave_encashment.LeaveEncashment.get_leave_details_for_encashment` | Populate grant, balance, quantity and amount for preview. | H-LEAVE-214 to H-LEAVE-220 |
| `hrms.hr.utils.get_employee_field_property` | Return a readable employee field and metadata with masking applied. | H-LEAVE-259 |
| `hrms.hr.utils.get_leave_period` | List overlapping active company periods subject to read and select rights. | H-LEAVE-268 to H-LEAVE-269 |
| `hrms.hr.utils.set_geolocation_from_coordinates` | Set a geographic point on the supplied document when enabled. | H-LEAVE-282 |

## India-specific behaviour

The leave calculations above are shared. India-specific dispatch in this package concerns payroll tax. Use the flagged company country when available, otherwise the country flag or system country. Resolve the last registered regional implementation. Without overrides, the housing calls return empty mappings and marginal relief returns null (H-LEAVE-290).

* Annual housing relief requires configured basic and housing components. Limit each salary assignment to the payroll timeline and preview qualifying structures. Weight basic and housing earnings by inclusive days, whole weeks, whole fortnights, inclusive months or half the month count according to frequency. With housing pay and rent, take the least of housing pay, annual rent less 10% of basic and 50% of basic in a metro city or 40% elsewhere. Floor relief at zero and divide positive annual relief by twelve for monthly relief (H-LEAVE-270, H-LEAVE-285, H-LEAVE-291 to H-LEAVE-293).
* With a rent payment require both bounds, a difference of at least fourteen days and no submitted proof for the employee and payroll period with an endpoint inside the interval. Divide inclusive days by thirty, round to the nearest half with even ties, derive monthly rent from the payment and multiply monthly relief by that factor (H-LEAVE-294 to H-LEAVE-295).
* With a truthy ceiling and earnings strictly between threshold and ceiling, cap tax at earnings less threshold. Otherwise preserve the supplied tax (H-LEAVE-296).

## Reports

### Employee Leave Balance

This report explains how opening days become closing days by employee and type. Company and both dates are required. The form uses the default company and first period covering today. End must follow start. Optional filters include employee, department and employee status, initially Active. Company changes clear employee. Restricted users can default to their own employee. Consolidation defaults on and is visible without an employee filter (H-LEAVE-391 to H-LEAVE-392).

Columns are leave type, employee identifier and name, opening, allocated, taken, expired and closing days. For visible employees and types in ascending type order, skip pairs without a submitted movement beginning by report end and suppress all-zero rows. With multiple employees, consolidation uses a heading for each populated type. A selected employee enables chart series for nonzero closing balances (H-LEAVE-392 to H-LEAVE-394).

* Sum submitted unexpired noncarry allocations and adjustments starting in range as new awards. Sum submitted unexpired carry allocations starting in range separately.
* If the predecessor ends the day before the report starts, open with carry and show only new awards as allocated. Otherwise open with the prior day’s balance and include carry in allocated.
* Negate signed usage for taken days. Take the absolute sum of submitted expired grant entries with either endpoint in range, rounding expiry before subtraction. Closing equals opening plus allocated less taken less rounded expiry. Round outputs at integer system float precision (H-LEAVE-393).

### Leave Ledger

This report answers which submitted movements lie entirely within the window. The form starts with year bounds, falling back to the first current period of the default company when either date is missing. Filter by company, employee, department, employee status (initially Active), leave type, reference name and transaction type. The transaction choices cover allocations, applications, adjustments and encashments. The separate ledger list picker omits adjustments (H-LEAVE-053, H-LEAVE-395).

The employee join supplies department and status filtering. Order by employee, type and start. Columns identify the ledger row, employee and name, creation date, interval, signed days, type, transaction type and link, carry, expiry and unpaid flags, company and holiday list. Negative days are red and other quantities green. Sum signed days with missing amounts treated as zero. Both employee and type filters force a total even for no matches. Otherwise require a selected employee or a single resulting employee and exactly one resulting type (H-LEAVE-396 to H-LEAVE-397).

For reconciliation, consider a request that starts before the reporting window and ends inside it. Leave Ledger omits that row because the start is outside. Employee Leave Balance can still include the part inside the window through its clipped usage calculation. A carry amount may also appear in opening days instead of allocated days. Check these boundaries before treating a difference as missing data (H-LEAVE-145, H-LEAVE-393, H-LEAVE-396).

### Application calendar and form balances

For Employee users, department events precede general events. Include overlapping Open and Approved requests below cancelled status and deduplicate whole event objects. Append blocks and holidays. Leave events expose dates, combined employee and type title, color, status and identifier. The form’s balance table normally includes usage through grant end. The salary-slip option stops at the selected date. These views use different horizons from the two transaction reports (H-LEAVE-151 to H-LEAVE-157, H-LEAVE-160, H-LEAVE-164, H-LEAVE-390). The table on the application form lists, per leave type, allocated, expired, used, pending and available days, shows available in green only when its integer value is above zero, and says so when there are no allocations (H-LEAVE-399).

## Porting notes

* Keep calendar dates separate from creation timestamps. The expiry deletion heuristic searches by a creation-day prefix. A missing timestamp can leave an empty prefix. Transaction name deletion does not require a matching type. Preserve query scope explicitly in compatibility tests (H-LEAVE-044 to H-LEAVE-047).
* Reproduce access checks at their actual boundaries. Some queries observe user permissions, others read all matching rows, and posting paths can bypass insertion permissions. Several first-match lookups have no ordering. The two adjustment searches inherit creation-descending order with no effective page limit (H-LEAVE-022 to H-LEAVE-023, H-LEAVE-045, H-LEAVE-115, H-LEAVE-398).
* Keep the employee savepoint, after-commit event, direct field write, update-without-modification-time and document submission operations distinct. Replaying every write as a full save can retrigger notifications or validation. Concurrent overlap checks, read-add-write credits, retry attempts and expiry draft scans need race tests. The shown selection and update steps alone do not establish exclusive processing (H-LEAVE-056, H-LEAVE-077, H-LEAVE-081, H-LEAVE-189 to H-LEAVE-190, H-LEAVE-203 to H-LEAVE-212, H-LEAVE-222).
* Preserve the compound indexes on ledger transaction type and name, and on application employee, start and end. Long attendance intervals make per-day reads and writes. Consecutive checks recurse through adjacent requests. Balance reporting scans employee/type pairs. Batch holiday resolution already groups multiple lists in one envelope (H-LEAVE-052, H-LEAVE-103, H-LEAVE-130 to H-LEAVE-132, H-LEAVE-158, H-LEAVE-249, H-LEAVE-392).
* Check the difference between the scheduled and older unscheduled earned paths, especially anchored half years and short months. Joining-day eligibility compares day numbers but the expected date can fall back to month end. Treat a missed schedule date and an attempted failure as different states (H-LEAVE-176, H-LEAVE-200 to H-LEAVE-209).
* Keep shared HR helpers separate from leave transactions. For example, cancelling employee history changes can delete matching child rows without a parent condition. Benefit totals filter submitted payroll or claims, while employee self-service restrictions look for a base-level writer outside the two employee roles (H-LEAVE-255 to H-LEAVE-258, H-LEAVE-265 to H-LEAVE-274).

* Decide the intended behaviour before reproducing four observed traps: manual credit needs only read access through the form handler (H-LEAVE-401), allocations with several credits escape nightly expiry (H-LEAVE-403), a joining-based draft created through the endpoint ends today (H-LEAVE-404), and compensatory changes fold carried days into the new-days field (H-LEAVE-008, H-LEAVE-400).

## Open questions

1. Which site-specific budget rules, dimensions, merges and payment ledger adjustments affect the final posted accounting rows after the encashment handoff (H-LEAVE-232)?
2. Which payment defaults and exchange-rate provider values determine the final editable payment draft on the target site (H-LEAVE-237)?
3. Which salary structure formulas and rounding choices determine each employee’s preview earnings for Indian housing relief (H-LEAVE-292)?
4. Is removing an expiry row while cancelling a non-allocation transaction intended (H-LEAVE-046)?
5. Is the missed expiry of allocations with several credits intended, or covered by another process (H-LEAVE-403)?
6. Must callers of the single-assignment endpoint always send an end date on a joining basis (H-LEAVE-404)?
7. Do deployment controls restrict the manual allocation method beyond read access (H-LEAVE-401)?
8. Is the blank leave period on assignment-made allocations intended (H-LEAVE-171), and do site defaults fill the currency of automatic encashment drafts (H-LEAVE-212)?
9. Framework behaviour read from code and not observed: permission flags kept between insert and submit (H-LEAVE-009), link checks on cancelling a linked allocation (H-LEAVE-010), a lookup with an empty block list name (H-LEAVE-029), the bulk response handler failure (H-LEAVE-196) and stale history rows after deletion (H-LEAVE-257).
10. The Leave Allocation list indicator tests a status field that the definition does not have, so it may never appear (H-LEAVE-083). No caller was found for the benefit totals or the bulk status message helper (H-LEAVE-271, H-LEAVE-272, H-LEAVE-281).
