---
title: "H-ATTEND: rules 001 to 120"
description: "Rule catalogue for Attendance, shifts, check-ins and overtime, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Attendance, shifts, check-ins and overtime](/kb/hr/h-attend/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-attend-001"></a>

### H-ATTEND-001 · Roster employee filter restrictions

`permission` · trigger `called-by:get_events` · applies to Employee, Shift Assignment · confidence high

Roster queries inspect every employee filter key before fetching data. They accept only status, company, department, branch, designation and employee display name (`employee_name`). The holiday, leave and shift helpers repeat the same check on the filters they receive.

**Conditions**

- The caller supplies employee filters.

**Refused when**

- Any other key causes a permission error identifying the disallowed employee filter.

**Evidence** [roster.py L28–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L28-L34) `_validate_employee_filters`; [roster.py L12–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L12-L19) `<module>`; [roster.py L314–314](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L314-L314) `get_holidays`; [roster.py L335–335](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L335-L335) `get_leaves`; [roster.py L368–369](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L368-L369) `get_shifts`

---

<a id="h-attend-002"></a>

### H-ATTEND-002 · Roster assignment filter restrictions

`permission` · trigger `called-by:get_events` · applies to Shift Assignment · confidence high

The roster accepts shift type (`shift_type`), status and location (`shift_location`) as assignment filters. It checks every supplied key.

**Conditions**

- The caller supplies assignment filters.

**Refused when**

- An unknown key causes a permission error naming the invalid shift filter.

**Evidence** [roster.py L37–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L37-L43) `_validate_shift_filters`; [roster.py L21–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L21-L25) `<module>`

---

<a id="h-attend-003"></a>

### H-ATTEND-003 · Roster company

`defaulting` · trigger `api:hrms.api.roster.get_default_company` · applies to Shift Assignment · confidence high

The roster returns the current user's Company default directly, without a separate company lookup or local fallback.

**Evidence** [roster.py L57–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L57-L58) `get_default_company`

---

<a id="h-attend-004"></a>

### H-ATTEND-004 · Available roster selectors

`permission` · trigger `api:hrms.api.roster.get_permitted_filter_doctypes` · applies to Shift Assignment · confidence high

The roster tests select permission for Company, Department, Branch, Designation, Shift Type and Shift Location in that order. It returns only permitted document types.

**Conditions**

- Each candidate requires select permission.

**Evidence** [roster.py L62–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L62-L64) `get_permitted_filter_doctypes`; [roster.py L46–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L46-L53) `<module>`

---

<a id="h-attend-005"></a>

### H-ATTEND-005 · Monthly employee event lists

`report` · trigger `api:hrms.api.roster.get_events` · applies to Shift Assignment, Shift Request · confidence high

The roster checks employee then shift filters under [H-ATTEND-001](/kb/rules/h-attend-1/#h-attend-001) and [H-ATTEND-002](/kb/rules/h-attend-1/#h-attend-002). It combines holiday, leave and shift lists in that order for each employee, preserving duplicates. Leave and shift rows lose the employee field because it becomes the grouping key.

**Conditions**

- Both filter sets must pass validation.

**Steps**

1. The roster checks employee then shift filters under [H-ATTEND-001](/kb/rules/h-attend-1/#h-attend-001) and [H-ATTEND-002](/kb/rules/h-attend-1/#h-attend-002).
2. It combines holiday, leave and shift lists in that order for each employee, preserving duplicates.
3. Leave and shift rows lose the employee field because it becomes the grouping key.

**Edge cases**

- `get_events` performs no document permission check of its own; what a user sees is limited only by the permission handling inside the three underlying queries ([H-ATTEND-006](/kb/rules/h-attend-1/#h-attend-006) to [H-ATTEND-008](/kb/rules/h-attend-1/#h-attend-008)).

**Evidence** [roster.py L68–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L68-L84) `get_events`; [roster.py L414–420](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L414-L420) `group_by_employee`

---

<a id="h-attend-006"></a>

### H-ATTEND-006 · Month-end holiday selection

`report` · trigger `called-by:get_events` · applies to Shift Assignment · confidence high

For each employee returned by the permission-aware list with validated filters, the roster uses the holiday hook at month end. Among submitted assignments ordered by recipient then start, use the latest effective employee assignment, then latest effective company assignment, then earliest employee assignment, then earliest company assignment. Skip employees without a list. Fetch all holidays on that list between both endpoints once per list and copy the results per employee, including identifier, date, description and weekly-off flag. The result uses `holiday` for the source identifier.

**Conditions**

- Employee filters pass [H-ATTEND-001](/kb/rules/h-attend-1/#h-attend-001).
- The hook resolves a holiday list for the employee.

**Edge cases**

- One list, the one in effect at the month end, supplies the whole month: an assignment change during the month is not split here, unlike the attendance calendar in [H-ATTEND-031](/kb/rules/h-attend-1/#h-attend-031).

**Porting notes**

- The employee list has no explicit ordering or limit. The override used is the last registered one.
- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [roster.py L313–331](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L313-L331) `get_holidays`; [employee.py L427–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L427-L431) `get_holiday_list_for_employee`; [hooks.py L416–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L416-L416) `<module>`; [holiday_list.py L218–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L278) `resolve_holiday_list_assignment`

---

<a id="h-attend-007"></a>

### H-ATTEND-007 · Leave on the roster

`report` · trigger `called-by:get_events` · applies to Shift Assignment, Leave Application · confidence high

The roster retrieves permission-visible submitted Approved leave beginning by month end and ending on or after month start. It left joins Employee, applying every validated employee filter by equality, then groups the identifier, leave type and original dates by employee without clipping dates. The result uses `leave` for the source identifier.

**Conditions**

- The application is submitted and approved, intersects the requested period and matches employee filters.

**Edge cases**

- The half-day flag and half-day date of a leave are not returned, so the roster receives a half-day leave like any other leave over its from and to dates.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [roster.py L334–362](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L334-L362) `get_leaves`

---

<a id="h-attend-008"></a>

### H-ATTEND-008 · Shift layers on the roster

`report` · trigger `called-by:get_events` · applies to Shift Assignment · confidence high

The roster selects visible submitted assignments starting by month end and ending on or after month start or having a null end. Left joins supply employee filters and shift start time, end time and color. Apply every validated employee and assignment filter by equality and group the assignment name, type, location, dates, status, schedule assignment and timing data by employee. No active-only condition is implicit.

**Conditions**

- The assignment is submitted, overlaps the month and matches both filter sets.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [roster.py L365–411](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L365-L411) `get_shifts`

---

<a id="h-attend-009"></a>

### H-ATTEND-009 · Read a roster recurrence

`permission` · trigger `api:hrms.api.roster.get_schedule_from_assignment` · applies to Shift Schedule Assignment, Shift Schedule · confidence high

Require read permission on the schedule assignment, then follow its schedule to return frequency and all day values whose parent is that schedule. The query specifies no weekday sort or further permission check.

**Conditions**

- The user may read this schedule assignment.

**Refused when**

- A denied read stops retrieval with a permission failure.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [roster.py L88–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L88-L95) `get_schedule_from_assignment`

---

<a id="h-attend-010"></a>

### H-ATTEND-010 · Create a recurrence from the roster

`state` · trigger `api:hrms.api.roster.create_shift_schedule_assignment` · applies to Shift Schedule Assignment, Shift Schedule · confidence high

On POST, require employee read and schedule assignment create access. Resolve or insert the schedule for the requested type, frequency and repeat days, then insert an assignment with the employee, company, requested shift status and optional location. Enable it only for an open end. Record telemetry for frequency, status, presence of an end and count of repeat days, treating a missing list as empty for counting.

**Conditions**

- The employee is readable and schedule assignments may be created.

**Steps**

1. On POST, require employee read and schedule assignment create access.
2. Resolve or insert the schedule for the requested type, frequency and repeat days, then insert an assignment with the employee, company, requested shift status and optional location.
3. Enable it only for an open end.
4. Record telemetry for frequency, status, presence of an end and count of repeat days, treating a missing list as empty for counting.

**Refused when**

- Lack of employee read permission blocks creation.
- Lack of schedule assignment creation rights blocks insertion.

**Evidence** [roster.py L98–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L98-L133) `create_shift_schedule_assignment`

---

<a id="h-attend-011"></a>

### H-ATTEND-011 · Dispatch recurring shift generation

`automation` · trigger `api:hrms.api.roster.create_shift_schedule_assignment` · applies to Shift Schedule Assignment · confidence high

After roster insertion, generate shifts immediately and return the result if the end is missing or the end minus start is at most 90 days. For longer intervals enqueue generation with both dates and a 4500 second timeout.

**Conditions**

- The roster has inserted the schedule assignment.

**Steps**

1. After roster insertion, generate shifts immediately and return the result if the end is missing or the end minus start is at most 90 days.
2. For longer intervals enqueue generation with both dates and a 4500 second timeout.

**Evidence** [roster.py L135–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L135-L140) `create_shift_schedule_assignment`

---

<a id="h-attend-012"></a>

### H-ATTEND-012 · Remove a schedule and its shifts, all or nothing

`state` · trigger `api:hrms.api.roster.delete_shift_schedule_assignment` · applies to Shift Schedule Assignment, Shift Assignment · confidence high

On POST the roster checks delete permission on the schedule assignment, then loads every Shift Assignment that references it through `shift_schedule_assignment`, whether past or future. For each one it requires read permission on its employee, and cancel permission when the shift is submitted or delete permission otherwise. A submitted shift is cancelled through the ordinary cancel action, so a shift with matching check-ins or attendance refuses cancellation ([H-ATTEND-110](/kb/rules/h-attend-1/#h-attend-110) and [H-ATTEND-111](/kb/rules/h-attend-1/#h-attend-111)). A draft or cancelled shift is not cancelled. Each shift is then deleted and the schedule assignment is deleted last, both deletions ignoring further permission checks. The loop handles no error and commits nothing itself, so one refusal ends the whole call before the schedule assignment is deleted.

**Conditions**

- The parent passes delete permission.
- Each linked employee is readable and the corresponding shift action is authorized.

**Steps**

1. Check delete permission on the schedule assignment.
2. Load every referencing shift assignment.
3. For each shift check read permission on the employee and cancel or delete permission on the shift.
4. Cancel the shift if it is submitted, then delete it.
5. Delete the schedule assignment.

**Refused when**

- Deletion is refused when the user lacks delete permission on the schedule assignment.
- Deletion is refused when the user may not read the employee of a linked shift.
- Deletion is refused when the user lacks cancel permission on a submitted linked shift or delete permission on an unsubmitted one.
- The cancellation refusals of a linked shift (matching check-ins or attendance) stop the whole deletion.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.
- Undoing the cancellations made before a refusal depends on the framework rolling back the request transaction; a re-implementation must run the whole removal in one transaction.

**Evidence** [roster.py L143–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L143-L157) `delete_shift_schedule_assignment`; [shift_assignment.py L37–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L37-L40) `ShiftAssignment.on_cancel`

---

<a id="h-attend-013"></a>

### H-ATTEND-013 · Authorize shift exchange

`permission` · trigger `api:hrms.api.roster.swap_shift` · applies to Shift Assignment · confidence high

POST rejects identical assignment identifiers. Require source employee read and source assignment write, target employee read and assignment create rights. With a target assignment, also require read on its employee and write on it, take its company and break it at the target date. Otherwise read the target employee's company.

**Conditions**

- The source and optional target identifiers differ.

**Steps**

1. POST rejects identical assignment identifiers.
2. Require source employee read and source assignment write, target employee read and assignment create rights.
3. With a target assignment, also require read on its employee and write on it, take its company and break it at the target date.
4. Otherwise read the target employee's company.

**Refused when**

- Equal identifiers are refused as a self swap.
- Missing any required read, write or create permission blocks the swap.

**Edge cases**

- The code does not check that the target assignment `tgt_shift` belongs to the chosen target employee `tgt_employee`: permissions are checked on the employee of that assignment, and its company is used for the assignment created for `tgt_employee`.

**Evidence** [roster.py L160–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L160-L182) `swap_shift`

---

<a id="h-attend-014"></a>

### H-ATTEND-014 · Transfer a day or exchange two days

`state` · trigger `api:hrms.api.roster.swap_shift` · applies to Shift Assignment · confidence high

After resolving the target and breaking any target assignment, record whether the swap is mutual. Break the source at its date. Insert the source type, status and location for the target employee and company on the target date alone. Only for a mutual exchange, insert the target attributes for the source employee and company on the source date alone. Each of these insertions goes through `insert_shift`, so it can extend or join an adjacent matching assignment instead of creating a one-day record ([H-ATTEND-017](/kb/rules/h-attend-1/#h-attend-017) and [H-ATTEND-018](/kb/rules/h-attend-1/#h-attend-018)).

**Conditions**

- Exchange authorization passes [H-ATTEND-013](/kb/rules/h-attend-1/#h-attend-013).
- A reverse transfer requires a target assignment.

**Steps**

1. After resolving the target and breaking any target assignment, record whether the swap is mutual.
2. Break the source at its date.
3. Insert the source type, status and location for the target employee and company on the target date alone.
4. Only for a mutual exchange, insert the target attributes for the source employee and company on the source date alone.

**Refused when**

- The call is refused at the start when the source and target assignment identifiers are the same ([H-ATTEND-013](/kb/rules/h-attend-1/#h-attend-013)).

**Evidence** [roster.py L174–206](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L174-L206) `swap_shift`; [roster.py L272–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L272-L287) `insert_shift`; [roster.py L164–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L164-L165) `swap_shift`

---

<a id="h-attend-015"></a>

### H-ATTEND-015 · Validate a day to remove

`validation` · trigger `api:hrms.api.roster.break_shift` · applies to Shift Assignment · confidence high

On POST or internal exchange, resolve a named assignment or use the supplied document. Require employee read and assignment write rights. Permit removal at either boundary and allow an open end.

**Conditions**

- A date and assignment are supplied.

**Refused when**

- A date beyond a populated end is refused as too late.
- A date before the start is refused as too early.
- Missing employee read or assignment write rights causes a permission failure.

**Evidence** [roster.py L209–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L209-L220) `break_shift`

---

<a id="h-attend-016"></a>

### H-ATTEND-016 · Split an assignment around a gap

`state` · trigger `api:hrms.api.roster.break_shift` · applies to Shift Assignment · confidence high

After validating the removal date, preserve employee, company, type, status, location and original end. If removing the start, cancel and delete the original. Otherwise save it ending the preceding day. Only if open or ending later, create a separate assignment from the following day through the original end using the preserved attributes. The later part is created and submitted with only employee, company, type, dates, status and location.

**Conditions**

- The day lies within the assignment and permissions pass [H-ATTEND-015](/kb/rules/h-attend-1/#h-attend-015).

**Steps**

1. After validating the removal date, preserve employee, company, type, status, location and original end.
2. If removing the start, cancel and delete the original.
3. Otherwise save it ending the preceding day.
4. Only if open or ending later, create a separate assignment from the following day through the original end using the preserved attributes.

**Refused when**

- A day after a filled end date is refused as after the end date ([H-ATTEND-015](/kb/rules/h-attend-1/#h-attend-015)).
- A day before the start date is refused as before the start date ([H-ATTEND-015](/kb/rules/h-attend-1/#h-attend-015)).

**Edge cases**

- The new later assignment does not receive the `shift_schedule_assignment` link of the original, and its `overtime_type` is not copied from the original; the field is instead filled from the shift type when empty.
- Saving a shortened submitted assignment runs the after-submit date and overlap checks. Cancelling the original when its first day is removed runs the check-in and attendance guards of [H-ATTEND-110](/kb/rules/h-attend-1/#h-attend-110) and [H-ATTEND-111](/kb/rules/h-attend-1/#h-attend-111), and the cancel and delete calls apply the user's cancel and delete permissions although `break_shift` itself checked only write.

**Evidence** [roster.py L222–239](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L222-L239) `break_shift`; [shift_assignment_tool.py L323–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L323-L344) `create_shift_assignment`; [shift_assignment.py L32–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L32-L40) `ShiftAssignment.on_update_after_submit`; [shift_assignment.json L140–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L140-L147) `<module>`; [roster.py L210–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L210-L220) `break_shift`

---

<a id="h-attend-017"></a>

### H-ATTEND-017 · Find mergeable roster neighbors

`validation` · trigger `api:hrms.api.roster.insert_shift` · applies to Shift Assignment · confidence high

POST requires employee read and assignment create rights. Find a noncancelled assignment ending the day before the start and, only with a finite end, one beginning the day after the end. Both searches match employee, company, type, status and location exactly. When either exists, validate a temporary assignment for the proposed interval and attributes before any direct write.

**Conditions**

- The caller can read the employee and create assignments.
- Neighbor validation runs only for an adjacent match.

**Steps**

1. POST requires employee read and assignment create rights.
2. Find a noncancelled assignment ending the day before the start and, only with a finite end, one beginning the day after the end.
3. Both searches match employee, company, type, status and location exactly.
4. When either exists, validate a temporary assignment for the proposed interval and attributes before any direct write.

**Refused when**

- Missing read or create permission prevents insertion.

**Evidence** [roster.py L242–270](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L242-L270) `insert_shift`; [roster.py L290–310](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L290-L310) `validate_new_shift_dates`

---

<a id="h-attend-018"></a>

### H-ATTEND-018 · Extend, bridge or create an assignment

`state` · trigger `api:hrms.api.roster.insert_shift` · applies to Shift Assignment · confidence high

With a preceding match, require write access and set its end directly to the supplied end or null. If both neighbors exist, first require write on the following row, use its end instead, require delete, set its document status to 2 directly and delete it. With only a following match require write and set its start directly. With neither, create an assignment using all supplied attributes.

**Conditions**

- The checks in [H-ATTEND-017](/kb/rules/h-attend-1/#h-attend-017) pass.
- Neighbor presence selects the update path.

**Steps**

1. With a preceding match, require write access and set its end directly to the supplied end or null.
2. If both neighbors exist, first require write on the following row, use its end instead, require delete, set its document status to 2 directly and delete it.
3. With only a following match require write and set its start directly.
4. With neither, create an assignment using all supplied attributes.

**Refused when**

- A denied write on any changed neighbor or denied delete of a bridged successor stops the merge.

**Porting notes**

- Direct database changes bypass normal assignment events.

**Evidence** [roster.py L272–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/roster.py#L272-L287) `insert_shift`

---

<a id="h-attend-019"></a>

### H-ATTEND-019 · Normalize the other half

`defaulting` · trigger `before_insert` · applies to Attendance · confidence high

Before inserting attendance, replace an empty string in the other half's status (`half_day_status`) with null. Leave other values unchanged.

**Conditions**

- The supplied value is the empty string.

**Evidence** [attendance.py L43–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L43-L45) `Attendance.before_insert`

---

<a id="h-attend-020"></a>

### H-ATTEND-020 · Attendance validation sequence

`validation` · trigger `validate` · applies to Attendance · confidence high

Attendance accepts Present, Absent, On Leave, Half Day or Work From Home. It checks the supplied employee for Inactive status, then checks joining date, duplicates, conflicting shifts and employee status again before applying leave.

**Conditions**

- Attendance is being validated.

**Steps**

1. Attendance accepts Present, Absent, On Leave, Half Day or Work From Home.
2. It checks the supplied employee for Inactive status, then checks joining date, duplicates, conflicting shifts and employee status again before applying leave.

**Refused when**

- An unrecognized status is refused with the allowed choices.
- An employee supplied with Inactive status cannot receive a transaction.

**Evidence** [attendance.py L47–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L47-L56) `Attendance.validate`; [status_updater.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L19-L21) `validate_status`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-attend-021"></a>

### H-ATTEND-021 · Employment start boundary

`validation` · trigger `validate` · applies to Attendance · confidence high

Read the employee joining date and compare calendar dates. Allow attendance on that date and omit the lower bound when the date is missing.

**Conditions**

- The employee has a joining date and attendance predates it.

**Refused when**

- An earlier mark is refused with employee, attendance and joining dates.

**Edge cases**

- Neither this check nor the rest of the attendance validation compares the attendance date with the relieving date or with today.

**Evidence** [attendance.py L61–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L61-L71) `Attendance.validate_attendance_date`

---

<a id="h-attend-022"></a>

### H-ATTEND-022 · Duplicate attendance lock

`validation` · trigger `validate` · applies to Attendance · confidence high

Lock other attendance rows for this employee and day with document status below 2 and either a null or empty other-half status or `modify_half_day_status` equal to 0. Without a proposed shift all these rows qualify. With one, only blank, null or equal shifts qualify. Use the first returned name without explicit ordering, allowing the save if none exists.

**Conditions**

- A different noncancelled record matches employee, day, half-day restrictions and any shift restriction.

**Steps**

1. Lock other attendance rows for this employee and day with document status below 2 and either a null or empty other-half status or `modify_half_day_status` equal to 0.
2. Without a proposed shift all these rows qualify.
3. With one, only blank, null or equal shifts qualify.
4. Use the first returned name without explicit ordering, allowing the save if none exists.

**Refused when**

- A match raises `DuplicateAttendanceError` with employee, date and a link to the existing mark.

**Edge cases**

- A row whose other-half status is filled and whose `modify_half_day_status` is not 0, such as a leave half still waiting for punches, is not treated as a duplicate.

**Porting notes**

- The query locks matches for update. Empty-result concurrency depends on database isolation.

**Evidence** [attendance.py L73–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L73-L85) `Attendance.validate_duplicate_record`; [attendance.py L87–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L87-L117) `Attendance.get_duplicate_attendance_record`

**Tests cited** `TestAttendance.test_duplicate_attendance`, `TestAttendance.test_duplicate_attendance_with_shift`, `TestAttendance.test_allow_attendance_with_different_shifts`, `TestAttendance.test_duplicate_attendance_when_created_from_checkins_and_tool`

---

<a id="h-attend-023"></a>

### H-ATTEND-023 · Cross-shift conflict

`validation` · trigger `validate` · applies to Attendance · confidence high

Without a shift skip the check. Otherwise scan other records for the employee and date with document status below 2 and a different shift. Stop at the first overlapping timing under [H-ATTEND-114](/kb/rules/h-attend-1/#h-attend-114), regardless of half-day editability. No match permits the mark.

**Conditions**

- A shift is supplied and another noncancelled different shift on the same day overlaps.

**Refused when**

- The user receives `OverlappingShiftAttendanceError` identifying the employee and linking the conflicting shift attendance.

**Evidence** [attendance.py L119–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L119-L131) `Attendance.validate_overlapping_shift_attendance`; [attendance.py L133–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L133-L154) `Attendance.get_overlapping_shift_attendance`; [shift_assignment.py L151–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L151-L163) `has_overlapping_timings`

**Tests cited** `TestAttendance.test_overlapping_shift_attendance_validation`, `TestAttendance.test_allow_attendance_with_different_shifts`

---

<a id="h-attend-024"></a>

### H-ATTEND-024 · Recheck inactivity

`validation` · trigger `validate` · applies to Attendance · confidence high

After checking competing shifts, reread employee status and reject Inactive. Other values pass this particular check.

**Conditions**

- The database status equals Inactive.

**Refused when**

- The employee is identified as inactive and cannot be marked.

**Evidence** [attendance.py L156–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L156-L158) `Attendance.validate_employee_status`

---

<a id="h-attend-025"></a>

### H-ATTEND-025 · Approved leave determines attendance

`state` · trigger `validate` · applies to Attendance · confidence high

Find every submitted Approved leave for this employee covering the attendance day inclusively. For each match overwrite leave type and application, set Half Day when the leave half-day date equals the attendance date and On Leave otherwise, and notify the user of the employee's leave for that day. A separate half-day flag is fetched but does not gate the comparison.

**Conditions**

- At least one submitted approved application covers the day.

**Steps**

1. Find every submitted Approved leave for this employee covering the attendance day inclusively.
2. For each match overwrite leave type and application, set Half Day when the leave half-day date equals the attendance date and On Leave otherwise, and notify the user of the employee's leave for that day.
3. A separate half-day flag is fetched but does not gate the comparison.

**Edge cases**

- The override applies whatever status the caller supplied, including Present or Absent. This step does not set `half_day_status` or `modify_half_day_status` when a leave record exists.

**Porting notes**

- The last match wins without an explicit order.

**Evidence** [attendance.py L160–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L160-L196) `Attendance.check_leave_record`; [attendance.py L198–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L198-L201) `Attendance.check_leave_record`

**Tests cited** `TestEmployeeCheckin.test_modifying_half_attendance_created_from_leave`

---

<a id="h-attend-026"></a>

### H-ATTEND-026 · Unbacked leave and obsolete links

`state` · trigger `validate` · applies to Attendance · confidence high

For On Leave or Half Day with no matching leave, keep the main status, disable `modify_half_day_status`, mark the other half Absent and alert the user that leave is missing. For any other status, clear both leave type and application only when a leave type is set. Otherwise leave these fields alone.

**Conditions**

- The status is leave-related without a matching record, or another status has a leave type.

**Evidence** [attendance.py L198–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L198-L210) `Attendance.check_leave_record`

**Tests cited** `TestAttendanceRequest.test_half_day_status_change`

---

<a id="h-attend-027"></a>

### H-ATTEND-027 · Explicit active employee check

`validation` · trigger `called-by:direct invocation of Attendance.validate_employee` · applies to Attendance · confidence high

When invoked separately, the attendance employee check searches by employee identifier and Active status. The ordinary validation sequence does not call this stricter method.

**Conditions**

- The explicit employee check is called.

**Refused when**

- It refuses a missing employee or one without Active status as unavailable for attendance.

**Evidence** [attendance.py L212–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L212-L220) `Attendance.validate_employee`; [attendance.py L47–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L47-L56) `Attendance.validate`

---

<a id="h-attend-028"></a>

### H-ATTEND-028 · Cancellation frees check-ins

`state` · trigger `on_cancel` · applies to Attendance, Employee Checkin · confidence high

On cancellation lock every Employee Checkin referring to the attendance. If any exist, directly replace their attendance reference with an empty string and show links to all affected logs. Do nothing when none refer to it.

**Conditions**

- Attendance is cancelled and linked logs exist.

**Steps**

1. On cancellation lock every Employee Checkin referring to the attendance.
2. If any exist, directly replace their attendance reference with an empty string and show links to all affected logs.
3. Do nothing when none refer to it.

**Edge cases**

- Only the `attendance` link of the check-ins is written; their other fields stay as they were.

**Evidence** [attendance.py L58–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L58-L59) `Attendance.on_cancel`; [attendance.py L222–247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L222-L247) `Attendance.unlink_attendance_from_checkins`

**Tests cited** `TestEmployeeCheckin.test_unlink_attendance_on_cancellation`

---

<a id="h-attend-029"></a>

### H-ATTEND-029 · Refresh the attendance calendar

`integration` · trigger `on_update/after_delete` · applies to Attendance · confidence high

After an update or deletion, read the employee's cached user identifier. After commit request a refresh of `hrms:attendance_calendar_events` for that user or, if absent, the session user.

**Evidence** [attendance.py L249–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L249-L250) `Attendance.on_update`; [attendance.py L252–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L252-L253) `Attendance.after_delete`; [attendance.py L255–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L255-L257) `Attendance.publish_update`; [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`

---

<a id="h-attend-030"></a>

### H-ATTEND-030 · Visible attendance calendar

`report` · trigger `api:hrms.hr.doctype.attendance.attendance.get_events` · applies to Attendance · confidence high

Look up an employee by session user and return an empty list if absent. Decode string filters as JSON, replace empty filters with a list and append an inclusive date constraint using the date portions of both endpoints. Request visible attendance identifiers, document type, day, employee name, status and document status, titling rows with employee name and status, then append holidays. The attendance query adds no employee or document status restriction of its own. The browser calendar for Attendance calls this method to draw its events.

**Conditions**

- A matching session employee exists.

**Steps**

1. Look up an employee by session user and return an empty list if absent.
2. Decode string filters as JSON, replace empty filters with a list and append an inclusive date constraint using the date portions of both endpoints.
3. Request visible attendance identifiers, document type, day, employee name, status and document status, titling rows with employee name and status, then append holidays.
4. The attendance query adds no employee or document status restriction of its own.

**Edge cases**

- The attendance rows are limited only by the user's list permissions, so a user who can read several employees sees all their marks, while the holidays shown are those of the session user's own employee.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [attendance.py L261–275](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L261-L275) `get_events`; [attendance.py L278–293](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L278-L293) `add_attendance`; [attendance_calendar.js L29–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance_calendar.js#L29-L29) `<module>`

**Tests cited** `TestAttendance.test_get_events_returns_attendance`

---

<a id="h-attend-031"></a>

### H-ATTEND-031 · Calendar holidays across assignment changes

`report` · trigger `called-by:get_events` · applies to Attendance · confidence high

For the session employee, order submitted holiday assignments by recipient and start. Clip each effective period through the day before the next start to the requested inclusive range. Fill gaps with company periods, then resolve remaining gaps at their start under [H-ATTEND-006](/kb/rules/h-attend-1/#h-attend-006) and merge adjacent identical lists. Fetch holidays for those lists between the extreme dates ordered by day, retain each range's own dates in range order including weekly days off, and append all-day events with holiday name, date and a holiday title containing the description. No dates add no events.

**Conditions**

- The session user has an employee and the calendar requests holiday events.

**Steps**

1. For the session employee, order submitted holiday assignments by recipient and start.
2. Clip each effective period through the day before the next start to the requested inclusive range.
3. Fill gaps with company periods, then resolve remaining gaps at their start under [H-ATTEND-006](/kb/rules/h-attend-1/#h-attend-006) and merge adjacent identical lists.
4. Fetch holidays for those lists between the extreme dates ordered by day, retain each range's own dates in range order including weekly days off, and append all-day events with holiday name, date and a holiday title containing the description.
5. No dates add no events.

**Refused when**

- If no period resolves, the default lookup asks for a holiday list assignment for the employee or company.

**Edge cases**

- The error for an unresolved holiday list is raised inside the calendar request, so in that case no attendance events are returned either.

**Evidence** [attendance.py L296–310](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L296-L310) `add_holidays`; [utils.py L748–764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L748-L764) `get_holidays_for_employee`; [holiday_list.py L60–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L60-L117) `get_holidays_in_ranges`; [holiday_list.py L120–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L120-L176) `get_holiday_list_ranges_for_employee`; [holiday_list.py L179–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L234) `fill_uncovered_dates_with_assigned_holiday_list`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L309–394](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L394) `build_effective_date_ranges_for_holiday_assignments`; [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`

**Tests cited** `TestAttendance.test_unmarked_days_excluding_holidays_across_two_holiday_list_assignments`

---

<a id="h-attend-032"></a>

### H-ATTEND-032 · Create a single attendance mark

`state` · trigger `called-by:ShiftType.mark_absent_for_dates_with_no_attendance` · applies to Attendance · confidence high

Set a savepoint, create an attendance document from employee, day and status, then insert and submit it and return its name. Shift, leave type and other-half status default to null and late and early flags to false. On duplicate or overlapping attendance roll back to the savepoint and return no name. Other failures propagate.

**Conditions**

- The caller supplies employee, day and status.

**Steps**

1. Set a savepoint, create an attendance document from employee, day and status, then insert and submit it and return its name.
2. Shift, leave type and other-half status default to null and late and early flags to false.
3. On duplicate or overlapping attendance roll back to the savepoint and return no name.
4. Other failures propagate.

**Edge cases**

- The attendance validation can still replace the requested status with On Leave or Half Day when an approved leave covers the day ([H-ATTEND-025](/kb/rules/h-attend-1/#h-attend-025)).

**Evidence** [attendance.py L313–347](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L313-L347) `mark_attendance`

**Tests cited** `TestAttendance.test_mark_absent`

---

<a id="h-attend-033"></a>

### H-ATTEND-033 · Check batch employee visibility

`permission` · trigger `called-by:mark_bulk_attendance or mark_employee_attendance` · applies to Attendance · confidence high

An empty collection needs no check. Otherwise require nonempty strings, remove duplicates preserving input order and fetch names and companies for the requested employees through one unrestricted-length permission-aware list. Compare against all supplied names before any company check.

**Conditions**

- At least one employee is requested.

**Steps**

1. An empty collection needs no check.
2. Otherwise require nonempty strings, remove duplicates preserving input order and fetch names and companies for the requested employees through one unrestricted-length permission-aware list.
3. Compare against all supplied names before any company check.

**Refused when**

- A missing, empty or nonstring element is refused as an invalid employee identifier.
- Any omitted name produces an access denial listing the inaccessible employees.

**Evidence** [attendance.py L350–369](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L350-L369) `validate_employee_access`

**Tests cited** `TestAttendance.test_bulk_attendance_rejects_malformed_input`, `TestAttendance.test_bulk_attendance_outside_company_scope`

---

<a id="h-attend-034"></a>

### H-ATTEND-034 · Constrain accessible employees to the company

`permission` · trigger `called-by:mark_employee_attendance` · applies to Attendance · confidence high

After ensuring visibility, compare every retrieved company against the supplied company only if that argument is truthy. Without it, visibility suffices.

**Conditions**

- A company was provided and one or more visible employees belong elsewhere.

**Refused when**

- A missing name fails the preliminary access check with the denied names.
- A mismatch rejects the batch listing the employees outside the selected company.

**Evidence** [attendance.py L360–376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L360-L376) `validate_employee_access`

---

<a id="h-attend-035"></a>

### H-ATTEND-035 · Validate bulk date input

`validation` · trigger `api:hrms.hr.doctype.attendance.attendance.mark_bulk_attendance` · applies to Attendance · confidence high

On POST parse a string payload as JSON and use dictionary fields. Check employee and date-list types before checking Attendance create rights and employee visibility under [H-ATTEND-033](/kb/rules/h-attend-1/#h-attend-033) without a company argument. Finally require at least one selected date.

**Conditions**

- The caller requests bulk marking.

**Steps**

1. On POST parse a string payload as JSON and use dictionary fields.
2. Check employee and date-list types before checking Attendance create rights and employee visibility under [H-ATTEND-033](/kb/rules/h-attend-1/#h-attend-033) without a company argument.
3. Finally require at least one selected date.

**Refused when**

- A missing, empty or nonstring employee is refused as invalid.
- A non-list `unmarked_days` is refused because dates must be supplied as a list.
- An empty list prompts the caller to select a day.
- Missing creation rights or employee visibility blocks processing.

**Evidence** [attendance.py L379–395](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L379-L395) `mark_bulk_attendance`

**Tests cited** `TestAttendance.test_bulk_attendance_rejects_malformed_input`, `TestAttendance.test_bulk_attendance_outside_company_scope`

---

<a id="h-attend-036"></a>

### H-ATTEND-036 · Deduplicate long attendance jobs

`automation` · trigger `api:hrms.hr.doctype.attendance.attendance.mark_bulk_attendance` · applies to Attendance · confidence high

For more than 10 dates or the `test_bg_job` flag, enqueue batch marking with a 600 second timeout and deduplicate by employee. Give a job link for either the newly queued job or the existing running job. Otherwise run inline and alert success when processing returns.

**Conditions**

- The payload passed [H-ATTEND-035](/kb/rules/h-attend-1/#h-attend-035).
- The size or test flag selects asynchronous execution.

**Refused when**

- Before any marking, an `employee` value that is not a non-empty string is refused ([H-ATTEND-035](/kb/rules/h-attend-1/#h-attend-035)).
- An `unmarked_days` value that is not a list is refused ([H-ATTEND-035](/kb/rules/h-attend-1/#h-attend-035)).
- An empty date list is refused with a request to select a date ([H-ATTEND-035](/kb/rules/h-attend-1/#h-attend-035)).

**Edge cases**

- Inline processing swallows the error of each failed date, so the success alert appears even when some or all dates were not marked.

**Evidence** [attendance.py L396–412](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L396-L412) `mark_bulk_attendance`; [attendance.py L386–395](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L386-L395) `mark_bulk_attendance`

**Tests cited** `TestAttendance.test_bulk_attendance_marking_through_bg`

---

<a id="h-attend-037"></a>

### H-ATTEND-037 · Commit bulk attendance in chunks

`state` · trigger `called-by:mark_bulk_attendance` · applies to Attendance · confidence high

Process dates in input batches of 20 by default. For each date set a savepoint, parse the day and insert then submit attendance with employee, status and shift. Set the other half Absent for Half Day and null otherwise. Catch every ordinary exception and continue. Outside tests roll back each failure to its savepoint and commit after each batch, omitting both transaction operations in tests.

**Conditions**

- The bulk request is accepted.
- Rollback and commit require `in_test` to be false.

**Steps**

1. Process dates in input batches of 20 by default.
2. For each date set a savepoint, parse the day and insert then submit attendance with employee, status and shift.
3. Set the other half Absent for Half Day and null otherwise.
4. Catch every ordinary exception and continue.
5. Outside tests roll back each failure to its savepoint and commit after each batch, omitting both transaction operations in tests.

**Edge cases**

- Failed dates are neither logged nor reported to the caller. The same per-batch commit also applies when the dates are processed inside the web request.

**Evidence** [attendance.py L415–436](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L415-L436) `process_bulk_attendance_in_batches`

**Tests cited** `TestAttendance.test_bulk_attendance_marking_through_bg`

---

<a id="h-attend-038"></a>

### H-ATTEND-038 · Find days without attendance

`report` · trigger `api:hrms.hr.doctype.attendance.attendance.get_unmarked_days` · applies to Attendance · confidence high

Require employee read permission. Raise the start to the cached joining date and lower the end to the cached relieving date when present, then enforce the inclusive length limit. Exclude all dates having any noncancelled attendance for that employee. If `exclude_holidays` converts to a nonzero integer, also exclude holiday dates under [H-ATTEND-031](/kb/rules/h-attend-1/#h-attend-031), tolerating missing lists. Return remaining days in ascending inclusive order, empty for reversed bounds.

**Conditions**

- The user may read the employee.
- Holiday exclusion defaults off and tries integer conversion then truncation through a float, falling back to zero.

**Steps**

1. Require employee read permission.
2. Raise the start to the cached joining date and lower the end to the cached relieving date when present, then enforce the inclusive length limit.
3. Exclude all dates having any noncancelled attendance for that employee.
4. If `exclude_holidays` converts to a nonzero integer, also exclude holiday dates under [H-ATTEND-031](/kb/rules/h-attend-1/#h-attend-031), tolerating missing lists.
5. Return remaining days in ascending inclusive order, empty for reversed bounds.

**Refused when**

- Missing employee read rights prevent lookup.
- A clipped interval longer than 366 days is refused with both dates and the limit.

**Evidence** [attendance.py L440–480](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L440-L480) `get_unmarked_days`; [utils.py L205–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L205-L212) `validate_date_range_length`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [holiday_list.py L39–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L39-L57) `get_holiday_dates_between_range`

**Tests cited** `TestAttendance.test_unmarked_days`, `TestAttendance.test_unmarked_days_excluding_holidays`, `TestAttendance.test_unmarked_days_excluding_holidays_across_two_holiday_list_assignments`, `TestAttendance.test_unmarked_days_as_per_joining_and_relieving_dates`

---

<a id="h-attend-039"></a>

### H-ATTEND-039 · Default the attendance shift

`defaulting` · trigger `api:hrms.hr.doctype.attendance.attendance.get_employee_shift` · applies to Attendance · confidence high

Return null for a missing or unreadable employee or without general Shift Assignment read permission. Parse the requested date, defaulting to today. Select at most one submitted Active assignment starting by that date and ending on or after it or with unset end, latest start first. Return its type if a row exists. Otherwise return the employee default shift or null.

**Conditions**

- The employee exists as an input and both read checks pass.

**Steps**

1. Return null for a missing or unreadable employee or without general Shift Assignment read permission.
2. Parse the requested date, defaulting to today.
3. Select at most one submitted Active assignment starting by that date and ending on or after it or with unset end, latest start first.
4. Return its type if a row exists. Otherwise return the employee default shift or null.

**Edge cases**

- The browser forms send an extra `consider_default_shift` argument, which this method does not accept; the default shift fallback always applies.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [attendance.py L484–520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L484-L520) `get_employee_shift`; [attendance.js L47–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.js#L47-L52) `<module>`

---

<a id="h-attend-040"></a>

### H-ATTEND-040 · Request eligibility and validation order

`validation` · trigger `validate` · applies to Attendance Request · confidence high

Check employee status, then date order and available employment bounds with future starts allowed. Limit the inclusive period to 366 days. Next resolve shifts, validate the half day, reject overlapping requests and check that some attendance can change.

**Conditions**

- A request is validated.

**Steps**

1. Check employee status, then date order and available employment bounds with future starts allowed.
2. Limit the inclusive period to 366 days.
3. Next resolve shifts, validate the half day, reject overlapping requests and check that some attendance can change.

**Refused when**

- Inactive employees cannot make requests.
- A reversed range is refused as incorrectly ordered.
- A start before a known joining date is refused as too early.
- An end beyond a known relieving date is refused as too late.
- A longer range is refused with the dates and maximum duration.

**Evidence** [attendance_request.py L21–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L21-L28) `AttendanceRequest.validate`; [utils.py L191–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L191-L212) `validate_dates`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-attend-041"></a>

### H-ATTEND-041 · Require a half-day date

`validation` · trigger `validate` · applies to Attendance Request · confidence high

Only when the request is flagged for a half day, require its half-day date and compare parsed dates inclusively against the request boundaries. Otherwise skip both checks.

**Conditions**

- The half-day flag is set.

**Refused when**

- A missing date triggers a mandatory-field failure naming the field.
- An out-of-range date must be moved inside the period.

**Evidence** [attendance_request.py L30–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L30-L40) `AttendanceRequest.validate_half_day`

**Tests cited** `TestAttendanceRequest.test_half_day_request_requires_half_day_date`

---

<a id="h-attend-042"></a>

### H-ATTEND-042 · Daily candidates for historical requests

`defaulting` · trigger `called-by:AttendanceRequest.validate_shifts or AttendanceRequest.onload` · applies to Attendance Request · confidence high

Fetch all submitted assignments for the employee starting by the request end and ending no earlier than its start or without an end. For each inclusive day skip holidays unless included and skip blocking leave. Keep covering types that are Active or ended strictly before today, falling back to the employee default then an empty set. Separately allow explicit selection of the default and every type covering any retained day, including stopped assignments.

**Conditions**

- A date is inside the request and passes holiday and leave checks.

**Steps**

1. Fetch all submitted assignments for the employee starting by the request end and ending no earlier than its start or without an end.
2. For each inclusive day skip holidays unless included and skip blocking leave.
3. Keep covering types that are Active or ended strictly before today, falling back to the employee default then an empty set.
4. Separately allow explicit selection of the default and every type covering any retained day, including stopped assignments.

**Refused when**

- When `include_holidays` is off and no holiday list can be resolved for the employee or company on a requested date, the holiday check refuses with a request to assign a holiday list.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [attendance_request.py L105–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L105-L149) `AttendanceRequest.get_shifts_by_date`; [employee.py L460–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L460-L463) `is_holiday`; [holiday_list.py L270–273](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L270-L273) `get_holiday_list_for_employee`; [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`

**Tests cited** `TestAttendanceRequest.test_expired_shift_assignment_is_auto_fetched`, `TestAttendanceRequest.test_open_ended_shift_assignment_is_auto_fetched`, `TestAttendanceRequest.test_default_shift_is_auto_fetched`, `TestAttendanceRequest.test_shift_change_within_request_period`

---

<a id="h-attend-043"></a>

### H-ATTEND-043 · Infer a common request shift

`defaulting` · trigger `validate` · applies to Attendance Request · confidence high

For an empty request shift intersect all nonempty daily sets under [H-ATTEND-042](/kb/rules/h-attend-1/#h-attend-042) and sort the result. No populated sets or an empty intersection leaves the field blank. A unique type fills it automatically.

**Conditions**

- The request has no shift.

**Refused when**

- Several common types require the requester to select one.

**Evidence** [attendance_request.py L64–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L64-L77) `AttendanceRequest.validate_shifts`; [attendance_request.py L100–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L100-L103) `AttendanceRequest.get_active_shifts`

**Tests cited** `TestAttendanceRequest.test_expired_shift_assignment_is_auto_fetched`, `TestAttendanceRequest.test_open_ended_shift_assignment_is_auto_fetched`, `TestAttendanceRequest.test_default_shift_is_auto_fetched`, `TestAttendanceRequest.test_shift_change_within_request_period`

---

<a id="h-attend-044"></a>

### H-ATTEND-044 · Check a specified request shift

`validation` · trigger `validate` · applies to Attendance Request · confidence high

An explicitly selected type in the period's allowed set passes. If there are no allowed types, accept it and warn only in draft that submission will use that type. Otherwise reject the selection.

**Conditions**

- The supplied shift is outside the allowed set in [H-ATTEND-042](/kb/rules/h-attend-1/#h-attend-042).

**Refused when**

- If alternatives exist, identify the employee and invalid shift and suggest allowed types in sorted order.

**Evidence** [attendance_request.py L78–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L78-L84) `AttendanceRequest.validate_shifts`; [attendance_request.py L86–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L86-L98) `AttendanceRequest.get_unassigned_shift_message`

**Tests cited** `TestAttendanceRequest.test_shift_not_assigned_to_employee`

---

<a id="h-attend-045"></a>

### H-ATTEND-045 · Recheck saved request assignments

`state` · trigger `onload` · applies to Attendance Request · confidence high

On loading a draft with a shift, recompute the allowed set. If that type has become unavailable, supply a `shift_warning` with the unassigned explanation and red severity if alternatives exist or orange otherwise. Other loads produce no warning. The warning identifies employee and type, offering sorted alternatives or explaining that submission uses the chosen type when there are none.

**Conditions**

- Document status is 0 and a selected shift is outside the recomputed allowed set.

**Edge cases**

- Recomputing the allowed set runs the daily holiday check, so loading such a draft can fail when no holiday list resolves ([H-ATTEND-042](/kb/rules/h-attend-1/#h-attend-042)).

**Evidence** [attendance_request.py L184–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L184-L199) `AttendanceRequest.onload`; [attendance_request.py L86–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L86-L98) `AttendanceRequest.get_unassigned_shift_message`

---

<a id="h-attend-046"></a>

### H-ATTEND-046 · Prevent intersecting attendance requests

`validation` · trigger `validate` · applies to Attendance Request · confidence high

Set a temporary new-request name when unnamed. Find another request for the employee with document status below 2 and inclusive intersecting dates. When the current shift is populated require the same shift, otherwise consider all shifts. Use the first result without explicit sorting.

**Conditions**

- Another noncancelled request overlaps and matches the optional shift restriction.

**Refused when**

- Raise `OverlappingAttendanceRequestError` naming the employee and linking the conflicting request.

**Edge cases**

- When the request being validated has a shift, another request with a blank shift does not match the equality restriction and is not reported as overlapping.

**Evidence** [attendance_request.py L151–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L151-L174) `AttendanceRequest.validate_request_overlap`; [attendance_request.py L176–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L176-L182) `AttendanceRequest.throw_overlap_error`

**Tests cited** `TestAttendanceRequest.test_attendance_request_overlap`, `TestAttendanceRequest.test_overlap_with_different_shifts`

---

<a id="h-attend-047"></a>

### H-ATTEND-047 · Leave that blocks a correction

`validation` · trigger `called-by:AttendanceRequest.get_shifts_by_date, should_mark_attendance or get_attendance_warnings` · applies to Attendance Request · confidence high

Fetch all submitted Approved leave applications covering the employee and date inclusively. On the request's designated half day only, remove a single matching flagged half-day leave if exactly one has that half-day date. Return the first remaining name without explicit ordering or null, so two matching halves or a full day still block correction.

**Conditions**

- The employee has covering approved submitted leave.
- Removal needs both request half-day fields, matching dates and exactly one matching half leave.

**Steps**

1. Fetch all submitted Approved leave applications covering the employee and date inclusively.
2. On the request's designated half day only, remove a single matching flagged half-day leave if exactly one has that half-day date.
3. Return the first remaining name without explicit ordering or null, so two matching halves or a full day still block correction.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [attendance_request.py L305–330](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L305-L330) `AttendanceRequest.has_leave_record`

**Tests cited** `TestAttendanceRequest.test_half_day_absent_half_to_present`, `TestAttendanceRequest.test_half_day_request_on_full_leave_day`, `TestAttendanceRequest.test_half_day_request_on_two_half_day_leaves`

---

<a id="h-attend-048"></a>

### H-ATTEND-048 · Find an existing mark to correct

`report` · trigger `called-by:AttendanceRequest.create_or_update_attendance, status_unchanged or get_attendance_warnings` · applies to Attendance Request · confidence high

Look for at most one noncancelled attendance, draft or submitted, for the employee and day with no shift or, when the request specifies one, that same shift. Load the matching document or return null. The query gives no ordering of its own, so the default list order of Attendance (`creation`, newest first) decides between several matches, with no preference for shifted or unshifted rows.

**Conditions**

- A day is evaluated for preview or submission.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [attendance_request.py L332–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L332-L349) `AttendanceRequest.get_attendance_doc`; [attendance.json L326–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L326-L327) `<module>`

**Tests cited** `TestAttendanceRequest.test_overwrite_attendance_without_shift`

---

<a id="h-attend-049"></a>

### H-ATTEND-049 · Status requested for the day

`defaulting` · trigger `called-by:AttendanceRequest.create_or_update_attendance or status_unchanged` · applies to Attendance Request · confidence high

Return Half Day on the designated date when the half-day flag is set. Otherwise return Work From Home for that reason and Present for every other reason.

**Conditions**

- Half-day date equality overrides the work-from-home reason.

**Evidence** [attendance_request.py L351–357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L351-L357) `AttendanceRequest.get_attendance_status`

**Tests cited** `TestAttendanceRequest.test_on_duty_attendance_request`, `TestAttendanceRequest.test_work_from_home_attendance_request`, `TestAttendanceRequest.test_half_day_status_change`

---

<a id="h-attend-050"></a>

### H-ATTEND-050 · Detect a meaningful correction

`validation` · trigger `called-by:AttendanceRequest.get_attendance_warnings` · applies to Attendance Request · confidence high

An existing mark with the requested main status normally counts as unchanged. Treat it as changeable when both statuses are Half Day, the request is flagged half day and the other half is Absent. Missing or differently marked attendance also counts as changeable.

**Conditions**

- A matching mark exists with equal status and the absent-half exception does not apply.

**Evidence** [attendance_request.py L359–366](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L359-L366) `AttendanceRequest.status_unchanged`

**Tests cited** `TestAttendanceRequest.test_half_day_absent_half_to_present`

---

<a id="h-attend-051"></a>

### H-ATTEND-051 · Preview corrections

`report` · trigger `api:hrms.hr.doctype.attendance_request.attendance_request.AttendanceRequest.get_attendance_warnings` · applies to Attendance Request · confidence high

Enforce the 366 day inclusive maximum, then visit each date from start through end. Emit only the first applicable warning per day, skipping excluded holidays, blocking leave or unchanged attendance in that order. Otherwise warn of overwrite with the record identifier when attendance exists. New marks have no warning. Each warning identifies the date, reason and action.

**Conditions**

- The request passes the duration limit.
- Holiday skipping requires `include_holidays` to be false.

**Steps**

1. Enforce the 366 day inclusive maximum, then visit each date from start through end.
2. Emit only the first applicable warning per day, skipping excluded holidays, blocking leave or unchanged attendance in that order.
3. Otherwise warn of overwrite with the record identifier when attendance exists.
4. New marks have no warning.
5. Each warning identifies the date, reason and action.

**Refused when**

- An excessive range is refused with dates and the duration limit.

**Evidence** [attendance_request.py L380–407](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L380-L407) `AttendanceRequest.get_attendance_warnings`; [utils.py L205–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L205-L212) `validate_date_range_length`

**Tests cited** `TestAttendanceRequest.test_overwrite_attendance`, `TestAttendanceRequest.test_skip_attendance_on_holiday`, `TestAttendanceRequest.test_skip_attendance_on_leave`, `TestAttendanceRequest.test_validate_no_attendance_to_create`, `TestAttendanceRequest.test_half_day_request_on_full_leave_day`, `TestAttendanceRequest.test_half_day_request_on_two_half_day_leaves`

---

<a id="h-attend-052"></a>

### H-ATTEND-052 · Require some effective change

`validation` · trigger `validate` · applies to Attendance Request · confidence high

Count days inclusively. When the number of warnings equals this count and none proposes Overwrite, stop validation. Any new mark or overwrite allows the request to proceed.

**Conditions**

- Every day has a warning and no warning calls for overwrite.

**Refused when**

- The failure presents a table showing the date, reason and action for every skipped day.

**Evidence** [attendance_request.py L42–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L42-L62) `AttendanceRequest.validate_no_attendance_to_create`

**Tests cited** `TestAttendanceRequest.test_validate_no_attendance_to_create`

---

<a id="h-attend-053"></a>

### H-ATTEND-053 · Submit eligible request dates

`state` · trigger `on_submit` · applies to Attendance Request, Attendance · confidence high

Visit the inclusive range chronologically. Unless holidays are included, check the list resolved for that date under [H-ATTEND-006](/kb/rules/h-attend-1/#h-attend-006) for any holiday including weekly days off. Announce and skip such dates first. Next announce and skip leave under [H-ATTEND-047](/kb/rules/h-attend-1/#h-attend-047). Process the remaining dates individually.

**Conditions**

- Submission requires a date inside the period.
- The day passes both exclusion checks before a write.

**Steps**

1. Visit the inclusive range chronologically.
2. Unless holidays are included, check the list resolved for that date under [H-ATTEND-006](/kb/rules/h-attend-1/#h-attend-006) for any holiday including weekly days off.
3. Announce and skip such dates first.
4. Next announce and skip leave under [H-ATTEND-047](/kb/rules/h-attend-1/#h-attend-047).
5. Process the remaining dates individually.

**Refused when**

- A required holiday check without a resolvable list requests a holiday assignment.

**Edge cases**

- An error raised while inserting or submitting the mark for one date, for example an overlapping shift conflict, is not caught, so the whole request submission fails.

**Evidence** [attendance_request.py L201–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L201-L202) `AttendanceRequest.on_submit`; [attendance_request.py L213–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L213-L218) `AttendanceRequest.create_attendance_records`; [attendance_request.py L284–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L284-L303) `AttendanceRequest.should_mark_attendance`; [employee.py L449–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L449-L474) `is_holiday`; [holiday_list.py L270–273](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L270-L273) `<module>`; [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`

**Tests cited** `TestAttendanceRequest.test_skip_attendance_on_holiday`, `TestAttendanceRequest.test_skip_attendance_on_leave`, `TestAttendanceRequest.test_include_holidays_check`

---

<a id="h-attend-054"></a>

### H-ATTEND-054 · Overwrite the main attendance status

`state` · trigger `on_submit` · applies to Attendance Request, Attendance · confidence high

For a matching mark with a different status, directly set the new status and request link. Supply the request shift only when the mark lacks one. For a change to Half Day also write Absent for the other half, otherwise leave that field untouched. Add an informational comment describing the change and show the date and linked attendance with old and new status.

**Conditions**

- An eligible date has matching attendance under [H-ATTEND-048](/kb/rules/h-attend-1/#h-attend-048) and its status differs.

**Steps**

1. For a matching mark with a different status, directly set the new status and request link.
2. Supply the request shift only when the mark lacks one.
3. For a change to Half Day also write Absent for the other half, otherwise leave that field untouched.
4. Add an informational comment describing the change and show the date and linked attendance with old and new status.

**Edge cases**

- A matching draft attendance is changed in the same way and stays a draft. The direct write runs no attendance validation and checks no write permission on the attendance.

**Evidence** [attendance_request.py L220–251](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L220-L251) `AttendanceRequest.create_or_update_attendance`

**Tests cited** `TestAttendanceRequest.test_overwrite_attendance`, `TestAttendanceRequest.test_half_day_status_change_when_existing_attendance_is_updated`, `TestAttendanceRequest.test_overwrite_attendance_without_shift`

---

<a id="h-attend-055"></a>

### H-ATTEND-055 · Restore the other half

`state` · trigger `on_submit` · applies to Attendance Request, Attendance · confidence high

If existing and requested status are both Half Day, the request is flagged half day and the other half is Absent, directly change that half to Present and link the request. Supply a requested shift only if missing. Comment on the change and notify the user with date and record link. Other equal statuses cause no write.

**Conditions**

- The eligible matching mark already has Half Day status, the request is for a half day and its other half is absent.

**Steps**

1. If existing and requested status are both Half Day, the request is flagged half day and the other half is Absent, directly change that half to Present and link the request.
2. Supply a requested shift only if missing.
3. Comment on the change and notify the user with date and record link.
4. Other equal statuses cause no write.

**Edge cases**

- `modify_half_day_status` is not changed by this update.

**Evidence** [attendance_request.py L224–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L224-L229) `AttendanceRequest.create_or_update_attendance`; [attendance_request.py L252–270](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L252-L270) `AttendanceRequest.create_or_update_attendance`; [attendance.py L200–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L200-L201) `Attendance.check_leave_record`

**Tests cited** `TestAttendanceRequest.test_half_day_absent_half_to_present`, `TestAttendanceRequest.test_half_day_with_shift_auto_absent`

---

<a id="h-attend-056"></a>

### H-ATTEND-056 · Insert request attendance

`state` · trigger `on_submit` · applies to Attendance Request, Attendance · confidence high

If an eligible day has no matching mark, create attendance with request employee, day, shift, company, request link and computed status. Set the other half to Absent for Half Day and null otherwise. Insert bypassing permission checks and submit.

**Conditions**

- No matching attendance exists for the eligible date.

**Steps**

1. If an eligible day has no matching mark, create attendance with request employee, day, shift, company, request link and computed status.
2. Set the other half to Absent for Half Day and null otherwise.
3. Insert bypassing permission checks and submit.

**Edge cases**

- The attendance validation can replace the computed status with On Leave or Half Day when an approved leave covers the day ([H-ATTEND-025](/kb/rules/h-attend-1/#h-attend-025)).

**Evidence** [attendance_request.py L220–224](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L220-L224) `AttendanceRequest.create_or_update_attendance`; [attendance_request.py L271–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L271-L282) `AttendanceRequest.create_or_update_attendance`

**Tests cited** `TestAttendanceRequest.test_on_duty_attendance_request`, `TestAttendanceRequest.test_work_from_home_attendance_request`, `TestAttendanceRequest.test_half_day_status_change`

---

<a id="h-attend-057"></a>

### H-ATTEND-057 · Cancel linked attendance

`state` · trigger `on_cancel` · applies to Attendance Request, Attendance · confidence high

Cancel every submitted attendance referencing this request and employee, including records linked during an overwrite. Leave other rows untouched. No prior status is restored.

**Conditions**

- The request is cancelled and matching submitted records exist.

**Edge cases**

- Each cancellation is an ordinary document cancel without a permission bypass, so it also unlinks check-ins ([H-ATTEND-028](/kb/rules/h-attend-1/#h-attend-028)), and a failure on one record stops the cancellation of the request.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [attendance_request.py L204–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L204-L211) `AttendanceRequest.on_cancel`

**Tests cited** `TestAttendanceRequest.test_on_duty_attendance_request`, `TestAttendanceRequest.test_work_from_home_attendance_request`

---

<a id="h-attend-058"></a>

### H-ATTEND-058 · Refresh request lists

`integration` · trigger `on_update/after_delete` · applies to Attendance Request · confidence high

Following update or deletion request after-commit refreshes for the employee's personal attendance requests and the session user's team requests. Use the cached employee user, falling back to the session user.

**Evidence** [attendance_request.py L368–369](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L368-L369) `AttendanceRequest.on_update`; [attendance_request.py L371–372](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L371-L372) `AttendanceRequest.after_delete`; [attendance_request.py L374–377](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L374-L377) `AttendanceRequest.publish_update`; [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`

---

<a id="h-attend-059"></a>

### H-ATTEND-059 · Build attendance tool groups

`report` · trigger `api:hrms.hr.doctype.employee_attendance_tool.employee_attendance_tool.get_employees` · applies to Employee Attendance Tool · confidence high

List visible Active employees joined by the date, filtering by any truthy department, branch, company, employment type, designation or grade. Independently list visible submitted marks for that date with `modify_half_day_status` off, including status, shift and leave type, and list employees with that flag on and leave type populated separately. Order each list by employee name. Return both attendance lists and the candidate employees absent from both, optionally narrowing only this last group by shift.

**Conditions**

- The date is supplied.
- Employee attributes constrain only the initial employee list.

**Steps**

1. List visible Active employees joined by the date, filtering by any truthy department, branch, company, employment type, designation or grade.
2. Independently list visible submitted marks for that date with `modify_half_day_status` off, including status, shift and leave type, and list employees with that flag on and leave type populated separately.
3. Order each list by employee name.
4. Return both attendance lists and the candidate employees absent from both, optionally narrowing only this last group by shift.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [employee_attendance_tool.py L65–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L65-L126) `get_employees`; [employee_attendance_tool.py L129–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L129-L137) `_get_unmarked_attendance`

**Tests cited** `TestEmployeeAttendanceTool.test_get_employee_attendance`, `TestEmployeeAttendanceTool.test_get_employees_for_half_day_attendance`

---

<a id="h-attend-060"></a>

### H-ATTEND-060 · Narrow unmarked employees by shift

`report` · trigger `api:hrms.hr.doctype.employee_attendance_tool.employee_attendance_tool.get_employees` · applies to Employee Attendance Tool · confidence high

With `filter_by_shift` enabled, retain unmarked employees in the union of visible employees with that default and visible assignments of that type starting by the date. Deduplicate membership and preserve candidate order. The assignment lookup does not test end, status or document state.

**Conditions**

- The tool's shift filter is enabled.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [employee_attendance_tool.py L117–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L117-L126) `get_employees`; [employee_attendance_tool.py L140–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L140-L168) `_get_unmarked_attendance_with_shift`

**Tests cited** `TestEmployeeAttendanceTool.test_get_unmarked_attendance_with_shift`

---

<a id="h-attend-061"></a>

### H-ATTEND-061 · Mark selected employees

`state` · trigger `api:hrms.hr.doctype.employee_attendance_tool.employee_attendance_tool.mark_employee_attendance` · applies to Employee Attendance Tool, Attendance · confidence high

On POST decode a textual employee list as JSON. For a nonempty list require Attendance create and apply [H-ATTEND-033](/kb/rules/h-attend-1/#h-attend-033) and [H-ATTEND-034](/kb/rules/h-attend-1/#h-attend-034) before looping over the original entries. Insert and submit each employee's mark with parsed date, status, late and early flags and shift. Reset the supplied leave type to null before its conditional check, so even On Leave receives no input leave type.

**Conditions**

- The main list has entries and the caller passes creation and employee checks.

**Steps**

1. On POST decode a textual employee list as JSON.
2. For a nonempty list require Attendance create and apply [H-ATTEND-033](/kb/rules/h-attend-1/#h-attend-033) and [H-ATTEND-034](/kb/rules/h-attend-1/#h-attend-034) before looping over the original entries.
3. Insert and submit each employee's mark with parsed date, status, late and early flags and shift.
4. Reset the supplied leave type to null before its conditional check, so even On Leave receives no input leave type.

**Refused when**

- Missing creation access blocks marking.
- Employees outside visibility or supplied company scope block the batch.

**Edge cases**

- The loop that inserts and submits marks handles no errors, so an exception for one employee propagates to the caller instead of skipping that employee, unlike bulk marking from the list view.

**Evidence** [employee_attendance_tool.py L179–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L179-L218) `mark_employee_attendance`

**Tests cited** `TestEmployeeAttendanceTool.test_mark_employee_attendance`

---

<a id="h-attend-062"></a>

### H-ATTEND-062 · Authorize other-half edits

`permission` · trigger `api:hrms.hr.doctype.employee_attendance_tool.employee_attendance_tool.mark_employee_attendance` · applies to Employee Attendance Tool · confidence high

When `mark_half_day` is truthy, the attendance tool runs its other-half phase after the full-day marks of the same request. It requires general Attendance write permission, decodes a textual `half_day_employee_list` as JSON and validates employee access: every entry must be a non-empty string, every distinct employee must be visible to the caller in a permission-aware Employee list, and, when `company` is supplied, must belong to it; an empty list skips these checks. It then reads, through the permission-aware list and without a row limit, all submitted Attendance rows of those employees whose `attendance_date` equals the supplied date as given, whatever their status, shift or edit flag. An empty result ends the request silently; otherwise write permission is checked on every row, rebuilt from its `name`, `owner`, `docstatus` and every Attendance link field that is not flagged `ignore_user_permissions` (so a flagged link field such as `amended_from` is left out of the row that is checked), before any row of this phase is changed.

**Conditions**

- The other-half option is enabled.
- Every selected row must permit writing.

**Steps**

1. Require Attendance write permission.
2. Decode the half-day employee list and validate employee access and company.
3. Read the submitted rows for those employees and the date.
4. Stop if there are none.
5. Check write permission on each row before the update.

**Refused when**

- A missing general write permission or a missing write permission on any one selected row stops the phase.
- An entry that is not a non-empty string is refused.
- An employee the caller cannot see is refused with a permission error naming the employees.
- With a company supplied, an employee of another company is refused.

**Edge cases**

- The submitted-row query does not require the status to be Half Day, so any submitted mark of a listed employee on that date is selected.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [employee_attendance_tool.py L219–243](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L219-L243) `mark_employee_attendance`; [employee_attendance_tool.py L171–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L171-L176) `get_permission_check_fields`; [attendance.py L350–376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L350-L376) `validate_employee_access`; [attendance.json L171–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L171-L180) `<module>`

**Tests cited** `TestEmployeeAttendanceTool.test_update_half_day_attendance`

---

<a id="h-attend-063"></a>

### H-ATTEND-063 · Close all selected other halves

`state` · trigger `api:hrms.hr.doctype.employee_attendance_tool.employee_attendance_tool.mark_employee_attendance` · applies to Employee Attendance Tool, Attendance · confidence high

Once [H-ATTEND-062](/kb/rules/h-attend-1/#h-attend-062) has authorised the rows, one direct database update by name sets `half_day_status` to the supplied value and `shift` to the supplied value, sets `late_entry` and `early_exit` to the supplied value or 0 when falsy, and sets `modify_half_day_status` to 0 on all of them together. The main status, leave type and leave application are left unchanged. Because the update bypasses document saving, no Attendance validation or document event runs and the modification stamp is not touched.

**Conditions**

- Other-half marking is enabled, matching submitted rows exist and all write checks pass.

**Refused when**

- A row-specific permission refusal prevents the update.

**Edge cases**

- An omitted `shift` or `half_day_status` (both default to none) overwrites the stored value with an empty value on every selected row.
- The supplied `half_day_status` is not checked against its allowed values in this function.

**Evidence** [employee_attendance_tool.py L226–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L226-L249) `mark_employee_attendance`; [employee_attendance_tool.py L179–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L179-L192) `mark_employee_attendance`

**Tests cited** `TestEmployeeAttendanceTool.test_update_half_day_attendance`

---

<a id="h-attend-064"></a>

### H-ATTEND-064 · Prepare check-in validation

`validation` · trigger `before_validate` · applies to Employee Checkin · confidence high

Before validation the check-in `time` is parsed to a datetime (a missing value becomes the current server time) and its fraction of a second is removed. Validation then, in this order, refuses an employee whose status is Inactive, checks for a duplicate log ([H-ATTEND-065](/kb/rules/h-attend-1/#h-attend-065)), checks a change of time on a linked log ([H-ATTEND-066](/kb/rules/h-attend-1/#h-attend-066)), resolves the shift ([H-ATTEND-068](/kb/rules/h-attend-1/#h-attend-068) to [H-ATTEND-070](/kb/rules/h-attend-1/#h-attend-070)), sets the map geometry ([H-ATTEND-067](/kb/rules/h-attend-1/#h-attend-067)) and enforces the location rule ([H-ATTEND-071](/kb/rules/h-attend-1/#h-attend-071), [H-ATTEND-072](/kb/rules/h-attend-1/#h-attend-072)). Only the status Inactive is refused by this employee check.

**Conditions**

- The check-in is validated.

**Steps**

1. Parse `time` and drop microseconds.
2. Refuse an Inactive employee.
3. Check duplicates, then time change, then shift, then map data, then location.

**Refused when**

- A supplied inactive employee is refused as ineligible for transactions.

**Porting notes**

- The truncation runs in `before_validate`, which the framework also runs on a save that sets `ignore_validate` ([H-ATTEND-335](/kb/rules/h-attend-3/#h-attend-335)); the other checks are then skipped.

**Evidence** [employee_checkin.py L25–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L25-L26) `EmployeeCheckin.before_validate`; [employee_checkin.py L28–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L28-L34) `EmployeeCheckin.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`; [data.py L165–169](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L165-L169) `get_datetime`

---

<a id="h-attend-065"></a>

### H-ATTEND-065 · Duplicate punch identity

`validation` · trigger `validate` · applies to Employee Checkin · confidence medium

A check-in is refused when another Employee Checkin with a different name has the same `employee`, the same `time` (already cut to whole seconds) and the same `log_type`. An IN and an OUT punch at the same instant can therefore coexist. No other attribute, such as the device, the linked attendance or the skip flag, is compared.

**Conditions**

- Another check-in matches all three values.

**Refused when**

- A duplicate is refused with a link to the existing check-in.

**Edge cases**

- A punch whose `log_type` is null searches only for records whose `log_type` is null, because the query engine turns an equality with a missing value into an is-null test.

**Open questions**

- Whether a direction left blank is stored as null or as an empty string on the deployed database, which decides whether two blank punches from different entry paths match each other.

**Evidence** [employee_checkin.py L36–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L36-L50) `EmployeeCheckin.validate_duplicate_log`; [query.py L767–784](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L767-L784) `<module>`

---

<a id="h-attend-066"></a>

### H-ATTEND-066 · Freeze linked timestamps

`validation` · trigger `validate` · applies to Employee Checkin · confidence high

A check-in that carries a linked `attendance` is refused when its `time` differs from the previously stored value. The comparison parses the current value to a datetime before comparing. A check-in without a linked attendance is not restricted.

**Conditions**

- Attendance is linked and time changed.

**Refused when**

- A time change (or an insert with `attendance` set) is refused and the user is told to cancel the linked attendance first.

**Edge cases**

- The change test reports a change when there is no previous version, so inserting a new check-in that already has `attendance` filled in is refused as well.

**Evidence** [employee_checkin.py L52–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L52-L59) `EmployeeCheckin.validate_time_change`; [document.py L954–973](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L954-L973) `Document.has_value_changed`; [document.py L1765–1772](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1765-L1772) `Document.load_doc_before_save`

**Tests cited** `TestEmployeeCheckin.test_validate_time_change`

---

<a id="h-attend-067"></a>

### H-ATTEND-067 · Populate check-in map geometry

`defaulting` · trigger `validate; api:hrms.hr.doctype.employee_checkin.employee_checkin.EmployeeCheckin.set_geolocation (location button on the form, H-ATTEND-198)` · applies to Employee Checkin · confidence high

If tracking and both coordinates are truthy, serialize a geographic feature collection containing one point with empty properties and longitude before latitude. Otherwise leave the geometry untouched, including when either coordinate is zero.

**Conditions**

- Tracking is enabled and both coordinates are truthy.

**Settings**

- HR Settings `allow_geolocation_tracking` defaults off and gates geometry creation.

**Evidence** [employee_checkin.py L62–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L62-L63) `EmployeeCheckin.set_geolocation`; [utils.py L1034–1052](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1034-L1052) `set_geolocation_from_coordinates`; [hr_settings.json L295–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L295-L300) `<module>`; [employee_checkin.py L28–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L28-L34) `EmployeeCheckin.validate`

**Tests cited** `TestEmployeeCheckin.test_geolocation_tracking`

---

<a id="h-attend-068"></a>

### H-ATTEND-068 · Classify an off-shift punch

`state` · trigger `api:hrms.hr.doctype.employee_checkin.employee_checkin.EmployeeCheckin.fetch_shift` · applies to Employee Checkin · confidence high

Resolve actual shift bounds at the employee's timestamp with default shifts enabled. If none qualifies, clear shift and set `offshift` to 1 even for linked attendance. This branch leaves stored timings and overtime type untouched.

**Conditions**

- No shift covers the timestamp.

**Evidence** [employee_checkin.py L65–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L65-L74) `EmployeeCheckin.fetch_shift`

**Tests cited** `TestEmployeeCheckin.test_fetch_shift`, `TestEmployeeCheckin.test_fetch_shift_based_on_default_shift`, `TestEmployeeCheckin.test_if_logs_are_marked_invalid`

---

<a id="h-attend-069"></a>

### H-ATTEND-069 · Require direction in strict mode

`validation` · trigger `validate; api:hrms.hr.doctype.employee_checkin.employee_checkin.EmployeeCheckin.fetch_shift; called-by:bulk_fetch_shift` · applies to Employee Checkin · confidence high

After a shift resolves, the punch is to be refused when that shift type interprets punches strictly by log type, the check-in has no `log_type` and `skip_auto_attendance` is false. The test comes before the linked-attendance guard, so it would also apply to a linked log. With the shift lookup as written this refusal never fires, because the looked-up shift type does not carry the interpretation setting ([H-ATTEND-330](/kb/rules/h-attend-3/#h-attend-330)).

**Conditions**

- The shift uses strict log types, the direction is missing and `skip_auto_attendance` is false.

**Settings**

- Shift Type `determine_check_in_and_check_out` selects explicit or alternating directions.

**Refused when**

- Reject the punch and identify the shift requiring direction.

**Porting notes**

- A re-implementation has to decide whether to reproduce the observed behaviour (no refusal) or the evidently intended one.

**Evidence** [employee_checkin.py L76–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L76-L86) `EmployeeCheckin.fetch_shift`; [employee_checkin.py L28–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L28-L34) `EmployeeCheckin.validate`

---

<a id="h-attend-070"></a>

### H-ATTEND-070 · Snapshot shift timings

`state` · trigger `api:hrms.hr.doctype.employee_checkin.employee_checkin.EmployeeCheckin.fetch_shift` · applies to Employee Checkin · confidence high

When a shift resolves and the check-in has no linked `attendance`, set `offshift` to 0 and copy onto the check-in the shift type name (`shift`), the buffered start and end (`shift_actual_start`, `shift_actual_end`), the nominal start and end (`shift_start`, `shift_end`) and the resolved `overtime_type`, or null. A linked check-in keeps its existing values. For a shift found through a Shift Assignment the overtime type is the assignment's `overtime_type` (null when the assignment has none, even if the shift type has one); for the employee's default shift it is the shift type's `overtime_type`. The shift type's overtime permission is not consulted here.

**Conditions**

- A shift resolves, the direction check passes and attendance is unset.

**Evidence** [employee_checkin.py L87–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L87-L94) `EmployeeCheckin.fetch_shift`; [shift_assignment.py L283–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L283-L291) `get_valid_shifts_for_time`; [shift_assignment.py L629–641](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L629-L641) `get_shift_details`; [shift_assignment.py L456–459](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L456-L459) `get_employee_shift`

**Tests cited** `TestEmployeeCheckin.test_fetch_shift_for_assignment_with_end_date`, `TestEmployeeCheckin.test_shift_start_and_end_timings`, `TestEmployeeCheckin.test_if_logs_are_marked_valid_again`

---

<a id="h-attend-071"></a>

### H-ATTEND-071 · Find applicable check-in locations

`validation` · trigger `validate` · applies to Employee Checkin · confidence high

Skip location validation with tracking off. Otherwise reject only when both latitude and longitude are falsy, even before looking for assignments. Find all Active submitted assignments matching employee and shift with location populated, start at or before the timestamp and end unset or at or after it. Without a match stop. For datetime inputs compare calendar dates as in [H-ATTEND-332](/kb/rules/h-attend-3/#h-attend-332).

**Conditions**

- Tracking is enabled.
- At least one coordinate must be truthy before searching.

**Steps**

1. Skip location validation with tracking off.
2. Otherwise reject only when both latitude and longitude are falsy, even before looking for assignments.
3. Find all Active submitted assignments matching employee and shift with location populated, start at or before the timestamp and end unset or at or after it.
4. Without a match stop.
5. For datetime inputs compare calendar dates as in [H-ATTEND-332](/kb/rules/h-attend-3/#h-attend-332).

**Settings**

- HR Settings `allow_geolocation_tracking` defaults off and enables the location check.

**Refused when**

- When neither coordinate is truthy the user is asked for latitude and longitude.

**Edge cases**

- An off-shift punch has no `shift`, so the search on `shift_type` cannot match and no radius is enforced, although coordinates are still required while tracking is on.
- A punch resolved to the default shift without a matching Shift Assignment is not restricted.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [employee_checkin.py L96–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L96-L117) `EmployeeCheckin.validate_distance_from_shift_location`; [hr_settings.json L295–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L295-L300) `<module>`

**Tests cited** `TestEmployeeCheckin.test_geofencing`

---

<a id="h-attend-072"></a>

### H-ATTEND-072 · Check the location radius

`calculation` · trigger `validate` · applies to Employee Checkin · confidence high

Among the matching assignments of [H-ATTEND-071](/kb/rules/h-attend-1/#h-attend-071) only the first is used, in the default list order of Shift Assignment, which is newest creation first. Its Shift Location supplies `checkin_radius`, latitude and longitude. A radius of 0 or less disables the check. Otherwise the great-circle distance in metres between the location and the punch is computed without rounding, and the punch is refused only when the distance is strictly greater than the radius.

**Conditions**

- Tracking passes [H-ATTEND-071](/kb/rules/h-attend-1/#h-attend-071), a location exists and its radius is positive.

**Refused when**

- A greater distance raises `CheckinRadiusExceededError` giving the allowed meters.

**Edge cases**

- Other matching assignments with other locations are ignored, even if the punch is inside one of them.
- Only one of latitude and longitude needs to be truthy to pass the presence test of [H-ATTEND-071](/kb/rules/h-attend-1/#h-attend-071); the distance formula then receives the other value as it is, with no default in this code.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Formula**

For latitudes A and B and longitude difference D in radians, distance = 2 × 6371 × 1000 × asin(√((1 − cos(B − A) + cos(A) cos(B) (1 − cos(D))) / 2)). Radians = degrees × π / 180.

**Evidence** [employee_checkin.py L116–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L116-L130) `EmployeeCheckin.validate_distance_from_shift_location`; [utils.py L1056–1063](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1056-L1063) `get_distance_between_coordinates`; [shift_assignment.json L197–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L197-L198) `<module>`

**Tests cited** `TestEmployeeCheckin.test_geofencing`

---

<a id="h-attend-073"></a>

### H-ATTEND-073 · Identify a device employee

`validation` · trigger `api:hrms.hr.doctype.employee_checkin.employee_checkin.add_log_based_on_employee_field` · applies to Employee Checkin · confidence high

POST requires a truthy employee lookup value and timestamp. Default to `attendance_device_id` and also permit `name` or `employee`. Fetch identifiers, employee name and lookup field by exact equality and take the first match without explicit ordering.

**Conditions**

- The timestamp and value are present and the lookup field is allowed.

**Steps**

1. POST requires a truthy employee lookup value and timestamp.
2. Default to `attendance_device_id` and also permit `name` or `employee`.
3. Fetch identifiers, employee name and lookup field by exact equality and take the first match without explicit ordering.

**Refused when**

- Missing or falsy lookup value or timestamp triggers a required-input failure.
- A disallowed lookup field is refused with the supported fields.
- No employee match is refused with the field and value.

**Evidence** [employee_checkin.py L133–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L133-L178) `add_log_based_on_employee_field`

**Tests cited** `TestEmployeeCheckin.test_add_log_based_on_employee_field`

---

<a id="h-attend-074"></a>

### H-ATTEND-074 · Insert a device check-in

`state` · trigger `api:hrms.hr.doctype.employee_checkin.employee_checkin.add_log_based_on_employee_field` · applies to Employee Checkin · confidence high

For the employee found by [H-ATTEND-073](/kb/rules/h-attend-1/#h-attend-073) a new Employee Checkin is built with the employee identifier and display name, the supplied timestamp, device identifier, log type, latitude and longitude. `skip_auto_attendance` is converted to an integer (through a float if needed, 0 on failure) and only a result of 1 sets the skip field. The document is then inserted through the normal insert path, so the caller's create permission is checked and all of [H-ATTEND-064](/kb/rules/h-attend-1/#h-attend-064) runs; the inserted check-in is returned. A caller without write access to the time field's permission level does not keep the supplied timestamp ([H-ATTEND-348](/kb/rules/h-attend-3/#h-attend-348)). The preceding employee lookup of [H-ATTEND-073](/kb/rules/h-attend-1/#h-attend-073) is a direct database read: it is not filtered by the caller's record permissions or by employee status, so a Left or Inactive employee is matched and only an Inactive one is then refused, by the check-in validation.

**Conditions**

- The device lookup of [H-ATTEND-073](/kb/rules/h-attend-1/#h-attend-073) succeeded.

**Steps**

1. Fill the new check-in.
2. Set the skip field only when the converted flag is 1.
3. Insert and return it.

**Refused when**

- A missing timestamp or lookup value is refused ([H-ATTEND-073](/kb/rules/h-attend-1/#h-attend-073)).
- A lookup field outside the three allowed ones is refused ([H-ATTEND-073](/kb/rules/h-attend-1/#h-attend-073)).
- A lookup value matching no employee is refused ([H-ATTEND-073](/kb/rules/h-attend-1/#h-attend-073)).

**Evidence** [employee_checkin.py L180–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L180-L192) `add_log_based_on_employee_field`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [document.py L727–736](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L727-L736) `Document.insert`; [employee_checkin.py L156–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L156-L178) `add_log_based_on_employee_field`; [employee_checkin.py L29–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L29-L29) `EmployeeCheckin.validate`; [utils.py L862–862](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L862-L862) `validate_active_employee`

**Tests cited** `TestEmployeeCheckin.test_add_log_based_on_employee_field`

---

<a id="h-attend-075"></a>

### H-ATTEND-075 · Recompute selected shift snapshots

`state` · trigger `api:hrms.hr.doctype.employee_checkin.employee_checkin.bulk_fetch_shift` · applies to Employee Checkin · confidence high

The bulk refresh, offered as the Fetch Shifts action of the check-in list, takes a list of check-in names (a textual list is decoded as JSON). For each name in turn it loads the check-in, runs the shift resolution of [H-ATTEND-068](/kb/rules/h-attend-1/#h-attend-068) to [H-ATTEND-070](/kb/rules/h-attend-1/#h-attend-070), sets `ignore_validate` and saves. The save therefore skips the duplicate, employee-status, time-change, map and location checks, while the save's permission check and the timestamp truncation still apply. There is no per-record error handling, so one failure stops the whole request.

**Conditions**

- The caller supplies check-in names.

**Steps**

1. On POST decode a textual list as JSON.
2. In sequence load each named check-in, run shift resolution and save with `ignore_validate` enabled.
3. The server method does not independently exclude linked logs.

**Edge cases**

- Linked check-ins are not filtered out: their shift snapshot is kept, but one that no longer falls in any shift still has `shift` cleared and `offshift` set to 1.

**Evidence** [employee_checkin.py L196–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L196-L203) `bulk_fetch_shift`; [employee_checkin.py L67–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L67-L94) `EmployeeCheckin.fetch_shift`; [employee_checkin_list.js L8–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin_list.js#L8-L17) `<module>`

**Tests cited** `TestEmployeeCheckin.test_bulk_fetch_shift`, `TestEmployeeCheckin.test_bulk_fetch_shift_if_shift_settings_change_for_the_same_shift`

---

<a id="h-attend-076"></a>

### H-ATTEND-076 · Route a punch group

`validation` · trigger `called-by:ShiftType._process` · applies to Employee Checkin · confidence high

Collect every supplied log name and take the employee from the first log. For Skip directly flag all those names to skip automatic attendance and return no mark. Only Present, Absent and Half Day go on to creation. Hours, punch endpoints, shift and overtime type default to null and late and early flags default to false.

**Conditions**

- The group must contain a first log.
- Skip returns before creating attendance.

**Refused when**

- Any other status is rejected as invalid.

**Edge cases**

- An empty group has no first employee and cannot be processed.
- The only automatic caller derives the status from the hour thresholds as Absent, Half Day or Present, so it never passes Skip.

**Evidence** [employee_checkin.py L206–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L206-L234) `mark_attendance_and_link_log`; [employee_checkin.py L465–471](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L465-L471) `skip_attendance_in_checkins`; [shift_type.py L263–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L263-L272) `ShiftType.get_attendance`

**Tests cited** `TestEmployeeCheckin.test_mark_attendance_and_link_log`

---

<a id="h-attend-077"></a>

### H-ATTEND-077 · Link a processed group

`state` · trigger `called-by:ShiftType._process` · applies to Employee Checkin, Attendance · confidence high

For an accepted status a database savepoint is set and attendance is created or completed ([H-ATTEND-079](/kb/rules/h-attend-1/#h-attend-079), [H-ATTEND-080](/kb/rules/h-attend-1/#h-attend-080)) with the employee of the first log, the date, status, working hours, shift, late and early flags, in and out times and overtime type. When the requested status is Absent, a comment saying the hours threshold was not met is added to that Attendance, including when an existing leave half day was completed. Every check-in of the group is then linked to the Attendance by a direct database update, which runs no check-in validation, and the Attendance is returned.

**Conditions**

- [H-ATTEND-076](/kb/rules/h-attend-1/#h-attend-076) permits creation.

**Steps**

1. Set the savepoint.
2. Create or complete the attendance.
3. For a requested Absent add the comment.
4. Link all check-ins of the group and return the attendance.

**Evidence** [employee_checkin.py L236–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L236-L262) `mark_attendance_and_link_log`; [employee_checkin.py L474–480](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L474-L480) `update_attendance_in_checkins`

**Tests cited** `TestEmployeeCheckin.test_mark_attendance_and_link_log`

---

<a id="h-attend-078"></a>

### H-ATTEND-078 · Quarantine failed automatic marks

`state` · trigger `called-by:mark_attendance_and_link_log` · applies to Employee Checkin · confidence high

On validation error roll back to the creation savepoint, clear messages and directly flag every involved check-in to skip automatic marking. Insert a comment against each check-in bypassing permissions, explaining the skip with the error detail. Other exception types are not caught here.

**Conditions**

- A validation error occurs during the guarded attendance write or linking.

**Steps**

1. On validation error roll back to the creation savepoint, clear messages and directly flag every involved check-in to skip automatic marking.
2. Insert a comment against each check-in bypassing permissions, explaining the skip with the error detail.
3. Other exception types are not caught here.

**Edge cases**

- The flagged check-ins are excluded from later automatic runs, which only pick up logs with `skip_auto_attendance` equal to 0; they stay excluded until the flag is cleared by hand.

**Evidence** [employee_checkin.py L441–445](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L441-L445) `handle_attendance_exception`; [employee_checkin.py L448–462](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L448-L462) `add_comment_in_checkins`; [employee_checkin.py L465–471](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L465-L471) `skip_attendance_in_checkins`; [employee_checkin.py L260–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L260-L262) `mark_attendance_and_link_log`; [shift_type.py L227–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L227-L234) `ShiftType.get_employee_checkins`

**Tests cited** `TestShiftType.test_skip_auto_attendance_for_duplicate_record`, `TestShiftType.test_skip_auto_attendance_for_overlapping_shift`

---

<a id="h-attend-079"></a>

### H-ATTEND-079 · Complete a leave half with punches

`state` · trigger `called-by:mark_attendance_and_link_log` · applies to Employee Checkin, Attendance · confidence high

Before creating attendance, look for an Attendance of the employee on the date with status Half Day, a `leave_type` set and `modify_half_day_status` equal to 1. The search has no shift or document-status condition. If one is found, a direct database update writes `working_hours`, `shift`, `late_entry`, `early_exit`, `in_time` and `out_time` from the punches, sets `half_day_status` to Absent when the requested status is Absent and to Present otherwise (so a requested Half Day also gives Present), and sets `modify_half_day_status` to 0. The main status and overtime fields are not changed, no document validation runs, and the reloaded document is returned.

**Conditions**

- An editable leave half exists on the date.

**Steps**

1. Find a Half Day attendance for employee and date with a leave type and `modify_half_day_status` equal to 1, without a shift or document-status test.
2. Directly replace hours, shift, late and early flags and in and out times.
3. Set the other half Absent only for requested Absent, otherwise Present.
4. Disable further modification and reload the document, leaving overtime and main status alone.

**Edge cases**

- A draft or cancelled leave half day that still has the edit flag also matches and is updated instead of a new attendance being created.
- Missing values such as an absent out time overwrite what was stored.

**Evidence** [employee_checkin.py L265–293](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L265-L293) `create_or_update_attendance`; [employee_checkin.py L355–370](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L355-L370) `get_existing_half_day_attendance`

**Tests cited** `TestEmployeeCheckin.test_modifying_half_attendance_created_from_leave`, `TestEmployeeCheckin.test_half_day_attendance_when_checkins_exists_but_threshold_is_unmet`, `TestEmployeeCheckin.test_half_day_attendance_when_employee_checkins_exists_and_attendance_is_full_day`

---

<a id="h-attend-080"></a>

### H-ATTEND-080 · Submit attendance from punches

`state` · trigger `called-by:mark_attendance_and_link_log` · applies to Employee Checkin, Attendance · confidence high

Without a matching leave half day ([H-ATTEND-079](/kb/rules/h-attend-1/#h-attend-079)) a new Attendance is built with the employee, date, requested status, working hours, shift, late and early flags and in and out times. Only when an overtime type was passed and the status is Present is [H-ATTEND-081](/kb/rules/h-attend-1/#h-attend-081) asked for overtime; if it returns data, `overtime_type`, `standard_working_hours` and `actual_overtime_duration` are set. The record is then saved and submitted through the normal document path, whether or not overtime was set, so Attendance validations and the running user's permissions apply; a validation error is handled by [H-ATTEND-078](/kb/rules/h-attend-1/#h-attend-078).

**Conditions**

- [H-ATTEND-079](/kb/rules/h-attend-1/#h-attend-079) found no eligible mark.
- Overtime needs Present, a supplied type and positive eligible excess.

**Steps**

1. Without an editable leave half, create attendance with employee, date, requested status, hours, shift, flags and punch endpoints.
2. Only a Present result with an overtime type attempts [H-ATTEND-081](/kb/rules/h-attend-1/#h-attend-081).
3. If that returns data, copy the type, standard hours and actual excess.
4. Save and submit the mark even if overtime was omitted.

**Porting notes**

- Save and submit are two separate writes; the savepoint of [H-ATTEND-077](/kb/rules/h-attend-1/#h-attend-077) is what removes a saved draft when submission fails with a validation error.

**Evidence** [employee_checkin.py L294–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L294-L325) `create_or_update_attendance`; [employee_checkin.py L236–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L236-L262) `mark_attendance_and_link_log`

**Tests cited** `TestEmployeeCheckin.test_mark_attendance_and_link_log`, `TestShiftAssignment.test_auto_attendance_calculates_ot_for_default_shift`

---

<a id="h-attend-081"></a>

### H-ATTEND-081 · Measure overtime against the nominal shift

`calculation` · trigger `called-by:create_or_update_attendance` · applies to Employee Checkin, Attendance · confidence high

Read the shift's overtime permission and nominal clock times. Return no data for an unknown or disabled shift. Move the end forward a day only when earlier than the start. Round absolute duration in hours to two decimals with native nearest-even rounding, then return standard hours and unrounded excess only for strictly greater working hours.

**Conditions**

- The caller supplies a type for Present attendance, the shift exists and allows overtime, and hours exceed the standard.

**Steps**

1. Read the shift's overtime permission and nominal clock times.
2. Return no data for an unknown or disabled shift.
3. Move the end forward a day only when earlier than the start.
4. Round absolute duration in hours to two decimals with native nearest-even rounding, then return standard hours and unrounded excess only for strictly greater working hours.

**Settings**

- Shift Type `allow_overtime` enables the comparison.

**Edge cases**

- Missing working hours have no fallback before comparison with the nominal duration.
- Equal start and end clock times give standard hours of 0, so any positive working time counts entirely as overtime.
- The shift's grace and buffer minutes play no part; only `start_time` and `end_time` are used.

**Formula**

Standard hours = round(absolute elapsed seconds / 3600, 2). Excess = working hours − standard hours.

**Evidence** [employee_checkin.py L328–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L328-L352) `get_overtime_data`; [employee_checkin.py L483–488](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L483-L488) `calculate_time_difference`

**Tests cited** `TestShiftAssignment.test_auto_attendance_calculates_ot_for_default_shift`

---

<a id="h-attend-082"></a>

### H-ATTEND-082 · Alternating punch hours

`calculation` · trigger `called-by:ShiftType.get_attendance` · applies to Employee Checkin · confidence high

For chronological alternating logs always take the first time as entry. Report the last as exit only with at least two logs and null otherwise. In outer-span mode use last minus first even with one log. In pair mode sum consecutive disjoint pairs from the front, ignoring an unmatched final log for hours while still reporting it as the last exit if multiple logs exist. Unrecognized calculation modes leave hours zero.

**Conditions**

- Alternating interpretation uses a nonempty chronological group.

**Edge cases**

- In alternating mode the recorded direction of each punch is ignored; only the order of the logs matters.
- The function reads the first log without a guard, so it needs a non-empty group.

**Formula**

Each span contributes round(elapsed seconds / 3600, 2) using native nearest-even rounding. Sum rounded spans without another rounding step.

**Evidence** [employee_checkin.py L373–395](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L373-L395) `calculate_working_hours`; [employee_checkin.py L433–434](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L433-L434) `time_diff_in_hours`; [employee_checkin.py L430–430](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L430-L430) `calculate_working_hours`

**Tests cited** `TestEmployeeCheckin.test_calculate_working_hours`

---

<a id="h-attend-083"></a>

### H-ATTEND-083 · Strict first and last punches

`calculation` · trigger `called-by:ShiftType.get_attendance` · applies to Employee Checkin · confidence high

In strict outer-span mode find the earliest IN and search in reverse for the latest OUT. Return their times independently, with null for missing directions. Compute hours only when both exist, otherwise return zero. Reversed endpoints can produce negative hours.

**Conditions**

- Strict direction and first-to-last calculation are selected.

**Formula**

Hours = round((last exit − first entry) in seconds / 3600, 2) with native nearest-even rounding.

**Evidence** [employee_checkin.py L381–382](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L381-L382) `calculate_working_hours`; [employee_checkin.py L396–409](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L396-L409) `calculate_working_hours`; [employee_checkin.py L430–430](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L430-L430) `calculate_working_hours`; [employee_checkin.py L433–434](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L433-L434) `time_diff_in_hours`; [employee_checkin.py L437–438](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L437-L438) `find_index_in_dict`

**Tests cited** `TestEmployeeCheckin.test_calculate_working_hours`

---

<a id="h-attend-084"></a>

### H-ATTEND-084 · Strict paired hours

`calculation` · trigger `called-by:ShiftType.get_attendance` · applies to Employee Checkin · confidence high

In strict pair mode ignore logs until an IN, retain that first entry time, then ignore further entries until an OUT. Consume each completed pair before starting another and include a completed final pair. Return the first entry even if unmatched, the last paired exit or null and the sum. Unsupported interpretation leaves both endpoints null and hours zero.

**Conditions**

- Strict direction and paired calculation are selected.
- Only completed pairs contribute.

**Steps**

1. In strict pair mode ignore logs until an IN, retain that first entry time, then ignore further entries until an OUT.
2. Consume each completed pair before starting another and include a completed final pair.
3. Return the first entry even if unmatched, the last paired exit or null and the sum.
4. Unsupported interpretation leaves both endpoints null and hours zero.

**Formula**

Hours = sum of native nearest-even round(pair seconds / 3600, 2), starting from zero.

**Evidence** [employee_checkin.py L381–382](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L381-L382) `calculate_working_hours`; [employee_checkin.py L396–396](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L396-L396) `calculate_working_hours`; [employee_checkin.py L410–430](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L410-L430) `calculate_working_hours`; [employee_checkin.py L433–434](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L433-L434) `time_diff_in_hours`

**Tests cited** `TestEmployeeCheckin.test_calculate_working_hours`

---

<a id="h-attend-085"></a>

### H-ATTEND-085 · Validate the overtime period

`validation` · trigger `validate` · applies to Overtime Slip · confidence medium

Only if both endpoints are falsy derive payroll dates. Compare the endpoints directly, allowing equality. Check overlapping slips before checking detail dates and duration. A single missing endpoint does not trigger derivation.

**Conditions**

- The slip is validated.

**Steps**

1. Only if both endpoints are falsy derive payroll dates.
2. Compare the endpoints directly, allowing equality.
3. Check overlapping slips before checking detail dates and duration.
4. A single missing endpoint does not trigger derivation.

**Refused when**

- A start later than the end is refused as a reversed period.

**Edge cases**

- When exactly one of `start_date` and `end_date` is missing, no dates are derived and the comparison is attempted with a missing value, which fails with a type error before any friendly mandatory-field message.

**Evidence** [overtime_slip.py L22–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L22-L30) `OvertimeSlip.validate`

---

<a id="h-attend-086"></a>

### H-ATTEND-086 · Exclude overlapping overtime periods

`validation` · trigger `validate` · applies to Overtime Slip · confidence high

On every validation of an Overtime Slip, search all other Overtime Slips of the same employee that are not cancelled, whose `end_date` is on or after the proposed `start_date` and whose `start_date` is on or before the proposed `end_date`. A shared boundary day counts as overlap and drafts count. If any exist the save is refused, linking the first one in the default list order (newest creation first) and quoting the proposed slip's own dates.

**Conditions**

- At least one other qualifying slip intersects the period.

**Refused when**

- Refuse with the proposed dates and a link to the first matching slip.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [overtime_slip.py L35–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L35-L51) `OvertimeSlip.validate_overlap`; [overtime_slip.json L218–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L218-L220) `<module>`

---

<a id="h-attend-087"></a>

### H-ATTEND-087 · One overtime row per date

`validation` · trigger `validate` · applies to Overtime Slip · confidence high

Overtime Details rows are visited in order and each `date` is remembered; a date already seen refuses the whole slip. The test runs before the row's reference is looked at, so it applies to rows fetched from attendance and to manual rows alike, whatever their shift or overtime type.

**Conditions**

- A detail date was seen earlier in the slip.

**Refused when**

- Reject the repeated date and identify it.

**Edge cases**

- The check does not require a detail date to fall inside the slip period.
- Two attendance records of one employee on the same date (for example for different shifts) each produce a fetched row ([H-ATTEND-091](/kb/rules/h-attend-1/#h-attend-091)), so saving that fetched slip is refused.
- Dates are compared as held on the rows, without parsing.

**Evidence** [overtime_slip.py L53–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L53-L63) `OvertimeSlip.validate_overtime_date_and_duration`; [overtime_slip.py L130–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L130-L140) `OvertimeSlip.create_overtime_details_row_for_attendance`

---

<a id="h-attend-088"></a>

### H-ATTEND-088 · Manual overtime ceiling

`validation` · trigger `validate` · applies to Overtime Slip · confidence high

Skip the duration test for any populated reference. Otherwise cache the maximum hours per overtime type. Enforce a truthy maximum, including a negative one, only against a strictly greater duration. Zero or unset disables this check.

**Conditions**

- The row has no reference, the type maximum is truthy and duration exceeds it.

**Settings**

- Overtime Type `maximum_overtime_hours_allowed` caps manual entries.

**Refused when**

- The user is told the duration on that date exceeds the allowed maximum.

**Edge cases**

- Rows with a `reference_document` are never re-checked, so an edited duration on a row fetched from attendance can exceed the type maximum without refusal.

**Evidence** [overtime_slip.py L61–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L61-L76) `OvertimeSlip.validate_overtime_date_and_duration`

---

<a id="h-attend-089"></a>

### H-ATTEND-089 · Derive payroll dates

`defaulting` · trigger `validate (only when both dates are empty); api:hrms.hr.doctype.overtime_slip.overtime_slip.OvertimeSlip.get_frequency_and_dates (client, when employee or posting date changes, H-ATTEND-202)` · applies to Overtime Slip · confidence high

Select the latest submitted salary structure assignment for the employee effective by posting date, limited to one, returning none for missing inputs. Use its payroll frequency and the employee company. Daily, Weekly and Fortnightly begin on posting date and end that day, 6 or 13 days later respectively. For Monthly, empty frequency or Bimonthly advance fiscal year start by the difference in month numbers modulo 12 and use that start through calendar month end. Bimonthly uses only the part through day 15 for postings up to that day, otherwise day 16 through month end. Write both dates.

**Conditions**

- The API is called or validation lacks both dates.

**Steps**

1. Select the latest submitted salary structure assignment for the employee effective by posting date, limited to one, returning none for missing inputs.
2. Use its payroll frequency and the employee company.
3. Daily, Weekly and Fortnightly begin on posting date and end that day, 6 or 13 days later respectively.
4. For Monthly, empty frequency or Bimonthly advance fiscal year start by the difference in month numbers modulo 12 and use that start through calendar month end.
5. Bimonthly uses only the part through day 15 for postings up to that day, otherwise day 16 through month end.
6. Write both dates.

**Refused when**

- Missing assignment stops derivation with employee and the slip start field in the diagnostic.
- A missing fiscal year start causes a fiscal year lookup failure.

**Edge cases**

- A salary structure whose frequency is none of Monthly, Bimonthly, Weekly, Fortnightly, Daily or an empty string (for example null) leaves the end date undefined, so the call fails.
- Month start is the fiscal year start shifted by whole months, so it keeps the fiscal year start's day of month.
- The method only sets the two fields on the document in memory; it does not save.

**Evidence** [overtime_slip.py L79–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L79-L95) `OvertimeSlip.get_frequency_and_dates`; [salary_structure_assignment.py L554–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L554-L571) `get_assigned_salary_structure`; [payroll_entry.py L1605–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1605-L1634) `get_start_end_dates`; [payroll_entry.py L1662–1687](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1662-L1687) `get_month_details`; [overtime_slip.py L22–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L22-L24) `OvertimeSlip.validate`

---

<a id="h-attend-090"></a>

### H-ATTEND-090 · Source overtime from attendance

`report` · trigger `called-by:OvertimeSlip.get_emp_and_overtime_details` · applies to Overtime Slip · confidence high

Only when both endpoints exist, fetch all submitted Present attendance for the employee with a nonempty overtime type between the parsed dates inclusively. Return name, date, type, actual excess and standard hours without an explicit sort. Missing bounds yield an empty list without this lookup.

**Conditions**

- Both slip endpoints are present.

**Refused when**

- If the bounded query is empty, the user is told there is no qualifying attendance for the employee and period.

**Edge cases**

- No order is requested, so the rows come in the default Attendance list order, newest creation first, and the detail rows are appended in that order.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [overtime_slip.py L142–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L142-L168) `OvertimeSlip.get_attendance_records`; [attendance.json L326–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L326-L327) `<module>`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`

---

<a id="h-attend-091"></a>

### H-ATTEND-091 · Rebuild capped details

`calculation` · trigger `called-by:OvertimeSlip.get_emp_and_overtime_details` · applies to Overtime Slip, Overtime Details · confidence high

Clear previous details when processing a nonempty source list. Cache each type's maximum, use zero for missing or falsy actual duration and apply only a positive cap. Append positive results with attendance reference, date, type, duration and standard hours. Do not aggregate same-day records.

**Conditions**

- Attendance records were returned.
- Only a positive resulting duration produces a row.

**Steps**

1. Clear previous details when processing a nonempty source list.
2. Cache each type's maximum, use zero for missing or falsy actual duration and apply only a positive cap.
3. Append positive results with attendance reference, date, type, duration and standard hours.
4. Do not aggregate same-day records.

**Settings**

- Overtime Type `maximum_overtime_hours_allowed` limits imported hours.

**Edge cases**

- A null maximum has no explicit normalization before the numeric comparison.
- Rebuilding replaces the whole detail table, so manually entered rows are lost whenever at least one attendance record is returned.

**Formula**

Duration = minimum of actual hours and a positive maximum, otherwise actual hours.

**Evidence** [overtime_slip.py L110–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L110-L140) `OvertimeSlip.create_overtime_details_row_for_attendance`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`

---

<a id="h-attend-092"></a>

### H-ATTEND-092 · Total and save overtime

`calculation` · trigger `api:hrms.hr.doctype.overtime_slip.overtime_slip.OvertimeSlip.get_emp_and_overtime_details` · applies to Overtime Slip · confidence high

On POST retrieve attendance under [H-ATTEND-090](/kb/rules/h-attend-1/#h-attend-090) and rebuild details only for nonempty results. If any details now exist, replace the total with the sum of non-null durations, including zero and negative values without rounding. With no rows leave the total unchanged. Save the slip in either case.

**Conditions**

- The attendance lookup returns normally.
- Total replacement requires at least one detail.

**Steps**

1. On POST retrieve attendance under [H-ATTEND-090](/kb/rules/h-attend-1/#h-attend-090) and rebuild details only for nonempty results.
2. If any details now exist, replace the total with the sum of non-null durations, including zero and negative values without rounding.
3. With no rows leave the total unchanged.
4. Save the slip in either case.

**Edge cases**

- The Overtime Details table is mandatory, so when no detail row exists after the fetch (all attendance records had zero duration and there were no earlier rows) the save is refused by the mandatory check.
- `total_overtime_duration` is set only by this method; adding, editing or removing rows by hand and saving does not recompute it.

**Formula**

Total hours = sum of non-null detail hours from zero.

**Evidence** [overtime_slip.py L98–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L98-L108) `OvertimeSlip.get_emp_and_overtime_details`; [overtime_slip.json L98–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.json#L98-L110) `<module>`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`

---

<a id="h-attend-093"></a>

### H-ATTEND-093 · Preload overtime policy

`report` · trigger `called-by:OvertimeSlip.get_overtime_component_amounts` · applies to Overtime Slip, Overtime Type, Overtime Salary Component · confidence high

For the distinct requested type names fetch all matching types and index by name, returning an empty map for no names. Include standard, weekend and public holiday multipliers, both applicability flags, output component, method and hourly rate. For salary-component-based types alone fetch all child components by parent, retaining duplicates and supplying empty lists for missing children.

**Conditions**

- A list of distinct types is supplied.
- Child lookup requires at least one component-based type.

**Steps**

1. For the distinct requested type names fetch all matching types and index by name, returning an empty map for no names.
2. Include standard, weekend and public holiday multipliers, both applicability flags, output component, method and hourly rate.
3. For salary-component-based types alone fetch all child components by parent, retaining duplicates and supplying empty lists for missing children.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [overtime_slip.py L229–279](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L229-L279) `OvertimeSlip._bulk_load_overtime_types`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`

---

<a id="h-attend-094"></a>

### H-ATTEND-094 · Read one overtime policy

`report` · trigger `called-by:direct invocation of OvertimeSlip.get_overtime_type_details` · applies to Overtime Slip · confidence high

For a single name return the type's name, three multipliers, two applicability flags, output salary component, method and hourly rate. Always attach a component list, filled from every matching child only for component-based calculation and empty otherwise.

**Conditions**

- A named type is requested.

**Edge cases**

- A missing type has no explicit fallback before reading its method.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Open questions**

- No caller of this method was found in the application source; the payroll calculation uses the bulk loader of [H-ATTEND-093](/kb/rules/h-attend-1/#h-attend-093).

**Evidence** [overtime_slip.py L362–388](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L362-L388) `OvertimeSlip.get_overtime_type_details`

---

<a id="h-attend-095"></a>

### H-ATTEND-095 · Choose the hourly rate

`calculation` · trigger `called-by:OvertimeSlip.get_overtime_component_amounts` · applies to Overtime Slip · confidence high

Index the loaded type by name. For Fixed Hourly Rate use its stored rate, defaulting to zero for an absent key. For Salary Component Based compute a rate using the row's standard hours. Other methods yield zero.

**Conditions**

- The detail has a loaded type.

**Settings**

- Overtime Type `overtime_calculation_method` chooses the rate basis.

**Edge cases**

- The standard hours argument defaults to zero when omitted.

**Formula**

Rate = stored fixed rate, [H-ATTEND-097](/kb/rules/h-attend-1/#h-attend-097) component rate, or zero according to method.

**Evidence** [overtime_slip.py L281–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L281-L292) `OvertimeSlip._get_applicable_hourly_rate`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`

---

<a id="h-attend-096"></a>

### H-ATTEND-096 · Cache the payroll basis

`integration` · trigger `called-by:OvertimeSlip._get_applicable_hourly_rate` · applies to Overtime Slip · confidence medium

On the first component-based calculation resolve the most recent submitted employee structure effective by slip start. Map the cached structure to a Salary Slip without copying child tables, mapping total earnings to gross pay, name to structure and retaining currency. Set employee and posting date to the employee and slip start, process the structure with preview disabled and no leave correction, then reuse this salary slip for subsequent rows. Do this even before testing for an empty component list.

**Conditions**

- A component-based rate is requested and the cached slip attribute is absent.

**Steps**

1. On the first component-based calculation resolve the most recent submitted employee structure effective by slip start.
2. Map the cached structure to a Salary Slip without copying child tables, mapping total earnings to gross pay, name to structure and retaining currency.
3. Set employee and posting date to the employee and slip start, process the structure with preview disabled and no leave correction, then reuse this salary slip for subsequent rows.
4. Do this even before testing for an empty component list.

**Refused when**

- An employee read denial prevents salary slip generation.
- When no submitted Salary Structure Assignment is effective on the slip start date, the lookup returns nothing and the salary slip cannot be generated, so overtime submission fails.

**Edge cases**

- The generated salary slip is never saved; it is kept on the Overtime Slip object only for the duration of the calculation.

**Open questions**

- How do downstream payroll policies change the generated earnings and payment days for a particular employee?

**Evidence** [overtime_slip.py L294–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L294-L302) `OvertimeSlip._calculate_component_based_hourly_rate`; [overtime_slip.py L314–321](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L314-L321) `OvertimeSlip._make_salary_slip`; [salary_structure_assignment.py L554–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L554-L571) `get_assigned_salary_structure`; [salary_structure.py L349–413](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L349-L413) `make_salary_slip`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`

---

<a id="h-attend-097"></a>

### H-ATTEND-097 · Calculate pay per standard hour

`calculation` · trigger `called-by:OvertimeSlip._get_applicable_hourly_rate` · applies to Overtime Slip · confidence high

Return zero if the component list is empty or the cached slip attribute is absent after preparation. Otherwise sum earnings whose component is in the selected list and whose additional salary reference is falsy. Divide by payment days floored at one, then by this detail's standard hours without intermediate rounding.

**Conditions**

- The method is component-based, components exist and the salary slip is cached.

**Steps**

1. Return zero if the component list is empty or the cached slip attribute is absent after preparation.
2. Otherwise sum earnings whose component is in the selected list and whose additional salary reference is falsy.
3. Divide by payment days floored at one, then by this detail's standard hours without intermediate rounding.

**Edge cases**

- Zero or missing standard hours have no division guard.

**Formula**

Rate = eligible earnings / max(payment days, 1) / standard hours.

**Evidence** [overtime_slip.py L294–312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L294-L312) `OvertimeSlip._calculate_component_based_hourly_rate`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`

---

<a id="h-attend-098"></a>

### H-ATTEND-098 · Classify overtime dates

`report` · trigger `called-by:OvertimeSlip.get_overtime_component_amounts` · applies to Overtime Slip · confidence high

Before pricing the rows, the employee's holidays from the slip `start_date` to `end_date` are resolved once: the period is split by the holiday list in effect on each date (the employee's holiday list assignments, with company assignments filling gaps, as in [H-ATTEND-031](/kb/rules/h-attend-1/#h-attend-031)), and all holidays of those lists in their own date ranges are returned, weekly days off included. They are keyed by the text form of the holiday date, a later entry replacing an earlier one for the same date. If no holiday list can be resolved at all, the calculation is refused.

**Conditions**

- Component calculation has at least one detail.

**Refused when**

- An employee for whom no holiday list range resolves raises the missing holiday list error, so the slip cannot be submitted.

**Edge cases**

- The call passes `select_weekly_offs`, which the helper does not use; weekly days off are included because skipping them is off by default.
- The holiday's half-day marker is not read, so a half holiday is priced like a full one.

**Evidence** [overtime_slip.py L349–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L349-L360) `OvertimeSlip.get_holiday_map`; [holiday_list.py L39–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L39-L57) `get_holiday_dates_between_range`; [holiday_list.py L84–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L84-L115) `<module>`; [holiday_list.py L131–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L131-L134) `get_holiday_list_ranges_for_employee`; [holiday_list.py L155–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L155-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L84–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L84-L99) `get_holidays_in_ranges_map`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`

---

<a id="h-attend-099"></a>

### H-ATTEND-099 · Price each overtime detail

`calculation` · trigger `called-by:OvertimeSlip.get_overtime_component_amounts` · applies to Overtime Slip · confidence high

Return zero for missing type details in this calculation or a nonpositive hourly rate. Start with the standard multiplier, defaulting to one for an absent key. For a mapped holiday use the weekend multiplier only on weekly days off with weekend applicability enabled, or the public holiday multiplier on other holidays with public applicability enabled. Missing override keys retain the standard multiplier. Multiply without rounding or clamping duration.

**Conditions**

- Type details exist and rate is positive.
- Only a matching holiday and enabled category change the multiplier.

**Steps**

1. Return zero for missing type details in this calculation or a nonpositive hourly rate.
2. Start with the standard multiplier, defaulting to one for an absent key.
3. For a mapped holiday use the weekend multiplier only on weekly days off with weekend applicability enabled, or the public holiday multiplier on other holidays with public applicability enabled.
4. Missing override keys retain the standard multiplier.
5. Multiply without rounding or clamping duration.

**Settings**

- Overtime Type `applicable_for_weekend` and `applicable_for_public_holiday` independently enable special rates.

**Edge cases**

- An explicit zero multiplier is retained because only absent keys use the fallback.

**Formula**

Amount = overtime duration × hourly rate × selected multiplier.

**Evidence** [overtime_slip.py L323–347](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L323-L347) `OvertimeSlip.calculate_overtime_amount`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`

---

<a id="h-attend-100"></a>

### H-ATTEND-100 · Group pay by output component

`calculation` · trigger `called-by:OvertimeSlip.process_overtime_slip` · applies to Overtime Slip · confidence high

Return an empty map without details. Otherwise load all distinct type policies and the holiday map once. Recompute hourly rate separately per row using its own standard hours, price its duration on its date and add the unrounded amount to the running total for that type's output salary component, starting at zero.

**Conditions**

- Details exist and their type keys resolve.

**Steps**

1. Return an empty map without details.
2. Otherwise load all distinct type policies and the holiday map once.
3. Recompute hourly rate separately per row using its own standard hours, price its duration on its date and add the unrounded amount to the running total for that type's output salary component, starting at zero.

**Edge cases**

- A missing loaded type can fail during rate lookup before the amount helper can return zero.

**Formula**

Component total = sum of [H-ATTEND-099](/kb/rules/h-attend-1/#h-attend-099) amounts for that salary component.

**Evidence** [overtime_slip.py L194–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L194-L227) `OvertimeSlip.get_overtime_component_amounts`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`

---

<a id="h-attend-101"></a>

### H-ATTEND-101 · Submit additional pay

`posting` · trigger `on_submit` · applies to Overtime Slip, Additional Salary · confidence high

On submission, for each component total strictly above zero before rounding, submit an Additional Salary for the slip company and employee with that component and the amount rounded under [H-ATTEND-102](/kb/rules/h-attend-1/#h-attend-102). Use the period end as payroll date, disable replacement of structure amounts and reference the Overtime Slip by type and name. Skip nonpositive totals. The payload supplies no currency conversion or account entry.

**Conditions**

- The slip is submitted and the component total is positive.

**Steps**

1. On submission, for each component total strictly above zero before rounding, submit an Additional Salary for the slip company and employee with that component and the amount rounded under [H-ATTEND-102](/kb/rules/h-attend-1/#h-attend-102).
2. Use the period end as payroll date, disable replacement of structure amounts and reference the Overtime Slip by type and name.
3. Skip nonpositive totals.
4. The payload supplies no currency conversion or account entry.

**Settings**

- System Settings `currency_precision` is a choice of blank or 0 through 9. Blank falls back to 2. The string zero is truthy and requests whole units.

**Edge cases**

- The positive test is made on the unrounded total, so a tiny total can produce an Additional Salary whose rounded amount is 0.
- Each Additional Salary is submitted with the submitting user's permissions; by the standard grants only System Manager, HR Manager and HR User can create and submit it, so another role that may submit the slip is stopped here.
- The slip's link to a salary slip is not written by this step.

**Formula**

Amount = component total rounded to System Settings currency precision or 2 if falsy.

**Evidence** [overtime_slip.py L32–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L32-L33) `OvertimeSlip.on_submit`; [overtime_slip.py L170–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L170-L175) `OvertimeSlip.process_overtime_slip`; [overtime_slip.py L177–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L177-L192) `OvertimeSlip.create_additional_salary`; [system_settings.json L217–223](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L217-L223) `<module>`; [database.py L50–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L50-L50) `<module>`; [database.py L947–950](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L947-L950) `Database.get_single_value`; [data.py L1081–1091](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1081-L1091) `cast`; [additional_salary.json L214–251](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L214-L251) `<module>`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`, `TestOvertimeSlip.test_overtime_slip_creation_via_payroll_entry_mid_month_leaver`

---

<a id="h-attend-102"></a>

### H-ATTEND-102 · Final monetary rounding

`calculation` · trigger `called-by:create_additional_salary` · applies to Overtime Slip · confidence high

Convert to float after stripping string commas, using zero for null or conversion failure. Use the system method, falling back to legacy banker rounding. Legacy scales by the decimal factor, rounds to 8 places, then rounds to nearest integer with exact halves toward positive infinity at nonzero precision or to even at zero. Modern banker rounding scales the absolute value, rounds to 12 places and treats a fraction within strictly one binary epsilon of half as a tie to even when epsilon is below half, otherwise using native nearest-even, then restores sign. Commercial rounding adds one floating-point spacing away from zero before native rounding at precision, except that finite values with spacing at least a quarter of a rounding step use exact decimal half-up quantization. Modern and commercial methods return zero directly for zero.

**Conditions**

- A positive component total is converted with a specified precision.

**Steps**

1. Convert to float after stripping string commas, using zero for null or conversion failure.
2. Use the system method, falling back to legacy banker rounding.
3. Legacy scales by the decimal factor, rounds to 8 places, then rounds to nearest integer with exact halves toward positive infinity at nonzero precision or to even at zero.
4. Modern banker rounding scales the absolute value, rounds to 12 places and treats a fraction within strictly one binary epsilon of half as a tie to even when epsilon is below half, otherwise using native nearest-even, then restores sign.
5. Commercial rounding adds one floating-point spacing away from zero before native rounding at precision, except that finite values with spacing at least a quarter of a rounding step use exact decimal half-up quantization.
6. Modern and commercial methods return zero directly for zero.

**Settings**

- System Settings `rounding_method` selects legacy, modern banker or commercial rounding.

**Refused when**

- An unknown configured rounding method propagates an invalid-method error.
- If float conversion encounters an invalid rounding method, it rethrows that configuration failure instead of returning zero.

**Edge cases**

- The modern banker method also returns zero if the scaled magnitude becomes zero at the intermediate rounding step.

**Formula**

Banker methods divide the integer result by 10 raised to precision. Modern epsilon = 2 raised to (base-two logarithm of the positive scaled magnitude − 52).

**Evidence** [overtime_slip.py L177–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L177-L192) `OvertimeSlip.create_additional_salary`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [system_settings.json L574–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L574-L580) `<module>`

**Tests cited** `TestOvertimeSlip.test_overtime_calculation_and_additional_salary_creation`, `TestOvertimeSlip.test_overtime_calculation_for_fixed_hourly_rate`

---

<a id="h-attend-103"></a>

### H-ATTEND-103 · Payroll overtime eligibility

`report` · trigger `called-by:PayrollEntry.create_overtime_slips or PayrollEntry.get_overtime_slip_details` · applies to Overtime Slip · confidence high

Return an empty list for empty input, otherwise decode non-list input as JSON. Find distinct listed employees with submitted Present attendance in the inclusive period and a non-null, nonempty overtime type. Return early if none. Subtract employees with any noncancelled overtime slip intersecting the period inclusively. Return the unordered difference without applying the optional limit or a duration threshold.

**Conditions**

- The employee is listed, has qualifying attendance and lacks a conflicting slip.

**Steps**

1. Return an empty list for empty input, otherwise decode non-list input as JSON.
2. Find distinct listed employees with submitted Present attendance in the inclusive period and a non-null, nonempty overtime type.
3. Return early if none.
4. Subtract employees with any noncancelled overtime slip intersecting the period inclusively.
5. Return the unordered difference without applying the optional limit or a duration threshold.

**Evidence** [overtime_slip.py L391–438](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L391-L438) `filter_employees_for_overtime_slip_creation`

**Tests cited** `TestOvertimeSlip.test_overtime_slip_creation_via_payroll_entry`, `TestOvertimeSlip.test_overtime_slip_creation_via_payroll_entry_mid_month_leaver`

---

<a id="h-attend-104"></a>

### H-ATTEND-104 · Offer a payroll overtime step

`defaulting` · trigger `onload` · applies to Overtime Slip, Payroll Entry · confidence high

For a draft payroll entry with employees and no salary slips created, test eligibility and presence of at least one linked draft overtime slip only when payroll settings enable it. Offer submission before creation, otherwise no step. With the switch off both indicators are false.

**Conditions**

- A draft payroll entry has employees and no salary slips created.
- Overtime checks require the payroll switch.

**Settings**

- Payroll Settings `create_overtime_slip` enables the proposed step. It defaults off.

**Evidence** [overtime_slip.py L391–396](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L391-L396) `filter_employees_for_overtime_slip_creation`; [payroll_entry.py L42–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L42-L51) `PayrollEntry.onload`; [payroll_entry.py L1429–1442](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1429-L1442) `PayrollEntry.get_unsubmitted_overtime_slips`; [payroll_entry.py L1443–1455](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1443-L1455) `PayrollEntry.get_overtime_slip_details`; [payroll_settings.json L183–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L183-L188) `<module>`

**Tests cited** `TestOvertimeSlip.test_overtime_slip_creation_via_payroll_entry`

---

<a id="h-attend-105"></a>

### H-ATTEND-105 · Dispatch payroll overtime batches

`automation` · trigger `called-by:PayrollEntry` · applies to Overtime Slip, Payroll Entry · confidence high

Both payroll POST actions require write access. Creation passes eligible employees, posting and period dates, company, currency and payroll reference. Submission takes all draft slip names linked to the entry. Empty lists do nothing. Above 30 items or with `enqueue_payroll_entry` set, write Queued, enqueue the corresponding worker with a 3000 second timeout and notify the user. Otherwise run inline.

**Conditions**

- The caller has write access and the relevant list is nonempty.
- Size or the force flag selects queuing.

**Steps**

1. Both payroll POST actions require write access.
2. Creation passes eligible employees, posting and period dates, company, currency and payroll reference.
3. Submission takes all draft slip names linked to the entry.
4. Empty lists do nothing.
5. Above 30 items or with `enqueue_payroll_entry` set, write Queued, enqueue the corresponding worker with a 3000 second timeout and notify the user.
6. Otherwise run inline.

**Refused when**

- Missing payroll write access blocks creation.
- Missing payroll write access blocks submission.

**Evidence** [overtime_slip.py L441–444](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L441-L444) `create_overtime_slips_for_employees`; [overtime_slip.py L479–483](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L479-L483) `submit_overtime_slips_for_employees`; [payroll_entry.py L1364–1402](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1364-L1402) `PayrollEntry.create_overtime_slips`; [payroll_entry.py L1403–1428](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1403-L1428) `PayrollEntry.submit_overtime_slips`; [payroll_entry.py L1429–1440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1429-L1440) `PayrollEntry.get_unsubmitted_overtime_slips`

**Tests cited** `TestOvertimeSlip.test_overtime_slip_creation_via_payroll_entry`

---

<a id="h-attend-106"></a>

### H-ATTEND-106 · Create employee overtime slips

`state` · trigger `called-by:PayrollEntry.create_overtime_slips` · applies to Overtime Slip, Payroll Entry · confidence high

Copy payroll arguments per employee. If a relieving date precedes the requested end, parse the start and replace the end with the relieving date. Set document type and employee, then populate and save under [H-ATTEND-092](/kb/rules/h-attend-1/#h-attend-092). Count successes and on each caught failure clear the last message, collect employee and error and log the traceback. Show any success count and failure list, write payroll status Failed if any errors or Draft otherwise and publish `completed_overtime_slip_creation` to the session user.

**Conditions**

- Payroll dispatch selects employees.
- Only an earlier relieving date clips the range.

**Steps**

1. Copy payroll arguments per employee.
2. If a relieving date precedes the requested end, parse the start and replace the end with the relieving date.
3. Set document type and employee, then populate and save under [H-ATTEND-092](/kb/rules/h-attend-1/#h-attend-092).
4. Count successes and on each caught failure clear the last message, collect employee and error and log the traceback.
5. Show any success count and failure list, write payroll status Failed if any errors or Draft otherwise and publish `completed_overtime_slip_creation` to the session user.

**Edge cases**

- If the relieving date is before the payroll start date, the clipped slip has its end before its start; the employee then fails and is listed among the errors.
- A caught failure is not rolled back to a savepoint; processing continues with the next employee in the same transaction.

**Porting notes**

- Argument preparation is outside the per-employee exception handler.

**Evidence** [overtime_slip.py L441–476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L441-L476) `create_overtime_slips_for_employees`

**Tests cited** `TestOvertimeSlip.test_overtime_slip_creation_via_payroll_entry`, `TestOvertimeSlip.test_overtime_slip_creation_via_payroll_entry_mid_month_leaver`

---

<a id="h-attend-107"></a>

### H-ATTEND-107 · Submit employee overtime slips

`state` · trigger `called-by:PayrollEntry.submit_overtime_slips` · applies to Overtime Slip, Payroll Entry · confidence medium

For each supplied slip load it, set `submitted_via_payroll_entry` to 1 and submit. Count successes. On each exception clear the last message, record the slip and error and log the traceback before continuing. Show any success count and failure list, write the payroll status Failed for any error or Draft otherwise and publish `completed_overtime_slip_submission` to the session user.

**Conditions**

- Payroll dispatch selects draft slips.

**Steps**

1. For each supplied slip load it, set `submitted_via_payroll_entry` to 1 and submit.
2. Count successes.
3. On each exception clear the last message, record the slip and error and log the traceback before continuing.
4. Show any success count and failure list, write the payroll status Failed for any error or Draft otherwise and publish `completed_overtime_slip_submission` to the session user.

**Porting notes**

- There is no savepoint per slip. A failure raised during `on_submit` (for example on the second Additional Salary) happens after the slip's submitted state has been written, and because the exception is caught here the slip can remain submitted with only part of its pay records, while being reported as failed.

**Open questions**

- The partial-commit outcome follows from the control flow and was not executed.

**Evidence** [overtime_slip.py L479–510](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L479-L510) `submit_overtime_slips_for_employees`; [document.py L1795–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1802) `Document.run_post_save_methods`; [overtime_slip.py L170–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L170-L175) `OvertimeSlip.process_overtime_slip`

**Tests cited** `TestOvertimeSlip.test_overtime_slip_creation_via_payroll_entry`

---

<a id="h-attend-108"></a>

### H-ATTEND-108 · Require a component basis

`validation` · trigger `validate` · applies to Overtime Type · confidence high

Only the salary-component-based method checks for rows in `applicable_salary_component`. Other methods bypass this rule.

**Conditions**

- The calculation method is Salary Component Based and the component table is empty.

**Refused when**

- Require selection of the components on which overtime is based.

**Evidence** [overtime_type.py L10–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L10-L12) `OvertimeType.validate`; [overtime_type.py L14–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_type/overtime_type.py#L14-L16) `OvertimeType.validate_applicable_components`

---

<a id="h-attend-109"></a>

### H-ATTEND-109 · Assignment date order

`validation` · trigger `validate/on_update_after_submit` · applies to Shift Assignment · confidence high

During ordinary validation first reject an Inactive employee. Both ordinary validation and edits after submission check date order if an end exists and then check overlapping assignments. Missing endpoints bypass date ordering and equal dates pass.

**Conditions**

- The assignment is validated or changed after submission.
- Both dates must exist for ordering.

**Steps**

1. During ordinary validation first reject an Inactive employee.
2. Both ordinary validation and edits after submission check date order if an end exists and then check overlapping assignments.
3. Missing endpoints bypass date ordering and equal dates pass.

**Refused when**

- Ordinary validation refuses transactions for an inactive employee.
- An end before the start is refused with the two date labels.

**Edge cases**

- After submission only `end_date` and `status` are editable among these fields; setting the status back to Active re-runs the overlap test.
- Shortening `end_date` or making the assignment Inactive after submission is not checked against existing check-ins or attendance.

**Evidence** [shift_assignment.py L26–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L26-L30) `ShiftAssignment.validate`; [shift_assignment.py L32–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L32-L35) `ShiftAssignment.on_update_after_submit`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`; [shift_assignment.json L99–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.json#L99-L110) `<module>`

---

<a id="h-attend-110"></a>

### H-ATTEND-110 · Protect assignment check-ins

`state` · trigger `on_cancel` · applies to Shift Assignment · confidence medium

Before a Shift Assignment is cancelled, search Employee Checkins of the same employee whose `shift` is the assignment's shift type and whose `time` lies between `start_date` and `end_date`. Any match blocks the cancellation; no direct link to the assignment, skip flag or attendance link is required. For an assignment without an `end_date` the range keeps a null upper bound, which in SQL matches no row, so this guard does not block open-ended assignments.

**Conditions**

- Cancellation finds at least one matching check-in.

**Refused when**

- The first matching check-in is linked as the reason cancellation is blocked.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Open questions**

- The effect of the null upper bound follows from the query construction and SQL comparison with null; it was not executed.

**Evidence** [shift_assignment.py L37–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L37-L40) `ShiftAssignment.on_cancel`; [shift_assignment.py L42–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L42-L57) `ShiftAssignment.validate_employee_checkin`; [operator_map.py L98–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/operator_map.py#L98-L108) `func_between`; [query.py L708–710](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L708-L710) `<module>`

---

<a id="h-attend-111"></a>

### H-ATTEND-111 · Protect marked shifts and deactivate

`state` · trigger `on_cancel` · applies to Shift Assignment · confidence medium

After the check-in guard, search Attendance of the same employee and shift type with `attendance_date` between the assignment's `start_date` and `end_date`, with no document-status condition. Any match, including a draft or cancelled record, blocks the cancellation. If there is none, `status` is written as Inactive directly, without changing the modification stamp. For an assignment without an `end_date` the null upper bound makes the search match nothing, so existing attendance does not block it.

**Conditions**

- Cancellation passes the check-in test.
- Inactivation also requires no matching attendance.

**Refused when**

- Any matching attendance prevents cancellation and the first result is linked.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Open questions**

- The effect of the null upper bound follows from the query construction and SQL comparison with null; it was not executed.

**Evidence** [shift_assignment.py L37–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L37-L40) `ShiftAssignment.on_cancel`; [shift_assignment.py L59–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L59-L74) `ShiftAssignment.validate_attendance`; [operator_map.py L98–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/operator_map.py#L98-L108) `func_between`; [query.py L708–710](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L708-L710) `<module>`

**Tests cited** `TestShiftRequest.test_make_shift_request`

---

<a id="h-attend-112"></a>

### H-ATTEND-112 · Assignment intersections

`validation` · trigger `validate/on_update_after_submit` · applies to Shift Assignment · confidence high

Skip overlap validation for Inactive assignments. Supply a temporary name if necessary and find all other submitted Active assignments for this employee whose end is null or at least the proposed start. If proposing an end also require their start no later than that end. Only matches require the multiplicity and timing checks.

**Conditions**

- The current assignment is not Inactive and other submitted Active rows overlap inclusively.

**Steps**

1. Skip overlap validation for Inactive assignments.
2. Supply a temporary name if necessary and find all other submitted Active assignments for this employee whose end is null or at least the proposed start.
3. If proposing an end also require their start no later than that end.
4. Only matches require the multiplicity and timing checks.

**Evidence** [shift_assignment.py L76–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L76-L86) `ShiftAssignment.validate_overlapping_shifts`; [shift_assignment.py L116–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L116-L136) `ShiftAssignment.get_overlapping_dates`

**Tests cited** `TestShiftAssignment.test_overlapping_for_ongoing_shift`, `TestShiftAssignment.test_overlapping_for_fixed_period_shift`, `TestShiftAssignment.test_overlapping_for_a_fixed_period_shift_and_ongoing_shift`

---

<a id="h-attend-113"></a>

### H-ATTEND-113 · Allow several assignments on one date

`validation` · trigger `validate` · applies to Shift Assignment · confidence high

When [H-ATTEND-112](/kb/rules/h-attend-1/#h-attend-112) finds matches, read the multiple-assignment switch as an integer, defaulting failed conversions to zero. With it enabled, warn about the first assignment only in draft and continue to the timing test. With it disabled even disjoint times cannot share a date.

**Conditions**

- A noninactive assignment has a matching date overlap.
- Only a falsy document status receives the enabled-mode warning.

**Settings**

- HR Settings `allow_multiple_shift_assignments` defaults to 0.

**Refused when**

- Disabled sharing raises `MultipleShiftError` linking the first assignment and directing the user to HR Settings.

**Evidence** [shift_assignment.py L88–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L88-L114) `ShiftAssignment.validate_same_date_multiple_shifts`; [hr_settings.json L278–283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L278-L283) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestShiftAssignment.test_multiple_shift_assignments_for_same_date`

---

<a id="h-attend-114"></a>

### H-ATTEND-114 · Nominal timing intersection

`calculation` · trigger `called-by:ShiftAssignment.validate_overlapping_shifts, ShiftRequest.validate_overlapping_shift_requests or Attendance.get_overlapping_shift_attendance` · applies to Shift Assignment · confidence high

Read each shift's start and end clock values. Extend its end by one day if at or before its start. Compare on the same starting day without grace periods. Touching endpoints are allowed and the comparison does not also slide a shift into the next day.

**Conditions**

- Both shift type names are supplied.

**Formula**

Overlap holds when the first adjusted end exceeds the second start and the first start precedes the second adjusted end.

**Evidence** [shift_assignment.py L151–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L151-L163) `has_overlapping_timings`

**Tests cited** `TestShiftAssignment.test_overlap_for_shifts_on_same_day_with_overlapping_timeslots`, `TestShiftAssignment.test_overlap_for_midnight_shifts`, `TestShiftRequest.test_allow_non_overlapping_shift_requests_for_same_day`

---

<a id="h-attend-115"></a>

### H-ATTEND-115 · Refuse intersecting work hours

`validation` · trigger `validate/on_update_after_submit` · applies to Shift Assignment · confidence high

After the shared-date check passes, compare each date match using [H-ATTEND-114](/kb/rules/h-attend-1/#h-attend-114). Only an overlapping submitted Active conflict triggers the error. Nonintersecting work periods can coexist.

**Conditions**

- The proposed assignment is not Inactive, date sharing passed and nominal hours intersect another submitted Active assignment.

**Refused when**

- Raise `OverlappingShiftError` identifying employee, conflicting shift and assignment link.

**Evidence** [shift_assignment.py L76–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L76-L86) `ShiftAssignment.validate_overlapping_shifts`; [shift_assignment.py L138–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L138-L148) `ShiftAssignment.throw_overlap_error`

**Tests cited** `TestShiftAssignment.test_overlap_for_shifts_on_same_day_with_overlapping_timeslots`, `TestShiftAssignment.test_overlap_for_midnight_shifts`

---

<a id="h-attend-116"></a>

### H-ATTEND-116 · Select assignment calendar rows

`report` · trigger `api:hrms.hr.doctype.shift_assignment.shift_assignment.get_events` · applies to Shift Assignment · confidence high

Resolve the session employee and company but do not use the result to restrict events. Decode string filters as JSON or use an empty list for absent filters. Append submitted status and start no later than window end, with end unset or at least window start. Build [H-ATTEND-117](/kb/rules/h-attend-1/#h-attend-117) events from visible assignments with name, dates, employee identifier and name, document status and type irrespective of active status.

**Conditions**

- The row intersects the requested interval and matches supplied filters.

**Steps**

1. Resolve the session employee and company but do not use the result to restrict events.
2. Decode string filters as JSON or use an empty list for absent filters.
3. Append submitted status and start no later than window end, with end unset or at least window start.
4. Build [H-ATTEND-117](/kb/rules/h-attend-1/#h-attend-117) events from visible assignments with name, dates, employee identifier and name, document status and type irrespective of active status.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [shift_assignment.py L167–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L167-L177) `get_events`; [shift_assignment.py L199–224](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L199-L224) `get_shift_assignments`

**Tests cited** `TestShiftAssignment.test_calendar`

---

<a id="h-attend-117"></a>

### H-ATTEND-117 · Expand assignments into calendar events

`report` · trigger `called-by:get_events` · applies to Shift Assignment · confidence high

Load all referenced shift clock pairs indexed by type. For every assignment expand the full inclusive range, using today as an open end without clipping to the search window. Combine each date with both clocks and move the finish to tomorrow only for a strictly earlier end clock. Emit distinct timed events with assignment name, document type and status, employee name and shift type in the title and user time-zone conversion disabled.

**Conditions**

- The start must not exceed the actual or substituted end for events to appear.

**Steps**

1. Load all referenced shift clock pairs indexed by type.
2. For every assignment expand the full inclusive range, using today as an open end without clipping to the search window.
3. Combine each date with both clocks and move the finish to tomorrow only for a strictly earlier end clock.
4. Emit distinct timed events with assignment name, document type and status, employee name and shift type in the title and user time-zone conversion disabled.

**Porting notes**

- Checking each event against the accumulated list can be quadratic.

**Evidence** [shift_assignment.py L227–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L227-L262) `get_shift_events`; [shift_assignment.py L265–276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L265-L276) `get_shift_type_timing`

**Tests cited** `TestShiftAssignment.test_calendar`, `TestShiftAssignment.test_calendar_for_night_shift`

---

<a id="h-attend-118"></a>

### H-ATTEND-118 · Retire expired assignments

`automation` · trigger `scheduler:daily` · applies to Shift Assignment · confidence high

Each day find submitted Active assignments with a non-null end strictly before yesterday. Directly write Inactive for each. Assignments ending yesterday still remain active for this run.

**Conditions**

- Document status is 1, status is Active and end predates yesterday.

**Evidence** [shift_assignment.py L180–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L180-L196) `mark_expired_shift_assignments_as_inactive`; [hooks.py L271–275](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L271-L275) `<module>`

**Tests cited** `TestShiftAssignment.test_mark_expired_shift_assignments_as_inactive`, `TestAttendanceRequest.test_expired_shift_assignment_is_auto_fetched`

---

<a id="h-attend-119"></a>

### H-ATTEND-119 · Find assignment candidates around midnight

`report` · trigger `called-by:get_employee_shift` · applies to Shift Assignment · confidence high

Use the employee and timestamp date to fetch all submitted Active assignments starting no later than tomorrow and ending no earlier than yesterday or open. Return names, types, dates and overtime types for timing selection. Without candidates return an empty mapping.

**Conditions**

- Employee matches and the active interval intersects the date plus or minus one day.

**Evidence** [shift_assignment.py L389–428](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L389-L428) `get_shifts_for_date`; [shift_assignment.py L431–435](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L431-L435) `get_shift_for_timestamp`

**Tests cited** `TestEmployeeCheckin.test_fetch_night_shift_for_assignment_without_end_date`, `TestEmployeeCheckin.test_fetch_night_shift_on_assignment_boundary`

---

<a id="h-attend-120"></a>

### H-ATTEND-120 · Build buffered shift details

`calculation` · trigger `called-by:get_valid_shifts_for_time, get_employee_shift or get_actual_shift_end` · applies to Shift Assignment · confidence high

Without a type return an empty mapping. Default a missing timestamp to now. Read cached name, clock times, minute buffers and overtime permission and type, resolve nominal datetimes and return those plus buffered datetimes and both overtime fields. A zero margin preserves its nominal datetime.

**Conditions**

- A shift type is supplied.

**Steps**

1. Without a type return an empty mapping.
2. Default a missing timestamp to now.
3. Read cached name, clock times, minute buffers and overtime permission and type, resolve nominal datetimes and return those plus buffered datetimes and both overtime fields.
4. A zero margin preserves its nominal datetime.

**Settings**

- Shift Type `begin_check_in_before_shift_start_time` and `allow_check_out_after_shift_end_time` extend the window.

**Formula**

Actual start = nominal start minus early check-in minutes. Actual end = nominal end plus late checkout minutes.

**Evidence** [shift_assignment.py L607–642](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L607-L642) `get_shift_details`; [shift_assignment.py L645–659](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L645-L659) `get_shift_type`

**Tests cited** `TestEmployeeCheckin.test_shift_start_and_end_timings`, `TestShiftAssignment.test_auto_attendance_calculates_ot_for_default_shift`

---
