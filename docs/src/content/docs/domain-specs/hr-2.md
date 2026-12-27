---
title: "HR: shifts, attendance and overtime (part 2)"
description: "Shift definitions and rosters, employee punches, attendance marking and correction, and overtime pay inputs."
sidebar:
  order: 61
---

## Scope

This part covers shifts, assignments and rosters, check-ins, attendance, correction requests and overtime up to the earning handed to payroll. Leave and holiday calendars are in part 1. Salary calculation and payment days belong to the page payroll; this part states only what it hands over.

Terms used here:

- **Shift**: a daily work interval with marking rules.
- **Punch window**: the shift interval widened by an entry margin and an exit margin. Punches inside it belong to the shift.
- **Punch**: one check-in instant.
- **Attendance**: the conclusion for an employee on a working date. The working date can differ from the calendar date of a punch.
- **Sync time**: the instant up to which punches of a shift are complete.

## Concepts and records

| Record | Represents | Key data | ERPNext name |
|---|---|---|---|
| Shift | Work interval and marking policy | start, end, margins, hour cut-offs, grace, sync time, holiday calendar, overtime type | Shift Type ([H-ATTEND-120](/kb/rules/h-attend-1/#h-attend-120), [H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167)) |
| Work location | Permitted place to punch | coordinates, radius | Shift Location ([H-ATTEND-072](/kb/rules/h-attend-1/#h-attend-072), [H-ATTEND-145](/kb/rules/h-attend-2/#h-attend-145)) |
| Shift pattern | Repeating weekdays | frequency, weekdays, shift | Shift Schedule ([H-ATTEND-157](/kb/rules/h-attend-2/#h-attend-157), [H-ATTEND-158](/kb/rules/h-attend-2/#h-attend-158)) |
| Pattern assignment | Generates shifts for an employee | enabled flag, generated-up-to date | Shift Schedule Assignment ([H-ATTEND-160](/kb/rules/h-attend-2/#h-attend-160), [H-ATTEND-163](/kb/rules/h-attend-2/#h-attend-163)) |
| Shift assignment | Employee on a shift for dates | start, optional end, Active or Inactive, location, overtime type | Shift Assignment ([H-ATTEND-109](/kb/rules/h-attend-1/#h-attend-109), [H-ATTEND-112](/kb/rules/h-attend-1/#h-attend-112)) |
| Shift request | Employee asks for a shift | dates, approver, decision | Shift Request ([H-ATTEND-146](/kb/rules/h-attend-2/#h-attend-146), [H-ATTEND-154](/kb/rules/h-attend-2/#h-attend-154)) |
| Bulk tool | Assigns or decides in batches | action, filters, selection | Shift Assignment Tool ([H-ATTEND-138](/kb/rules/h-attend-2/#h-attend-138), [H-ATTEND-143](/kb/rules/h-attend-2/#h-attend-143)) |
| Punch | One instant | time, direction, device, position, skip and off-shift flags, resolved shift | Employee Checkin ([H-ATTEND-064](/kb/rules/h-attend-1/#h-attend-064), [H-ATTEND-070](/kb/rules/h-attend-1/#h-attend-070)) |
| Attendance | Mark for a day | date, shift, status, other half, hours, late, early, leave link | Attendance ([H-ATTEND-020](/kb/rules/h-attend-1/#h-attend-020), [H-ATTEND-080](/kb/rules/h-attend-1/#h-attend-080)) |
| Attendance correction | Correction over dates | period, reason, shift, half day | Attendance Request ([H-ATTEND-040](/kb/rules/h-attend-1/#h-attend-040), [H-ATTEND-056](/kb/rules/h-attend-1/#h-attend-056)) |
| Day marking tool | Marks many employees on one day | date, filters, statuses | Employee Attendance Tool ([H-ATTEND-059](/kb/rules/h-attend-1/#h-attend-059), [H-ATTEND-061](/kb/rules/h-attend-1/#h-attend-061)) |
| Overtime type | Pay policy | ceiling, rate basis, multipliers, input earnings, output component | Overtime Type ([H-ATTEND-093](/kb/rules/h-attend-1/#h-attend-093), [H-ATTEND-108](/kb/rules/h-attend-1/#h-attend-108)) |
| Overtime slip | One employee, one period | dates, detail rows, total | Overtime Slip ([H-ATTEND-086](/kb/rules/h-attend-1/#h-attend-086), [H-ATTEND-092](/kb/rules/h-attend-1/#h-attend-092)) |

~~~mermaid
erDiagram
  SHIFT ||--o{ SHIFT_ASSIGNMENT : defines
  SHIFT_PATTERN ||--o{ PATTERN_ASSIGNMENT : used_by
  PATTERN_ASSIGNMENT ||--o{ SHIFT_ASSIGNMENT : generates
  SHIFT ||--o{ PUNCH : receives
  ATTENDANCE ||--o{ PUNCH : links
  ATTENDANCE ||--o{ OVERTIME_ROW : sources
  OVERTIME_SLIP ||--o{ OVERTIME_ROW : contains
~~~

Attendance statuses are Present, Absent, On Leave, Half Day and Work From Home. A Half Day also has an other-half status of Present or Absent, and an editability flag ([H-ATTEND-020](/kb/rules/h-attend-1/#h-attend-020), [H-ATTEND-026](/kb/rules/h-attend-1/#h-attend-026)).

## Lifecycles

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: submit
  Submitted --> Cancelled: cancel
  Draft --> Cancelled: discard
~~~

| Record | Transition | Checks and effects |
|---|---|---|
| Shift assignment | Submit, end-date change, Inactive, cancel | Overlap checks on submit and later edits ([H-ATTEND-109](/kb/rules/h-attend-1/#h-attend-109)). A daily job inactivates ended ones ([H-ATTEND-118](/kb/rules/h-attend-1/#h-attend-118)). Cancel refused if punches or attendance exist, then Inactive ([H-ATTEND-110](/kb/rules/h-attend-1/#h-attend-110), [H-ATTEND-111](/kb/rules/h-attend-1/#h-attend-111)) |
| Shift request | Draft, Approved or Rejected, submitted, cancelled | Only a decided request submits; approval creates an assignment; cancel cancels its assignments ([H-ATTEND-154](/kb/rules/h-attend-2/#h-attend-154), [H-ATTEND-155](/kb/rules/h-attend-2/#h-attend-155), [H-ATTEND-156](/kb/rules/h-attend-2/#h-attend-156)) |
| Punch | Saved, linked, or skipped | Linked punches keep their time and shift ([H-ATTEND-066](/kb/rules/h-attend-1/#h-attend-066), [H-ATTEND-070](/kb/rules/h-attend-1/#h-attend-070)) |
| Attendance | Submit, cancel | Cancel clears punch links ([H-ATTEND-028](/kb/rules/h-attend-1/#h-attend-028)) |
| Attendance correction | Submit, cancel | Creates or changes marks; cancel cancels every mark linked to it ([H-ATTEND-056](/kb/rules/h-attend-1/#h-attend-056), [H-ATTEND-057](/kb/rules/h-attend-1/#h-attend-057)) |
| Overtime slip | Draft, submitted, cancelled | Submit creates earnings; a submitted earning blocks cancellation ([H-ATTEND-101](/kb/rules/h-attend-1/#h-attend-101), [H-ATTEND-347](/kb/rules/h-attend-3/#h-attend-347)) |

## Requirements

### Shifts, assignments and rosters

### HR-R-101 Shift definition
A shift's start and end must differ; an end earlier than the start means it crosses midnight. Length in whole minutes (ties to even) plus both margins must be under 1,440. The start time must not change while unprocessed on-shift punches exist. ([H-ATTEND-164](/kb/rules/h-attend-2/#h-attend-164), [H-ATTEND-165](/kb/rules/h-attend-2/#h-attend-165), [H-ATTEND-166](/kb/rules/h-attend-2/#h-attend-166))

### HR-R-102 Assignment validation
An assignment must refuse an inactive employee and an end before the start. An Active assignment is checked against other submitted Active ones with inclusive date intersection. Without the multiple-shift setting any shared date is refused. With it, shared dates are allowed unless the work times intersect; touching times are allowed and margins are ignored. ([H-ATTEND-109](/kb/rules/h-attend-1/#h-attend-109), [H-ATTEND-112](/kb/rules/h-attend-1/#h-attend-112), [H-ATTEND-113](/kb/rules/h-attend-1/#h-attend-113), [H-ATTEND-114](/kb/rules/h-attend-1/#h-attend-114), [H-ATTEND-115](/kb/rules/h-attend-1/#h-attend-115))

### HR-R-103 Ending and cancelling
Active assignments ending before yesterday must become Inactive daily. Cancellation must be refused while punches or attendance of the employee and shift fall in its dates. Design decision: apply the same check to open-ended assignments, because the source check matches nothing without an end date. ([H-ATTEND-110](/kb/rules/h-attend-1/#h-attend-110), [H-ATTEND-111](/kb/rules/h-attend-1/#h-attend-111), [H-ATTEND-118](/kb/rules/h-attend-1/#h-attend-118), [H-ATTEND-333](/kb/rules/h-attend-3/#h-attend-333))
- A successful cancellation sets the assignment Inactive. ([H-ATTEND-111](/kb/rules/h-attend-1/#h-attend-111))

### HR-R-104 Shift request
A request must refuse: an inactive employee; an end before the start; work times that overlap, on a shared date, with another live, not rejected request; an approver who is neither a department shift approver nor the employee's own; and the employee's default shift. Submit only Approved or Rejected. Approval creates a submitted assignment. ([H-ATTEND-146](/kb/rules/h-attend-2/#h-attend-146), [H-ATTEND-147](/kb/rules/h-attend-2/#h-attend-147), [H-ATTEND-148](/kb/rules/h-attend-2/#h-attend-148), [H-ATTEND-149](/kb/rules/h-attend-2/#h-attend-149), [H-ATTEND-154](/kb/rules/h-attend-2/#h-attend-154), [H-ATTEND-155](/kb/rules/h-attend-2/#h-attend-155))
- Cancelling a request cancels the submitted assignments it created; their own cancellation checks can stop it. ([H-ATTEND-155](/kb/rules/h-attend-2/#h-attend-155))

### HR-R-105 Bulk assignment and decisions
The tool must assign a shift or pattern to selected employees, excluding conflicting ones (for a direct assignment only when the proposed status is Active), require action, type or pattern, company, start and a selection, refuse an end before the start, and isolate failures per employee. Bulk decisions must likewise be isolated per request. Design decision: roll back each failed decision, because the source can leave a request Approved with no assignment. ([H-ATTEND-133](/kb/rules/h-attend-2/#h-attend-133), [H-ATTEND-135](/kb/rules/h-attend-2/#h-attend-135), [H-ATTEND-136](/kb/rules/h-attend-2/#h-attend-136), [H-ATTEND-138](/kb/rules/h-attend-2/#h-attend-138), [H-ATTEND-140](/kb/rules/h-attend-2/#h-attend-140), [H-ATTEND-143](/kb/rules/h-attend-2/#h-attend-143), [H-ATTEND-144](/kb/rules/h-attend-2/#h-attend-144), [H-ATTEND-359](/kb/rules/h-attend-3/#h-attend-359))

### HR-R-106 Recurring shifts
A submitted pattern is reused when type, frequency and sorted weekdays match; a stored pattern keeps each weekday once, so an input listing a day twice never matches. Generation starts at the requested date; the weekday before it closes the cycle week; frequencies of one to four weeks skip zero to three weeks; consecutive chosen days form one assignment. With no end, generate the start plus 90 days. An hourly job continues enabled patterns from the day after the last generated date. Design decision: keep the original anchor on continuation, because the source re-anchors and can drift on multi-week cycles. ([H-ATTEND-157](/kb/rules/h-attend-2/#h-attend-157), [H-ATTEND-158](/kb/rules/h-attend-2/#h-attend-158), [H-ATTEND-160](/kb/rules/h-attend-2/#h-attend-160), [H-ATTEND-161](/kb/rules/h-attend-2/#h-attend-161), [H-ATTEND-162](/kb/rules/h-attend-2/#h-attend-162), [H-ATTEND-163](/kb/rules/h-attend-2/#h-attend-163))

### HR-R-107 Roster edits
The roster must remove one day from an assignment (shorten and recreate the tail), move or exchange one day between employees, and insert a range, merging with adjacent assignments with equal employee, company, shift, status and location after validating the range. Permissions to read the employee and write or create assignments apply. Removing a pattern removes its assignments in one transaction, refusing if any cannot be cancelled. ([H-ATTEND-012](/kb/rules/h-attend-1/#h-attend-012), [H-ATTEND-013](/kb/rules/h-attend-1/#h-attend-013), [H-ATTEND-014](/kb/rules/h-attend-1/#h-attend-014), [H-ATTEND-015](/kb/rules/h-attend-1/#h-attend-015), [H-ATTEND-016](/kb/rules/h-attend-1/#h-attend-016), [H-ATTEND-017](/kb/rules/h-attend-1/#h-attend-017), [H-ATTEND-018](/kb/rules/h-attend-1/#h-attend-018))
- Removing the first day cancels and deletes the original instead of shortening it; a day outside the assignment is refused. ([H-ATTEND-015](/kb/rules/h-attend-1/#h-attend-015), [H-ATTEND-016](/kb/rules/h-attend-1/#h-attend-016))
- Exchanging an assignment with itself is refused. ([H-ATTEND-013](/kb/rules/h-attend-1/#h-attend-013))

### HR-R-108 Roster and calendars
The system must show per employee holidays, approved leave and submitted shifts for a month, and attendance and assignment calendars limited by the user's permissions. ([H-ATTEND-005](/kb/rules/h-attend-1/#h-attend-005), [H-ATTEND-006](/kb/rules/h-attend-1/#h-attend-006), [H-ATTEND-007](/kb/rules/h-attend-1/#h-attend-007), [H-ATTEND-008](/kb/rules/h-attend-1/#h-attend-008), [H-ATTEND-030](/kb/rules/h-attend-1/#h-attend-030), [H-ATTEND-116](/kb/rules/h-attend-1/#h-attend-116))

### Punches

### HR-R-110 Recording a punch
A punch must be stored to the whole second. Refuse an inactive employee, a second punch with the same employee, time and direction, and a time change on a punch linked to attendance (or a new punch that already carries a link). A device may identify the employee only by an allowed identifier field. ([H-ATTEND-064](/kb/rules/h-attend-1/#h-attend-064), [H-ATTEND-065](/kb/rules/h-attend-1/#h-attend-065), [H-ATTEND-066](/kb/rules/h-attend-1/#h-attend-066), [H-ATTEND-073](/kb/rules/h-attend-1/#h-attend-073), [H-ATTEND-074](/kb/rules/h-attend-1/#h-attend-074))
- A device call without an identifier value or timestamp, or matching no employee, is refused. ([H-ATTEND-073](/kb/rules/h-attend-1/#h-attend-073))

### HR-R-111 Trusted time
Only callers holding the right to set punch time may supply it; others get the server time on a new punch and keep the stored time on an edit. Design decision: tell the caller when their time was replaced, because the source replaces it silently. ([H-ATTEND-348](/kb/rules/h-attend-3/#h-attend-348), [H-ATTEND-074](/kb/rules/h-attend-1/#h-attend-074))

### HR-R-112 Finding the shift
The shift of a punch must be found among submitted Active assignments reaching yesterday to tomorrow. A window is nominal start minus entry margin to nominal end plus exit margin, both ends inclusive. Neighbouring windows are split so the later one opens no earlier than the earlier nominal end; the earlier shift wins a tie. The employee's default shift applies only when no assignment matches. ([H-ATTEND-119](/kb/rules/h-attend-1/#h-attend-119), [H-ATTEND-120](/kb/rules/h-attend-1/#h-attend-120), [H-ATTEND-121](/kb/rules/h-attend-2/#h-attend-121), [H-ATTEND-122](/kb/rules/h-attend-2/#h-attend-122), [H-ATTEND-123](/kb/rules/h-attend-2/#h-attend-123), [H-ATTEND-124](/kb/rules/h-attend-2/#h-attend-124), [H-ATTEND-125](/kb/rules/h-attend-2/#h-attend-125), [H-ATTEND-126](/kb/rules/h-attend-2/#h-attend-126), [H-ATTEND-127](/kb/rules/h-attend-2/#h-attend-127), [H-ATTEND-131](/kb/rules/h-attend-2/#h-attend-131))
- A window that starts or ends outside the assignment dates is dropped, apart from narrow one-day cases for windows crossing midnight. ([H-ATTEND-123](/kb/rules/h-attend-2/#h-attend-123), [H-ATTEND-124](/kb/rules/h-attend-2/#h-attend-124))

### HR-R-113 Storing the resolution
An unlinked punch must store shift, nominal and window bounds and the overtime type: the assignment's (even if empty), or the shift's for a default shift. With no shift it is marked off-shift. A linked punch keeps its stored values, except that when no shift covers it, its shift is cleared and it is marked off-shift. ([H-ATTEND-068](/kb/rules/h-attend-1/#h-attend-068), [H-ATTEND-070](/kb/rules/h-attend-1/#h-attend-070), [H-ATTEND-075](/kb/rules/h-attend-1/#h-attend-075), [H-ATTEND-125](/kb/rules/h-attend-2/#h-attend-125))

### HR-R-114 Required direction
Where a shift reads punches by direction, a punch without direction (and not skipped) must be refused. Design decision: enforce this; the source intends it but its check never fires. ([H-ATTEND-069](/kb/rules/h-attend-1/#h-attend-069), [H-ATTEND-330](/kb/rules/h-attend-3/#h-attend-330))

### HR-R-115 Location rule
With location tracking on, a punch needs coordinates (it is refused when both are missing). If the newest submitted Active assignment of the employee with a location for that shift and date has a radius above zero, the punch is refused when its great-circle distance is strictly greater than the radius. Design decision: treat zero coordinates as valid positions, because the source treats them as missing. ([H-ATTEND-067](/kb/rules/h-attend-1/#h-attend-067), [H-ATTEND-071](/kb/rules/h-attend-1/#h-attend-071), [H-ATTEND-072](/kb/rules/h-attend-1/#h-attend-072), [H-ATTEND-332](/kb/rules/h-attend-3/#h-attend-332))

### Turning punches into attendance

### HR-R-120 Which punches are processed
Automatic marking must run for a shift only when it is enabled and has a processing start date and a sync time, and a caller without write permission on the shift is refused. It takes unlinked, unskipped, on-shift punches from the start date whose window ends strictly before the sync time, grouped by employee and shift start; the group's date is the nominal start date. Holidays are skipped unless the shift marks holidays; half holidays do not skip. ([H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167), [H-ATTEND-168](/kb/rules/h-attend-2/#h-attend-168), [H-ATTEND-170](/kb/rules/h-attend-2/#h-attend-170), [H-ATTEND-171](/kb/rules/h-attend-2/#h-attend-171))

### HR-R-121 Sync time
When automatic marking and automatic sync are both on, the sync time must advance to one minute after the latest finished window end, only when that end is later than the stored time and already past. ([H-ATTEND-182](/kb/rules/h-attend-2/#h-attend-182), [H-ATTEND-361](/kb/rules/h-attend-3/#h-attend-361))

### HR-R-122 Hours worked
Hours must be computed by the shift's direction mode and calculation mode:

| Direction | First to last | Sum of pairs |
|---|---|---|
| Alternating | last minus first; one punch gives zero hours and no exit | consecutive pairs; an odd last punch adds nothing |
| By direction | earliest IN to latest OUT; missing either gives zero | pairs IN to next OUT, ignoring extra entries |

Each span is rounded to 2 decimals (ties to even), then summed. Design decision: refuse negative spans; the source can produce them. ([H-ATTEND-082](/kb/rules/h-attend-1/#h-attend-082), [H-ATTEND-083](/kb/rules/h-attend-1/#h-attend-083), [H-ATTEND-084](/kb/rules/h-attend-1/#h-attend-084))

### HR-R-123 Status, late and early
Absent when the absence cut-off is non-zero and hours are strictly below it; else Half Day under the same test for the half-day cut-off; else Present. Both cut-offs are halved on a half holiday. Late means entry strictly after start plus grace; early means exit strictly before end minus grace; each needs its switch and a known time. ([H-ATTEND-172](/kb/rules/h-attend-2/#h-attend-172), [H-ATTEND-173](/kb/rules/h-attend-2/#h-attend-173), [H-ATTEND-174](/kb/rules/h-attend-2/#h-attend-174), [H-ATTEND-175](/kb/rules/h-attend-2/#h-attend-175))

### HR-R-124 Writing the mark
If an editable leave half day exists on the date, the system must fill its times, hours and flags and set the other half Absent or Present; otherwise submit a new mark. Link all punches. On a validation failure undo the mark, exclude those punches and record why. ([H-ATTEND-077](/kb/rules/h-attend-1/#h-attend-077), [H-ATTEND-078](/kb/rules/h-attend-1/#h-attend-078), [H-ATTEND-079](/kb/rules/h-attend-1/#h-attend-079), [H-ATTEND-080](/kb/rules/h-attend-1/#h-attend-080))

### HR-R-125 Missing punches
For eligible employees (assigned, or default shift) the system must mark Absent every working date without attendance, from the later of processing start and joining to the last finished shift start, capped at relieving. Exclude all holidays including half and weekly, and dates marked for this shift or with no shift. An editable half day whose shift window has ended gets other half Absent. ([H-ATTEND-176](/kb/rules/h-attend-2/#h-attend-176), [H-ATTEND-177](/kb/rules/h-attend-2/#h-attend-177), [H-ATTEND-178](/kb/rules/h-attend-2/#h-attend-178), [H-ATTEND-179](/kb/rules/h-attend-2/#h-attend-179), [H-ATTEND-180](/kb/rules/h-attend-2/#h-attend-180), [H-ATTEND-181](/kb/rules/h-attend-2/#h-attend-181))

### HR-R-126 Scheduled processing
An hourly job must advance sync times, process each enabled shift, and continue pattern generation. Design decision: isolate failures per shift, because one failure stops the source run. ([H-ATTEND-163](/kb/rules/h-attend-2/#h-attend-163), [H-ATTEND-182](/kb/rules/h-attend-2/#h-attend-182), [H-ATTEND-183](/kb/rules/h-attend-2/#h-attend-183))

### Attendance records and corrections

### HR-R-130 Attendance validation
A mark must be refused for an unknown status, an inactive employee, a date before joining, another live mark on the date that is not an open leave half (any shift, or same or blank shift when one is given), or a mark for another shift with overlapping times. ([H-ATTEND-020](/kb/rules/h-attend-1/#h-attend-020), [H-ATTEND-021](/kb/rules/h-attend-1/#h-attend-021), [H-ATTEND-022](/kb/rules/h-attend-1/#h-attend-022), [H-ATTEND-023](/kb/rules/h-attend-1/#h-attend-023), [H-ATTEND-024](/kb/rules/h-attend-1/#h-attend-024))

### HR-R-131 Leave precedence
A submitted approved leave covering the date must set the mark to On Leave, or Half Day on its half-day date, with the leave link. On Leave or Half Day entered without leave keeps its status with the other half Absent and a warning. Any other status clears leave links. ([H-ATTEND-025](/kb/rules/h-attend-1/#h-attend-025), [H-ATTEND-026](/kb/rules/h-attend-1/#h-attend-026))

### HR-R-132 Cancelling attendance
Cancelling must unlink its punches and refresh views after commit. ([H-ATTEND-028](/kb/rules/h-attend-1/#h-attend-028), [H-ATTEND-029](/kb/rules/h-attend-1/#h-attend-029))

### HR-R-133 Bulk marking
The system must mark a set of dates for one employee, or one day for many employees, after checking create rights and that each employee is visible (and, when marking many employees, in the company if one is given). Each date of a one-employee batch is isolated; a failure in the many-employee call is not caught and stops it. Filling the other half of existing half days needs write rights on every row. Design decision: run attendance validation on that update and limit it to editable rows, because the source writes directly to all rows of the date. ([H-ATTEND-033](/kb/rules/h-attend-1/#h-attend-033), [H-ATTEND-034](/kb/rules/h-attend-1/#h-attend-034), [H-ATTEND-035](/kb/rules/h-attend-1/#h-attend-035), [H-ATTEND-036](/kb/rules/h-attend-1/#h-attend-036), [H-ATTEND-037](/kb/rules/h-attend-1/#h-attend-037), [H-ATTEND-059](/kb/rules/h-attend-1/#h-attend-059), [H-ATTEND-061](/kb/rules/h-attend-1/#h-attend-061), [H-ATTEND-062](/kb/rules/h-attend-1/#h-attend-062), [H-ATTEND-063](/kb/rules/h-attend-1/#h-attend-063))

### HR-R-134 Correction request
A correction must be refused for an inactive employee, reversed dates, dates outside employment, more than 366 days, a half day without an in-range date, an overlapping correction (for the same shift when given), a shift not among those allowed for the period (when any are allowed), or when no date would change. Future dates are allowed. ([H-ATTEND-040](/kb/rules/h-attend-1/#h-attend-040), [H-ATTEND-041](/kb/rules/h-attend-1/#h-attend-041), [H-ATTEND-044](/kb/rules/h-attend-1/#h-attend-044), [H-ATTEND-046](/kb/rules/h-attend-1/#h-attend-046), [H-ATTEND-051](/kb/rules/h-attend-1/#h-attend-051), [H-ATTEND-052](/kb/rules/h-attend-1/#h-attend-052), [H-ATTEND-042](/kb/rules/h-attend-1/#h-attend-042))

### HR-R-135 Applying a correction
On submission skip excluded holidays and approved leave (a matching single half-day leave on the chosen date does not block). Set Half Day on the chosen date, else Work From Home for that reason, else Present. Update an existing mark of the day, or create one. Show a preview of skips and overwrites in draft. ([H-ATTEND-047](/kb/rules/h-attend-1/#h-attend-047), [H-ATTEND-048](/kb/rules/h-attend-1/#h-attend-048), [H-ATTEND-049](/kb/rules/h-attend-1/#h-attend-049), [H-ATTEND-050](/kb/rules/h-attend-1/#h-attend-050), [H-ATTEND-053](/kb/rules/h-attend-1/#h-attend-053), [H-ATTEND-054](/kb/rules/h-attend-1/#h-attend-054), [H-ATTEND-055](/kb/rules/h-attend-1/#h-attend-055), [H-ATTEND-056](/kb/rules/h-attend-1/#h-attend-056), [H-ATTEND-191](/kb/rules/h-attend-2/#h-attend-191))
- A Half Day set by the correction has the other half Absent; on a half-day request, an existing Half Day mark with an absent other half is changed to Present for that half. ([H-ATTEND-054](/kb/rules/h-attend-1/#h-attend-054), [H-ATTEND-055](/kb/rules/h-attend-1/#h-attend-055), [H-ATTEND-056](/kb/rules/h-attend-1/#h-attend-056))

### HR-R-136 Cancelling a correction
Cancelling must undo what the request did. Design decision: restore the previous status of overwritten marks, because the source cancels them, including ones it did not create. ([H-ATTEND-057](/kb/rules/h-attend-1/#h-attend-057))

### Overtime

### HR-R-140 Overtime on a mark
A Present mark created from punches that carry an overtime type, on a shift that allows overtime, must record standard hours (nominal length rounded to 2 decimals) and the excess of worked hours, only when positive. ([H-ATTEND-080](/kb/rules/h-attend-1/#h-attend-080), [H-ATTEND-081](/kb/rules/h-attend-1/#h-attend-081))

### HR-R-141 Overtime slip
A slip must cover a period (derived from the payroll frequency when both dates are blank), must not overlap another live slip of the employee, and must not repeat a date. Fetching imports submitted Present marks with an overtime type, caps each by the type's daily maximum and drops zero or less. A manually entered row above the maximum is refused. ([H-ATTEND-085](/kb/rules/h-attend-1/#h-attend-085), [H-ATTEND-086](/kb/rules/h-attend-1/#h-attend-086), [H-ATTEND-087](/kb/rules/h-attend-1/#h-attend-087), [H-ATTEND-088](/kb/rules/h-attend-1/#h-attend-088), [H-ATTEND-089](/kb/rules/h-attend-1/#h-attend-089), [H-ATTEND-090](/kb/rules/h-attend-1/#h-attend-090), [H-ATTEND-091](/kb/rules/h-attend-1/#h-attend-091), [H-ATTEND-092](/kb/rules/h-attend-1/#h-attend-092))
- A start after the end is refused. ([H-ATTEND-085](/kb/rules/h-attend-1/#h-attend-085))
- When fetching returns attendance, it replaces all detail rows, including manual ones. ([H-ATTEND-091](/kb/rules/h-attend-1/#h-attend-091))

### HR-R-142 Pricing and hand-off
Amount per row is hours times hourly rate times multiplier. Rows accumulate by output component; each positive total, rounded to money precision, becomes one submitted additional earning dated at the period end. No accounting is posted. ([H-ATTEND-095](/kb/rules/h-attend-1/#h-attend-095), [H-ATTEND-096](/kb/rules/h-attend-1/#h-attend-096), [H-ATTEND-097](/kb/rules/h-attend-1/#h-attend-097), [H-ATTEND-098](/kb/rules/h-attend-1/#h-attend-098), [H-ATTEND-099](/kb/rules/h-attend-1/#h-attend-099), [H-ATTEND-100](/kb/rules/h-attend-1/#h-attend-100), [H-ATTEND-101](/kb/rules/h-attend-1/#h-attend-101), [H-ATTEND-345](/kb/rules/h-attend-3/#h-attend-345), [H-ATTEND-346](/kb/rules/h-attend-3/#h-attend-346))
- Submission fails when no holiday list resolves for the employee, or, for a salary-based rate, no submitted salary structure assignment is effective at the slip start. ([H-ATTEND-096](/kb/rules/h-attend-1/#h-attend-096), [H-ATTEND-098](/kb/rules/h-attend-1/#h-attend-098))

### HR-R-143 Hourly rate and multipliers
The rate is fixed, or the selected earnings (additional-salary lines excluded) of a salary calculation for the period divided by the larger of payment days and 1, then by standard hours. Weekly-off days use the weekend multiplier if enabled; other holidays the holiday multiplier if enabled; else the standard one. Design decision: refuse zero standard hours, because the source divides by them unguarded. ([H-ATTEND-095](/kb/rules/h-attend-1/#h-attend-095), [H-ATTEND-097](/kb/rules/h-attend-1/#h-attend-097), [H-ATTEND-099](/kb/rules/h-attend-1/#h-attend-099))

### HR-R-144 Batch overtime
A payroll run may create and submit slips for its eligible employees, clipping the period to the relieving date, reporting success and failure per employee. Design decision: each failure must leave no partial record. ([H-ATTEND-103](/kb/rules/h-attend-1/#h-attend-103), [H-ATTEND-104](/kb/rules/h-attend-1/#h-attend-104), [H-ATTEND-105](/kb/rules/h-attend-1/#h-attend-105), [H-ATTEND-106](/kb/rules/h-attend-1/#h-attend-106), [H-ATTEND-107](/kb/rules/h-attend-1/#h-attend-107), [H-ATTEND-359](/kb/rules/h-attend-3/#h-attend-359))
- Eligible means: submitted Present attendance with an overtime type in the period and no live overlapping slip. Creating or submitting requires write access to the payroll run. ([H-ATTEND-103](/kb/rules/h-attend-1/#h-attend-103), [H-ATTEND-105](/kb/rules/h-attend-1/#h-attend-105))

## Calculations in full

### Night shift punch window

Shift 22:00 to 06:00, margins 60 minutes. Window 21:00 to 07:00. A punch at 05:30 on 11 March has a clock earlier than 21:00, so it belongs to the shift that started on 10 March ([H-ATTEND-120](/kb/rules/h-attend-1/#h-attend-120), [H-ATTEND-121](/kb/rules/h-attend-2/#h-attend-121)). If the shift ends the next morning after the assignment's end, it is still accepted ([H-ATTEND-124](/kb/rules/h-attend-2/#h-attend-124)).

### Hours and status

Alternating, sum of pairs, punches 09:12, 13:00, 13:45, 17:40. Spans 3.80 (3h48m) and 3.92 (3h55m = 3.9167). Total 7.72 ([H-ATTEND-082](/kb/rules/h-attend-1/#h-attend-082)). Absence cut-off 4, half-day cut-off 8: 7.72 is below 8, so Half Day ([H-ATTEND-175](/kb/rules/h-attend-2/#h-attend-175)). Grace 10 minutes on a 09:00 start: 09:12 is after 09:10, so late ([H-ATTEND-173](/kb/rules/h-attend-2/#h-attend-173)).

### Location distance

Distance in metres = 12,742,000 x arcsin(square root of ((1 - cos(B - A) + cos A x cos B x (1 - cos D)) / 2)), with A and B the latitudes and D the longitude difference in radians. Compare unrounded ([H-ATTEND-072](/kb/rules/h-attend-1/#h-attend-072), [H-LEAVE-283](/kb/rules/h-leave-3/#h-leave-283)).

### Overtime money

Standard 8 hours, selected earnings 24,000, payment days 30. Rate = 24,000 / 30 / 8 = 100.00 ([H-ATTEND-097](/kb/rules/h-attend-1/#h-attend-097)). Weekday 1.5 hours at standard multiplier 1.5: 225.00. A manually entered row of 4 hours on a weekly off at weekend multiplier 2: 800.00. Component total 1,025.00, one earning dated at period end ([H-ATTEND-099](/kb/rules/h-attend-1/#h-attend-099), [H-ATTEND-100](/kb/rules/h-attend-1/#h-attend-100), [H-ATTEND-101](/kb/rules/h-attend-1/#h-attend-101)).

## Settings

| Setting (ERPNext) | Effect | Default | Rules |
|---|---|---|---|
| allow_multiple_shift_assignments | Shared dates if times do not intersect | off | [H-ATTEND-113](/kb/rules/h-attend-1/#h-attend-113), [H-RECRUIT-PERF-070](/kb/rules/h-recruit-perf-1/#h-recruit-perf-070) |
| allow_geolocation_tracking | Coordinates and radius rule | off | [H-ATTEND-071](/kb/rules/h-attend-1/#h-attend-071), [H-RECRUIT-PERF-070](/kb/rules/h-recruit-perf-1/#h-recruit-perf-070) |
| allow_employee_checkin_from_mobile_app | Self-service punching in the mobile app | on | [H-RECRUIT-PERF-070](/kb/rules/h-recruit-perf-1/#h-recruit-perf-070) |
| begin_check_in_before_shift_start_time, allow_check_out_after_shift_end_time | Window margins | 60 minutes each | [H-ATTEND-120](/kb/rules/h-attend-1/#h-attend-120), [H-ATTEND-315](/kb/rules/h-attend-3/#h-attend-315), [H-ATTEND-316](/kb/rules/h-attend-3/#h-attend-316), [H-ATTEND-317](/kb/rules/h-attend-3/#h-attend-317) |
| enable_auto_attendance, process_attendance_after, last_sync_of_checkin | Automatic marking and its bounds | off, today, none | [H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167), [H-ATTEND-315](/kb/rules/h-attend-3/#h-attend-315), [H-ATTEND-319](/kb/rules/h-attend-3/#h-attend-319), [H-ATTEND-320](/kb/rules/h-attend-3/#h-attend-320) |
| auto_update_last_sync | Sync time advances automatically | off | [H-ATTEND-182](/kb/rules/h-attend-2/#h-attend-182), [H-ATTEND-212](/kb/rules/h-attend-2/#h-attend-212) |
| determine_check_in_and_check_out, working_hours_calculation_based_on | Hours modes | alternating; first to last | [H-ATTEND-349](/kb/rules/h-attend-3/#h-attend-349) |
| working_hours_threshold_for_absent, ..._half_day | Status cut-offs; zero disables | none | [H-ATTEND-172](/kb/rules/h-attend-2/#h-attend-172), [H-ATTEND-175](/kb/rules/h-attend-2/#h-attend-175) |
| enable_late_entry_marking, enable_early_exit_marking and grace minutes | Flags | off | [H-ATTEND-173](/kb/rules/h-attend-2/#h-attend-173), [H-ATTEND-174](/kb/rules/h-attend-2/#h-attend-174) |
| holiday_list, mark_auto_attendance_on_holidays | Calendar override; process holiday punches | marking off | [H-ATTEND-171](/kb/rules/h-attend-2/#h-attend-171) |
| allow_overtime, overtime_type | Record excess hours | off | [H-ATTEND-081](/kb/rules/h-attend-1/#h-attend-081), [H-ATTEND-212](/kb/rules/h-attend-2/#h-attend-212) |
| maximum_overtime_hours_allowed, overtime_calculation_method | Daily ceiling (zero none); rate basis | component based | [H-ATTEND-088](/kb/rules/h-attend-1/#h-attend-088), [H-ATTEND-095](/kb/rules/h-attend-1/#h-attend-095), [H-ATTEND-269](/kb/rules/h-attend-3/#h-attend-269), [H-ATTEND-270](/kb/rules/h-attend-3/#h-attend-270) |
| applicable_for_weekend, applicable_for_public_holiday | Special multipliers | off | [H-ATTEND-099](/kb/rules/h-attend-1/#h-attend-099) |
| create_overtime_slip (payroll) | Payroll run offers overtime slips | off | [H-ATTEND-104](/kb/rules/h-attend-1/#h-attend-104) |
| enqueue_payroll_entry | Force background processing | off | [H-ATTEND-105](/kb/rules/h-attend-1/#h-attend-105) |
| currency_precision, rounding_method | Overtime amount rounding | 2; legacy bankers | [H-ATTEND-101](/kb/rules/h-attend-1/#h-attend-101), [H-ATTEND-102](/kb/rules/h-attend-1/#h-attend-102) |

Defaults cited to H-RECRUIT-PERF rules come from a package that has since been re-read line by line.

## Architecture-neutral requirements

- Architecture-neutral requirement: one live mark per employee, date and shift must be guaranteed under concurrent writes; the source locks matching rows only. ([H-ATTEND-022](/kb/rules/h-attend-1/#h-attend-022), [H-ATTEND-023](/kb/rules/h-attend-1/#h-attend-023))
- Architecture-neutral requirement: punch processing and absence backfill must be idempotent and linked punches never reprocessed. ([H-ATTEND-168](/kb/rules/h-attend-2/#h-attend-168), [H-ATTEND-179](/kb/rules/h-attend-2/#h-attend-179))
- Architecture-neutral requirement: a mark and its punch links must be written atomically per employee and day. ([H-ATTEND-077](/kb/rules/h-attend-1/#h-attend-077), [H-ATTEND-078](/kb/rules/h-attend-1/#h-attend-078))
- Architecture-neutral requirement: punches arriving late (before the sync time) are not reprocessed once a date is marked Absent; a correction path must exist. ([H-ATTEND-168](/kb/rules/h-attend-2/#h-attend-168), [H-ATTEND-180](/kb/rules/h-attend-2/#h-attend-180))
- Architecture-neutral requirement: bulk and queued work must isolate each item and report results after commit. ([H-ATTEND-037](/kb/rules/h-attend-1/#h-attend-037), [H-ATTEND-140](/kb/rules/h-attend-2/#h-attend-140), [H-ATTEND-144](/kb/rules/h-attend-2/#h-attend-144), [H-ATTEND-106](/kb/rules/h-attend-1/#h-attend-106))
- Status changes made by direct writes in the source (bulk half-day, roster merge) must be audited in the new system. ([H-ATTEND-018](/kb/rules/h-attend-1/#h-attend-018), [H-ATTEND-063](/kb/rules/h-attend-1/#h-attend-063))

## India

No India-specific behaviour exists in the attendance rules: no country test, statutory rate or hour limit ([H-ATTEND-099](/kb/rules/h-attend-1/#h-attend-099), [H-ATTEND-101](/kb/rules/h-attend-1/#h-attend-101)). [India]

Statutory points from research that the rules do not enforce [India]:

| Point | Claim |
|---|---|
| Ordinary eight-hour day; overtime by the more favourable of daily or weekly computation; worker consent required | claim 03-212 |
| Overtime pays twice the wage rate for covered workers | claim 03-029 |
| Central rule distinguishes a daily wager over eight hours and others over 48 hours a week, paid at twice at wage-period end | claim 03-213 |
| Attendance, overtime and wage registers in set forms, preserved five years after the last entry | claim 03-215 |

Gaps: overtime is computed per day against shift length only, with no weekly test ([H-ATTEND-081](/kb/rules/h-attend-1/#h-attend-081)); multipliers default to whatever the type holds, not a statutory twice ([H-ATTEND-099](/kb/rules/h-attend-1/#h-attend-099)); there is no consent record and no register. Design decision: the new system needs a weekly computation, a consent record, a minimum multiplier rule by worker class and statutory registers, to meet the claims above. Coverage needs legal confirmation.

## Competing products and user pain points

| Observation | Claim |
|---|---|
| Shift schedules can vary by role, site and team | claim 14-005 |
| Biometric device logs can be synced from multiple locations by API | claim 14-177 |
| Plans offer selfie checks, geo-fencing, face recognition and automatic clock-in | claim 14-113 |
| Policy can permit correction of missed punches | claim 14-064 |
| The attendance cycle is aligned with payroll | claim 14-065 |
| A user reports difficulty managing home-working attendance without location entry | claim 14-193 |

## Do not copy without a decision

| Behaviour | Why doubtful | Rules |
|---|---|---|
| Open-ended assignment escapes cancellation guards | Orphans punches | [H-ATTEND-110](/kb/rules/h-attend-1/#h-attend-110), [H-ATTEND-111](/kb/rules/h-attend-1/#h-attend-111), [H-ATTEND-333](/kb/rules/h-attend-3/#h-attend-333) |
| Bulk tool treats touching times as conflict, validation allows them; compares overnight only forward | Two answers | [H-ATTEND-114](/kb/rules/h-attend-1/#h-attend-114), [H-ATTEND-137](/kb/rules/h-attend-2/#h-attend-137) |
| Direction requirement never fires | Missing field in a lookup | [H-ATTEND-069](/kb/rules/h-attend-1/#h-attend-069), [H-ATTEND-330](/kb/rules/h-attend-3/#h-attend-330) |
| Forward shift search behaves differently with and without a default shift | Accident | [H-ATTEND-128](/kb/rules/h-attend-2/#h-attend-128), [H-ATTEND-129](/kb/rules/h-attend-2/#h-attend-129) |
| Leave loop writes every match; last wins | Unordered | [H-ATTEND-025](/kb/rules/h-attend-1/#h-attend-025) |
| Leave half-day completion ignores shift and document status; requested Half Day gives other half Present | Wrong half | [H-ATTEND-079](/kb/rules/h-attend-1/#h-attend-079) |
| Attendance correction picks the newest matching mark with no shift preference | Unordered | [H-ATTEND-048](/kb/rules/h-attend-1/#h-attend-048) |
| Cancelling a correction cancels overwritten marks without restoring | Data loss | [H-ATTEND-057](/kb/rules/h-attend-1/#h-attend-057) |
| First-day removal in a swap can leave the moved day Inactive | Accident | [H-ATTEND-331](/kb/rules/h-attend-3/#h-attend-331) |
| Roster drag refuses holiday or leave only in the browser | Server allows it | [H-ATTEND-353](/kb/rules/h-attend-3/#h-attend-353) |
| Backfill returns no dates at all when another shift wins the last lookup | Lost absences | [H-ATTEND-178](/kb/rules/h-attend-2/#h-attend-178) |
| Zero coordinates treated as missing | Valid places rejected | [H-ATTEND-067](/kb/rules/h-attend-1/#h-attend-067), [H-ATTEND-071](/kb/rules/h-attend-1/#h-attend-071) |
| Overtime payload has no currency or rate; a taxable variable component is rejected | Submission can fail | [H-ATTEND-101](/kb/rules/h-attend-1/#h-attend-101), [H-ATTEND-346](/kb/rules/h-attend-3/#h-attend-346) |
| Manual overtime total is unchanged when no rows exist | Stale total | [H-ATTEND-092](/kb/rules/h-attend-1/#h-attend-092) |
| Batch decision or overtime submission traps errors without rollback | Half-written records | [H-ATTEND-107](/kb/rules/h-attend-1/#h-attend-107), [H-ATTEND-359](/kb/rules/h-attend-3/#h-attend-359) |
| Bulk marking deduplicated by employee only; same queue job may drop a second request | Lost work | [H-ATTEND-036](/kb/rules/h-attend-1/#h-attend-036) |

## Open questions

1. Is an empty punch direction equal to another empty one for duplicates? ([H-ATTEND-065](/kb/rules/h-attend-1/#h-attend-065), confidence medium)
2. What do partial-pay leave and payment-day adjustments return to component pricing? ([H-ATTEND-096](/kb/rules/h-attend-1/#h-attend-096), [H-ATTEND-344](/kb/rules/h-attend-3/#h-attend-344), confidence medium)
3. Which currency does the overtime earning take when employee and company differ? ([H-ATTEND-346](/kb/rules/h-attend-3/#h-attend-346), confidence medium)
4. Do partial writes after failed batch submissions persist? ([H-ATTEND-107](/kb/rules/h-attend-1/#h-attend-107), [H-ATTEND-359](/kb/rules/h-attend-3/#h-attend-359), confidence medium)
5. How does the roster dialog treat an empty end date? ([H-ATTEND-354](/kb/rules/h-attend-3/#h-attend-354), confidence medium)
6. The statutory daily and weekly limits, spread-over and rest intervals are not in the rules; who supplies them?
7. How should a punch arriving after its date was marked Absent be applied? The rules give no automatic path. ([H-ATTEND-168](/kb/rules/h-attend-2/#h-attend-168), [H-ATTEND-180](/kb/rules/h-attend-2/#h-attend-180))
8. Overtime slip approval: the rules show submit rights but no approval step. ([H-ATTEND-267](/kb/rules/h-attend-3/#h-attend-267))

## Not covered in this part

Per-role permission grants, browser-only form behaviour (pickers, calendars, buttons), roster filter endpoints, naming series and generic framework persistence rules are not restated.

## Traceability
| Requirement | Rules | Test hint |
|---|---|---|
| HR-R-101 | [H-ATTEND-164](/kb/rules/h-attend-2/#h-attend-164), [H-ATTEND-165](/kb/rules/h-attend-2/#h-attend-165), [H-ATTEND-166](/kb/rules/h-attend-2/#h-attend-166) | 09:00 to 09:00 refused; margins that make 1,440 minutes refused. Source test: test circular shift times. |
| HR-R-102 | [H-ATTEND-109](/kb/rules/h-attend-1/#h-attend-109), [H-ATTEND-112](/kb/rules/h-attend-1/#h-attend-112), [H-ATTEND-113](/kb/rules/h-attend-1/#h-attend-113), [H-ATTEND-114](/kb/rules/h-attend-1/#h-attend-114), [H-ATTEND-115](/kb/rules/h-attend-1/#h-attend-115) | 09-17 and 17-21 on one date pass with the setting on. Source test: test overlapping for ongoing shift. |
| HR-R-103 | [H-ATTEND-110](/kb/rules/h-attend-1/#h-attend-110), [H-ATTEND-111](/kb/rules/h-attend-1/#h-attend-111), [H-ATTEND-118](/kb/rules/h-attend-1/#h-attend-118), [H-ATTEND-333](/kb/rules/h-attend-3/#h-attend-333) | Cancel an open-ended assignment with punches: refused. Source test: test make shift request. |
| HR-R-104 | [H-ATTEND-146](/kb/rules/h-attend-2/#h-attend-146), [H-ATTEND-147](/kb/rules/h-attend-2/#h-attend-147), [H-ATTEND-148](/kb/rules/h-attend-2/#h-attend-148), [H-ATTEND-149](/kb/rules/h-attend-2/#h-attend-149), [H-ATTEND-154](/kb/rules/h-attend-2/#h-attend-154), [H-ATTEND-155](/kb/rules/h-attend-2/#h-attend-155) | Request for the default shift refused. Source test: test overlap for request without to date. |
| HR-R-105 | [H-ATTEND-133](/kb/rules/h-attend-2/#h-attend-133), [H-ATTEND-135](/kb/rules/h-attend-2/#h-attend-135), [H-ATTEND-136](/kb/rules/h-attend-2/#h-attend-136), [H-ATTEND-138](/kb/rules/h-attend-2/#h-attend-138), [H-ATTEND-140](/kb/rules/h-attend-2/#h-attend-140), [H-ATTEND-143](/kb/rules/h-attend-2/#h-attend-143), [H-ATTEND-144](/kb/rules/h-attend-2/#h-attend-144), [H-ATTEND-359](/kb/rules/h-attend-3/#h-attend-359) | One failing employee does not undo the others. Source test: test get employees for assigning shifts. |
| HR-R-106 | [H-ATTEND-157](/kb/rules/h-attend-2/#h-attend-157), [H-ATTEND-158](/kb/rules/h-attend-2/#h-attend-158), [H-ATTEND-160](/kb/rules/h-attend-2/#h-attend-160), [H-ATTEND-161](/kb/rules/h-attend-2/#h-attend-161), [H-ATTEND-162](/kb/rules/h-attend-2/#h-attend-162), [H-ATTEND-163](/kb/rules/h-attend-2/#h-attend-163) | Every-2-weeks Monday pattern keeps its phase across runs. Source test: test create shifts when end date is last day of schedule week. |
| HR-R-107 | [H-ATTEND-012](/kb/rules/h-attend-1/#h-attend-012), [H-ATTEND-013](/kb/rules/h-attend-1/#h-attend-013), [H-ATTEND-014](/kb/rules/h-attend-1/#h-attend-014), [H-ATTEND-015](/kb/rules/h-attend-1/#h-attend-015), [H-ATTEND-016](/kb/rules/h-attend-1/#h-attend-016), [H-ATTEND-017](/kb/rules/h-attend-1/#h-attend-017), [H-ATTEND-018](/kb/rules/h-attend-1/#h-attend-018) | Removing a middle day yields two assignments. |
| HR-R-108 | [H-ATTEND-005](/kb/rules/h-attend-1/#h-attend-005), [H-ATTEND-006](/kb/rules/h-attend-1/#h-attend-006), [H-ATTEND-007](/kb/rules/h-attend-1/#h-attend-007), [H-ATTEND-008](/kb/rules/h-attend-1/#h-attend-008), [H-ATTEND-030](/kb/rules/h-attend-1/#h-attend-030), [H-ATTEND-116](/kb/rules/h-attend-1/#h-attend-116) | Draft leave is absent from the roster. Source test: test get events returns attendance. |
| HR-R-110 | [H-ATTEND-064](/kb/rules/h-attend-1/#h-attend-064), [H-ATTEND-065](/kb/rules/h-attend-1/#h-attend-065), [H-ATTEND-066](/kb/rules/h-attend-1/#h-attend-066), [H-ATTEND-073](/kb/rules/h-attend-1/#h-attend-073), [H-ATTEND-074](/kb/rules/h-attend-1/#h-attend-074) | IN and OUT at the same second coexist; a repeated IN is refused. Source test: test validate time change. |
| HR-R-111 | [H-ATTEND-348](/kb/rules/h-attend-3/#h-attend-348), [H-ATTEND-074](/kb/rules/h-attend-1/#h-attend-074) | A device account without the right stores server time. Source test: test add log based on employee field. |
| HR-R-112 | [H-ATTEND-119](/kb/rules/h-attend-1/#h-attend-119), [H-ATTEND-120](/kb/rules/h-attend-1/#h-attend-120), [H-ATTEND-121](/kb/rules/h-attend-2/#h-attend-121), [H-ATTEND-122](/kb/rules/h-attend-2/#h-attend-122), [H-ATTEND-123](/kb/rules/h-attend-2/#h-attend-123), [H-ATTEND-124](/kb/rules/h-attend-2/#h-attend-124), [H-ATTEND-125](/kb/rules/h-attend-2/#h-attend-125), [H-ATTEND-126](/kb/rules/h-attend-2/#h-attend-126), [H-ATTEND-127](/kb/rules/h-attend-2/#h-attend-127), [H-ATTEND-131](/kb/rules/h-attend-2/#h-attend-131) | Night shift 22-06: a 05:00 punch belongs to the previous date. Source test: test fetch night shift for assignment without end date. |
| HR-R-113 | [H-ATTEND-068](/kb/rules/h-attend-1/#h-attend-068), [H-ATTEND-070](/kb/rules/h-attend-1/#h-attend-070), [H-ATTEND-075](/kb/rules/h-attend-1/#h-attend-075), [H-ATTEND-125](/kb/rules/h-attend-2/#h-attend-125) | Punch outside every window is off-shift and excluded from marking. Source test: test fetch shift. |
| HR-R-114 | [H-ATTEND-069](/kb/rules/h-attend-1/#h-attend-069), [H-ATTEND-330](/kb/rules/h-attend-3/#h-attend-330) | Directionless punch on a direction-based shift is refused. |
| HR-R-115 | [H-ATTEND-067](/kb/rules/h-attend-1/#h-attend-067), [H-ATTEND-071](/kb/rules/h-attend-1/#h-attend-071), [H-ATTEND-072](/kb/rules/h-attend-1/#h-attend-072), [H-ATTEND-332](/kb/rules/h-attend-3/#h-attend-332) | Distance equal to radius passes. Source test: test geolocation tracking. |
| HR-R-120 | [H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167), [H-ATTEND-168](/kb/rules/h-attend-2/#h-attend-168), [H-ATTEND-170](/kb/rules/h-attend-2/#h-attend-170), [H-ATTEND-171](/kb/rules/h-attend-2/#h-attend-171) | Window ending exactly at the sync time waits. Source test: test mark attendance. |
| HR-R-121 | [H-ATTEND-182](/kb/rules/h-attend-2/#h-attend-182), [H-ATTEND-361](/kb/rules/h-attend-3/#h-attend-361) | Run during a shift: unchanged. Source test: test auto update last sync of checkin for single day shift. |
| HR-R-122 | [H-ATTEND-082](/kb/rules/h-attend-1/#h-attend-082), [H-ATTEND-083](/kb/rules/h-attend-1/#h-attend-083), [H-ATTEND-084](/kb/rules/h-attend-1/#h-attend-084) | 09:00, 13:00, 14:00, 18:00 gives 8.00 in pairs and 9.00 first to last. Source test: test calculate working hours. |
| HR-R-123 | [H-ATTEND-172](/kb/rules/h-attend-2/#h-attend-172), [H-ATTEND-173](/kb/rules/h-attend-2/#h-attend-173), [H-ATTEND-174](/kb/rules/h-attend-2/#h-attend-174), [H-ATTEND-175](/kb/rules/h-attend-2/#h-attend-175) | Hours equal to the cut-off are not below it. Source test: test working hours threshold for half day holiday. |
| HR-R-124 | [H-ATTEND-077](/kb/rules/h-attend-1/#h-attend-077), [H-ATTEND-078](/kb/rules/h-attend-1/#h-attend-078), [H-ATTEND-079](/kb/rules/h-attend-1/#h-attend-079), [H-ATTEND-080](/kb/rules/h-attend-1/#h-attend-080) | Half-day leave plus punches gives other half Present. Source test: test mark attendance and link log. |
| HR-R-125 | [H-ATTEND-176](/kb/rules/h-attend-2/#h-attend-176), [H-ATTEND-177](/kb/rules/h-attend-2/#h-attend-177), [H-ATTEND-178](/kb/rules/h-attend-2/#h-attend-178), [H-ATTEND-179](/kb/rules/h-attend-2/#h-attend-179), [H-ATTEND-180](/kb/rules/h-attend-2/#h-attend-180), [H-ATTEND-181](/kb/rules/h-attend-2/#h-attend-181) | Run twice: no duplicate absences. Source test: test mark absent for dates with no attendance. |
| HR-R-126 | [H-ATTEND-163](/kb/rules/h-attend-2/#h-attend-163), [H-ATTEND-182](/kb/rules/h-attend-2/#h-attend-182), [H-ATTEND-183](/kb/rules/h-attend-2/#h-attend-183) | A failing shift does not stop the next. Source test: test auto update last sync of checkin for single day shift. |
| HR-R-130 | [H-ATTEND-020](/kb/rules/h-attend-1/#h-attend-020), [H-ATTEND-021](/kb/rules/h-attend-1/#h-attend-021), [H-ATTEND-022](/kb/rules/h-attend-1/#h-attend-022), [H-ATTEND-023](/kb/rules/h-attend-1/#h-attend-023), [H-ATTEND-024](/kb/rules/h-attend-1/#h-attend-024) | Two shifts with separate times each get a mark. Source test: test duplicate attendance. |
| HR-R-131 | [H-ATTEND-025](/kb/rules/h-attend-1/#h-attend-025), [H-ATTEND-026](/kb/rules/h-attend-1/#h-attend-026) | Manual Present on an approved leave day becomes On Leave. Source test: test modifying half attendance created from leave. |
| HR-R-132 | [H-ATTEND-028](/kb/rules/h-attend-1/#h-attend-028), [H-ATTEND-029](/kb/rules/h-attend-1/#h-attend-029) | Cancelled mark's punches become processable. Source test: test unlink attendance on cancellation. |
| HR-R-133 | [H-ATTEND-033](/kb/rules/h-attend-1/#h-attend-033), [H-ATTEND-034](/kb/rules/h-attend-1/#h-attend-034), [H-ATTEND-035](/kb/rules/h-attend-1/#h-attend-035), [H-ATTEND-036](/kb/rules/h-attend-1/#h-attend-036), [H-ATTEND-037](/kb/rules/h-attend-1/#h-attend-037), [H-ATTEND-059](/kb/rules/h-attend-1/#h-attend-059), [H-ATTEND-061](/kb/rules/h-attend-1/#h-attend-061), [H-ATTEND-062](/kb/rules/h-attend-1/#h-attend-062), [H-ATTEND-063](/kb/rules/h-attend-1/#h-attend-063) | One duplicate date fails; others are marked. Source test: test bulk attendance rejects malformed input. |
| HR-R-134 | [H-ATTEND-040](/kb/rules/h-attend-1/#h-attend-040), [H-ATTEND-041](/kb/rules/h-attend-1/#h-attend-041), [H-ATTEND-044](/kb/rules/h-attend-1/#h-attend-044), [H-ATTEND-046](/kb/rules/h-attend-1/#h-attend-046), [H-ATTEND-051](/kb/rules/h-attend-1/#h-attend-051), [H-ATTEND-052](/kb/rules/h-attend-1/#h-attend-052), [H-ATTEND-042](/kb/rules/h-attend-1/#h-attend-042) | Range of only unchanged days refused. Source test: test half day request requires half day date. |
| HR-R-135 | [H-ATTEND-047](/kb/rules/h-attend-1/#h-attend-047), [H-ATTEND-048](/kb/rules/h-attend-1/#h-attend-048), [H-ATTEND-049](/kb/rules/h-attend-1/#h-attend-049), [H-ATTEND-050](/kb/rules/h-attend-1/#h-attend-050), [H-ATTEND-053](/kb/rules/h-attend-1/#h-attend-053), [H-ATTEND-054](/kb/rules/h-attend-1/#h-attend-054), [H-ATTEND-055](/kb/rules/h-attend-1/#h-attend-055), [H-ATTEND-056](/kb/rules/h-attend-1/#h-attend-056), [H-ATTEND-191](/kb/rules/h-attend-2/#h-attend-191) | Half day with absent other half becomes other half Present. Source test: test half day absent half to present. |
| HR-R-136 | [H-ATTEND-057](/kb/rules/h-attend-1/#h-attend-057) | Cancel restores the original mark. Source test: test on duty attendance request. |
| HR-R-140 | [H-ATTEND-080](/kb/rules/h-attend-1/#h-attend-080), [H-ATTEND-081](/kb/rules/h-attend-1/#h-attend-081) | 8.00 standard, 9.50 worked: excess 1.50. Source test: test mark attendance and link log. |
| HR-R-141 | [H-ATTEND-085](/kb/rules/h-attend-1/#h-attend-085), [H-ATTEND-086](/kb/rules/h-attend-1/#h-attend-086), [H-ATTEND-087](/kb/rules/h-attend-1/#h-attend-087), [H-ATTEND-088](/kb/rules/h-attend-1/#h-attend-088), [H-ATTEND-089](/kb/rules/h-attend-1/#h-attend-089), [H-ATTEND-090](/kb/rules/h-attend-1/#h-attend-090), [H-ATTEND-091](/kb/rules/h-attend-1/#h-attend-091), [H-ATTEND-092](/kb/rules/h-attend-1/#h-attend-092) | Shared boundary day with another slip refused. Source test: test overtime calculation and additional salary creation. |
| HR-R-142 | [H-ATTEND-095](/kb/rules/h-attend-1/#h-attend-095), [H-ATTEND-096](/kb/rules/h-attend-1/#h-attend-096), [H-ATTEND-097](/kb/rules/h-attend-1/#h-attend-097), [H-ATTEND-098](/kb/rules/h-attend-1/#h-attend-098), [H-ATTEND-099](/kb/rules/h-attend-1/#h-attend-099), [H-ATTEND-100](/kb/rules/h-attend-1/#h-attend-100), [H-ATTEND-101](/kb/rules/h-attend-1/#h-attend-101), [H-ATTEND-345](/kb/rules/h-attend-3/#h-attend-345), [H-ATTEND-346](/kb/rules/h-attend-3/#h-attend-346) | Totals of zero create nothing. Source test: test overtime calculation and additional salary creation. |
| HR-R-143 | [H-ATTEND-095](/kb/rules/h-attend-1/#h-attend-095), [H-ATTEND-097](/kb/rules/h-attend-1/#h-attend-097), [H-ATTEND-099](/kb/rules/h-attend-1/#h-attend-099) | Weekly off with only the holiday switch on uses the standard multiplier. Source test: test overtime calculation and additional salary creation. |
| HR-R-144 | [H-ATTEND-103](/kb/rules/h-attend-1/#h-attend-103), [H-ATTEND-104](/kb/rules/h-attend-1/#h-attend-104), [H-ATTEND-105](/kb/rules/h-attend-1/#h-attend-105), [H-ATTEND-106](/kb/rules/h-attend-1/#h-attend-106), [H-ATTEND-107](/kb/rules/h-attend-1/#h-attend-107), [H-ATTEND-359](/kb/rules/h-attend-3/#h-attend-359) | A failed submission stays draft. Source test: test overtime slip creation via payroll entry. |
