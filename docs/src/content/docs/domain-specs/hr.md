---
title: "HR: leave and holidays"
description: "Holiday calendars, leave types, entitlement, the leave ledger, applications, balances, expiry and encashment."
sidebar:
  order: 60
---

&lt;!-- parts:start -->
:::note[This specification has 5 parts]
1. [HR: leave and holidays](/domain-specs/hr/): 53 requirements, HR-R-001 to HR-R-065
2. [HR: shifts, attendance and overtime (part 2)](/domain-specs/hr-2/): 33 requirements, HR-R-101 to HR-R-144
3. [HR: expense claims, advances, lifecycle and settlement (part 3)](/domain-specs/hr-3/): 40 requirements, HR-R-201 to HR-R-265
4. [HR: recruitment, performance, training and HR records (part 4)](/domain-specs/hr-4/): 25 requirements, HR-R-301 to HR-R-353
5. [HR: expense claims, advances, lifecycle and settlement (part 5: further requirements for entry, payments, onboarding and the employee overview)](/domain-specs/hr-5/): 50 requirements, HR-R-401 to HR-R-449

Later parts were written after this page. Where this page says a topic is not specified, check the later parts first.
:::
&lt;!-- parts:end -->

The HR specification has four parts. Requirement ids are unique across them.

| Part | File | Covers | Requirement ids |
|---|---|---|---|
| 1 (this page) | hr.md | Holidays and leave | HR-R-001 onwards |
| 2 | hr-2.md | Shifts, check-ins, attendance, overtime | HR-R-101 onwards |
| 3 | hr-3.md | Expense claims, advances, employee lifecycle, full and final settlement | HR-R-201 onwards |
| 4 | hr-4.md | Recruitment, appraisal, training, grievances and other HR records | HR-R-301 onwards |

## Scope

This part covers the working calendar, leave entitlement and its use, expiry and cash-out.

It does not cover salary calculation or payroll runs (page payroll). It states only what leave records hand to payroll: unpaid and partial-pay flags on leave, the half-day attendance produced by approval, and the leave encashment amount. General ledger behaviour is stated only for the encashment payable; the ledger itself belongs to the finance core.

Terms used here:

- **Allocation**: the grant of leave days of one type to one employee for a date range.
- **Leave ledger**: the signed list of day movements. Positive adds entitlement, negative uses it.
- **Carried days**: unused days of an earlier allocation moved into a new one.
- **Earned leave**: leave granted in instalments over time.
- **Compensatory leave**: leave credited for working on a holiday.
- **Encashment**: payment for unused days.

## Concepts and records

| Record | Represents | Key data | ERPNext name |
|---|---|---|---|
| Holiday calendar | Dated holidays, including weekly offs | range, holiday rows, half-day and weekly-off flags | Holiday List ([H-LEAVE-012](/kb/rules/h-leave-1/#h-leave-012), [H-LEAVE-248](/kb/rules/h-leave-3/#h-leave-248)) |
| Calendar assignment | Which calendar applies to a company or employee from a date | target, start date, calendar | Holiday List Assignment ([H-LEAVE-012](/kb/rules/h-leave-1/#h-leave-012), [H-LEAVE-238](/kb/rules/h-leave-2/#h-leave-238)) |
| Leave type | Rules for one kind of leave | pay category, limits, earning, carry and cash-out settings | Leave Type ([H-LEAVE-035](/kb/rules/h-leave-1/#h-leave-035), [H-LEAVE-168](/kb/rules/h-leave-2/#h-leave-168)) |
| Leave period | Company entitlement interval | company, start, end, active, optional holiday calendar | Leave Period ([H-LEAVE-030](/kb/rules/h-leave-1/#h-leave-030), [H-LEAVE-110](/kb/rules/h-leave-1/#h-leave-110)) |
| Leave policy and line | Annual days per leave type | type, annual days | Leave Policy, Leave Policy Detail ([H-LEAVE-032](/kb/rules/h-leave-1/#h-leave-032)) |
| Policy assignment | Gives a policy to an employee for an interval | basis, effective dates, carry request, granted flag | Leave Policy Assignment ([H-LEAVE-165](/kb/rules/h-leave-2/#h-leave-165), [H-LEAVE-169](/kb/rules/h-leave-2/#h-leave-169)) |
| Bulk allocation tool | Grants to many employees at once | filters, dates, mode, quantity | Leave Control Panel ([H-LEAVE-186](/kb/rules/h-leave-2/#h-leave-186)) |
| Allocation | Entitlement of one type | dates, new days, carried days, total, encashed days, expired flag | Leave Allocation ([H-LEAVE-054](/kb/rules/h-leave-1/#h-leave-054), [H-LEAVE-171](/kb/rules/h-leave-2/#h-leave-171)) |
| Earning schedule line | One expected earned-leave instalment | date, days, attempted, allocated, failed | Earned Leave Schedule ([H-LEAVE-179](/kb/rules/h-leave-2/#h-leave-179), [H-LEAVE-208](/kb/rules/h-leave-2/#h-leave-208)) |
| Adjustment | Dated increase or reduction of an allocation | direction, days, posting date | Leave Adjustment ([H-LEAVE-016](/kb/rules/h-leave-1/#h-leave-016), [H-LEAVE-021](/kb/rules/h-leave-1/#h-leave-021)) |
| Holiday work request | Claims leave for work on holidays | work dates, half day, type | Compensatory Leave Request ([H-LEAVE-002](/kb/rules/h-leave-1/#h-leave-002), [H-LEAVE-007](/kb/rules/h-leave-1/#h-leave-007)) |
| Leave application | Request and decision | type, dates, half day, days, approver, status | Leave Application ([H-LEAVE-087](/kb/rules/h-leave-1/#h-leave-087), [H-LEAVE-122](/kb/rules/h-leave-2/#h-leave-122)) |
| Block list | Dates on which approval is restricted | company, departments, type, dates, exempt users | Leave Block List ([H-LEAVE-025](/kb/rules/h-leave-1/#h-leave-025), [H-LEAVE-028](/kb/rules/h-leave-1/#h-leave-028)) |
| Leave ledger entry | Signed movement in days | employee, type, dates, days, carried, expired, unpaid, source | Leave Ledger Entry ([H-LEAVE-045](/kb/rules/h-leave-1/#h-leave-045)) |
| Encashment | Sale of unused days | allocation, days, amount, paid amount, status | Leave Encashment ([H-LEAVE-214](/kb/rules/h-leave-2/#h-leave-214), [H-LEAVE-222](/kb/rules/h-leave-2/#h-leave-222)) |

~~~mermaid
erDiagram
  LEAVE_POLICY ||--o{ POLICY_ASSIGNMENT : "assigned by"
  POLICY_ASSIGNMENT ||--o{ ALLOCATION : grants
  LEAVE_TYPE ||--o{ ALLOCATION : classifies
  ALLOCATION ||--o{ LEDGER_ENTRY : posts
  APPLICATION ||--o{ LEDGER_ENTRY : posts
  ADJUSTMENT ||--o{ LEDGER_ENTRY : posts
  ENCASHMENT ||--o{ LEDGER_ENTRY : posts
  ALLOCATION ||--o{ SCHEDULE_LINE : expects
~~~

## Lifecycles

A document is draft, submitted or cancelled. A business status is separate from that.

### Leave application

~~~mermaid
stateDiagram-v2
  [*] --> Open
  Open --> Approved: approver decides
  Open --> Rejected: approver decides
  Approved --> SubmittedApproved: submit
  Rejected --> SubmittedRejected: submit
  SubmittedApproved --> Cancelled: cancel
  SubmittedRejected --> Cancelled: cancel
  Open --> Cancelled: discard
~~~

| Transition | Trigger and checks | Effects |
|---|---|---|
| Save draft | All checks of HR-R-030 to HR-R-038 ([H-LEAVE-087](/kb/rules/h-leave-1/#h-leave-087)) | Notice to approver, sharing ([H-LEAVE-119](/kb/rules/h-leave-1/#h-leave-119), [H-LEAVE-120](/kb/rules/h-leave-1/#h-leave-120), [H-LEAVE-273](/kb/rules/h-leave-3/#h-leave-273)) |
| Submit | Status must be Approved or Rejected ([H-LEAVE-122](/kb/rules/h-leave-2/#h-leave-122)) | Approved: attendance and ledger. Rejected: no consumption ([H-LEAVE-122](/kb/rules/h-leave-2/#h-leave-122), [H-LEAVE-130](/kb/rules/h-leave-2/#h-leave-130), [H-LEAVE-134](/kb/rules/h-leave-2/#h-leave-134)) |
| Cancel | Status set to Cancelled ([H-LEAVE-124](/kb/rules/h-leave-2/#h-leave-124)) | Ledger rows removed, employee told, attendance cancelled ([H-LEAVE-125](/kb/rules/h-leave-2/#h-leave-125), [H-LEAVE-133](/kb/rules/h-leave-2/#h-leave-133)) |
| Discard | Draft discarded ([H-LEAVE-124](/kb/rules/h-leave-2/#h-leave-124)) | Status Cancelled ([H-LEAVE-124](/kb/rules/h-leave-2/#h-leave-124)) |

### Other records

| Record | States and transitions | Effects |
|---|---|---|
| Policy assignment | Draft, submitted (grants once), cancelled | Submit creates allocations ([H-LEAVE-169](/kb/rules/h-leave-2/#h-leave-169), [H-LEAVE-171](/kb/rules/h-leave-2/#h-leave-171)). Cancelling the last linked allocation clears the granted flag ([H-LEAVE-071](/kb/rules/h-leave-1/#h-leave-071)) |
| Allocation | Draft, submitted, expired flag, cancelled | Submit posts days and expires the predecessor on carry ([H-LEAVE-069](/kb/rules/h-leave-1/#h-leave-069), [H-LEAVE-070](/kb/rules/h-leave-1/#h-leave-070)). Cancel removes movements ([H-LEAVE-044](/kb/rules/h-leave-1/#h-leave-044), [H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047)) |
| Holiday work request | Draft, submitted, cancelled | Submit credits days, cancel reverses them ([H-LEAVE-008](/kb/rules/h-leave-1/#h-leave-008), [H-LEAVE-010](/kb/rules/h-leave-1/#h-leave-010)) |
| Encashment | Draft, Unpaid or Paid, Cancelled ([H-LEAVE-226](/kb/rules/h-leave-2/#h-leave-226)) | Submit creates the payout and deducts days ([H-LEAVE-222](/kb/rules/h-leave-2/#h-leave-222), [H-LEAVE-224](/kb/rules/h-leave-2/#h-leave-224)) |

## Requirements

### Holiday calendars

### HR-R-001 Calendar assignment
The system must assign a holiday calendar to a company or an employee from a start date. It must refuse a start date outside the calendar's range (both ends allowed), and refuse a second submitted assignment with the same target and start date. ([H-LEAVE-012](/kb/rules/h-leave-1/#h-leave-012), [H-LEAVE-013](/kb/rules/h-leave-1/#h-leave-013))

### HR-R-002 Calendar in force on a date
The calendar for an employee on a date must be taken in this order: the latest employee assignment already started; else the latest company assignment already started; else the earliest employee assignment; else the earliest company assignment. A lookup for one named target skips the two fallbacks. ([H-LEAVE-239](/kb/rules/h-leave-2/#h-leave-239), [H-LEAVE-242](/kb/rules/h-leave-3/#h-leave-242))

### HR-R-003 Calendars over a date range
Over a range, each assignment must apply from its start to the day before the next one, clipped to the range. The calendar's own end date must not end the assignment. Gaps in employee coverage must be filled from company assignments, remaining gaps resolved at their first day, and adjacent intervals with the same calendar merged. ([H-LEAVE-243](/kb/rules/h-leave-3/#h-leave-243), [H-LEAVE-244](/kb/rules/h-leave-3/#h-leave-244), [H-LEAVE-245](/kb/rules/h-leave-3/#h-leave-245), [H-LEAVE-246](/kb/rules/h-leave-3/#h-leave-246), [H-LEAVE-247](/kb/rules/h-leave-3/#h-leave-247))

### HR-R-004 Missing calendar
Where a holiday list is required and none resolves, the action must be refused with the employee, company and date. A caller such as a calendar view may ask for an empty result instead. ([H-LEAVE-240](/kb/rules/h-leave-2/#h-leave-240), [H-LEAVE-241](/kb/rules/h-leave-3/#h-leave-241), [H-LEAVE-157](/kb/rules/h-leave-2/#h-leave-157))

### Leave types, policies and grants

### HR-R-010 Leave type consistency
The system must refuse a leave type that is both earned and compensatory, or both unpaid and partially paid. A partial-pay salary fraction must lie from 0 to 1 inclusive. ([H-LEAVE-036](/kb/rules/h-leave-1/#h-leave-036), [H-LEAVE-037](/kb/rules/h-leave-1/#h-leave-037), [H-LEAVE-038](/kb/rules/h-leave-1/#h-leave-038))

### HR-R-011 Unpaid conversion
A leave type must not be marked unpaid while any allocation of it spans today. Lowering the maximum of an earned type while an allocation spans today must warn and still save. ([H-LEAVE-035](/kb/rules/h-leave-1/#h-leave-035), [H-LEAVE-039](/kb/rules/h-leave-1/#h-leave-039))

### HR-R-012 Policy and assignment
A policy line must not exceed the leave type maximum when that maximum is above zero. A submitted assignment must not overlap another submitted assignment of the same employee, and a policy may be granted only once per assignment. ([H-LEAVE-032](/kb/rules/h-leave-1/#h-leave-032), [H-LEAVE-166](/kb/rules/h-leave-2/#h-leave-166), [H-LEAVE-169](/kb/rules/h-leave-2/#h-leave-169))
Effective dates follow the basis: a leave period supplies both dates; the joining basis starts on the joining date and, when no end is given, ends on the last day of the month twelve months later; other bases use the entered dates ([H-LEAVE-165](/kb/rules/h-leave-2/#h-leave-165)).

### HR-R-013 Grant from a policy
Submitting a policy assignment must create and submit one allocation per policy line, except unpaid types. A line whose initial days are zero creates no allocation unless the type is earned; the skip must be recorded on the assignment. Any refusal from an allocation aborts the whole submission. Requested carry is switched off for types that do not allow it, with a warning. ([H-LEAVE-167](/kb/rules/h-leave-2/#h-leave-167), [H-LEAVE-169](/kb/rules/h-leave-2/#h-leave-169), [H-LEAVE-170](/kb/rules/h-leave-2/#h-leave-170), [H-LEAVE-171](/kb/rules/h-leave-2/#h-leave-171))

### HR-R-014 Initial days
The initial grant must be: zero for compensatory types; for an earned type assigned before the effective end, the instalments of the periods elapsed so far; otherwise the annual days, prorated for a joining date after the start. The result is capped at the annual days (except yearly earned types) and rounded to the precision of the days field. ([H-LEAVE-172](/kb/rules/h-leave-2/#h-leave-172), [H-LEAVE-174](/kb/rules/h-leave-2/#h-leave-174))

### HR-R-015 Joining proration
Proration must be annual days multiplied by inclusive days from joining to end, divided by inclusive days of the period. It applies only when joining is after the start. Ordinary types round to whole days with the system rounding method; earned types round to the system number precision. ([H-LEAVE-173](/kb/rules/h-leave-2/#h-leave-173), [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001))

### HR-R-016 Earned instalment
A regular instalment must be annual days divided by 12, 4, 2 or 1 for monthly, quarterly, half-yearly or yearly earning. The joining period's instalment is prorated. Rounding setting 0.25 or 0.5 rounds to that step with ties to even; any other non-empty value rounds to whole days; empty means no rounding. ([H-LEAVE-197](/kb/rules/h-leave-2/#h-leave-197), [H-LEAVE-198](/kb/rules/h-leave-2/#h-leave-198))

### HR-R-017 Earning day and periods
The instalment date must be the first or last day of the month, quarter, half year or year, or for monthly earning the monthly joining day, falling back to month end when the day does not exist. Half years may be counted from the effective start instead of the calendar semester. ([H-LEAVE-176](/kb/rules/h-leave-2/#h-leave-176), [H-LEAVE-199](/kb/rules/h-leave-2/#h-leave-199), [H-LEAVE-200](/kb/rules/h-leave-2/#h-leave-200), [H-LEAVE-201](/kb/rules/h-leave-2/#h-leave-201))

### HR-R-018 Earning schedule
An earned allocation must carry a schedule of expected instalments. A non-zero opening grant is recorded as an allocated line. Lines dated before today are recorded as already credited. For non-yearly types the future lines must be reduced or dropped so the total does not pass the annual days. ([H-LEAVE-178](/kb/rules/h-leave-2/#h-leave-178), [H-LEAVE-179](/kb/rules/h-leave-2/#h-leave-179), [H-LEAVE-180](/kb/rules/h-leave-2/#h-leave-180), [H-LEAVE-181](/kb/rules/h-leave-2/#h-leave-181), [H-LEAVE-182](/kb/rules/h-leave-2/#h-leave-182))
- When the effective start is before the joining date, the first line is overwritten with the prorated joining-period amount, even if already allocated; with no line to overwrite the assignment submission fails. ([H-LEAVE-181](/kb/rules/h-leave-2/#h-leave-181))

### HR-R-019 Scheduled earning
A daily job must credit the line dated today for current submitted allocations that came from a policy assignment, of employees who have not left. Missed days are not caught up. A positive non-yearly credit is limited to the annual days less the non-carried days already posted. Any positive credit is then limited to the room under a set type maximum; no room is an error. A zero credit still completes the line. ([H-LEAVE-202](/kb/rules/h-leave-2/#h-leave-202), [H-LEAVE-203](/kb/rules/h-leave-2/#h-leave-203), [H-LEAVE-205](/kb/rules/h-leave-2/#h-leave-205), [H-LEAVE-206](/kb/rules/h-leave-2/#h-leave-206), [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207), [H-LEAVE-208](/kb/rules/h-leave-2/#h-leave-208))

### HR-R-020 Earning failures and retry
A failed credit must mark the line attempted and failed with a reason, notify HR managers once per run, and allow a permitted user to retry it with the stored days and date. One employee's failure must not stop the others. ([H-LEAVE-204](/kb/rules/h-leave-2/#h-leave-204), [H-LEAVE-209](/kb/rules/h-leave-2/#h-leave-209), [H-LEAVE-210](/kb/rules/h-leave-2/#h-leave-210), [H-LEAVE-080](/kb/rules/h-leave-1/#h-leave-080), [H-LEAVE-081](/kb/rules/h-leave-1/#h-leave-081))

### HR-R-021 Bulk allocation
The system must grant by policy or by type and days to a selected set of employees, excluding those with an overlapping submitted allocation of the relevant types. It must require the date fields of the chosen basis and the leave policy (policy mode) or leave type (direct mode), refuse zero days, reversed dates and an empty selection, and isolate each employee so one failure does not undo others. ([H-LEAVE-186](/kb/rules/h-leave-2/#h-leave-186), [H-LEAVE-187](/kb/rules/h-leave-2/#h-leave-187), [H-LEAVE-188](/kb/rules/h-leave-2/#h-leave-188), [H-LEAVE-189](/kb/rules/h-leave-2/#h-leave-189), [H-LEAVE-190](/kb/rules/h-leave-2/#h-leave-190), [H-LEAVE-191](/kb/rules/h-leave-2/#h-leave-191), [H-LEAVE-192](/kb/rules/h-leave-2/#h-leave-192))

### Allocations and adjustments

### HR-R-022 Allocation validation
An allocation must be refused when: it ends before it starts; it overlaps another submitted allocation of the employee and type; the type is unpaid; carry is requested for a type that does not carry and a predecessor exists; a later submitted carried-forward allocation exists; the total is zero for a type that is neither earned nor compensatory; the total exceeds the calendar days (a warning if the type allows over-allocation); or the cumulative maximum of HR-R-024 is exceeded. ([H-LEAVE-054](/kb/rules/h-leave-1/#h-leave-054), [H-LEAVE-055](/kb/rules/h-leave-1/#h-leave-055), [H-LEAVE-056](/kb/rules/h-leave-1/#h-leave-056), [H-LEAVE-057](/kb/rules/h-leave-1/#h-leave-057), [H-LEAVE-058](/kb/rules/h-leave-1/#h-leave-058), [H-LEAVE-059](/kb/rules/h-leave-1/#h-leave-059), [H-LEAVE-063](/kb/rules/h-leave-1/#h-leave-063), [H-LEAVE-066](/kb/rules/h-leave-1/#h-leave-066))

### HR-R-023 Carried days
The predecessor is the latest submitted allocation ending before the new start; it need not be adjacent. When carry is requested and a predecessor exists, carried days are the net of the ledger movements wholly inside the predecessor (expiry rows excluded unless they are carried-day expiries), limited to the type's carry ceiling when set, rounded to the carried-days precision. Total is carried plus new, rounded; if above a non-zero type maximum, total is the maximum and carried is the maximum less new. ([H-LEAVE-061](/kb/rules/h-leave-1/#h-leave-061), [H-LEAVE-062](/kb/rules/h-leave-1/#h-leave-062), [H-LEAVE-064](/kb/rules/h-leave-1/#h-leave-064), [H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065), [H-LEAVE-068](/kb/rules/h-leave-1/#h-leave-068))
- With carry requested, every save (including a draft) writes the carried days onto the predecessor; cancellation writes zero there. ([H-LEAVE-068](/kb/rules/h-leave-1/#h-leave-068))

### HR-R-024 Cumulative maximum
When the type maximum is above zero, the totals of other submitted allocations in the active leave period containing this allocation (or, when none contains it, in its own date range), plus the new days of this one, must not exceed it. Carried days of this allocation are not counted. ([H-LEAVE-060](/kb/rules/h-leave-1/#h-leave-060))

### HR-R-025 Posting a grant
Submission must post carried days (when not zero) as a carried movement from the start, ending on the earlier of the allocation end and, when the type sets expiry days, start plus those days less one, then post the new days over the whole allocation even when zero, then expire the predecessor's remaining balance when carrying. ([H-LEAVE-069](/kb/rules/h-leave-1/#h-leave-069), [H-LEAVE-070](/kb/rules/h-leave-1/#h-leave-070))
- Expiring the predecessor requires write permission on that allocation. ([H-LEAVE-070](/kb/rules/h-leave-1/#h-leave-070))

### HR-R-026 Changing a submitted allocation
New days of a submitted allocation may be changed, except for an earned allocation created by a policy assignment. Total becomes carried plus new; approved leave days in the period must not exceed the total as held on the record before the server recalculates it (a note only, when the type allows negative balance); the later-carry, calendar-length and maximum checks run again; the ledger receives only the difference. ([H-LEAVE-072](/kb/rules/h-leave-1/#h-leave-072), [H-LEAVE-073](/kb/rules/h-leave-1/#h-leave-073), [H-LEAVE-074](/kb/rules/h-leave-1/#h-leave-074))

### HR-R-027 Extra credit
A permitted user may credit extra days to an allocation from an effective date (a supplied date must lie inside it; the default, today, is not checked). The stored total is capped at a type maximum above zero, while the ledger still receives the full requested days. The credit is refused when the capped total does not change or the non-carried days would exceed the policy's annual days. The credit must be audited with user and date. Design decision: require write permission on the allocation, because the source checks only read permission. ([H-LEAVE-075](/kb/rules/h-leave-1/#h-leave-075), [H-LEAVE-076](/kb/rules/h-leave-1/#h-leave-076), [H-LEAVE-077](/kb/rules/h-leave-1/#h-leave-077), [H-LEAVE-401](/kb/rules/h-leave-4/#h-leave-401))

### HR-R-028 Cancelling an allocation
Cancellation must be refused while application movements of the employee and type lie fully inside its dates. Otherwise it removes the allocation's movements, clears (when the allocation carries forward) the carried counter on the predecessor, and clears the granted flag of the policy assignment when no submitted allocation remains. ([H-LEAVE-044](/kb/rules/h-leave-1/#h-leave-044), [H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047), [H-LEAVE-068](/kb/rules/h-leave-1/#h-leave-068), [H-LEAVE-071](/kb/rules/h-leave-1/#h-leave-071))

### HR-R-029 Adjustment
A leave adjustment must increase or reduce one allocation by a positive number of days (zero after rounding and negative values are refused). There may be only one submitted adjustment per employee and allocation. An increase must not take the allocation above a non-zero type maximum; a reduction must not exceed the balance on the posting date (equality passes). Submit posts one signed movement over the adjustment dates; cancel removes it. ([H-LEAVE-017](/kb/rules/h-leave-1/#h-leave-017), [H-LEAVE-018](/kb/rules/h-leave-1/#h-leave-018), [H-LEAVE-019](/kb/rules/h-leave-1/#h-leave-019), [H-LEAVE-020](/kb/rules/h-leave-1/#h-leave-020), [H-LEAVE-021](/kb/rules/h-leave-1/#h-leave-021), [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001), [H-LEAVE-314](/kb/rules/h-leave-3/#h-leave-314))

### Applying for leave

### HR-R-030 Basic checks
On every save and on submission the system must refuse: an inactive employee; an end before the start; a half-day date outside the range; a count of zero or fewer chargeable days; and, when back-dating is restricted, a past start by a user without the configured role (everyone is refused when no role is configured). ([H-LEAVE-087](/kb/rules/h-leave-1/#h-leave-087), [H-LEAVE-088](/kb/rules/h-leave-1/#h-leave-088), [H-LEAVE-089](/kb/rules/h-leave-1/#h-leave-089), [H-LEAVE-090](/kb/rules/h-leave-1/#h-leave-090), [H-LEAVE-096](/kb/rules/h-leave-1/#h-leave-096), [H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275))

### HR-R-031 Day count
Chargeable days must be end minus start plus one, less a half day when the half-day flag is set and applies, less the number of holidays in the range when the type does not include holidays. A single-date half day is 0.5 before holiday subtraction. Holidays follow calendar changes inside the range and include weekly offs. ([H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097), [H-LEAVE-098](/kb/rules/h-leave-1/#h-leave-098))
- When holidays must be subtracted and no holiday list resolves for the employee, the count is refused. ([H-LEAVE-098](/kb/rules/h-leave-1/#h-leave-098))

### HR-R-032 Allocation coverage
For paid types that do not allow negative balance, at least one end date must fall in an allocation and the application must fit one allocation. An application must be refused when a submitted carried-forward allocation starts after the application's end date (checked on save for paid types and at submission for every type). At submission, when it needs separate entries across two allocations, they must be adjacent. ([H-LEAVE-092](/kb/rules/h-leave-1/#h-leave-092), [H-LEAVE-093](/kb/rules/h-leave-1/#h-leave-093), [H-LEAVE-094](/kb/rules/h-leave-1/#h-leave-094), [H-LEAVE-135](/kb/rules/h-leave-2/#h-leave-135))

### HR-R-033 Balance sufficiency
For paid types, unless the status is Rejected, the consumable balance (HR-R-050) rounded to system precision must be non-zero and not less than the requested days. When the type allows negative balance the shortage is a warning. ([H-LEAVE-099](/kb/rules/h-leave-1/#h-leave-099), [H-LEAVE-100](/kb/rules/h-leave-1/#h-leave-100))

### HR-R-034 Overlap
An application must not overlap another Open or Approved application of the employee of any type, except two half-day applications on the same half-day date where this one counts 0.5 day or the two touch at an end, and only while the other half days on that date total less than one. ([H-LEAVE-101](/kb/rules/h-leave-1/#h-leave-101), [H-LEAVE-102](/kb/rules/h-leave-1/#h-leave-102))

### HR-R-035 Continuous absence, service and optional days
The system must refuse: a chain of adjacent same-type applications whose chargeable days exceed the type's continuous limit; a start sooner after joining than the type's waiting days; and, for optional leave, any date not on the leave period's optional holiday calendar. ([H-LEAVE-095](/kb/rules/h-leave-1/#h-leave-095), [H-LEAVE-103](/kb/rules/h-leave-1/#h-leave-103), [H-LEAVE-104](/kb/rules/h-leave-1/#h-leave-104), [H-LEAVE-110](/kb/rules/h-leave-1/#h-leave-110), [H-LEAVE-111](/kb/rules/h-leave-1/#h-leave-111))
- A start before the joining date is not refused by the waiting-days check. ([H-LEAVE-095](/kb/rules/h-leave-1/#h-leave-095))
- Optional leave is also refused when no active leave period is found or the period names no optional holiday calendar. ([H-LEAVE-110](/kb/rules/h-leave-1/#h-leave-110))

### HR-R-036 Block dates
Block lists for the company, the department, or a leave type must warn on any blocked date in the range, and must refuse an Approved status for a user who is not exempted on that list. ([H-LEAVE-028](/kb/rules/h-leave-1/#h-leave-028), [H-LEAVE-029](/kb/rules/h-leave-1/#h-leave-029), [H-LEAVE-105](/kb/rules/h-leave-1/#h-leave-105), [H-LEAVE-106](/kb/rules/h-leave-1/#h-leave-106))

### HR-R-037 Conflicts with pay and attendance
Unpaid leave must be refused when a submitted salary slip covers either end date. Any leave must be refused when submitted attendance marks the employee present or working from home on a date in range, unless the half-day status is Absent. ([H-LEAVE-107](/kb/rules/h-leave-1/#h-leave-107), [H-LEAVE-108](/kb/rules/h-leave-1/#h-leave-108))

### HR-R-038 Approver and self-approval
The approver is the employee's named approver, else the first approver of the department. An approver is mandatory only when the setting says so. When self-approval is prevented and no approval workflow exists, an employee must not set their own application to Approved. ([H-LEAVE-112](/kb/rules/h-leave-1/#h-leave-112), [H-LEAVE-113](/kb/rules/h-leave-1/#h-leave-113), [H-LEAVE-116](/kb/rules/h-leave-1/#h-leave-116))

### HR-R-039 Approval effect on attendance
On submitting an Approved application the system must, for each date: on an excluded holiday remove existing attendance; otherwise create or update attendance as On Leave, or Half Day with the other half Present on the half-day date. ([H-LEAVE-130](/kb/rules/h-leave-2/#h-leave-130), [H-LEAVE-131](/kb/rules/h-leave-2/#h-leave-131), [H-LEAVE-132](/kb/rules/h-leave-2/#h-leave-132))

### HR-R-040 Ledger posting of an application
An Approved application must post negative days over its dates, carrying the unpaid flag and the calendar used. If carried days expire inside the range, or the two ends fall in different allocations or only one end has one, it must post two segments, each recounted, omitting zero segments. ([H-LEAVE-134](/kb/rules/h-leave-2/#h-leave-134), [H-LEAVE-135](/kb/rules/h-leave-2/#h-leave-135), [H-LEAVE-136](/kb/rules/h-leave-2/#h-leave-136), [H-LEAVE-137](/kb/rules/h-leave-2/#h-leave-137), [H-LEAVE-138](/kb/rules/h-leave-2/#h-leave-138))
- In a split, a one-day segment counts 0.5 whenever the application is a half day, even if the half-day date is in the other segment. ([H-LEAVE-136](/kb/rules/h-leave-2/#h-leave-136), [H-LEAVE-137](/kb/rules/h-leave-2/#h-leave-137))

### HR-R-041 Back-dated leave after expiry
When an application is submitted and the allocation containing its posting date ended before today and the type does not carry, the system must add an offsetting positive movement at the allocation end so expiry does not remove the same days twice. Design decision: do this only for Approved applications and only when an expiry movement was really posted, because the source does it for Rejected ones too and does not test for an expiry. ([H-LEAVE-123](/kb/rules/h-leave-2/#h-leave-123), [H-LEAVE-224](/kb/rules/h-leave-2/#h-leave-224))

### HR-R-042 Cancellation
Cancelling must remove the application's movements and the attendance it produced, and tell the employee when leave notifications are enabled. Design decision: cancel only attendance linked to this application and restore what it overwrote, because the source cancels any On Leave or Half Day record in the range and restores nothing. ([H-LEAVE-125](/kb/rules/h-leave-2/#h-leave-125), [H-LEAVE-133](/kb/rules/h-leave-2/#h-leave-133), [H-LEAVE-402](/kb/rules/h-leave-4/#h-leave-402))
- In the source, a split application is removed by recounting its segments at cancellation; if both now count zero, no movement is removed. ([H-LEAVE-402](/kb/rules/h-leave-4/#h-leave-402))

### HR-R-043 Notices and visibility
The system must notify the approver of a new application and the employee of a decision, share the draft with the current approver and withdraw the previous approver's access. Leave data of an employee is visible to the employee, the approver, users with read access to the employee, and a caller supplying a readable leave application of that employee. A department leave calendar may bypass leave permissions to show colleagues' leave only when the setting is on. ([H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115), [H-LEAVE-119](/kb/rules/h-leave-1/#h-leave-119), [H-LEAVE-120](/kb/rules/h-leave-1/#h-leave-120), [H-LEAVE-121](/kb/rules/h-leave-2/#h-leave-121), [H-LEAVE-127](/kb/rules/h-leave-2/#h-leave-127), [H-LEAVE-128](/kb/rules/h-leave-2/#h-leave-128), [H-LEAVE-154](/kb/rules/h-leave-2/#h-leave-154), [H-LEAVE-273](/kb/rules/h-leave-3/#h-leave-273))

### Holiday work

### HR-R-044 Holiday work request
A request for compensatory leave must be refused unless: the employee is not inactive; dates are ordered, the start is not in the future, and both are within employment; a half day has its date, inside the range; it does not overlap another request; every day is a holiday for the employee; submitted present, work-from-home or half-day attendance covers the days; any half-day attendance requires the half-day flag with its date on one of those days; and a leave type is given. Design decision: require the type to be compensatory and count distinct attendance dates, because the source checks neither. ([H-LEAVE-002](/kb/rules/h-leave-1/#h-leave-002), [H-LEAVE-003](/kb/rules/h-leave-1/#h-leave-003), [H-LEAVE-004](/kb/rules/h-leave-1/#h-leave-004), [H-LEAVE-005](/kb/rules/h-leave-1/#h-leave-005), [H-LEAVE-006](/kb/rules/h-leave-1/#h-leave-006), [H-LEAVE-011](/kb/rules/h-leave-1/#h-leave-011), [H-LEAVE-260](/kb/rules/h-leave-3/#h-leave-260), [H-LEAVE-261](/kb/rules/h-leave-3/#h-leave-261), [H-LEAVE-262](/kb/rules/h-leave-3/#h-leave-262), [H-LEAVE-264](/kb/rules/h-leave-3/#h-leave-264))

### HR-R-045 Holiday work credit
On submission the credit is inclusive days less 0.5 for a half day, effective the day after the work ends. A leave period must cover that date. An existing covering allocation is increased; otherwise one is created to the period end. Cancellation reverses the same number. All allocation checks apply. ([H-LEAVE-007](/kb/rules/h-leave-1/#h-leave-007), [H-LEAVE-008](/kb/rules/h-leave-1/#h-leave-008), [H-LEAVE-009](/kb/rules/h-leave-1/#h-leave-009), [H-LEAVE-010](/kb/rules/h-leave-1/#h-leave-010), [H-LEAVE-400](/kb/rules/h-leave-4/#h-leave-400))

### Expiry, ledger and balances

### HR-R-046 Leave ledger
Every change of entitlement must be a dated signed movement with its source record. Users must not cancel movements directly, except an expiry, which clears the allocation's expired flag, and an adjustment. ([H-LEAVE-042](/kb/rules/h-leave-1/#h-leave-042), [H-LEAVE-043](/kb/rules/h-leave-1/#h-leave-043), [H-LEAVE-045](/kb/rules/h-leave-1/#h-leave-045))
- A movement whose start is after its end is refused. ([H-LEAVE-042](/kb/rules/h-leave-1/#h-leave-042))

### HR-R-047 Expiry of allocations
A daily job must expire allocations that have ended. The expiry movement is the negative of the net days of the employee and type up to the allocation end (nothing is posted when that is zero), and the allocation is flagged expired. A permitted user may expire an allocation early. Design decision: expire every ended allocation exactly once, because the source skips allocations with more than one non-carried credit. ([H-LEAVE-048](/kb/rules/h-leave-1/#h-leave-048), [H-LEAVE-049](/kb/rules/h-leave-1/#h-leave-049), [H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050), [H-LEAVE-082](/kb/rules/h-leave-1/#h-leave-082), [H-LEAVE-403](/kb/rules/h-leave-4/#h-leave-403))

### HR-R-048 Expiry of carried days
Carried days past their end must expire only to the extent unused: carried days plus usage between the row's dates, when positive. The allocation itself stays open. ([H-LEAVE-051](/kb/rules/h-leave-1/#h-leave-051))

### HR-R-050 Balance and consumable balance
The balance on a date must be built from unexpired paid grants and adjustments, less usage, with carried days used first until their expiry and dropped after it. Two figures are returned: the balance, and the consumable balance, which also limits carried days to the days left before their expiry and limits a positive result to the days from the query date to the allocation end. ([H-LEAVE-139](/kb/rules/h-leave-2/#h-leave-139), [H-LEAVE-140](/kb/rules/h-leave-2/#h-leave-140), [H-LEAVE-141](/kb/rules/h-leave-2/#h-leave-141), [H-LEAVE-143](/kb/rules/h-leave-2/#h-leave-143), [H-LEAVE-144](/kb/rules/h-leave-2/#h-leave-144), [H-LEAVE-145](/kb/rules/h-leave-2/#h-leave-145), [H-LEAVE-146](/kb/rules/h-leave-2/#h-leave-146), [H-LEAVE-147](/kb/rules/h-leave-2/#h-leave-147), [H-LEAVE-148](/kb/rules/h-leave-2/#h-leave-148))

### HR-R-051 Balance summary
For each type the system must show allocated, expired, taken, pending approval and remaining as of a date, rounded to system precision. ([H-LEAVE-149](/kb/rules/h-leave-2/#h-leave-149), [H-LEAVE-150](/kb/rules/h-leave-2/#h-leave-150), [H-LEAVE-151](/kb/rules/h-leave-2/#h-leave-151), [H-LEAVE-152](/kb/rules/h-leave-2/#h-leave-152))

### HR-R-052 Reports
The system must provide a balance report per employee and type (opening, allocated, taken, expired, closing, where closing is opening plus allocated less taken and expired) and a ledger report of movements, both filtered by date range, company, department, employee and employee status; the ledger report also by type. ([H-LEAVE-391](/kb/rules/h-leave-4/#h-leave-391), [H-LEAVE-392](/kb/rules/h-leave-4/#h-leave-392), [H-LEAVE-393](/kb/rules/h-leave-4/#h-leave-393), [H-LEAVE-395](/kb/rules/h-leave-4/#h-leave-395), [H-LEAVE-396](/kb/rules/h-leave-4/#h-leave-396), [H-LEAVE-397](/kb/rules/h-leave-4/#h-leave-397))
- The balance report refuses an end date on or before the start date. ([H-LEAVE-392](/kb/rules/h-leave-4/#h-leave-392))

### HR-R-053 Leave calendar
The leave calendar must show the Open and Approved leave visible to the user (plus department leave for the Employee role), block dates and holidays. ([H-LEAVE-153](/kb/rules/h-leave-2/#h-leave-153), [H-LEAVE-155](/kb/rules/h-leave-2/#h-leave-155), [H-LEAVE-156](/kb/rules/h-leave-2/#h-leave-156), [H-LEAVE-157](/kb/rules/h-leave-2/#h-leave-157))

### Encashment

### HR-R-060 Eligibility and quantity
Encashment must require an active employee, a salary assignment on the date, a covering submitted allocation and a type that allows it. The balance is total less carried-out days plus usage up to the date. Subtract the protected days (floor zero), then apply the maximum. Chosen days default to that figure and must not exceed it. Design decision: refuse a negative number of days, because the source sets no lower bound. ([H-LEAVE-213](/kb/rules/h-leave-2/#h-leave-213), [H-LEAVE-215](/kb/rules/h-leave-2/#h-leave-215), [H-LEAVE-216](/kb/rules/h-leave-2/#h-leave-216), [H-LEAVE-217](/kb/rules/h-leave-2/#h-leave-217), [H-LEAVE-218](/kb/rules/h-leave-2/#h-leave-218), [H-LEAVE-219](/kb/rules/h-leave-2/#h-leave-219))

### HR-R-061 Amount
Amount is chosen days times the daily encashment rate from the latest salary assignment, else from the salary structure, else zero. A zero or negative amount must block submission. ([H-LEAVE-220](/kb/rules/h-leave-2/#h-leave-220), [H-LEAVE-221](/kb/rules/h-leave-2/#h-leave-221))

### HR-R-062 Submission
Submission must deduct the days, add them to the allocation's encashed count, and either hand an additional earning to payroll (needs an earning component on the type) or post a payable: debit the expense account, credit the employee payable, for the full amount. ([H-LEAVE-222](/kb/rules/h-leave-2/#h-leave-222), [H-LEAVE-223](/kb/rules/h-leave-2/#h-leave-223), [H-LEAVE-224](/kb/rules/h-leave-2/#h-leave-224), [H-LEAVE-229](/kb/rules/h-leave-2/#h-leave-229), [H-LEAVE-230](/kb/rules/h-leave-2/#h-leave-230), [H-LEAVE-231](/kb/rules/h-leave-2/#h-leave-231), [H-LEAVE-232](/kb/rules/h-leave-2/#h-leave-232))
- When the allocation covering the encashment date ended before today and the type does not carry forward, an offsetting positive movement of the same days is posted at the allocation end. ([H-LEAVE-224](/kb/rules/h-leave-2/#h-leave-224))
- In payable mode, a payable or expense account in a currency other than the company currency is refused. ([H-LEAVE-230](/kb/rules/h-leave-2/#h-leave-230))

### HR-R-063 Payment status
Status must be Unpaid while the amount exceeds the paid amount, else Paid. Paying more than the amount must be refused. In payment-entry mode, a payment can be drafted for the outstanding amount. Paying through payroll sets the status from the salary slip. ([H-LEAVE-226](/kb/rules/h-leave-2/#h-leave-226), [H-LEAVE-227](/kb/rules/h-leave-2/#h-leave-227), [H-LEAVE-228](/kb/rules/h-leave-2/#h-leave-228), [H-LEAVE-236](/kb/rules/h-leave-2/#h-leave-236), [H-LEAVE-237](/kb/rules/h-leave-2/#h-leave-237), [H-LEAVE-384](/kb/rules/h-leave-4/#h-leave-384))

### HR-R-064 Cancelling an encashment
Cancellation must reverse the payroll earning or the accounting, reduce the encashed count and restore the days. The record must hold a link to its payroll earning. Design decision: store that link at submission, because the source does not and so cannot cancel the earning itself. ([H-LEAVE-223](/kb/rules/h-leave-2/#h-leave-223), [H-LEAVE-225](/kb/rules/h-leave-2/#h-leave-225), [H-LEAVE-233](/kb/rules/h-leave-2/#h-leave-233))

### HR-R-065 Automatic drafts
When enabled, the day after an encashable allocation ends the system must create draft encashments for employees with a salary assignment, one failure not stopping the rest. Design decision: do not create a second draft for the same allocation; the source checks none and stops at the first failure. ([H-LEAVE-211](/kb/rules/h-leave-2/#h-leave-211), [H-LEAVE-212](/kb/rules/h-leave-2/#h-leave-212))

## Calculations in full

### Day count

Type excludes holidays. Request Thursday to the next Tuesday, with Saturday and Sunday weekly offs, half day on Tuesday.

1. Span is 6 days.
2. Half day date is inside the range, so days = (end minus start) + 0.5 = 5.5.
3. Subtract 2 holidays: 3.5 days. ([H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097))

A half holiday in range is still subtracted as one whole holiday ([H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097)).

### Carry and total

Predecessor ledger: +18 granted, 10 used, so unused is 8 ([H-LEAVE-062](/kb/rules/h-leave-1/#h-leave-062)). Type ceiling 5, type maximum 20, new days 18.

1. Carried = 5 ([H-LEAVE-064](/kb/rules/h-leave-1/#h-leave-064)).
2. Total = 5 + 18 = 23, above 20, so total = 20 and carried = 20 - 18 = 2 ([H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065)).
3. The cumulative check adds 18 new days to other allocations' totals, not 20 ([H-LEAVE-060](/kb/rules/h-leave-1/#h-leave-060)).

### Carried days at expiry

Carried 5 with 90-day expiry. Usage between the carried row's dates is -3. Remainder 2, so -2 is posted as a carried expiry ([H-LEAVE-051](/kb/rules/h-leave-1/#h-leave-051), [H-LEAVE-069](/kb/rules/h-leave-1/#h-leave-069)).

### Earned leave with joining proration

Annual 18, monthly, last day, rounding 0.5. Period 1 January to 31 December. Joins 16 March.

1. Regular instalment 1.5 ([H-LEAVE-197](/kb/rules/h-leave-2/#h-leave-197)).
2. March instalment: 1.5 x 16 / 31 = 0.774..., precision rounding, then 0.5 step gives 1.0 ([H-LEAVE-173](/kb/rules/h-leave-2/#h-leave-173), [H-LEAVE-198](/kb/rules/h-leave-2/#h-leave-198)).
3. April onwards 1.5 each. Nine months from April give 13.5, total 14.5, within 18 ([H-LEAVE-182](/kb/rules/h-leave-2/#h-leave-182)).

### Encashment

Allocation total 20, carried out 0, usage to date -8, balance 12. Protected 5 leaves 7. Maximum 6 gives 6. Daily rate 1,000: amount 6,000 ([H-LEAVE-216](/kb/rules/h-leave-2/#h-leave-216), [H-LEAVE-218](/kb/rules/h-leave-2/#h-leave-218), [H-LEAVE-220](/kb/rules/h-leave-2/#h-leave-220)).

## Settings

| Setting (ERPNext) | Effect | Default | Rules |
|---|---|---|---|
| restrict_backdated_leave_application, role_allowed_to_create_backdated_leave_application | Past start needs the role; with no role set, all are refused | off | [H-LEAVE-088](/kb/rules/h-leave-1/#h-leave-088) |
| prevent_self_leave_approval | No self approval without a workflow | off | [H-LEAVE-112](/kb/rules/h-leave-1/#h-leave-112), [H-RECRUIT-PERF-071](/kb/rules/h-recruit-perf-1/#h-recruit-perf-071) |
| leave_approver_mandatory_in_leave_application | Approver required | off | [H-LEAVE-113](/kb/rules/h-leave-1/#h-leave-113) |
| send_leave_notification and the two templates | Emails on open request and on submit or cancel | on; templates unset | [H-LEAVE-127](/kb/rules/h-leave-2/#h-leave-127), [H-LEAVE-128](/kb/rules/h-leave-2/#h-leave-128), [H-RECRUIT-PERF-067](/kb/rules/h-recruit-perf-1/#h-recruit-perf-067) |
| show_leaves_of_all_department_members_in_calendar | Calendar shows department leave | off | [H-LEAVE-154](/kb/rules/h-leave-2/#h-leave-154) |
| auto_leave_encashment | Draft encashments after allocation end | off | [H-LEAVE-211](/kb/rules/h-leave-2/#h-leave-211) |
| Leave type is_lwp, is_ppl and fraction | Unpaid or partial pay for payroll | off | [H-LEAVE-037](/kb/rules/h-leave-1/#h-leave-037), [H-LEAVE-038](/kb/rules/h-leave-1/#h-leave-038), [H-LEAVE-091](/kb/rules/h-leave-1/#h-leave-091) |
| include_holiday | Holidays count as leave days | off | [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097) |
| is_optional_leave | Only optional-calendar dates | off | [H-LEAVE-110](/kb/rules/h-leave-1/#h-leave-110), [H-LEAVE-111](/kb/rules/h-leave-1/#h-leave-111) |
| allow_negative, allow_over_allocation | Shortage or over-length become warnings | off | [H-LEAVE-059](/kb/rules/h-leave-1/#h-leave-059), [H-LEAVE-100](/kb/rules/h-leave-1/#h-leave-100) |
| applicable_after, max_continuous_days_allowed, max_leaves_allowed | Waiting days, chain limit, grant ceiling; zero disables | none | [H-LEAVE-095](/kb/rules/h-leave-1/#h-leave-095), [H-LEAVE-104](/kb/rules/h-leave-1/#h-leave-104), [H-LEAVE-060](/kb/rules/h-leave-1/#h-leave-060) |
| is_carry_forward, maximum_carry_forwarded_leaves, expire_carry_forwarded_leaves_after_days | Carry, ceiling, validity | off, none | [H-LEAVE-063](/kb/rules/h-leave-1/#h-leave-063), [H-LEAVE-064](/kb/rules/h-leave-1/#h-leave-064), [H-LEAVE-069](/kb/rules/h-leave-1/#h-leave-069) |
| is_earned_leave, earned_leave_frequency, allocate_on_day, rounding | Earning rules | off | [H-LEAVE-172](/kb/rules/h-leave-2/#h-leave-172), [H-LEAVE-176](/kb/rules/h-leave-2/#h-leave-176), [H-LEAVE-198](/kb/rules/h-leave-2/#h-leave-198) |
| is_compensatory | Credit from holiday work | off | [H-LEAVE-002](/kb/rules/h-leave-1/#h-leave-002), [H-LEAVE-172](/kb/rules/h-leave-2/#h-leave-172) |
| allow_encashment, non_encashable_leaves, max_encashable_leaves, earning_component | Cash-out rules | off | [H-LEAVE-217](/kb/rules/h-leave-2/#h-leave-217), [H-LEAVE-218](/kb/rules/h-leave-2/#h-leave-218), [H-LEAVE-223](/kb/rules/h-leave-2/#h-leave-223) |
| pay_via_payment_entry (on the encashment) | Payable posting instead of payroll earning | off | [H-LEAVE-222](/kb/rules/h-leave-2/#h-leave-222) |
| float_precision, rounding_method, currency_precision | Rounding of days and money | 3 or 2 by function; legacy bankers rounding | [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001), [H-LEAVE-099](/kb/rules/h-leave-1/#h-leave-099), [H-LEAVE-383](/kb/rules/h-leave-4/#h-leave-383) |

Defaults cited to H-RECRUIT-PERF rules come from a package that has since been re-read line by line.

## Architecture-neutral requirements

- Architecture-neutral requirement: entitlement must be derived from dated signed movements, and the order of carried-day use must be reproducible for any past date. ([H-LEAVE-139](/kb/rules/h-leave-2/#h-leave-139), [H-LEAVE-144](/kb/rules/h-leave-2/#h-leave-144), [H-LEAVE-146](/kb/rules/h-leave-2/#h-leave-146))
- Architecture-neutral requirement: submitting an application, its attendance and its ledger rows must be atomic; so must an encashment with its payout and deduction. ([H-LEAVE-122](/kb/rules/h-leave-2/#h-leave-122), [H-LEAVE-222](/kb/rules/h-leave-2/#h-leave-222))
- Architecture-neutral requirement: the overlap and balance checks must hold under concurrent submissions for the same employee, because each reads before writing. ([H-LEAVE-056](/kb/rules/h-leave-1/#h-leave-056), [H-LEAVE-099](/kb/rules/h-leave-1/#h-leave-099), [H-LEAVE-101](/kb/rules/h-leave-1/#h-leave-101))
- Architecture-neutral requirement: scheduled earning and expiry must be idempotent per allocation and date. The source can credit twice on one day when there is no schedule. ([H-LEAVE-203](/kb/rules/h-leave-2/#h-leave-203), [H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050))
- Design decision: cancel by posting reversing movements and keep the originals, because an audit trail of entitlement is otherwise lost; the source deletes rows. ([H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047))
- Bulk operations must isolate each employee and report successes and failures after commit. ([H-LEAVE-184](/kb/rules/h-leave-2/#h-leave-184), [H-LEAVE-189](/kb/rules/h-leave-2/#h-leave-189), [H-LEAVE-190](/kb/rules/h-leave-2/#h-leave-190))

## India

The source has no India-specific leave rule. The only India dispatch in this package is in payroll tax (house rent exemption and marginal relief), which belongs to the payroll page. ([H-LEAVE-290](/kb/rules/h-leave-3/#h-leave-290)) [India]

Research on statutory leave under the labour codes, which the knowledge base does not implement [India]:

| Statutory point | Claim |
|---|---|
| Ordinary annual leave needs 180 days of work in the calendar year and earns one day per 20 worked; one per 15 for adolescents and below-ground mine workers | claim 03-038 |
| Year-end encashment on the worker's demand, including excess over carry | claim 03-039 |
| Carry cap of 30 days; leave applied for and refused carries without limit | claim 03-142 |
| Leave pay on discharge, dismissal or quitting is due by the second working day; on superannuation or death within two months | claim 03-040 |

Product gaps that follow: the source earns by elapsed time, not by days worked ([H-LEAVE-175](/kb/rules/h-leave-2/#h-leave-175), [H-LEAVE-197](/kb/rules/h-leave-2/#h-leave-197)); it has one carry ceiling and no separate carry for refused leave ([H-LEAVE-064](/kb/rules/h-leave-1/#h-leave-064)); it has no due date for leave pay ([H-LEAVE-226](/kb/rules/h-leave-2/#h-leave-226)). Design decision: the new system needs a days-worked earning basis and a refused-leave carry bucket for covered workers, to meet claims 03-038 and 03-142. Whether a given establishment is covered needs legal confirmation.

## Competing products and user pain points

| Observation | Claim |
|---|---|
| Unused leave may be carried or encashed at reset | claim 14-063 |
| Holidays can cover selected locations or all | claim 14-062 |
| Sandwich-leave absences can be reversed automatically | claim 14-075 |
| An India time-off add-on offers sandwich leave and optional holidays | claim 14-185 |
| A user reports a compensatory claim is refused if raised more than three days after the work | claim 14-189 |
| A user wants leave approvals to be simpler | claim 14-217 |

No sandwich-leave rule (charging holidays only when leave surrounds them) exists in the rules read; the source includes or excludes all holidays by type ([H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097)).

## Do not copy without a decision

| Behaviour | Why doubtful | Rules |
|---|---|---|
| A half holiday is subtracted as a full day; the day count has no floor and the calendar argument is ignored | Undercounts leave | [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097) |
| Carried days can come out negative when new days exceed the maximum; carry sums ignore document status | Negative carry | [H-LEAVE-062](/kb/rules/h-leave-1/#h-leave-062), [H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065) |
| Compensatory changes write total (with carried days) into the new-days field; cancel posts the full negative even when the field was floored at zero | Fields and ledger diverge | [H-LEAVE-008](/kb/rules/h-leave-1/#h-leave-008), [H-LEAVE-010](/kb/rules/h-leave-1/#h-leave-010) |
| Expiry scan skips allocations with several non-carried credits | Days never expire | [H-LEAVE-403](/kb/rules/h-leave-4/#h-leave-403) |
| Expiry matched for deletion by creation date can delete an unrelated expiry row | Data loss | [H-LEAVE-046](/kb/rules/h-leave-1/#h-leave-046) |
| Unpaid-leave payroll lock misses a slip wholly inside the leave | Payroll already run | [H-LEAVE-107](/kb/rules/h-leave-1/#h-leave-107) |
| Pending total misses a request enclosing the range; partial recount without a type uses no type | Wrong figures | [H-LEAVE-149](/kb/rules/h-leave-2/#h-leave-149), [H-LEAVE-150](/kb/rules/h-leave-2/#h-leave-150) |
| Cancellation cancels unrelated half-day attendance; both segments recounting to zero removes no ledger row | Wrong records | [H-LEAVE-133](/kb/rules/h-leave-2/#h-leave-133), [H-LEAVE-402](/kb/rules/h-leave-4/#h-leave-402) |
| Rejected applications still run overlap and can post a positive offset | Free days | [H-LEAVE-101](/kb/rules/h-leave-1/#h-leave-101), [H-LEAVE-123](/kb/rules/h-leave-2/#h-leave-123) |
| Single-assignment service ends a joining-basis assignment on the day it is created | Wrong dates | [H-LEAVE-183](/kb/rules/h-leave-2/#h-leave-183), [H-LEAVE-404](/kb/rules/h-leave-4/#h-leave-404) |
| Assignments made on a basis other than leave period leave the period blank on allocations, so automatic encashment fails | The test compares the basis to the wrong value | [H-LEAVE-171](/kb/rules/h-leave-2/#h-leave-171), [H-LEAVE-212](/kb/rules/h-leave-2/#h-leave-212) |
| Zero-days compensatory policy lines are silently skipped | Intent unclear | [H-LEAVE-170](/kb/rules/h-leave-2/#h-leave-170) |
| Schedule can gain an extra row for a day already covered; late joiner overwrite changes an already credited row | Double or altered credit | [H-LEAVE-180](/kb/rules/h-leave-2/#h-leave-180), [H-LEAVE-181](/kb/rules/h-leave-2/#h-leave-181) |
| Encashment in a foreign-currency account is always refused | No conversion rate field | [H-LEAVE-230](/kb/rules/h-leave-2/#h-leave-230) |
| Editing new days compares approved days with the old total for non-form callers | Check bypass | [H-LEAVE-073](/kb/rules/h-leave-1/#h-leave-073) |
| Re-running a form that reads a result the server never returns | Cosmetic defect | [H-LEAVE-196](/kb/rules/h-leave-2/#h-leave-196) |

## Open questions

1. Should ledger removal on cancel be replaced by reversal, and what must happen to an expiry already posted? ([H-LEAVE-046](/kb/rules/h-leave-1/#h-leave-046), [H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047))
2. Is the missed expiry of multi-credit allocations covered elsewhere? ([H-LEAVE-403](/kb/rules/h-leave-4/#h-leave-403), confidence medium)
3. What blank-period and currency defaults make automatic encashment drafts succeed? ([H-LEAVE-171](/kb/rules/h-leave-2/#h-leave-171), [H-LEAVE-212](/kb/rules/h-leave-2/#h-leave-212), confidence medium)
4. Which budget rules and payment defaults apply to the encashment payable? ([H-LEAVE-232](/kb/rules/h-leave-2/#h-leave-232), [H-LEAVE-237](/kb/rules/h-leave-2/#h-leave-237), confidence medium)
5. Proration has no guard when the period end is the day before its start. ([H-LEAVE-173](/kb/rules/h-leave-2/#h-leave-173))
6. Which statutory or company rules decide sandwich leave? The rules are silent.
7. Leave year-end processing for employees who leave mid-year (lapse or encash) is not defined except through settlement rows in part 3. ([H-LEAVE-222](/kb/rules/h-leave-2/#h-leave-222))
8. Who may run the extra credit? The source checks read permission only. ([H-LEAVE-401](/kb/rules/h-leave-4/#h-leave-401), confidence medium)

## Not covered in this part

The package also holds shared helpers used by other modules: employee property history ([H-LEAVE-255](/kb/rules/h-leave-3/#h-leave-255) to [H-LEAVE-258](/kb/rules/h-leave-3/#h-leave-258)), exemption totals and housing relief ([H-LEAVE-265](/kb/rules/h-leave-3/#h-leave-265) to [H-LEAVE-267](/kb/rules/h-leave-3/#h-leave-267), [H-LEAVE-270](/kb/rules/h-leave-3/#h-leave-270), [H-LEAVE-291](/kb/rules/h-leave-3/#h-leave-291) to [H-LEAVE-296](/kb/rules/h-leave-3/#h-leave-296)), benefit totals ([H-LEAVE-271](/kb/rules/h-leave-3/#h-leave-271), [H-LEAVE-272](/kb/rules/h-leave-3/#h-leave-272)), loan salary-deduction checks ([H-LEAVE-276](/kb/rules/h-leave-3/#h-leave-276) to [H-LEAVE-278](/kb/rules/h-leave-3/#h-leave-278)), bank matching ([H-LEAVE-279](/kb/rules/h-leave-3/#h-leave-279), [H-LEAVE-280](/kb/rules/h-leave-3/#h-leave-280)), and geolocation helpers ([H-LEAVE-282](/kb/rules/h-leave-3/#h-leave-282), [H-LEAVE-283](/kb/rules/h-leave-3/#h-leave-283)). Payroll, lending and banking pages own them; employee history appears in part 3. Per-role permission grants and browser form behaviour are not restated.

## Traceability
| Requirement | Rules | Test hint |
|---|---|---|
| HR-R-001 | [H-LEAVE-012](/kb/rules/h-leave-1/#h-leave-012), [H-LEAVE-013](/kb/rules/h-leave-1/#h-leave-013) | Start one day before the calendar begins is refused; duplicate target and start is refused. Source test: test exisitng assignment. |
| HR-R-002 | [H-LEAVE-239](/kb/rules/h-leave-2/#h-leave-239), [H-LEAVE-242](/kb/rules/h-leave-3/#h-leave-242) | An employee with only a future assignment and a company with a current one gets the company calendar. Source test: test fetch correct holiday list assignment. |
| HR-R-003 | [H-LEAVE-243](/kb/rules/h-leave-3/#h-leave-243), [H-LEAVE-244](/kb/rules/h-leave-3/#h-leave-244), [H-LEAVE-245](/kb/rules/h-leave-3/#h-leave-245), [H-LEAVE-246](/kb/rules/h-leave-3/#h-leave-246), [H-LEAVE-247](/kb/rules/h-leave-3/#h-leave-247) | Change of calendar mid-range returns holidays from each calendar for its own interval only. Source test: test holiday list ranges split on assignment change. |
| HR-R-004 | [H-LEAVE-240](/kb/rules/h-leave-2/#h-leave-240), [H-LEAVE-241](/kb/rules/h-leave-3/#h-leave-241), [H-LEAVE-157](/kb/rules/h-leave-2/#h-leave-157) | Leave day count for an employee with no calendar is refused. Source test: test fetch correct holiday list assignment. |
| HR-R-010 | [H-LEAVE-036](/kb/rules/h-leave-1/#h-leave-036), [H-LEAVE-037](/kb/rules/h-leave-1/#h-leave-037), [H-LEAVE-038](/kb/rules/h-leave-1/#h-leave-038) | Fraction 1.01 refused; fraction 1 accepted. |
| HR-R-011 | [H-LEAVE-035](/kb/rules/h-leave-1/#h-leave-035), [H-LEAVE-039](/kb/rules/h-leave-1/#h-leave-039) | Mark unpaid with a current allocation; refused. |
| HR-R-012 | [H-LEAVE-032](/kb/rules/h-leave-1/#h-leave-032), [H-LEAVE-166](/kb/rules/h-leave-2/#h-leave-166), [H-LEAVE-169](/kb/rules/h-leave-2/#h-leave-169), [H-LEAVE-165](/kb/rules/h-leave-2/#h-leave-165) | Second overlapping assignment refused; re-grant refused. Source test: test max leave allowed. |
| HR-R-013 | [H-LEAVE-167](/kb/rules/h-leave-2/#h-leave-167), [H-LEAVE-169](/kb/rules/h-leave-2/#h-leave-169), [H-LEAVE-170](/kb/rules/h-leave-2/#h-leave-170), [H-LEAVE-171](/kb/rules/h-leave-2/#h-leave-171) | Policy with an unpaid and a zero-day ordinary type creates neither. Source test: test grant leaves. |
| HR-R-014 | [H-LEAVE-172](/kb/rules/h-leave-2/#h-leave-172), [H-LEAVE-174](/kb/rules/h-leave-2/#h-leave-174) | Earned monthly type assigned mid-year grants only the elapsed months. Source test: test pro rated leave allocation. |
| HR-R-015 | [H-LEAVE-173](/kb/rules/h-leave-2/#h-leave-173), [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001) | 12 days, period of 365 days, 184 days served gives 6. Source test: test pro rated leave allocation. |
| HR-R-016 | [H-LEAVE-197](/kb/rules/h-leave-2/#h-leave-197), [H-LEAVE-198](/kb/rules/h-leave-2/#h-leave-198) | 18 days monthly gives 1.5; rounding 0.5 keeps 1.5. Source test: test monthly credit not rounded. |
| HR-R-017 | [H-LEAVE-176](/kb/rules/h-leave-2/#h-leave-176), [H-LEAVE-199](/kb/rules/h-leave-2/#h-leave-199), [H-LEAVE-200](/kb/rules/h-leave-2/#h-leave-200), [H-LEAVE-201](/kb/rules/h-leave-2/#h-leave-201) | Joining on the 31st, monthly joining-day type, gives 30 April. Source test: test allocate on first day. |
| HR-R-018 | [H-LEAVE-178](/kb/rules/h-leave-2/#h-leave-178), [H-LEAVE-179](/kb/rules/h-leave-2/#h-leave-179), [H-LEAVE-180](/kb/rules/h-leave-2/#h-leave-180), [H-LEAVE-181](/kb/rules/h-leave-2/#h-leave-181), [H-LEAVE-182](/kb/rules/h-leave-2/#h-leave-182) | Mid-year assignment: past lines marked credited, future lines total the remaining quota. Source test: test schedule for monthly earned leave allocated on first day. |
| HR-R-019 | [H-LEAVE-202](/kb/rules/h-leave-2/#h-leave-202), [H-LEAVE-203](/kb/rules/h-leave-2/#h-leave-203), [H-LEAVE-205](/kb/rules/h-leave-2/#h-leave-205), [H-LEAVE-206](/kb/rules/h-leave-2/#h-leave-206), [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207), [H-LEAVE-208](/kb/rules/h-leave-2/#h-leave-208) | Maximum already reached: the line is marked failed. Source test: test earned leave allocation. |
| HR-R-020 | [H-LEAVE-204](/kb/rules/h-leave-2/#h-leave-204), [H-LEAVE-209](/kb/rules/h-leave-2/#h-leave-209), [H-LEAVE-210](/kb/rules/h-leave-2/#h-leave-210), [H-LEAVE-080](/kb/rules/h-leave-1/#h-leave-080), [H-LEAVE-081](/kb/rules/h-leave-1/#h-leave-081) | Raise the maximum and retry a failed line. Source test: test error logging failed allocations. |
| HR-R-021 | [H-LEAVE-186](/kb/rules/h-leave-2/#h-leave-186), [H-LEAVE-187](/kb/rules/h-leave-2/#h-leave-187), [H-LEAVE-188](/kb/rules/h-leave-2/#h-leave-188), [H-LEAVE-189](/kb/rules/h-leave-2/#h-leave-189), [H-LEAVE-190](/kb/rules/h-leave-2/#h-leave-190), [H-LEAVE-191](/kb/rules/h-leave-2/#h-leave-191), [H-LEAVE-192](/kb/rules/h-leave-2/#h-leave-192) | One of three employees fails; two are granted and the failure is listed. Source test: test allocation based on leave type. |
| HR-R-022 | [H-LEAVE-054](/kb/rules/h-leave-1/#h-leave-054), [H-LEAVE-055](/kb/rules/h-leave-1/#h-leave-055), [H-LEAVE-056](/kb/rules/h-leave-1/#h-leave-056), [H-LEAVE-057](/kb/rules/h-leave-1/#h-leave-057), [H-LEAVE-058](/kb/rules/h-leave-1/#h-leave-058), [H-LEAVE-059](/kb/rules/h-leave-1/#h-leave-059), [H-LEAVE-063](/kb/rules/h-leave-1/#h-leave-063), [H-LEAVE-066](/kb/rules/h-leave-1/#h-leave-066) | Overlap by one day refused. Source test: test invalid period. |
| HR-R-023 | [H-LEAVE-061](/kb/rules/h-leave-1/#h-leave-061), [H-LEAVE-062](/kb/rules/h-leave-1/#h-leave-062), [H-LEAVE-064](/kb/rules/h-leave-1/#h-leave-064), [H-LEAVE-065](/kb/rules/h-leave-1/#h-leave-065), [H-LEAVE-068](/kb/rules/h-leave-1/#h-leave-068) | 8 unused with ceiling 5 carries 5. Source test: test carry forward calculation. |
| HR-R-024 | [H-LEAVE-060](/kb/rules/h-leave-1/#h-leave-060) | Sum equal to the maximum passes; one more day is refused. Source test: test validation for over allocation based on leave setup. |
| HR-R-025 | [H-LEAVE-069](/kb/rules/h-leave-1/#h-leave-069), [H-LEAVE-070](/kb/rules/h-leave-1/#h-leave-070) | Carry with 90 expiry days: carried row ends on day 90. Source test: test carry forward leaves expiry. |
| HR-R-026 | [H-LEAVE-072](/kb/rules/h-leave-1/#h-leave-072), [H-LEAVE-073](/kb/rules/h-leave-1/#h-leave-073), [H-LEAVE-074](/kb/rules/h-leave-1/#h-leave-074) | Reduce below approved days is refused. Source test: test earned leave update after submission. |
| HR-R-027 | [H-LEAVE-075](/kb/rules/h-leave-1/#h-leave-075), [H-LEAVE-076](/kb/rules/h-leave-1/#h-leave-076), [H-LEAVE-077](/kb/rules/h-leave-1/#h-leave-077), [H-LEAVE-401](/kb/rules/h-leave-4/#h-leave-401) | Credit on a full allocation refused; read-only user refused. Source test: test allocate leaves manually. |
| HR-R-028 | [H-LEAVE-044](/kb/rules/h-leave-1/#h-leave-044), [H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047), [H-LEAVE-068](/kb/rules/h-leave-1/#h-leave-068), [H-LEAVE-071](/kb/rules/h-leave-1/#h-leave-071) | Cancel with an approved leave inside: refused. Source test: test creation of leave ledger entry on submit. |
| HR-R-029 | [H-LEAVE-017](/kb/rules/h-leave-1/#h-leave-017), [H-LEAVE-018](/kb/rules/h-leave-1/#h-leave-018), [H-LEAVE-019](/kb/rules/h-leave-1/#h-leave-019), [H-LEAVE-020](/kb/rules/h-leave-1/#h-leave-020), [H-LEAVE-021](/kb/rules/h-leave-1/#h-leave-021), [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001), [H-LEAVE-314](/kb/rules/h-leave-3/#h-leave-314) | Reduce by more than balance refused. Source test: test duplicate leave adjustment. |
| HR-R-030 | [H-LEAVE-087](/kb/rules/h-leave-1/#h-leave-087), [H-LEAVE-088](/kb/rules/h-leave-1/#h-leave-088), [H-LEAVE-089](/kb/rules/h-leave-1/#h-leave-089), [H-LEAVE-090](/kb/rules/h-leave-1/#h-leave-090), [H-LEAVE-096](/kb/rules/h-leave-1/#h-leave-096), [H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275) | Range made only of excluded holidays is refused. Source test: test leave days across two holiday lists. |
| HR-R-031 | [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097), [H-LEAVE-098](/kb/rules/h-leave-1/#h-leave-098) | Fri to Mon with a weekend off counts 2. Source test: test leave days across two holiday lists. |
| HR-R-032 | [H-LEAVE-092](/kb/rules/h-leave-1/#h-leave-092), [H-LEAVE-093](/kb/rules/h-leave-1/#h-leave-093), [H-LEAVE-094](/kb/rules/h-leave-1/#h-leave-094), [H-LEAVE-135](/kb/rules/h-leave-2/#h-leave-135) | Application across non-adjacent allocations refused on submit. Source test: test separate leave ledger entry for boundary applications. |
| HR-R-033 | [H-LEAVE-099](/kb/rules/h-leave-1/#h-leave-099), [H-LEAVE-100](/kb/rules/h-leave-1/#h-leave-100) | Request equal to balance passes; 0.5 more refused. Source test: test insufficient leave balance validation. |
| HR-R-034 | [H-LEAVE-101](/kb/rules/h-leave-1/#h-leave-101), [H-LEAVE-102](/kb/rules/h-leave-1/#h-leave-102) | Two halves accepted; a third refused. Source test: test overlap. |
| HR-R-035 | [H-LEAVE-095](/kb/rules/h-leave-1/#h-leave-095), [H-LEAVE-103](/kb/rules/h-leave-1/#h-leave-103), [H-LEAVE-104](/kb/rules/h-leave-1/#h-leave-104), [H-LEAVE-110](/kb/rules/h-leave-1/#h-leave-110), [H-LEAVE-111](/kb/rules/h-leave-1/#h-leave-111) | Two adjoining 3-day requests with limit 5 refused. Source test: test applicable after. |
| HR-R-036 | [H-LEAVE-028](/kb/rules/h-leave-1/#h-leave-028), [H-LEAVE-029](/kb/rules/h-leave-1/#h-leave-029), [H-LEAVE-105](/kb/rules/h-leave-1/#h-leave-105), [H-LEAVE-106](/kb/rules/h-leave-1/#h-leave-106) | Approver without exemption cannot approve; request can still be saved as Open. Source test: test get applicable block dates for allowed user. |
| HR-R-037 | [H-LEAVE-107](/kb/rules/h-leave-1/#h-leave-107), [H-LEAVE-108](/kb/rules/h-leave-1/#h-leave-108) | Present attendance on one date blocks the application. |
| HR-R-038 | [H-LEAVE-112](/kb/rules/h-leave-1/#h-leave-112), [H-LEAVE-113](/kb/rules/h-leave-1/#h-leave-113), [H-LEAVE-116](/kb/rules/h-leave-1/#h-leave-116) | Self approval with the setting on is refused. Source test: test self leave approval allowed. |
| HR-R-039 | [H-LEAVE-130](/kb/rules/h-leave-2/#h-leave-130), [H-LEAVE-131](/kb/rules/h-leave-2/#h-leave-131), [H-LEAVE-132](/kb/rules/h-leave-2/#h-leave-132) | Three-day leave with a middle holiday yields two marks. Source test: test attendance for include holidays. |
| HR-R-040 | [H-LEAVE-134](/kb/rules/h-leave-2/#h-leave-134), [H-LEAVE-135](/kb/rules/h-leave-2/#h-leave-135), [H-LEAVE-136](/kb/rules/h-leave-2/#h-leave-136), [H-LEAVE-137](/kb/rules/h-leave-2/#h-leave-137), [H-LEAVE-138](/kb/rules/h-leave-2/#h-leave-138) | Leave spanning carry expiry posts two rows. Source test: test creation of leave ledger entry on submit. |
| HR-R-041 | [H-LEAVE-123](/kb/rules/h-leave-2/#h-leave-123), [H-LEAVE-224](/kb/rules/h-leave-2/#h-leave-224) | Rejected back-dated application posts nothing. Source test: test backdated application after expiry. |
| HR-R-042 | [H-LEAVE-125](/kb/rules/h-leave-2/#h-leave-125), [H-LEAVE-133](/kb/rules/h-leave-2/#h-leave-133), [H-LEAVE-402](/kb/rules/h-leave-4/#h-leave-402) | Cancel one of two half-day requests on a date; the other's attendance stays. Source test: test creation of leave ledger entry on submit. |
| HR-R-043 | [H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115), [H-LEAVE-119](/kb/rules/h-leave-1/#h-leave-119), [H-LEAVE-120](/kb/rules/h-leave-1/#h-leave-120), [H-LEAVE-121](/kb/rules/h-leave-2/#h-leave-121), [H-LEAVE-127](/kb/rules/h-leave-2/#h-leave-127), [H-LEAVE-128](/kb/rules/h-leave-2/#h-leave-128), [H-LEAVE-154](/kb/rules/h-leave-2/#h-leave-154), [H-LEAVE-273](/kb/rules/h-leave-3/#h-leave-273) | Change approver; old approver loses access. Source test: test leave access control flow. |
| HR-R-044 | [H-LEAVE-002](/kb/rules/h-leave-1/#h-leave-002), [H-LEAVE-003](/kb/rules/h-leave-1/#h-leave-003), [H-LEAVE-004](/kb/rules/h-leave-1/#h-leave-004), [H-LEAVE-005](/kb/rules/h-leave-1/#h-leave-005), [H-LEAVE-006](/kb/rules/h-leave-1/#h-leave-006), [H-LEAVE-011](/kb/rules/h-leave-1/#h-leave-011), [H-LEAVE-260](/kb/rules/h-leave-3/#h-leave-260), [H-LEAVE-261](/kb/rules/h-leave-3/#h-leave-261), [H-LEAVE-262](/kb/rules/h-leave-3/#h-leave-262), [H-LEAVE-264](/kb/rules/h-leave-3/#h-leave-264) | Working day in range refused. Source test: test half day compensatory leave. |
| HR-R-045 | [H-LEAVE-007](/kb/rules/h-leave-1/#h-leave-007), [H-LEAVE-008](/kb/rules/h-leave-1/#h-leave-008), [H-LEAVE-009](/kb/rules/h-leave-1/#h-leave-009), [H-LEAVE-010](/kb/rules/h-leave-1/#h-leave-010), [H-LEAVE-400](/kb/rules/h-leave-4/#h-leave-400) | Two holidays worked credits 2 days from the following day. Source test: test half day compensatory leave. |
| HR-R-046 | [H-LEAVE-042](/kb/rules/h-leave-1/#h-leave-042), [H-LEAVE-043](/kb/rules/h-leave-1/#h-leave-043), [H-LEAVE-045](/kb/rules/h-leave-1/#h-leave-045) | Direct cancel of a grant movement refused. Source test: test creation of leave ledger entry on submit. |
| HR-R-047 | [H-LEAVE-048](/kb/rules/h-leave-1/#h-leave-048), [H-LEAVE-049](/kb/rules/h-leave-1/#h-leave-049), [H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050), [H-LEAVE-082](/kb/rules/h-leave-1/#h-leave-082), [H-LEAVE-403](/kb/rules/h-leave-4/#h-leave-403) | Allocation with monthly earned credits expires after its end. Source test: test carry forward leaves expiry. |
| HR-R-048 | [H-LEAVE-051](/kb/rules/h-leave-1/#h-leave-051) | 5 carried, 3 used before expiry: 2 expire. Source test: test carry forward leaves expiry. |
| HR-R-050 | [H-LEAVE-139](/kb/rules/h-leave-2/#h-leave-139), [H-LEAVE-140](/kb/rules/h-leave-2/#h-leave-140), [H-LEAVE-141](/kb/rules/h-leave-2/#h-leave-141), [H-LEAVE-143](/kb/rules/h-leave-2/#h-leave-143), [H-LEAVE-144](/kb/rules/h-leave-2/#h-leave-144), [H-LEAVE-145](/kb/rules/h-leave-2/#h-leave-145), [H-LEAVE-146](/kb/rules/h-leave-2/#h-leave-146), [H-LEAVE-147](/kb/rules/h-leave-2/#h-leave-147), [H-LEAVE-148](/kb/rules/h-leave-2/#h-leave-148) | 10 days balance with 4 days left in the allocation gives consumable 4. Source test: test get leave allocation records. |
| HR-R-051 | [H-LEAVE-149](/kb/rules/h-leave-2/#h-leave-149), [H-LEAVE-150](/kb/rules/h-leave-2/#h-leave-150), [H-LEAVE-151](/kb/rules/h-leave-2/#h-leave-151), [H-LEAVE-152](/kb/rules/h-leave-2/#h-leave-152) | An Open request appears as pending, not taken. Source test: test get leave details for dashboard. |
| HR-R-052 | [H-LEAVE-391](/kb/rules/h-leave-4/#h-leave-391), [H-LEAVE-392](/kb/rules/h-leave-4/#h-leave-392), [H-LEAVE-393](/kb/rules/h-leave-4/#h-leave-393), [H-LEAVE-395](/kb/rules/h-leave-4/#h-leave-395), [H-LEAVE-396](/kb/rules/h-leave-4/#h-leave-396), [H-LEAVE-397](/kb/rules/h-leave-4/#h-leave-397) | Closing of one period equals opening of the next. |
| HR-R-053 | [H-LEAVE-153](/kb/rules/h-leave-2/#h-leave-153), [H-LEAVE-155](/kb/rules/h-leave-2/#h-leave-155), [H-LEAVE-156](/kb/rules/h-leave-2/#h-leave-156), [H-LEAVE-157](/kb/rules/h-leave-2/#h-leave-157) | Rejected leave is absent. Source test: test calendar shows other employees leaves only to permitted users. |
| HR-R-060 | [H-LEAVE-213](/kb/rules/h-leave-2/#h-leave-213), [H-LEAVE-215](/kb/rules/h-leave-2/#h-leave-215), [H-LEAVE-216](/kb/rules/h-leave-2/#h-leave-216), [H-LEAVE-217](/kb/rules/h-leave-2/#h-leave-217), [H-LEAVE-218](/kb/rules/h-leave-2/#h-leave-218), [H-LEAVE-219](/kb/rules/h-leave-2/#h-leave-219) | Balance 12, protected 5, maximum 6 gives 6. Source test: test leave encashment based on salary structure assignment. |
| HR-R-061 | [H-LEAVE-220](/kb/rules/h-leave-2/#h-leave-220), [H-LEAVE-221](/kb/rules/h-leave-2/#h-leave-221) | No rate: submit refused. Source test: test leave balance value and amount. |
| HR-R-062 | [H-LEAVE-222](/kb/rules/h-leave-2/#h-leave-222), [H-LEAVE-223](/kb/rules/h-leave-2/#h-leave-223), [H-LEAVE-224](/kb/rules/h-leave-2/#h-leave-224), [H-LEAVE-229](/kb/rules/h-leave-2/#h-leave-229), [H-LEAVE-230](/kb/rules/h-leave-2/#h-leave-230), [H-LEAVE-231](/kb/rules/h-leave-2/#h-leave-231), [H-LEAVE-232](/kb/rules/h-leave-2/#h-leave-232) | Payable route posts two balanced rows with the employee as party. Source test: test leave balance value and amount. |
| HR-R-063 | [H-LEAVE-226](/kb/rules/h-leave-2/#h-leave-226), [H-LEAVE-227](/kb/rules/h-leave-2/#h-leave-227), [H-LEAVE-228](/kb/rules/h-leave-2/#h-leave-228), [H-LEAVE-236](/kb/rules/h-leave-2/#h-leave-236), [H-LEAVE-237](/kb/rules/h-leave-2/#h-leave-237), [H-LEAVE-384](/kb/rules/h-leave-4/#h-leave-384) | Partial payment stays Unpaid. Source test: test status of leave encashment after payment via salary slip. |
| HR-R-064 | [H-LEAVE-223](/kb/rules/h-leave-2/#h-leave-223), [H-LEAVE-225](/kb/rules/h-leave-2/#h-leave-225), [H-LEAVE-233](/kb/rules/h-leave-2/#h-leave-233) | Cancel restores balance and the payroll input. Source test: test leave balance value and amount. |
| HR-R-065 | [H-LEAVE-211](/kb/rules/h-leave-2/#h-leave-211), [H-LEAVE-212](/kb/rules/h-leave-2/#h-leave-212) | Run twice: one draft. |
