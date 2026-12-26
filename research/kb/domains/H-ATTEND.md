# Attendance, shifts, check-ins and overtime

## Purpose and scope

A shift describes expected work. An assignment places a particular employee on that shift. A check-in records an instant, while attendance records the conclusion for a working date. The two dates can differ after midnight. Overtime follows a third timeline, the payroll period. For example, a punch after midnight may close yesterday's shift and add hours to yesterday's attendance. Pay generated from that attendance uses the end of the overtime period as its payroll date (H-ATTEND-119–H-ATTEND-131, H-ATTEND-170, H-ATTEND-101).

This chapter covers the pinned HRMS package, its browser actions and its interfaces to holiday assignments, leave, payroll and the document framework. The rule identifiers refer to the accompanying JSON Lines file. The metadata ranges in the table include the detailed field constraints, visibility rules, defaults, naming and role grants.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags and rules |
|---|---|---|---|---|
| Shift Type | A reusable work interval and marking policy | Start, end, margins, cutoffs, grace, sync time, color | Holiday List and Overtime Type | Named by the creator, saved without submission. Its connections list marks, punches, requests and assignments. H-ATTEND-313–H-ATTEND-329, H-ATTEND-362 |
| Shift Location | A permitted workplace | Unique location name, coordinates, map, radius | Referenced from assignments | Named from the location name, saved without submission. H-ATTEND-296–H-ATTEND-299 |
| Shift Schedule | A repeating calendar pattern | Frequency and repeated weekday rows | One Shift Type | Named by the creator and submittable. H-ATTEND-305–H-ATTEND-307 |
| Shift Schedule Assignment | An employee's calendar generator | Enabled flag, last generated boundary, status, company, location | Employee, Shift Schedule and the assignments it produces | Saved without submission. Enabled controls extension. H-ATTEND-308–H-ATTEND-312 |
| Shift Assignment | A dated allocation | Start, optional end, Active or Inactive, overtime type | Employee, company, type, location, optional request or schedule assignment | Submittable. End can change after submission. H-ATTEND-277–H-ATTEND-282 |
| Shift Request | A proposed allocation for approval | Interval, approver and decision | Employee, type and resulting assignment | Submittable after a decision. Lists the assignments it produced. H-ATTEND-300–H-ATTEND-304, H-ATTEND-360 |
| Shift Assignment Tool | A batch assignment and decision form | Action, employee filters, dates and selections | Types, schedules and requests | Singleton. H-ATTEND-283–H-ATTEND-295 |
| Employee Checkin | One employee punch | Whole-second time, direction, device, location, skip flag, off-shift flag, nominal and buffered bounds | Employee, Shift Type, overtime policy and resulting Attendance | Saved without submission. Linking restricts time edits, and only some roles may set the time at all. H-ATTEND-246–H-ATTEND-253, H-ATTEND-348 |
| Attendance | The day's mark for an employee, optionally by shift | Working date, status, other half, times, hours, flags and overtime | Employee, type, leave and correction request | Submittable. Cancellation releases punches. Lists its linked punches. H-ATTEND-213–H-ATTEND-227, H-ATTEND-355 |
| Attendance Request | A correction covering one or more days | Period, reason, shift, holiday and half-day choices | Employee and affected Attendance records | Submittable. A correction can take ownership of an existing mark. Lists its linked marks. H-ATTEND-228–H-ATTEND-234, H-ATTEND-355 |
| Employee Attendance Tool | A day-based marking form | Selection filters, status, shift and other-half controls | Employees and Attendance | Virtual singleton. H-ATTEND-235–H-ATTEND-245 |
| Overtime Type | A pay policy | Maximum hours, rate basis, rate and multipliers | Input earnings and output Salary Component | Named by the creator, saved without submission. H-ATTEND-268–H-ATTEND-276 |
| Overtime Salary Component | One eligible earning | Salary component | Child of Overtime Type | Editable child. H-ATTEND-258–H-ATTEND-260 |
| Overtime Slip | One employee's overtime for a period | Posting date, dates, totals and details | Payroll Entry, employee, company and generated Additional Salary | Submittable. H-ATTEND-261–H-ATTEND-267 |
| Overtime Details | One day of claimed time | Date, duration, type and standard hours | Child of Overtime Slip, optionally sourced from Attendance | Editable child. H-ATTEND-254–H-ATTEND-257 |

Several of these documents show the employee name as their title, and attendance can also be searched by employee, name, date and status (H-ATTEND-350). A new record fills a selection that has no default with its first option: a shift type starts with alternating punches and outer-span hours, a schedule with weekly frequency and an attendance request with work from home (H-ATTEND-341, H-ATTEND-349).

## Lifecycle and states

Keep document state separate from business status. Draft, submitted and cancelled have document values 0, 1 and 2. A submitted assignment may be Inactive. A rejected shift request can be submitted. A submitted attendance record can have a main status of Half Day and a second status of Absent or Present, with a separate flag controlling further edits. Draft marks and requests participate in several duplicate checks. The calendar and payroll queries use different state filters (H-ATTEND-022, H-ATTEND-046, H-ATTEND-090, H-ATTEND-112, H-ATTEND-116, H-ATTEND-154).

The framework applies new-document defaults, establishes identity and permissions, runs insert hooks, names the document and persists parent and child data. Normal submission validates, runs the pre-submit hook, persists and calls the update hook before the submit hook. Direct field writes omit normal validation. Cancellation runs its own hooks before the final link checks. Amendments require a cancelled predecessor and copy file associations. Unless a naming override selects ordinary naming, amendments use a suffix counter. Ordinary series use current time and a counter per expanded prefix (H-ATTEND-335–H-ATTEND-341).

* **Attendance.** Approved leave can replace the submitted values during validation. With no matching leave, a manually supplied leave or half-day status remains in place, the other half becomes Absent and editing closes. Cancellation locks and clears links on check-ins. Update and deletion schedule a calendar refresh after commit (H-ATTEND-019–H-ATTEND-029).
* **Attendance Request.** The draft preview distinguishes skips from overwrites. Submission inserts or modifies marks. Cancellation cancels all submitted marks for the employee linked to that request, including overwritten ones. There is no snapshot restoration (H-ATTEND-045–H-ATTEND-058).
* **Shift Request.** Creation can notify the approver. Sharing grants submit access where needed. Changing the populated approver removes the previous share. Clearing the approver bypasses this work. A decision change can notify the employee. Approval creates a submitted assignment with bypassed permissions. Rejection produces none. Cancellation cascades to submitted assignments for this employee and request. Discard writes Cancelled (H-ATTEND-150–H-ATTEND-156). A batch decision traps a failed submission without a rollback, so a request can stay Approved with no assignment, or stay a draft that already carries the decision (H-ATTEND-359).
* **Shift Assignment.** Cancellation checks punches and then attendance before deactivating the row. Neither check finds anything when the assignment has no end date (H-ATTEND-333). Expiry is a separate direct status change. A roster bridge can directly cancel and delete a successor without ordinary cancellation processing (H-ATTEND-018, H-ATTEND-110–H-ATTEND-111, H-ATTEND-118).
* **Overtime Slip.** Saving imported details and submitting pay are separate operations. A submitted Additional Salary referencing the slip can block cancellation. No corresponding negative salary is generated here (H-ATTEND-092, H-ATTEND-101, H-ATTEND-347).

## Main flows

### Plan work and revise the roster

1. Define the clock interval and its margins. For a direct assignment select an employee and dates, then check for active competing intervals. For an approval flow select an eligible approver and submit the decision. The picker can suggest an ancestor department's approver who fails the server's direct-department check (H-ATTEND-109–H-ATTEND-115, H-ATTEND-146–H-ATTEND-154, H-ATTEND-210).
2. For recurring work look for a submitted pattern matching type, frequency and sorted weekdays. Multiplicity matters during comparison. New patterns remove repeated weekdays, retaining the first. The roster enables ongoing generation only when no end was supplied. Its dialog creates a recurrence only when the start is filled, the end is empty or at least 7 days later, and either a weekday is left unselected or the frequency is not weekly. Otherwise it inserts an ordinary assignment (H-ATTEND-010, H-ATTEND-157–H-ATTEND-158, H-ATTEND-354). The default grants give HR User no submit right on schedules, so that role can reuse a pattern but cannot create a new one (H-ATTEND-158).
3. Anchor each generation at the supplied start. The weekday just before it ends the cycle week. Combine consecutive selected days into runs. After the boundary skip zero to three weeks according to frequency. A weekly run may straddle the boundary. With no end, include the day 90 days after start. Submit an assignment per run and advance the stored date to that run's end without changing the modification time (H-ATTEND-160–H-ATTEND-162).
4. To remove a day, cancel and delete a range beginning that day or shorten its end to the prior day. Recreate any tail starting the following day. An exchange breaks the destination when present and then the source. It transfers attributes for the single day in each applicable direction. A first-day cancellation can leave the exchanged day Inactive because the exchange reads the mutated object. The tail retains the original status. The exchanged day is created through the merging insert, so it can join an adjacent matching assignment. The roster drag and drop refuses a holiday, a leave or an identical shift in the target cell, but the server method does not (H-ATTEND-013–H-ATTEND-016, H-ATTEND-331, H-ATTEND-353).
5. Inserting a range looks for adjacent noncancelled assignments matching employee, company, shift, status and location. Validate the proposed interval before modifying neighbors. Extend the predecessor or move the successor's start. With both, retain the predecessor through the successor's end and delete the successor. Deleting an entire schedule assignment instead checks each child's access, cancels submitted children and deletes children before the parent. This covers past and future shifts, and one refused cancellation stops the whole removal (H-ATTEND-012, H-ATTEND-017–H-ATTEND-018).

### Record a punch and determine its work date

1. Device ingestion matches the supplied employee key exactly using the allowed identifier fields. Self-service offers OUT after the latest visible IN and IN otherwise. It captures time before requesting position, suppresses repeated submissions while busy and sends the original time after confirmation. The server keeps a sent time only from a caller allowed to write that field. An employee with only the Employee role gets the server's current time instead, and so does a device account without that right (H-ATTEND-073–H-ATTEND-074, H-ATTEND-199–H-ATTEND-201, H-ATTEND-348).
2. Drop fractional seconds, check employee, duplicate and linked-time constraints, then resolve the shift. Look for submitted Active assignments reaching yesterday and starting by tomorrow. Build the nominal interval near the timestamp and extend both ends by the configured minutes. Respect starting and ending assignment dates, including the midnight exceptions (H-ATTEND-064–H-ATTEND-070, H-ATTEND-119–H-ATTEND-124).
3. Use the assignment's overtime type, even when blank. Sort containing windows by buffered start. For adjacent windows push the later opening up to at least the earlier nominal end, then cap the earlier closing at the adjusted opening. Consider the default shift and neighboring shifts as specified in H-ATTEND-125–H-ATTEND-131. Both edges are inclusive and the earlier qualifying window wins ties. An overnight shift is dated from the punch clock against the buffered start, and a daytime shift whose margins cross midnight can move to the previous or next day (H-ATTEND-121, H-ATTEND-122). The adjacent-day search has limits: with a default shift configured it answers on its first step, and without one the forward search ignores assignments already running and only finds days where the punch clock falls inside a window (H-ATTEND-128, H-ATTEND-129).
4. Store the resolved clocks on unlinked punches. Failure clears the shift and marks the log off-shift even on a linked punch, leaving old timing data in place. A form recalculation is offered only for a saved unlinked punch. The list operation can send linked rows and saves with ordinary controller validation skipped (H-ATTEND-068–H-ATTEND-070, H-ATTEND-075, H-ATTEND-197, H-ATTEND-330).
5. With tracking enabled, build a map point only when both coordinates are truthy. Validation rejects absence of both. Use the first matching located assignment for that shift on the punch date, which by default ordering is the newest one and enforce only a positive radius (H-ATTEND-067, H-ATTEND-071–H-ATTEND-072, H-ATTEND-145, H-ATTEND-198, H-ATTEND-332).

### Turn punches into marks

1. Require shift write access, automatic marking, a processing start and a sync timestamp. Select unlinked, unskipped, on-shift punches for the type from the processing start whose buffered end is strictly before sync. Order by employee and time. A manual run over more than 1,000 punches is queued (H-ATTEND-169). Stably group by employee and nominal start. Use the start date and the first punch's overtime policy (H-ATTEND-167–H-ATTEND-170).
2. Skip a full holiday unless holiday marking is enabled. Prefer the shift's list, otherwise resolve the employee's dated list. A half holiday halves both hour cutoffs. Calculate the endpoints, hours, flags and main status as described below (H-ATTEND-171–H-ATTEND-175).
3. For an editable Half Day with leave type, update timings and flags, close editing and set the other half to Absent for absence or Present otherwise. This lookup omits shift and document status. Otherwise save and submit a new mark. Only a new Present result with a policy attempts overtime. An absence gets a comment about the hours threshold. Link all punches. A validation failure rolls back to a savepoint, flags all affected punches to skip and adds explanatory comments (H-ATTEND-076–H-ATTEND-081).
4. Even with no punches, collect eligible assigned employees and active default-shift employees. Start at the later of processing start and joining or employee creation. Resolve the last qualifying shift from the day before the sync window's end and cap at relieving. If another shift type wins that lookup and no assignment of this type is valid then, no days are returned, even earlier unmarked ones. Exclude holidays, including half holidays, and dates with a noncancelled mark for this shift or a null shift. Recheck the shift before creating each absence. Each absence is a submitted single mark, silently skipped when it is a duplicate or overlaps (H-ATTEND-032, H-ATTEND-176–H-ATTEND-180). A user can also start this run from the shift type form, which first checks that the automatic marking settings are filled (H-ATTEND-211).
5. Separately examine editable half days through the sync date with no lower bound. When the resolved type matches and its buffered end precedes sync, close the other half as Absent and add a comment (H-ATTEND-181).

### Enter or correct attendance

On the forms, a new attendance record defaults to today and a submitted absence offers a correction request. The employee picker lists Active and Suspended employees. A shift is suggested only into an empty field (H-ATTEND-184–H-ATTEND-186).

1. For one employee across dates, clip the day selector to employment, exclude noncancelled marks and optionally holidays. The browser caps selection at today. The browser asks for confirmation and refreshes the list without waiting for the result. The bulk endpoint checks the supplied list and rights, then attempts each supplied date independently (H-ATTEND-033–H-ATTEND-038, H-ATTEND-188–H-ATTEND-190).
2. For many employees on one day, separate visible marked rows, editable leave halves and unmarked candidates. The optional shift filter narrows only the last group and ignores assignment end and status. New marks discard the caller's leave type. For other-half edits authorize every visible submitted row for the selected employees and date before writing. The update can reach other shifts and rows without the edit flag. It overwrites their shift and late and early flags and runs no attendance validation (H-ATTEND-059–H-ATTEND-063, H-ATTEND-192–H-ATTEND-196).
3. For a correction, omit excluded holidays and blocking approved leave. A single matching half-day leave on the chosen half date can be removed from the blockers. Intersect nonempty daily candidate sets to suggest one common shift. Several common choices require selection. Explicit selection uses the broader period set, including stopped assignments. If no choices exist, keep the selection with a draft warning (H-ATTEND-040–H-ATTEND-047).
4. Preview at most one warning per date. A request with only skips fails. On submission choose Half Day on the selected date, otherwise Work From Home for that reason and Present for the rest. Match a noncancelled record with no shift or with the request's shift. When several match, the most recently created one is used (H-ATTEND-048). A status change writes the request link, fills a missing shift and sets the other half Absent for a change to Half Day. For an existing matching half day with an absent other half, change that half to Present. Otherwise an equal status remains unchanged. Insert missing records bypassing insert permissions and submit (H-ATTEND-048–H-ATTEND-056, H-ATTEND-191).

### Convert attendance to pay

1. Resolve the latest submitted salary structure assignment effective by posting date. Daily, weekly and fortnightly periods start on that date and last 1, 7 or 14 days. Month-based periods advance from the fiscal year start. Bimonthly splits at days 15 and 16. The form can request dates after either input changes. Validation derives them only when both bounds are absent (H-ATTEND-085, H-ATTEND-089, H-ATTEND-202).
2. Read submitted Present marks in the inclusive period with an overtime type. A nonempty result replaces the detail list, applying positive caps and dropping nonpositive durations. Keep each source separately. With no source rows retain existing details. Sum non-null durations when rows exist and save even when empty. With no rows the old total is left unchanged (H-ATTEND-090–H-ATTEND-092).
3. Load policy and holiday data (an employee with no resolvable holiday list stops the submission, H-ATTEND-098), compute an hourly rate per detail, apply the day's multiplier and accumulate by output component. Submit one Additional Salary for each positive pre-rounding total. For a payroll batch, first exclude employees with an intersecting noncancelled slip. A relieving date can shorten the employee's period (H-ATTEND-093–H-ATTEND-107).

## Calculations

### Clock time and distance

* **Shift length.** With distinct clocks, roll an earlier end into tomorrow. Round elapsed seconds divided by 60 to the nearest minute with ties to even, then add entry and exit margins. Reject a total of 1,440 minutes or more (H-ATTEND-164–H-ATTEND-165).
* **End used to advance the sync time.** Resolve the buffered shift at today's nominal start and take its end. If now is strictly earlier, subtract exactly one day. The result is not checked again. For an overnight shift whose window opens on its start day, nothing is written between midnight and that shift's buffered end (H-ATTEND-361).
* **Location.** Convert degrees to radians by multiplying by π/180. With latitudes A and B and longitude difference D, compute the distance in metres as 12,742,000 × arcsin(√((1 − cos(B − A) + cos(A) × cos(B) × (1 − cos(D))) / 2)). Compare without rounding. Equality passes (H-ATTEND-072).
* **Time worked.** Divide each counted span in seconds by 3,600 and round to two decimals with ties to even before summing. Do not round the sum again. A single punch can provide a start with zero hours (H-ATTEND-082–H-ATTEND-084).

| Direction mode | Outer span | Sum of pairs |
|---|---|---|
| Alternating | Use the first and last timestamps. A single punch has no displayed exit. | Pair consecutive punches from the start. An odd final punch adds no time but can still supply the displayed exit. |
| Explicit | Use the earliest IN and latest OUT independently. Missing either gives zero hours. Reversed endpoints can give negative hours. | Ignore leading exits and extra entries while waiting for an exit. Sum completed pairs. Keep the first entry and last paired exit. |

Late entry requires an entry strictly after nominal start plus grace. Early exit requires an exit strictly before nominal end minus grace. Each check needs its own switch and known endpoint. Test hours against a nonzero absence threshold first, then a nonzero half-day threshold. Each uses strict less-than. Otherwise use Present. Halve both thresholds without rounding on a half holiday (H-ATTEND-172–H-ATTEND-175).

### Overtime hours and money

1. Round absolute nominal elapsed hours to two decimals with ties to even, excluding margins. Record the unrounded difference only when worked hours exceed this standard and overtime is enabled. Import applies a positive daily ceiling (H-ATTEND-081, H-ATTEND-091).
2. Fixed pricing uses the policy rate. Component pricing generates and caches an employee salary slip effective at period start. Sum matching earnings without an Additional Salary reference. Divide by the larger of payment days and 1, then by the detail's standard hours. There is no zero-hours guard on that last division. Payroll has already applied each component's own precision (H-ATTEND-095–H-ATTEND-097, H-ATTEND-342).
3. Payment days depend on the employment interval, full and half holidays, unpaid leave and attendance policy. Payroll can deduct absences, unmarked days and the configured fraction for Half Day records with the other half Absent. Keep the payroll period of the generated salary slip separate from the imported attendance dates (H-ATTEND-343–H-ATTEND-344).
4. Price each row as duration × hourly rate × multiplier. Missing policy data in the amount calculation or a nonpositive rate returns zero. Use the standard multiplier unless an enabled weekly-off or other public-holiday override applies. A weekly day off uses the weekly branch even when the public-holiday switch is on. The date index retains the last holiday for a repeated key (H-ATTEND-098–H-ATTEND-100).
5. Sum unrounded amounts by output component. Test positivity before rounding to currency precision. Legacy rounding scales and rounds to eight places before its integer step. Half ties go toward positive infinity for nonzero precision and to even at zero precision. Modern banker rounding normalizes magnitude to twelve places and handles near-half ties at binary precision. Commercial rounding adjusts by floating-point spacing or uses decimal half-up for large spacing. H-ATTEND-102 specifies the exact thresholds. There is no second conversion to company currency (H-ATTEND-101–H-ATTEND-102, H-ATTEND-346).

## Ledger postings

| Operation | Persisted effect | Debit and credit | Cancellation or reversal |
|---|---|---|---|
| Mark attendance or apply approved leave (H-ATTEND-025, H-ATTEND-028, H-ATTEND-077) | Write the attendance result, leave links or punch links as applicable. | No account or leave-balance posting in this path. | Clear referring punch links on attendance cancellation. |
| Submit overtime (H-ATTEND-100–H-ATTEND-101, H-ATTEND-345–H-ATTEND-347) | Create submitted, non-replacing Additional Salary per positive component for the employee and company, dated at period end. | No ledger accounts are supplied. The amount is a payroll input. | Submitted dynamic references can prevent cancellation. This package has no automatic inverse posting. |

## Validations by document

| Document | Conditions that matter | Rules |
|---|---|---|
| Shift Type | Require unequal clocks and an interval including margins shorter than a day. Prevent start changes with unlinked, unskipped on-shift punches. | H-ATTEND-164–H-ATTEND-166 |
| Shift Assignment | Reject Inactive employees on ordinary validation. Check date order and competing assignments also on edits after submission. Inactive proposals bypass overlap. Active conflicts depend on the multiple-assignment switch. Cancellation checks employee and type across the dates, including attendance of any document state. An open-ended assignment passes both checks. | H-ATTEND-109–H-ATTEND-115, H-ATTEND-333 |
| Shift Request | Check employee, dates, other noncancelled and nonrejected requests with intersecting work times, approver and default shift. Require approval or rejection to submit. | H-ATTEND-146–H-ATTEND-149, H-ATTEND-154 |
| Shift Schedule and Shift Schedule Assignment | Remove duplicate weekdays. When the stored generation date changes on a saved assignment, check Active scheduled shifts for this employee ending at or after the new date, even from another schedule. | H-ATTEND-157–H-ATTEND-159 |
| Shift Assignment Tool | Require the action's type or schedule, company, start, valid dates and employee selection. Request processing needs a selection. Candidate searches apply user restrictions and action-specific conflicts. | H-ATTEND-132–H-ATTEND-139, H-ATTEND-143 |
| Employee Checkin and Shift Location | Reject inactive employees, duplicate employee/time/direction combinations, changes to linked times, missing coordinates under tracking and out-of-radius punches. Map generation skips zero coordinates. A sent time is silently replaced or restored for users without write access to it. The strict direction guard has a projection issue explained below, so it never fires. | H-ATTEND-064–H-ATTEND-072, H-ATTEND-145, H-ATTEND-330, H-ATTEND-348 |
| Attendance | Require an allowed status and employment start. Lock other noncancelled same-day marks with empty other half or editing disabled. Without a proposed shift all such marks conflict. With one, reject blank or equal shifts and separately check timing overlap with other shifts. The standalone Active-only test is outside ordinary validation. | H-ATTEND-019–H-ATTEND-027 |
| Attendance Request | Limit the inclusive range to 366 days inside supplied employment bounds. Future starts are allowed. Check shift choice, required in-range half date, other noncancelled overlapping requests for this employee and, when specified, this shift. Require at least one effective date. | H-ATTEND-040–H-ATTEND-052 |
| Employee Attendance Tool | Verify employee visibility and optional company, create rights for new marks and individual write rights for the other-half operation. Browser selection rules are additional constraints. | H-ATTEND-033–H-ATTEND-034, H-ATTEND-059–H-ATTEND-063, H-ATTEND-195–H-ATTEND-196 |
| Overtime Type and Overtime Salary Component | Component pricing requires at least one selected earning. Fixed pricing exposes a required rate instead. | H-ATTEND-108, H-ATTEND-258–H-ATTEND-260, H-ATTEND-269–H-ATTEND-275 |
| Overtime Slip and Overtime Details | Require ordered dates, no inclusive overlap with other noncancelled slips and no repeated detail date even across shifts. A referenced row bypasses the manual maximum test. A truthy manual ceiling rejects only a larger duration. | H-ATTEND-085–H-ATTEND-088 |
| All documents | Package refusals have their own named error types, all subtypes of the ordinary validation error. | H-ATTEND-351 |
| Additional Salary | Require an employment-compatible payroll date and an effective submitted structure assignment. A variable tax component requires replacement and is incompatible with this payload. An accrual component warns. | H-ATTEND-345–H-ATTEND-346 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| HR Settings `allow_multiple_shift_assignments` | Off by default. Enabling permits shared dates with compatible shift times. Draft assignments warn. Tool exclusions use a different endpoint test. | H-ATTEND-113–H-ATTEND-115, H-ATTEND-135–H-ATTEND-137 |
| HR Settings `allow_geolocation_tracking` | Off by default. Enables browser position controls, geometry and distance checks. | H-ATTEND-067, H-ATTEND-071–H-ATTEND-072, H-ATTEND-145, H-ATTEND-198–H-ATTEND-200 |
| System Settings `apply_strict_user_permissions` | Off permits blank links in the assignment candidate permission filter. | H-ATTEND-133 |
| Shift Type `begin_check_in_before_shift_start_time`, `allow_check_out_after_shift_end_time` | Each defaults to 60 minutes. Extend punch windows independently. | H-ATTEND-120, H-ATTEND-317 |
| Shift Type `enable_auto_attendance`, `process_attendance_after`, `last_sync_of_checkin` | Off by default. The start defaults to today. Automatic marking needs both boundaries. | H-ATTEND-167–H-ATTEND-168, H-ATTEND-315–H-ATTEND-320 |
| Shift Type `auto_update_last_sync` | Off by default. Turning on clears manual sync in the browser and makes it read-only. The scheduler can advance it. | H-ATTEND-182, H-ATTEND-212, H-ATTEND-320–H-ATTEND-321 |
| Shift Type `determine_check_in_and_check_out`, `working_hours_calculation_based_on` | The first options are alternating punches and outer span. Explicit direction and pair summation are independent alternatives. | H-ATTEND-082–H-ATTEND-084, H-ATTEND-317, H-ATTEND-341, H-ATTEND-349 |
| Shift Type `holiday_list`, `mark_auto_attendance_on_holidays` | Override employee holidays and optionally admit full-holiday punches. Marking on holidays defaults off. Missing-day backfill still excludes holidays. | H-ATTEND-171–H-ATTEND-172, H-ATTEND-179, H-ATTEND-318 |
| Shift Type `working_hours_threshold_for_absent`, `working_hours_threshold_for_half_day` | Zero disables each cutoff. The fields use two decimal places. | H-ATTEND-172, H-ATTEND-175, H-ATTEND-318 |
| Shift Type `enable_late_entry_marking`, `enable_early_exit_marking` | Both default off. Each enables its own minute grace setting. | H-ATTEND-173–H-ATTEND-174, H-ATTEND-323–H-ATTEND-326 |
| Shift Type `allow_overtime`, `overtime_type` | Off by default. Enabling requires a policy on the form. Disabling clears it. Assignment resolution can replace it with a blank value. | H-ATTEND-081, H-ATTEND-125, H-ATTEND-212, H-ATTEND-327–H-ATTEND-328 |
| Overtime Type `maximum_overtime_hours_allowed`, `overtime_calculation_method` | Zero disables the ceiling. Component pricing is the default. Fixed pricing uses `hourly_rate`. | H-ATTEND-088, H-ATTEND-091, H-ATTEND-095–H-ATTEND-097, H-ATTEND-269–H-ATTEND-271 |
| Overtime Type `applicable_for_weekend`, `applicable_for_public_holiday` | Both default off. Each enables its own multiplier instead of the standard one for that category. | H-ATTEND-099, H-ATTEND-272–H-ATTEND-275 |
| Payroll Settings `create_overtime_slip` | Off by default. When enabled a qualifying draft payroll entry proposes submission of existing drafts before creation of more slips. | H-ATTEND-103–H-ATTEND-105 |
| Payroll Settings `payroll_based_on`, `include_holidays_in_total_working_days` | Leave is the default basis and holiday inclusion defaults off. Attendance mode also uses `consider_unmarked_attendance_as` (fallback Present), `consider_marked_attendance_on_holidays` (off) and `daily_wages_fraction_for_half_day` (0.5). | H-ATTEND-343–H-ATTEND-344 |
| System Settings `currency_precision`, `rounding_method` | Blank precision falls back to two places. An explicit string zero selects whole units. Legacy banker rounding is the fallback. | H-ATTEND-101–H-ATTEND-102 |
| Document Naming Settings `default_amend_naming` | Defaults to a counter. A document-type override takes priority. | H-ATTEND-338 |

## Scheduled and background work

The `hourly_long` hook lists these operations in order (H-ATTEND-182, H-ATTEND-183, H-ATTEND-163).

1. `update_last_sync_of_checkin` examines shifts with both automatic switches enabled. Resolve today's buffered finish and step back a day if it is still ahead (H-ATTEND-361). Only a finish strictly before now and later than the saved sync, or with no saved sync, qualifies. Write one minute after that finish.
2. `process_auto_attendance_for_all_shifts` loads cached enabled types and runs each inline. A type without a processing start or sync time is passed over silently. No local exception handler isolates one type from the rest.
3. `process_auto_shift_creation` starts enabled schedules whose stored boundary is today or earlier, one day after it. That day counts as the start of a new working week, so schedules that skip weeks can drift (H-ATTEND-160). It comments on progress and logs each failure independently.

The daily hook `mark_expired_shift_assignments_as_inactive` deactivates submitted Active assignments ending strictly before yesterday. Yesterday itself is still eligible to remain Active (H-ATTEND-118).

| Work | Queue boundary and timeout | Isolation and completion |
|---|---|---|
| Roster recurrence (H-ATTEND-011) | A finite difference over 90 days queues for 4,500 seconds. | Shorter and open-ended requests run inline. |
| Bulk attendance (H-ATTEND-036–H-ATTEND-037) | Over 10 dates or the test flag queues for 600 seconds with employee deduplication. | Per-date savepoints and commits per 20 dates outside tests. An inline success alert does not establish that every day succeeded. |
| Bulk assignment (H-ATTEND-139–H-ATTEND-142) | All recurring work and over 30 direct employees queue for 3,000 seconds. | Roll back each failed employee independently. Report progress and send results after commit. |
| Bulk shift decisions (H-ATTEND-143–H-ATTEND-144) | Over 30 requests queue for 3,000 seconds. | Save and submit each decision. Collect exceptions without the assignment worker's per-employee savepoints, so partial writes can remain (H-ATTEND-359). |
| Manual automatic attendance (H-ATTEND-169, H-ATTEND-176) | Over 1,000 fetched logs or the test flag queues for 1,200 seconds with shift deduplication. | Outside tests commit after punch processing and every 50 backfill employees. Small manual runs return a result or an error-log link. A second manual request while the job is pending raises an error instead of returning a message. |
| Payroll creation and submission (H-ATTEND-105–H-ATTEND-107) | Over 30 items or the payroll queue flag writes Queued and dispatches for 3,000 seconds. | Continue after caught failures. Write Failed for any error or Draft otherwise. Publish the corresponding completion event to the session user. |

## Callable methods

The following are the package's browser-callable server methods. Class-qualified names identify document methods. POST indicates an explicit method restriction. Normal permissions and the checks in the listed rules still apply.

| Method | Purpose | Rules |
|---|---|---|
| `hrms.api.roster.get_default_company` | Return the current user’s default company. | H-ATTEND-003 |
| `hrms.api.roster.get_permitted_filter_doctypes` | List permitted roster filter types. | H-ATTEND-004 |
| `hrms.api.roster.get_events` | Return monthly events grouped by employee. | H-ATTEND-001–H-ATTEND-008, H-ATTEND-352 |
| `hrms.api.roster.get_schedule_from_assignment` | Read the frequency and weekdays behind an assignment. | H-ATTEND-009 |
| `hrms.api.roster.create_shift_schedule_assignment` (POST) | Create an employee recurrence and generate shifts. | H-ATTEND-010–H-ATTEND-011, H-ATTEND-158–H-ATTEND-162, H-ATTEND-354 |
| `hrms.api.roster.delete_shift_schedule_assignment` (POST) | Remove the schedule assignment and all its generated assignments. | H-ATTEND-012 |
| `hrms.api.roster.swap_shift` (POST) | Move or exchange one work day. | H-ATTEND-013–H-ATTEND-018, H-ATTEND-331, H-ATTEND-353 |
| `hrms.api.roster.break_shift` (POST) | Remove a day and preserve the remaining portions. | H-ATTEND-015, H-ATTEND-016, H-ATTEND-331 |
| `hrms.api.roster.insert_shift` (POST) | Create or merge a roster interval. | H-ATTEND-017, H-ATTEND-018 |
| `hrms.hr.doctype.attendance.attendance.get_events` | List visible attendance and session-employee holidays. | H-ATTEND-030–H-ATTEND-031 |
| `hrms.hr.doctype.attendance.attendance.mark_bulk_attendance` (POST) | Attempt a set of dates for one employee. | H-ATTEND-033–H-ATTEND-037 |
| `hrms.hr.doctype.attendance.attendance.get_unmarked_days` | Find unmarked days within employment bounds. | H-ATTEND-038 |
| `hrms.hr.doctype.attendance.attendance.get_employee_shift` | Suggest the latest covering active assignment or default. | H-ATTEND-039 |
| `hrms.hr.doctype.attendance_request.attendance_request.AttendanceRequest.get_attendance_warnings` | Preview skipped and overwritten dates. | H-ATTEND-047–H-ATTEND-052 |
| `hrms.hr.doctype.employee_attendance_tool.employee_attendance_tool.get_employees` | Group employees and existing marks for one day. | H-ATTEND-059, H-ATTEND-060 |
| `hrms.hr.doctype.employee_attendance_tool.employee_attendance_tool.mark_employee_attendance` (POST) | Insert selected marks or close other halves. | H-ATTEND-061, H-ATTEND-062, H-ATTEND-063 |
| `hrms.hr.doctype.employee_checkin.employee_checkin.EmployeeCheckin.set_geolocation` | Build a point from the current punch coordinates. | H-ATTEND-067 |
| `hrms.hr.doctype.employee_checkin.employee_checkin.EmployeeCheckin.fetch_shift` | Resolve and store shift timing on a punch. | H-ATTEND-068–H-ATTEND-070, H-ATTEND-119–H-ATTEND-131, H-ATTEND-330 |
| `hrms.hr.doctype.employee_checkin.employee_checkin.add_log_based_on_employee_field` (POST) | Match an employee and insert a device log. | H-ATTEND-073, H-ATTEND-074 |
| `hrms.hr.doctype.employee_checkin.employee_checkin.bulk_fetch_shift` (POST) | Recompute shifts for named check-ins. | H-ATTEND-075 |
| `hrms.hr.doctype.overtime_slip.overtime_slip.OvertimeSlip.get_frequency_and_dates` | Resolve payroll frequency and period. | H-ATTEND-089 |
| `hrms.hr.doctype.overtime_slip.overtime_slip.OvertimeSlip.get_emp_and_overtime_details` (POST) | Fetch attendance, rebuild details when applicable and save. | H-ATTEND-090–H-ATTEND-092 |
| `hrms.hr.doctype.shift_assignment.shift_assignment.get_events` | Expand visible submitted assignments into calendar events. | H-ATTEND-116–H-ATTEND-117 |
| `hrms.hr.doctype.shift_assignment_tool.shift_assignment_tool.ShiftAssignmentTool.get_employees` | Find candidate employees or draft requests for the selected action. | H-ATTEND-132–H-ATTEND-137 |
| `hrms.hr.doctype.shift_assignment_tool.shift_assignment_tool.ShiftAssignmentTool.bulk_assign` (POST) | Create direct or recurring assignments in bulk. | H-ATTEND-138–H-ATTEND-142 |
| `hrms.hr.doctype.shift_assignment_tool.shift_assignment_tool.ShiftAssignmentTool.bulk_process_shift_requests` (POST) | Apply and submit bulk request decisions. | H-ATTEND-143–H-ATTEND-144 |
| `hrms.hr.doctype.shift_location.shift_location.ShiftLocation.set_geolocation` | Build a point for the workplace. | H-ATTEND-145 |
| `hrms.hr.doctype.shift_type.shift_type.ShiftType.process_auto_attendance` (POST) | Process completed punch groups and missing days. | H-ATTEND-167–H-ATTEND-181 |

The neighboring Payroll Entry controller also offers `create_overtime_slips` and `submit_overtime_slips` as POST actions with write checks. They dispatch to the workers in H-ATTEND-105–H-ATTEND-107. The browser routes shift lists and forms to the assignment tool and the roster, switches controls by action and displays asynchronous results (H-ATTEND-204–H-ATTEND-209). Update and deletion of attendance and shift requests refresh personal and team views after commit (H-ATTEND-058, H-ATTEND-153).

## India-specific behaviour

No country test, India-only configuration, statutory rate or local currency conversion appears in these package rules. The overtime multiplier depends on the chosen policy and holiday classification (H-ATTEND-098–H-ATTEND-102).

## Reports

The package defines calendar and roster queries and a day-based tool view. There is no standalone report calculation in the checklist.

| View and question | Filters | Returned columns and derivation |
|---|---|---|
| Monthly roster — what work and leave are planned? (H-ATTEND-001–H-ATTEND-008) | Employee status, company, department, branch, designation and display name. Assignment type, status and location. Unknown keys fail. The page asks only after a company is chosen, always filters to Active employees and never filters on assignment status (H-ATTEND-352). | For each employee concatenate holidays, approved submitted leave and submitted shifts in that order, preserving duplicates. Holidays carry identifier, day, description and weekly-off flag from the list selected at month end. Leave supplies identifier, type and original dates. Shifts add source, type, location, dates, status, schedule assignment, clocks and color. Overlap selects records without clipping intervals. |
| Attendance calendar — what marks and holidays are visible? (H-ATTEND-030–H-ATTEND-031, H-ATTEND-187) | Require a session employee. Apply supplied filters and inclusive day bounds to permission-visible marks. No implicit employee or document status constraint is added to those marks. | Return record identity, type, day, employee name, status, document state and title. Append all-day holidays for the session employee, using effective employee ranges, company gaps and fallback lists. Show absence and leave as danger, half days as warning and other attendance as success. |
| Assignment calendar — when does each assigned shift run? (H-ATTEND-116–H-ATTEND-117, H-ATTEND-203) | Visible submitted assignments overlapping the requested window including open and Inactive rows, with optional supplied filters. | Expand the full assignment through its end or today, without clipping to the window. Emit timed start and finish, assignment identifier, document type and state, employee and type in the title. Advance a strictly earlier finish by a day and suppress user time-zone conversion. |
| Attendance tool — who still needs marking? (H-ATTEND-059–H-ATTEND-060, H-ATTEND-193–H-ATTEND-194) | Date, optional company, department, branch, employment type, designation and grade. Optional shift filtering affects only unmarked candidates. | Order by employee name. Subtract the two submitted mark groups from eligible employees. The read-only marked table shows employee identifier, name, status, shift and leave type. Editable leave halves appear separately. |

## Porting notes

* Preserve **which query sees which records**. Permission-aware lists differ from unrestricted reads. Unspecified ordering on a regular list can inherit document sort metadata. A first matching assignment or leave record need not be unique. The attendance leave loop writes every match, so the last one determines the result. Preserve filter, pagination and ordering choices in H-ATTEND-006, H-ATTEND-025, H-ATTEND-048, H-ATTEND-072 and H-ATTEND-334.
* Keep **work intervals, margins and dates** separate. Assignment validation compares nominal times on a common start day and permits touching intervals. The bulk tool excludes touching boundaries. Punch selection splits margins and includes endpoints. A directional search with a default returns on its first step. Without one it reads up to 366 candidate assignments and walks their dates one by one. The bulk tool compares overnight intervals only forward, so it can miss a night shift that overlaps an early morning one (H-ATTEND-114, H-ATTEND-126–H-ATTEND-131, H-ATTEND-137).
* Reproduce the **projection used by each caller**. The check-in direction guard reads a field omitted from the cached shift lookup. Missing attributes evaluate to null there, so a strict shift can admit a directionless punch. The hours calculation reads the complete shift and still requires directed pairs for strict pairing (H-ATTEND-069, H-ATTEND-083–H-ATTEND-084, H-ATTEND-330).
* Preserve **write boundaries**. A linked mark, a direct update and a fresh submission invoke different validations. The schedule tool sets a flag spelled `ingore_validate`. Treating it as the framework's `ignore_validate` would change the written call (H-ATTEND-075, H-ATTEND-141, H-ATTEND-335–H-ATTEND-336). Calendar events and batch results may be published after commit. Earlier committed batches survive a later failure. Payroll submission of overtime slips and batch approval of requests trap errors without a savepoint, so a record reported as failed can stay submitted or half written (H-ATTEND-107, H-ATTEND-359). Removing a recurrence depends on the request transaction to undo earlier cancellations (H-ATTEND-012).
* Enforce **field-level rights on the server**. The punch time reset happens before any controller validation and is silent (H-ATTEND-348).
* Protect **concurrent work**. Duplicate attendance detection locks matching rows. That alone does not establish serialization for two concurrent inserts into an empty day. Roster neighbor selection and the punch snapshot sent to a queue may become stale. Do not assume queue deduplication covers independent entry points (H-ATTEND-017–H-ATTEND-018, H-ATTEND-022, H-ATTEND-036, H-ATTEND-169).
* Budget for **range expansion**. Calendars can expand a long assignment from its original start. Backfill repeatedly resolves shifts. Schedule comparisons may load multiple matching schedules. Cache holiday lists, type policies and the employee salary basis only at the scope of the corresponding operation (H-ATTEND-006, H-ATTEND-093–H-ATTEND-098, H-ATTEND-117, H-ATTEND-158, H-ATTEND-176–H-ATTEND-181).

## Open questions

1. Cancellation of an open-ended assignment should match no punch or attendance, because the null upper bound matches nothing in SQL. This follows from the query construction and was not executed (H-ATTEND-110, H-ATTEND-111, H-ATTEND-333).
2. What earnings, partial-pay leave and payment-day adjustments does the employee's full payroll configuration return to component-based pricing? The division and the main payroll inputs are established, but the employee-specific payroll result is external (H-ATTEND-096–H-ATTEND-097, H-ATTEND-342–H-ATTEND-344).
3. Which permitted or site default supplies the required Additional Salary currency when employee and company currencies differ? The overtime caller passes no currency or exchange rate (H-ATTEND-101, H-ATTEND-341, H-ATTEND-346).
4. Is a blank punch direction stored as null or as an empty string? This decides whether two blank punches from different entry paths count as duplicates (H-ATTEND-065).
5. `get_overtime_type_details` has no caller in the application source (H-ATTEND-094).
6. Partly stored results after a failed overtime submission or batch approval follow from the control flow and were not executed. Does any deployment hook or database setting roll them back (H-ATTEND-107, H-ATTEND-359)?
7. The roster dialog's handling of an empty end date depends on how its date library compares an invalid date, and was not executed (H-ATTEND-354).
8. Sites can change role grants, so who may set punch time follows the shipped definition only. No test of the reset was found or looked for (H-ATTEND-348).
