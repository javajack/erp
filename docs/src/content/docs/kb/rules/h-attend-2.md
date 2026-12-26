---
title: "H-ATTEND: rules 121 to 240"
description: "Rule catalogue for Attendance, shifts, check-ins and overtime, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Attendance, shifts, check-ins and overtime](/kb/hr/h-attend/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-attend-121"></a>

### H-ATTEND-121 · Date an overnight shift

`calculation` · trigger `called-by:get_shift_details` · applies to Shift Assignment · confidence high

Compute buffered clock values from midnight plus each nominal time, subtracting the entry margin and adding the exit margin in minutes, discarding the dates. When nominal start exceeds end and the timestamp clock reaches or exceeds buffered start, use today's nominal start and tomorrow's end relative to the timestamp. Earlier timestamps use yesterday's start and today's end.

**Conditions**

- Nominal start is later than nominal end.

**Steps**

1. Compute buffered clock values from midnight plus each nominal time, subtracting the entry margin and adding the exit margin in minutes, discarding the dates.
2. When nominal start exceeds end and the timestamp clock reaches or exceeds buffered start, use today's nominal start and tomorrow's end relative to the timestamp.
3. Earlier timestamps use yesterday's start and today's end.

**Formula**

Nominal end date = chosen start date plus one day.

**Evidence** [shift_assignment.py L662–691](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L662-L691) `get_shift_timings`

**Tests cited** `TestEmployeeCheckin.test_fetch_night_shift_for_assignment_without_end_date`, `TestEmployeeCheckin.test_fetch_night_shift_on_assignment_boundary`

---

<a id="h-attend-122"></a>

### H-ATTEND-122 · Date daytime shifts with overnight margins

`calculation` · trigger `called-by:get_shift_details` · applies to Shift Assignment · confidence high

For a nominal same-day shift with buffered start clock later than buffered end, move both nominal times to the previous day when the input clock precedes buffered start and nominal end exceeds buffered end. Otherwise move both to the following day when the input clock exceeds buffered end and nominal start precedes buffered start. All other cases use the input date.

**Conditions**

- The shift does not nominally cross midnight.
- A day adjustment requires buffered start later than buffered end and the respective clock comparisons.

**Steps**

1. For a nominal same-day shift with buffered start clock later than buffered end, move both nominal times to the previous day when the input clock precedes buffered start and nominal end exceeds buffered end.
2. Otherwise move both to the following day when the input clock exceeds buffered end and nominal start precedes buffered start.
3. All other cases use the input date.

**Formula**

Selected date = timestamp date shifted by minus one, plus one or zero days in branch order.

**Evidence** [shift_assignment.py L662–677](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L662-L677) `get_shift_timings`; [shift_assignment.py L692–717](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L692-L717) `get_shift_timings`

**Tests cited** `TestEmployeeCheckin.test_fetch_night_shift_in_margin_period_after_shift`, `TestEmployeeCheckin.test_fetch_night_shift_in_margin_period_before_shift`

---

<a id="h-attend-123"></a>

### H-ATTEND-123 · Entry margin at the assignment boundary

`validation` · trigger `called-by:get_valid_shifts_for_time` · applies to Shift Assignment · confidence high

Define midnight crossing from the buffered start clock strictly exceeding the buffered end clock. Reject a buffered start date before the assignment unless the window crosses midnight, the nominal start date differs from the buffered start date and that buffered date is exactly the preceding day. Otherwise proceed to the end check.

**Conditions**

- The buffered start precedes assignment start.
- All three exceptions must hold together to keep it.

**Evidence** [shift_assignment.py L304–318](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L304-L318) `_is_shift_outside_assignment_period`; [shift_assignment.py L321–338](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L321-L338) `_is_shift_start_before_assignment`

**Tests cited** `TestEmployeeCheckin.test_fetch_night_shift_on_assignment_boundary`, `TestEmployeeCheckin.test_night_shift_not_fetched_outside_assignment_boundary_for_diff_start_date`, `TestEmployeeCheckin.test_night_shift_not_fetched_outside_before_shift_margin`

---

<a id="h-attend-124"></a>

### H-ATTEND-124 · Exit margin at the assignment boundary

`validation` · trigger `called-by:get_valid_shifts_for_time` · applies to Shift Assignment · confidence high

Skip this test without an assignment end. Always exclude buffered starts beyond the end. A buffered end beyond the assignment must be exactly the next day and the buffered clocks must cross midnight. Even then exclude the case where buffered end and both nominal datetimes share a calendar date.

**Conditions**

- An assignment end exists.
- Buffered start or end extends past it.

**Evidence** [shift_assignment.py L304–318](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L304-L318) `_is_shift_outside_assignment_period`; [shift_assignment.py L341–364](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L341-L364) `_is_shift_end_after_assignment`

**Tests cited** `TestEmployeeCheckin.test_fetch_night_shift_on_assignment_boundary`, `TestEmployeeCheckin.test_night_shift_not_fetched_outside_assignment_boundary_for_diff_end_date`, `TestEmployeeCheckin.test_night_shift_not_fetched_outside_after_shift_margin`

---

<a id="h-attend-125"></a>

### H-ATTEND-125 · Choose an assignment at a timestamp

`state` · trigger `called-by:get_shift_for_timestamp; called-by:ShiftType.get_scheduled_shift_at (which uses the filtered, adjusted list)` · applies to Shift Assignment · confidence high

For each candidate build shift details and replace the overtime type with the assignment value or null. Drop periods failing [H-ATTEND-123](/kb/rules/h-attend-2/#h-attend-123) or [H-ATTEND-124](/kb/rules/h-attend-2/#h-attend-124) and keep timestamps within both buffered boundaries inclusively. Sort by buffered start, adjust consecutive margins and return the first still containing the instant or an empty mapping. The intermediate list remains available after adjustment, before that final containment test.

**Conditions**

- A candidate passes the date boundaries and contains the timestamp before and after adjustment.

**Steps**

1. For each candidate build shift details and replace the overtime type with the assignment value or null.
2. Drop periods failing [H-ATTEND-123](/kb/rules/h-attend-2/#h-attend-123) or [H-ATTEND-124](/kb/rules/h-attend-2/#h-attend-124) and keep timestamps within both buffered boundaries inclusively.
3. Sort by buffered start, adjust consecutive margins and return the first still containing the instant or an empty mapping.
4. The intermediate list remains available after adjustment, before that final containment test.

**Evidence** [shift_assignment.py L279–296](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L279-L296) `get_valid_shifts_for_time`; [shift_assignment.py L299–301](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L299-L301) `get_shift_for_time`; [shift_assignment.py L367–369](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L367-L369) `_is_timestamp_within_shift`; [shift_assignment.py L594–604](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L594-L604) `get_exact_shift`; [shift_type.py L361–364](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L361-L364) `ShiftType.get_scheduled_shift_at`

**Tests cited** `TestEmployeeCheckin.test_fetch_shift`, `TestEmployeeCheckin.test_fetch_shift_for_assignment_with_end_date`, `TestEmployeeCheckin.test_consecutive_shift_assignments_overlapping_within_grace_period`

---

<a id="h-attend-126"></a>

### H-ATTEND-126 · Divide overlapping buffers

`calculation` · trigger `called-by:get_valid_shifts_for_time` · applies to Shift Assignment · confidence high

Visit neighboring shifts in order. For each populated pair delay the later buffered start to at least the earlier nominal end. Then cap the earlier buffered end at that adjusted start. Store both results before considering the next pair.

**Conditions**

- Both neighboring shift records exist.

**Steps**

1. Visit neighboring shifts in order.
2. For each populated pair delay the later buffered start to at least the earlier nominal end.
3. Then cap the earlier buffered end at that adjusted start.
4. Store both results before considering the next pair.

**Formula**

Later start = max(earlier nominal end, later buffered start). Earlier end = min(adjusted later start, earlier buffered end).

**Evidence** [shift_assignment.py L372–386](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L372-L386) `_adjust_overlapping_shifts`

**Tests cited** `TestEmployeeCheckin.test_consecutive_shift_assignments_overlapping_within_grace_period`, `TestShiftAssignment.test_shift_details_on_consecutive_days_with_overlapping_timings`

---

<a id="h-attend-127"></a>

### H-ATTEND-127 · Assignment, default and directional fallback

`defaulting` · trigger `called-by:get_employee_shift_timings or ShiftType backfill` · applies to Shift Assignment · confidence high

Default a missing timestamp to now. Resolve assigned shifts first and read the employee's cached default. Only when assignment selection is empty and `consider_default_shift` is enabled, build that default's details. Only if still empty and a direction is given search adjacent dates. Return an empty mapping on failure. Both options are disabled by default. Default details at this stage do not have to contain the instant. [H-ATTEND-131](/kb/rules/h-attend-2/#h-attend-131) checks containment for punches.

**Conditions**

- Default use requires no assigned match and caller opt-in.
- Directional search requires no result and a direction.

**Steps**

1. Default a missing timestamp to now.
2. Resolve assigned shifts first and read the employee's cached default.
3. Only when assignment selection is empty and `consider_default_shift` is enabled, build that default's details.
4. Only if still empty and a direction is given search adjacent dates.
5. Return an empty mapping on failure.
6. Both options are disabled by default.
7. Default details at this stage do not have to contain the instant.
8. [H-ATTEND-131](/kb/rules/h-attend-2/#h-attend-131) checks containment for punches.

**Evidence** [shift_assignment.py L438–467](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L438-L467) `get_employee_shift`

**Tests cited** `TestEmployeeCheckin.test_fetch_shift_based_on_default_shift`, `TestShiftType.test_mark_attendance_for_default_shift_when_shift_assignment_is_not_overlapping`

---

<a id="h-attend-128"></a>

### H-ATTEND-128 · Search adjacent days with a default

`report` · trigger `called-by:get_employee_shift` · applies to Shift Assignment · confidence high

When default consideration is enabled and a default exists, step away from the input one day at a time, up to 366 steps, keeping the clock time. Reverse moves backward and any other direction forward. Each step resolves the shift with default consideration on and no further search, and the first result is returned. Because the default type then answers any instant without an assigned match, the first step always yields a result. The only caller reaches this search after its own default fallback came back empty, so with a default configured this branch does not run through it.

**Conditions**

- Directional fallback is requested with a usable default.

**Steps**

1. With default consideration and a default shift, add one day, or subtract one day for reverse, to the input instant.
2. Resolve that instant with default consideration and no directional search.
3. Return the first non-empty result, otherwise continue for up to 366 steps.

**Edge cases**

- A lookup that allows the default and has one configured returns the default shift dated around the input instant, even if the instant is outside its window. It never looks for an earlier or later assignment.

**Evidence** [shift_assignment.py L470–487](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L470-L487) `get_prev_or_next_shift`; [shift_assignment.py L454–467](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L454-L467) `get_employee_shift`

---

<a id="h-attend-129"></a>

### H-ATTEND-129 · Search neighboring assignment periods

`report` · trigger `called-by:get_employee_shift` · applies to Shift Assignment · confidence high

Without a usable default, query at most 366 submitted Active assignments of the employee whose start date is strictly before the input date, newest start first, for reverse, or strictly after it, oldest first, otherwise. Scan each from its start through the day after its end, treating a missing end as today's server date before adding the day. Reverse caps the scan at the input date and walks backward. Forward raises the scan start to at least the input date. Each day is tested at the input clock time with no further search, returning the first hit or an empty mapping.

**Conditions**

- No current result exists, a direction is supplied and default consideration is disabled or no default exists.

**Steps**

1. Without a usable default, query at most 366 submitted Active assignments for this employee by strictly earlier start descending for reverse or strictly later start ascending otherwise.
2. Scan each inclusive range through the day after its end, treating a null end as now before adding a day.
3. In reverse cap the end at the input date and walk backward.
4. In forward mode raise the start to at least the input date.
5. Test the original clock on each day with further directional search off, returning the first match or an empty mapping.

**Edge cases**

- The forward search only considers assignments starting after the input date, so an assignment already running is never returned as the upcoming one.
- A day counts only if the input clock time falls inside a shift window on that day. An instant outside the window of every candidate shift therefore finds nothing, even when later shifts exist.
- An open-ended assignment whose start is later than the day after today's server date produces an empty scan range in a forward search. This follows from the code and was not executed.

**Evidence** [shift_assignment.py L478–521](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L478-L521) `get_prev_or_next_shift`; [__init__.py L39–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L39-L46) `generate_date_range`; [data.py L297–299](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L297-L299) `add_to_date`; [data.py L325–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L325-L327) `add_days`; [shift_assignment.py L431–435](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L431-L435) `get_shift_for_timestamp`

---

<a id="h-attend-130"></a>

### H-ATTEND-130 · Resolve surrounding shifts

`report` · trigger `called-by:get_actual_start_end_datetime_of_shift` · applies to Shift Assignment · confidence high

Use now for an omitted timestamp. Search forward from the instant for a current or upcoming shift. If found, search forward from its nominal start plus a day for the next. Search backward from its nominal end minus a day, or the original timestamp minus a day if absent, for the previous. Preserve the default consideration flag throughout and return previous, current and next in that order after adjustments.

**Conditions**

- The caller requests neighboring shifts.
- Looking up the next shift requires a current result.

**Steps**

1. Use now for an omitted timestamp.
2. Search forward from the instant for a current or upcoming shift.
3. If found, search forward from its nominal start plus a day for the next.
4. Search backward from its nominal end minus a day, or the original timestamp minus a day if absent, for the previous.
5. Preserve the default consideration flag throughout and return previous, current and next in that order after adjustments.

**Evidence** [shift_assignment.py L524–546](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L524-L546) `get_employee_shift_timings`; [shift_assignment.py L573–573](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L573-L573) `get_employee_shift_timings`

**Tests cited** `TestShiftAssignment.test_consecutive_day_and_night_shifts`, `TestShiftAssignment.test_shift_details_on_consecutive_days_with_overlapping_timings`

---

<a id="h-attend-131"></a>

### H-ATTEND-131 · Choose the final check-in window

`calculation` · trigger `called-by:EmployeeCheckin.fetch_shift` · applies to Shift Assignment · confidence high

When a current shift exists, apply the margin split of [H-ATTEND-126](/kb/rules/h-attend-2/#h-attend-126) first between previous and current, then current and next, skipping missing neighbors. Choose the first populated window containing the timestamp inclusively from previous, current and next. A shared endpoint therefore favors the earlier result. Return an empty mapping if none contains it.

**Conditions**

- The caller requests actual bounds.
- Margin adjustment needs a current shift and the relevant neighbor.

**Steps**

1. When a current shift exists, apply the margin split of [H-ATTEND-126](/kb/rules/h-attend-2/#h-attend-126) first between previous and current, then current and next, skipping missing neighbors.
2. Choose the first populated window containing the timestamp inclusively from previous, current and next.
3. A shared endpoint therefore favors the earlier result.
4. Return an empty mapping if none contains it.

**Formula**

A window qualifies when buffered start ≤ timestamp ≤ buffered end.

**Evidence** [shift_assignment.py L548–573](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L548-L573) `get_employee_shift_timings`; [shift_assignment.py L576–591](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L576-L591) `get_actual_start_end_datetime_of_shift`; [shift_assignment.py L594–604](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L594-L604) `get_exact_shift`

**Tests cited** `TestEmployeeCheckin.test_consecutive_shift_assignments_overlapping_within_grace_period`, `TestShiftAssignment.test_consecutive_day_and_night_shifts`, `TestShiftAssignment.test_shift_details_on_consecutive_days_with_overlapping_timings`

---

<a id="h-attend-132"></a>

### H-ATTEND-132 · Route assignment tool searches

`report` · trigger `api:hrms.hr.doctype.shift_assignment_tool.shift_assignment_tool.ShiftAssignmentTool.get_employees` · applies to Shift Assignment Tool · confidence high

Combine equality filters for truthy company, branch, department, designation, grade and employment type with supplied advanced filters or an empty list. Search requests for Process Shift Requests and employee candidates for every other action.

**Edge cases**

- Calling the search needs read permission on the tool itself, which the shipped grants give only to HR User. The search method is whitelisted without an HTTP method restriction.

**Evidence** [shift_assignment_tool.py L20–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L20-L37) `ShiftAssignmentTool.get_employees`; [handler.py L321–329](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L321-L329) `run_doc_method`; [shift_assignment_tool.json L219–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.json#L219-L228) `<module>`

**Tests cited** `TestShiftAssignmentTool.test_get_employees_for_assigning_shifts`, `TestShiftAssignmentTool.test_get_shift_requests`

---

<a id="h-attend-133"></a>

### H-ATTEND-133 · Select eligible employees

`permission` · trigger `called-by:ShiftAssignmentTool.get_employees` · applies to Shift Assignment Tool · confidence high

For assignment actions select filtered Active employees joined by the start, with no relieving date or one reaching the start and any specified end. Return identifier, display name, branch, department and default shift after the relevant exclusion and all employee match conditions. For each permission filter option use allowed employee names for Employee or membership on the last matching link field, which replaces any earlier criterion for that option. Non-strict permissions also allow empty or null links.

**Conditions**

- Employee filters, employment boundaries, exclusions and all generated match criteria pass.

**Steps**

1. For assignment actions select filtered Active employees joined by the start, with no relieving date or one reaching the start and any specified end.
2. Return identifier, display name, branch, department and default shift after the relevant exclusion and all employee match conditions.
3. For each permission filter option use allowed employee names for Employee or membership on the last matching link field, which replaces any earlier criterion for that option.
4. Non-strict permissions also allow empty or null links.

**Settings**

- System Settings `apply_strict_user_permissions` disallows the blank-link alternative. It defaults off.

**Evidence** [shift_assignment_tool.py L39–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L39-L73) `ShiftAssignmentTool.get_employees_for_assigning_shift`; [shift_assignment_tool.py L104–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L104-L106) `ShiftAssignmentTool.get_shift_requests`; [utils.py L2914–2941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2914-L2941) `build_qb_match_conditions`; [system_settings.json L263–268](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L263-L268) `<module>`

**Tests cited** `TestShiftAssignmentTool.test_get_employees_for_assigning_shifts`, `TestShiftAssignmentTool.test_get_employees_for_assigning_shift_schedule`

---

<a id="h-attend-134"></a>

### H-ATTEND-134 · Select draft shift requests

`report` · trigger `called-by:ShiftAssignmentTool.get_employees` · applies to Shift Assignment Tool · confidence high

Inner join filtered employees to requests with status Draft, without a separate document status or employment period condition. Optionally require exact type and approver, request end null or reaching the search start, and request start no later than the search end. Apply employee match conditions under [H-ATTEND-133](/kb/rules/h-attend-2/#h-attend-133). Return employee identifier, identifier-prefixed name, request name and link, type and dates.

**Conditions**

- The action processes requests and the Draft row passes each populated filter.

**Steps**

1. Inner join filtered employees to requests with status Draft, without a separate document status or employment period condition.
2. Optionally require exact type and approver, request end null or reaching the search start, and request start no later than the search end.
3. Apply employee match conditions under [H-ATTEND-133](/kb/rules/h-attend-2/#h-attend-133).
4. Return employee identifier, identifier-prefixed name, request name and link, type and dates.

**Edge cases**

- The employee's own status is not filtered, so draft requests of inactive employees are listed. Processing them fails the employee status check.

**Evidence** [shift_assignment_tool.py L75–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L75-L111) `ShiftAssignmentTool.get_shift_requests`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

**Tests cited** `TestShiftAssignmentTool.test_get_shift_requests`

---

<a id="h-attend-135"></a>

### H-ATTEND-135 · Exclude conflicting direct assignments

`report` · trigger `called-by:ShiftAssignmentTool.get_employees_for_assigning_shift` · applies to Shift Assignment Tool · confidence high

For direct assignment with proposed Active status, exclude distinct employees with submitted Active assignments ending on or after the start or without end and starting by the proposed end if supplied. When multiple shifts are enabled exclude only timing matches under [H-ATTEND-137](/kb/rules/h-attend-2/#h-attend-137). Inactive proposals omit this exclusion.

**Conditions**

- The action assigns a direct Active shift.

**Settings**

- HR Settings `allow_multiple_shift_assignments` narrows the exclusion to timing conflicts.

**Evidence** [shift_assignment_tool.py L61–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L61-L70) `ShiftAssignmentTool.get_employees_for_assigning_shift`; [shift_assignment_tool.py L113–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L113-L133) `ShiftAssignmentTool.get_query_for_employees_with_shifts`

**Tests cited** `TestShiftAssignmentTool.test_get_employees_for_assigning_shifts`

---

<a id="h-attend-136"></a>

### H-ATTEND-136 · Exclude recurring weekday conflicts

`report` · trigger `called-by:ShiftAssignmentTool.get_employees_for_assigning_shift` · applies to Shift Assignment Tool · confidence high

For a schedule assignment fetch day names by selected schedule parent. Join enabled schedule assignments through schedule to weekday rows and exclude distinct employees sharing any listed day, regardless of cycle frequency or proposed dates. When multiple shifts are allowed, also require a timing conflict with the selected schedule's type.

**Conditions**

- The action assigns a schedule and an enabled schedule shares a repeat day.

**Settings**

- HR Settings `allow_multiple_shift_assignments` requires a time conflict as well.

**Edge cases**

- Only enabled schedule assignments count. The tool saves a schedule assignment with an end date as disabled, so it does not exclude the employee from a later search.
- Unlike the direct assignment exclusion, this one applies whatever status is proposed.

**Evidence** [shift_assignment_tool.py L61–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L61-L70) `ShiftAssignmentTool.get_employees_for_assigning_shift`; [shift_assignment_tool.py L135–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L135-L157) `ShiftAssignmentTool.get_query_for_employees_with_same_shift_schedule`; [shift_assignment_tool.py L316–317](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L316-L317) `ShiftAssignmentTool.create_shift_schedule_assignment`

**Tests cited** `TestShiftAssignmentTool.test_get_employees_for_assigning_shift_schedule`

---

<a id="h-attend-137"></a>

### H-ATTEND-137 · Tool timing exclusion includes touching clocks

`calculation` · trigger `called-by:get_query_for_employees_with_shifts or get_query_for_employees_with_same_shift_schedule` · applies to Shift Assignment Tool · confidence high

Read proposed clocks and left join the existing type for each candidate. Add 24 hours separately to each end strictly earlier than its start. Exclude intersecting intervals including equal boundaries, with no check-in margins.

**Conditions**

- Multiple assignments are allowed and the corresponding direct or schedule exclusion applies.

**Edge cases**

- An overnight interval is only extended forward, never compared one day later. A night shift running from late evening to early morning is therefore not flagged against a proposed early morning shift, although they share time.
- An end equal to the start is not extended here, unlike the validation comparison.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Formula**

Conflict holds if adjusted existing end ≥ proposed start and existing start ≤ adjusted proposed end.

**Evidence** [shift_assignment_tool.py L159–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L159-L176) `ShiftAssignmentTool.get_query_checking_overlapping_shift_timings`

**Tests cited** `TestShiftAssignmentTool.test_get_employees_for_assigning_shifts`, `TestShiftAssignmentTool.test_get_employees_for_assigning_shift_schedule`

---

<a id="h-attend-138"></a>

### H-ATTEND-138 · Validate a bulk assignment action

`validation` · trigger `api:hrms.hr.doctype.shift_assignment_tool.shift_assignment_tool.ShiftAssignmentTool.bulk_assign` · applies to Shift Assignment Tool · confidence high

POST accepts Assign Shift with a shift type or Assign Shift Schedule with a schedule. Check that action-specific field, company and start in order, then both dates if present and finally employee selection.

**Conditions**

- The caller requests assignment creation.

**Steps**

1. POST accepts Assign Shift with a shift type or Assign Shift Schedule with a schedule.
2. Check that action-specific field, company and start in order, then both dates if present and finally employee selection.

**Refused when**

- Any other action is invalid.
- A missing required value is refused by field label.
- An earlier end is refused as out of sequence.
- An empty selection requires at least one employee.

**Evidence** [shift_assignment_tool.py L178–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L178-L193) `ShiftAssignmentTool.bulk_assign`; [utils.py L979–991](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L979-L991) `validate_bulk_tool_fields`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

**Tests cited** `TestShiftAssignmentTool.test_bulk_assign_shift`, `TestShiftAssignmentTool.test_bulk_assign_shift_schedule`

---

<a id="h-attend-139"></a>

### H-ATTEND-139 · Queue schedule creation and large assignments

`automation` · trigger `api:hrms.hr.doctype.shift_assignment_tool.shift_assignment_tool.ShiftAssignmentTool.bulk_assign` · applies to Shift Assignment Tool · confidence high

Only the actions Assign Shift and Assign Shift Schedule are accepted, with the checks of [H-ATTEND-138](/kb/rules/h-attend-2/#h-attend-138). For direct shifts with at most 30 employees run the worker immediately. Queue every schedule batch and larger direct batches with a 3000 second timeout and notify the user.

**Conditions**

- Bulk validation passes.
- All schedules and direct batches above the threshold use the queue.

**Refused when**

- Any other action is refused as invalid.

**Evidence** [shift_assignment_tool.py L195–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L195-L203) `ShiftAssignmentTool.bulk_assign`; [shift_assignment_tool.py L180–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L180-L193) `ShiftAssignmentTool.bulk_assign`

**Tests cited** `TestShiftAssignmentTool.test_bulk_assign_shift`, `TestShiftAssignmentTool.test_bulk_assign_shift_schedule`

---

<a id="h-attend-140"></a>

### H-ATTEND-140 · Isolate bulk assignment failures

`automation` · trigger `called-by:bulk_assign` · applies to Shift Assignment Tool · confidence high

Set a savepoint per employee. Create a direct assignment with company, type, dates, status and location or save a schedule assignment and generate shifts for the requested interval. On exception roll back that employee, log the failure and collect their identifier. Otherwise collect the employee and document link. Report progress after each attempt, clear messages and after commit send successes and failures to the session user using the direct or schedule completion event. The events are `completed_bulk_shift_assignment` and `completed_bulk_shift_schedule_assignment` respectively.

**Conditions**

- The worker receives validated employees and either assignment action.

**Steps**

1. Set a savepoint per employee.
2. Create a direct assignment with company, type, dates, status and location or save a schedule assignment and generate shifts for the requested interval.
3. On exception roll back that employee, log the failure and collect their identifier.
4. Otherwise collect the employee and document link.
5. Report progress after each attempt, clear messages and after commit send successes and failures to the session user using the direct or schedule completion event.
6. The events are `completed_bulk_shift_assignment` and `completed_bulk_shift_schedule_assignment` respectively.

**Formula**

Progress percent = attempted employees × 100 / employee count.

**Evidence** [shift_assignment_tool.py L205–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L205-L254) `ShiftAssignmentTool._bulk_assign`

**Tests cited** `TestShiftAssignmentTool.test_bulk_assign_shift`, `TestShiftAssignmentTool.test_bulk_assign_shift_schedule`

---

<a id="h-attend-141"></a>

### H-ATTEND-141 · Save a recurring employee assignment

`state` · trigger `called-by:ShiftAssignmentTool._bulk_assign` · applies to Shift Assignment Tool · confidence high

For a schedule batch copy schedule, employee, company, shift status and location to a new assignment. Enable it only when no end date was given, set `create_shifts_after` to the requested start, set a flag spelled `ingore_validate`, save and return the document.

**Conditions**

- The tool assigns a schedule.

**Steps**

1. Copy schedule, employee, company, shift status and location to a new schedule assignment.
2. Enable it only without an end date and set `create_shifts_after` to the requested start.
3. Set the flag, save and return the document.

**Edge cases**

- The flag name is misspelled, so it does not skip validation. The save uses the session user's permissions.

**Porting notes**

- Preserve the misspelling when assessing whether validation is skipped.

**Evidence** [shift_assignment_tool.py L309–320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L309-L320) `ShiftAssignmentTool.create_shift_schedule_assignment`

**Tests cited** `TestShiftAssignmentTool.test_bulk_assign_shift_schedule`

---

<a id="h-attend-142"></a>

### H-ATTEND-142 · Persist an individual shift

`state` · trigger `called-by:ShiftAssignmentTool._bulk_assign, ShiftScheduleAssignment.create_individual_assignment, insert_shift or break_shift` · applies to Shift Assignment · confidence high

Build a new assignment with employee, company, type, start, end, status, optional location and optional schedule-assignment reference. Save and submit it, returning the document. Neither optional reference is synthesized.

**Steps**

1. Build a new assignment with employee, company, type, start, end, status, optional location and optional schedule-assignment reference.
2. Save and submit it, returning the document.
3. Neither optional reference is synthesized.

**Evidence** [shift_assignment_tool.py L323–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L323-L344) `create_shift_assignment`

**Tests cited** `TestShiftAssignmentTool.test_bulk_assign_shift`, `TestShiftAssignmentTool.test_bulk_assign_shift_schedule`

---

<a id="h-attend-143"></a>

### H-ATTEND-143 · Dispatch bulk decisions

`automation` · trigger `api:hrms.hr.doctype.shift_assignment_tool.shift_assignment_tool.ShiftAssignmentTool.bulk_process_shift_requests` · applies to Shift Assignment Tool · confidence high

POST requires a nonempty request selection. Run at most 30 requests inline. For larger selections pass the requests and desired status to a queued worker with a 3000 second timeout and notify the user.

**Conditions**

- At least one request is selected.
- Only larger selections are queued.

**Refused when**

- An empty selection is refused with a request to select at least one shift request.

**Evidence** [shift_assignment_tool.py L257–274](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L257-L274) `ShiftAssignmentTool.bulk_process_shift_requests`

**Tests cited** `TestShiftAssignmentTool.test_bulk_process_shift_requests`

---

<a id="h-attend-144"></a>

### H-ATTEND-144 · Apply bulk request decisions

`state` · trigger `called-by:bulk_process_shift_requests` · applies to Shift Assignment Tool · confidence high

For each submitted input pair load the referenced request, set the supplied status, save and submit. On exception log the failure and collect the input employee. Otherwise collect the employee and request link. Publish progress after each attempt, clear messages and send `completed_bulk_shift_request_processing` with both result lists and `for_processing` true to the session user after commit.

**Conditions**

- The worker receives a nonempty request list.

**Steps**

1. For each submitted input pair load the referenced request, set the supplied status, save and submit.
2. On exception log the failure and collect the input employee.
3. Otherwise collect the employee and request link.
4. Publish progress after each attempt, clear messages and send `completed_bulk_shift_request_processing` with both result lists and `for_processing` true to the session user after commit.

**Edge cases**

- The batch takes no savepoint and rolls nothing back when a request fails. See [H-ATTEND-359](/kb/rules/h-attend-3/#h-attend-359) for what can remain.
- The batch does not check that the session user is the request's approver. Saving and submitting rely on the user's ordinary write and submit permissions and the request's own validations.

**Porting notes**

- There is no explicit per-request rollback around save and submit.

**Formula**

Progress percent = attempted requests × 100 / request count.

**Evidence** [shift_assignment_tool.py L276–307](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L276-L307) `ShiftAssignmentTool._bulk_process_shift_requests`; [shift_request.py L98–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L98-L99) `ShiftRequest.validate_approver`

**Tests cited** `TestShiftAssignmentTool.test_bulk_process_shift_requests`

---

<a id="h-attend-145"></a>

### H-ATTEND-145 · Map the workplace

`defaulting` · trigger `api:hrms.hr.doctype.shift_location.shift_location.ShiftLocation.set_geolocation` · applies to Shift Location · confidence high

During validation or an explicit map call, set the location geometry to a serialized feature collection with a single point and empty properties. Use longitude before latitude. If tracking or either coordinate is falsy, including numeric zero, leave existing geometry unchanged.

**Conditions**

- Tracking and both coordinates are truthy.

**Settings**

- HR Settings `allow_geolocation_tracking` defaults off.

**Evidence** [shift_location.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.py#L11-L12) `ShiftLocation.validate`; [shift_location.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.py#L15-L16) `ShiftLocation.set_geolocation`; [utils.py L1034–1052](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1034-L1052) `set_geolocation_from_coordinates`; [hr_settings.json L295–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L295-L300) `<module>`

---

<a id="h-attend-146"></a>

### H-ATTEND-146 · Validate the requested interval

`validation` · trigger `validate` · applies to Shift Request · confidence high

Check employee status and then require nondecreasing dates when both are populated. An open end bypasses date comparison. Next check request overlap, approver eligibility and the default shift in order.

**Conditions**

- A shift request is validated.

**Steps**

1. Check employee status and then require nondecreasing dates when both are populated.
2. An open end bypasses date comparison.
3. Next check request overlap, approver eligibility and the default shift in order.

**Refused when**

- An Inactive employee cannot request shifts.
- An end before the start fails date order validation.

**Evidence** [shift_request.py L21–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L21-L26) `ShiftRequest.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

---

<a id="h-attend-147"></a>

### H-ATTEND-147 · Competing shift requests

`validation` · trigger `validate` · applies to Shift Request · confidence high

Assign a temporary name if unnamed. Find other requests for this employee with document status below 2, status other than Rejected and end null or reaching the proposed start. For a finite proposal require their start by its end. Check each with [H-ATTEND-114](/kb/rules/h-attend-1/#h-attend-114), permitting shared dates with disjoint times.

**Conditions**

- An existing noncancelled, nonrejected request overlaps in dates and nominal time.

**Steps**

1. Assign a temporary name if unnamed.
2. Find other requests for this employee with document status below 2, status other than Rejected and end null or reaching the proposed start.
3. For a finite proposal require their start by its end.
4. Check each with [H-ATTEND-114](/kb/rules/h-attend-1/#h-attend-114), permitting shared dates with disjoint times.

**Refused when**

- Raise `OverlappingShiftRequestError` identifying employee, conflicting type and request link.

**Edge cases**

- Only other shift requests are compared here. A clash with an existing shift assignment surfaces only when approval creates the assignment.

**Evidence** [shift_request.py L102–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L102-L108) `ShiftRequest.validate_overlapping_shift_requests`; [shift_request.py L110–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L110-L130) `ShiftRequest.get_overlapping_dates`; [shift_request.py L132–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L132-L142) `ShiftRequest.throw_overlap_error`; [shift_request.py L47–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L47-L58) `ShiftRequest.on_submit`

**Tests cited** `TestShiftRequest.test_overlap_for_request_without_to_date`, `TestShiftRequest.test_overlap_for_request_with_from_and_to_dates`, `TestShiftRequest.test_rejected_request_does_not_block_new_request`, `TestShiftRequest.test_overlapping_for_a_fixed_period_shift_and_ongoing_shift`, `TestShiftRequest.test_allow_non_overlapping_shift_requests_for_same_day`

---

<a id="h-attend-148"></a>

### H-ATTEND-148 · Check the designated approver

`permission` · trigger `validate` · applies to Shift Request · confidence high

Fetch the employee's department and personal shift request approver. Accept every Department Approver matching that parent and the `shift_request_approver` parent field plus the personal value, appended even if blank. Compare the document approver to that collection.

**Conditions**

- The selected approver must be a department or employee approver.

**Refused when**

- A value outside the collection is rejected as unauthorized to approve the request.

**Edge cases**

- The check compares the document's approver field, not the session user, so it does not stop another user with write access from setting the decision.
- Only the employee's own department is read. The approver search on the form also offers approvers of parent departments, and choosing one of those fails this check.

**Evidence** [shift_request.py L85–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L85-L100) `ShiftRequest.validate_approver`; [department_approver.py L18–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L18-L98) `get_approvers`

**Tests cited** `TestShiftRequest.test_shift_request_approver_perms`

---

<a id="h-attend-149"></a>

### H-ATTEND-149 · Disallow requesting the default

`validation` · trigger `validate` · applies to Shift Request · confidence high

Compare the requested shift type to the employee's stored default shift. Other shift types pass this check.

**Conditions**

- The requested type equals the employee default.

**Refused when**

- The requester is told the named default cannot be requested.

**Evidence** [shift_request.py L78–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L78-L83) `ShiftRequest.validate_default_shift`

---

<a id="h-attend-150"></a>

### H-ATTEND-150 · Notify a new request's approver

`integration` · trigger `after_insert` · applies to Shift Request · confidence high

After insertion obtain the cached employee user and designated approver. Skip a missing approver or self-notification. Otherwise insert a PWA Notification bypassing permissions from the employee user to the approver with employee name and request reference.

**Conditions**

- The approver exists and differs from the employee user.

**Evidence** [shift_request.py L41–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L41-L42) `ShiftRequest.after_insert`; [pwa_notifications.py L33–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L33-L70) `PWANotificationsMixin.notify_approver`

---

<a id="h-attend-151"></a>

### H-ATTEND-151 · Maintain approver sharing

`permission` · trigger `on_update` · applies to Shift Request · confidence high

If the approver is populated and lacks submit access, add a document share granting submit while bypassing share permission and alert the user. With a previous version and changed approver, remove the previous approver's share. A blank current approver bypasses both operations.

**Conditions**

- An approver exists.
- Grant requires missing submit access and removal requires a changed approver on a prior version.

**Steps**

1. If the approver is populated and lacks submit access, add a document share granting submit while bypassing share permission and alert the user.
2. With a previous version and changed approver, remove the previous approver's share.
3. A blank current approver bypasses both operations.

**Evidence** [shift_request.py L28–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L28-L31) `ShiftRequest.on_update`; [utils.py L811–836](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L811-L836) `share_doc_with_approver`

**Tests cited** `TestShiftRequest.test_shift_request_approver_perms`

---

<a id="h-attend-152"></a>

### H-ATTEND-152 · Notify the employee of a decision

`integration` · trigger `on_update` · applies to Shift Request · confidence high

On a status change to Approved or Rejected, send a PWA Notification from the session user to the cached employee user unless they coincide. Include the acting user's cached full name, decision and request reference and insert bypassing permissions. Other changes send nothing.

**Conditions**

- Status changed to a decision and the employee user differs from the session user.

**Edge cases**

- A request inserted already Approved or Rejected counts as changed, because there is no previous version, and also notifies.

**Evidence** [shift_request.py L28–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L28-L31) `ShiftRequest.on_update`; [pwa_notifications.py L10–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L10-L31) `PWANotificationsMixin.notify_approval_status`; [pwa_notifications.py L52–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L52-L73) `PWANotificationsMixin._get_doc_status_field`; [document.py L954–961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L954-L961) `Document.has_value_changed`

---

<a id="h-attend-153"></a>

### H-ATTEND-153 · Refresh shift request lists

`integration` · trigger `on_update/after_delete` · applies to Shift Request · confidence high

After update or deletion request a personal shift request refresh for the cached employee user or session fallback and a team refresh for the session user. Both run after commit.

**Edge cases**

- Cancelling or discarding a request runs neither hook, so these paths send no list refresh from here. Submitting runs the update hook first and therefore refreshes.

**Evidence** [shift_request.py L28–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L28-L31) `ShiftRequest.on_update`; [shift_request.py L33–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L33-L34) `ShiftRequest.after_delete`; [shift_request.py L36–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L36-L39) `ShiftRequest.publish_update`; [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`; [document.py L1795–1801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1801) `Document.run_post_save_methods`

---

<a id="h-attend-154"></a>

### H-ATTEND-154 · Submit a shift decision

`state` · trigger `on_submit` · applies to Shift Request, Shift Assignment · confidence high

Only Approved or Rejected requests may be submitted. Rejection creates no assignment. Approval inserts and submits a new assignment ignoring permissions, copying company, type, employee, start, any supplied end and request reference, then announces its name and employee.

**Conditions**

- The request is submitted.
- Only Approved produces an assignment.

**Steps**

1. Only Approved or Rejected requests may be submitted.
2. Rejection creates no assignment.
3. Approval inserts and submits a new assignment ignoring permissions, copying company, type, employee, start, any supplied end and request reference, then announces its name and employee.

**Refused when**

- Any status other than Approved or Rejected is refused with the permitted choices.

**Edge cases**

- No status or shift location is copied, so the assignment takes its own defaults.
- The assignment's validations still apply. A clash raises during submission of the request.
- Submission runs the request's validation again, including the approver and default shift checks.

**Evidence** [shift_request.py L44–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L44-L64) `ShiftRequest.on_submit`

**Tests cited** `TestShiftRequest.test_make_shift_request`, `TestShiftRequest.test_rejected_request_does_not_block_new_request`

---

<a id="h-attend-155"></a>

### H-ATTEND-155 · Cancel requested assignments

`state` · trigger `on_cancel` · applies to Shift Request, Shift Assignment · confidence high

Cancel every submitted shift assignment matching both this employee and request. Leave unmatched and unsubmitted assignments alone.

**Conditions**

- The request is cancelled and matching submitted assignments exist.

**Edge cases**

- Each assignment is cancelled with the session user's permissions and its own cancellation checks, which can stop the request cancellation.
- Cancellation does not change the request status field.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [shift_request.py L66–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L66-L73) `ShiftRequest.on_cancel`

**Tests cited** `TestShiftRequest.test_make_shift_request`

---

<a id="h-attend-156"></a>

### H-ATTEND-156 · Discard a request

`state` · trigger `on_discard` · applies to Shift Request · confidence high

On discard write Cancelled directly to the request status. This operation does not iterate over assignments.

**Evidence** [shift_request.py L75–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.py#L75-L76) `ShiftRequest.on_discard`

**Tests cited** `TestShiftRequest.test_status_on_discard`

---

<a id="h-attend-157"></a>

### H-ATTEND-157 · Keep the first weekday

`state` · trigger `before_validate` · applies to Shift Schedule · confidence high

Before validation walk recurring day rows in order. Collect later occurrences of each day and remove those rows after the scan, preserving first occurrences.

**Conditions**

- A weekday occurs repeatedly.

**Steps**

1. Before validation walk recurring day rows in order.
2. Collect later occurrences of each day and remove those rows after the scan, preserving first occurrences.

**Evidence** [shift_schedule.py L10–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L10-L21) `ShiftSchedule.before_validate`

---

<a id="h-attend-158"></a>

### H-ATTEND-158 · Reuse a submitted recurrence

`state` · trigger `called-by:create_shift_schedule_assignment` · applies to Shift Schedule · confidence high

Search all submitted schedules of the requested type and frequency. Load each and return the first whose sorted day list equals the sorted input including multiplicities. If none matches, supply a random 10-character name and a child row for each supplied day, insert and submit a new schedule and return its name.

**Conditions**

- Reuse requires matching type, frequency and sorted days.
- Creation requires no match.

**Steps**

1. Search all submitted schedules of the requested type and frequency.
2. Load each and return the first whose sorted day list equals the sorted input including multiplicities.
3. If none matches, supply a random 10-character name and a child row for each supplied day, insert and submit a new schedule and return its name.

**Edge cases**

- A day listed twice in the input never matches, because stored schedules keep one row per day. Each such call creates another schedule.
- Creating a schedule submits it with the session user's permissions. The shipped grants give HR User no submit right, so reuse works for that role but creating a new pattern is refused.

**Porting notes**

- Repeated input days can prevent reuse before [H-ATTEND-157](/kb/rules/h-attend-2/#h-attend-157) removes duplicates.
- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [shift_schedule.py L24–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L24-L47) `get_or_insert_shift_schedule`; [shift_schedule.py L14–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.py#L14-L21) `ShiftSchedule.before_validate`; [shift_schedule.json L87–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.json#L87-L112) `<module>`

---

<a id="h-attend-159"></a>

### H-ATTEND-159 · Protect already generated shifts

`validation` · trigger `validate` · applies to Shift Schedule Assignment · confidence high

Only when changing `create_shifts_after` on a saved assignment, inner join shift assignments to their schedule assignments. Select all Active shifts for this employee ending on or after the proposed date ordered by end, regardless of schedule identity or document status. No matches allow the change.

**Conditions**

- The document is existing, the date changed and qualifying Active shifts exist.

**Steps**

1. Only when changing `create_shifts_after` on a saved assignment, inner join shift assignments to their schedule assignments.
2. Select all Active shifts for this employee ending on or after the proposed date ordered by end, regardless of schedule identity or document status.
3. No matches allow the change.

**Refused when**

- Refuse the change, link all matches and require a date later than the last end.

**Edge cases**

- Open-ended shifts have no end date and are not matched, so they never block the change.

**Evidence** [shift_schedule_assignment.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L13-L14) `ShiftScheduleAssignment.validate`; [shift_schedule_assignment.py L16–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L16-L38) `ShiftScheduleAssignment.validate_existing_shift_assignments`; [shift_schedule_assignment.py L40–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L40-L62) `ShiftScheduleAssignment.get_existing_shift_assignments`

**Tests cited** `TestShiftScheduleAssignment.test_existing_shift_assignment_validation`

---

<a id="h-attend-160"></a>

### H-ATTEND-160 · Anchor the recurring week

`defaulting` · trigger `called-by:create_shift_schedule_assignment, ShiftAssignmentTool._bulk_assign or process_auto_shift_creation` · applies to Shift Schedule Assignment · confidence high

Load the linked schedule and use the weekday immediately before the requested start as the week boundary. Use the configured repeat weekdays and map weekly through every 4 weeks to zero through 3 skipped weeks. If no end is supplied use start plus 90 days inclusive. The requested start anchors each new cycle, even when it follows a previous generation run.

**Conditions**

- The linked frequency is one of the four supported intervals.

**Steps**

1. Load the linked schedule and use the weekday immediately before the requested start as the week boundary.
2. Use the configured repeat weekdays and map weekly through every 4 weeks to zero through 3 skipped weeks.
3. If no end is supplied use start plus 90 days inclusive.
4. The requested start anchors each new cycle, even when it follows a previous generation run.

**Edge cases**

- An automatic extension starts the day after the last generated run and treats that day as the first day of a working week. For schedules that skip weeks, the skipped weeks due after the last run are lost and the cadence shifts. This follows from the code and was not executed.

**Evidence** [shift_schedule_assignment.py L64–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L64-L80) `ShiftScheduleAssignment.create_shifts`; [shift_schedule_assignment.py L132–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L132-L134) `process_auto_shift_creation`; [shift_schedule_assignment.py L119–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L119-L119) `ShiftScheduleAssignment.create_individual_assignment`

**Tests cited** `TestShiftScheduleAssignment.test_create_shifts_when_end_date_is_last_day_of_schedule_week`

---

<a id="h-attend-161"></a>

### H-ATTEND-161 · Coalesce recurring work days

`calculation` · trigger `called-by:create_shift_schedule_assignment, ShiftAssignmentTool._bulk_assign or process_auto_shift_creation` · applies to Shift Schedule Assignment · confidence high

Walk from start through end inclusively. Start a run on a selected weekday, closing it on the final date if selected or on the previous date when an unselected day arrives. At a week boundary with a nonzero gap, close any remaining run through that boundary before skipping whole weeks. Weekly runs can continue across boundaries. Empty or reversed intervals create no shifts.

**Conditions**

- The current date is within the inclusive horizon.
- Week skipping requires the boundary weekday and nonzero gap.

**Steps**

1. Walk from start through end inclusively.
2. Start a run on a selected weekday, closing it on the final date if selected or on the previous date when an unselected day arrives.
3. At a week boundary with a nonzero gap, close any remaining run through that boundary before skipping whole weeks.
4. Weekly runs can continue across boundaries.
5. Empty or reversed intervals create no shifts.

**Formula**

Advance one day per iteration plus 7 × skipped weeks at qualifying boundaries.

**Evidence** [shift_schedule_assignment.py L81–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L81-L106) `ShiftScheduleAssignment.create_shifts`

**Tests cited** `TestShiftScheduleAssignment.test_create_shifts_when_end_date_is_last_day_of_schedule_week`

---

<a id="h-attend-162"></a>

### H-ATTEND-162 · Persist a generated run

`state` · trigger `called-by:ShiftScheduleAssignment.create_shifts` · applies to Shift Schedule Assignment, Shift Assignment · confidence high

For each closed interval save and submit a shift with the employee, company, schedule type, inclusive run dates, configured status, location and this schedule assignment's identifier. Then directly set `create_shifts_after` to the run end without updating modification time.

**Conditions**

- A selected weekday run closes successfully.

**Steps**

1. For each closed interval save and submit a shift with the employee, company, schedule type, inclusive run dates, configured status, location and this schedule assignment's identifier.
2. Then directly set `create_shifts_after` to the run end without updating modification time.

**Evidence** [shift_schedule_assignment.py L108–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L108-L119) `ShiftScheduleAssignment.create_individual_assignment`; [shift_assignment_tool.py L323–344](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.py#L323-L344) `create_shift_assignment`

**Tests cited** `TestShiftScheduleAssignment.test_create_shifts_when_end_date_is_last_day_of_schedule_week`

---

<a id="h-attend-163"></a>

### H-ATTEND-163 · Extend recurring schedules

`automation` · trigger `scheduler:hourly_long` · applies to Shift Schedule Assignment · confidence high

Fetch all enabled schedule assignments whose `create_shifts_after` is no later than today. For each, start the next open-ended generation one day after the stored date. Add an informational comment spanning the previous and resulting stored dates. Log exceptions individually and continue.

**Conditions**

- The recurrence is enabled and its generation date is due.

**Steps**

1. Fetch all enabled schedule assignments whose `create_shifts_after` is no later than today.
2. For each, start the next open-ended generation one day after the stored date.
3. Add an informational comment spanning the previous and resulting stored dates.
4. Log exceptions individually and continue.

**Edge cases**

- No savepoint is taken. Runs created before a failure stay, `create_shifts_after` stays at the last successful run end, and the next hourly pass retries from there.
- An assignment whose period yields no selected weekday keeps its date and is picked up again every pass.

**Porting notes**

- No per-assignment rollback is visible. Without generated runs the due date may remain unchanged.
- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [shift_schedule_assignment.py L122–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L122-L144) `process_auto_shift_creation`; [hooks.py L266–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L266-L269) `<module>`; [shift_schedule_assignment.py L109–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment.py#L109-L119) `ShiftScheduleAssignment.create_individual_assignment`

---

<a id="h-attend-164"></a>

### H-ATTEND-164 · Require distinct nominal clocks

`validation` · trigger `validate` · applies to Shift Type · confidence high

Parse both shift clocks and reject equality before duration and outstanding-log checks. Earlier end clocks are allowed for overnight shifts.

**Conditions**

- Parsed start and end are identical.

**Refused when**

- Reject the shift because the clock times must differ.

**Evidence** [shift_type.py L44–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L44-L49) `ShiftType.validate`; [shift_type.py L51–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L51-L56) `ShiftType.validate_same_start_and_end`

---

<a id="h-attend-165"></a>

### H-ATTEND-165 · Prevent a self-overlapping shift

`validation` · trigger `validate` · applies to Shift Type · confidence high

Use today for the start and a later end, tomorrow for an earlier end. Round elapsed seconds divided by 60 to nearest whole minutes with ties to even before adding both minute buffers, treating falsy margins as zero. Require the result below 1440 minutes.

**Conditions**

- The clocks differ and the buffered duration reaches or exceeds 1440 minutes.

**Steps**

1. Use today for the start and a later end, tomorrow for an earlier end.
2. Round elapsed seconds divided by 60 to nearest whole minutes with ties to even before adding both minute buffers, treating falsy margins as zero.
3. Require the result below 1440 minutes.

**Refused when**

- Ask to reduce the larger buffer, preferring the checkout label on ties.

**Formula**

Total minutes = round(elapsed seconds / 60) + checkout margin + entry margin.

**Evidence** [shift_type.py L58–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L58-L67) `ShiftType.validate_circular_shift`; [shift_type.py L69–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L69-L77) `ShiftType.get_shift_start_and_shift_end`; [shift_type.py L79–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L79-L86) `ShiftType.get_total_shift_duration_in_minutes`; [shift_type.py L88–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L88-L97) `ShiftType.get_max_shift_buffer_label`

**Tests cited** `TestShiftType.test_circular_shift_times`

---

<a id="h-attend-166"></a>

### H-ATTEND-166 · Freeze start while punches await marking

`validation` · trigger `validate` · applies to Shift Type · confidence high

Only for an existing type with changed start time, check for any check-in on this shift with attendance unset, skip flag zero and off-shift flag zero. Other changed fields alone do not trigger this check.

**Conditions**

- The type already exists, start changed and at least one eligible log remains unlinked.

**Refused when**

- Require processing outstanding logs before changing the start.

**Evidence** [shift_type.py L99–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L99-L104) `ShiftType.validate_unlinked_logs`; [shift_type.py L106–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L106-L107) `ShiftType.is_field_modified`; [shift_type.py L109–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L109-L113) `ShiftType.unlinked_checkins_exist`

**Tests cited** `TestShiftType.test_validation_for_unlinked_logs_before_changing_important_shift_configuration`

---

<a id="h-attend-167"></a>

### H-ATTEND-167 · Gate automatic attendance

`permission` · trigger `api:hrms.hr.doctype.shift_type.shift_type.ShiftType.process_auto_attendance` · applies to Shift Type · confidence high

The POST method and internal callers first require write permission on the shift. Return without fetching logs if automatic marking converts to zero, processing start is missing or sync time is missing. Integer conversion tries direct conversion then a float and falls back to zero.

**Conditions**

- Shift write permission, enabled automatic attendance, processing start and last sync are all required.

**Settings**

- Shift Type `enable_auto_attendance`, `process_attendance_after` and `last_sync_of_checkin` must all be set.

**Refused when**

- Missing write permission prevents processing.

**Evidence** [shift_type.py L115–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L115-L121) `ShiftType.process_auto_attendance`; [shift_type.py L141–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L141-L146) `ShiftType.has_incorrect_shift_config`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="h-attend-168"></a>

### H-ATTEND-168 · Fetch completed unlinked punches

`report` · trigger `called-by:ShiftType.process_auto_attendance` · applies to Shift Type · confidence high

Fetch all logs for this type ordered by employee then time, including identifier, employee, direction, timestamp, shift, nominal and actual bounds, device and overtime type. Require unlinked attendance, skip and off-shift flags zero, time at or after the processing start and buffered end strictly before the sync timestamp. Equality at sync is excluded.

**Conditions**

- The shift passes [H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167) and each punch passes all link, flag, time and shift filters.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [shift_type.py L211–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L211-L236) `ShiftType.get_employee_checkins`

**Tests cited** `TestShiftType.test_mark_attendance`, `TestShiftType.test_do_not_mark_absent_before_shift_actual_end_time`, `TestShiftType.test_do_not_mark_absent_before_shift_actual_end_time_for_midnight_shift`

---

<a id="h-attend-169"></a>

### H-ATTEND-169 · Dispatch automatic attendance

`automation` · trigger `api:hrms.hr.doctype.shift_type.shift_type.ShiftType.process_auto_attendance` · applies to Shift Type · confidence high

Manual runs with over 1000 logs or `test_bg_job` enqueue the fetched logs with a shift-specific deduplicated job and 1200 second timeout, returning a job link. Smaller manual runs execute inline and return confirmation or catch an exception, log it and return an error-log link. Nonmanual runs always execute inline with no such catch or response.

**Conditions**

- Configuration passed.
- The manual flag defaults false and only manual calls may queue.

**Steps**

1. Manual runs with over 1000 logs or `test_bg_job` enqueue the fetched logs with a shift-specific deduplicated job and 1200 second timeout, returning a job link.
2. Smaller manual runs execute inline and return confirmation or catch an exception, log it and return an error-log link.
3. Nonmanual runs always execute inline with no such catch or response.

**Edge cases**

- A second manual call while the job for this shift is queued or running gets no job back from the queue, and reading its identifier then raises an error instead of returning a message. This follows from the code and was not executed.

**Porting notes**

- The queue branch dereferences the returned job without checking for a deduplication miss.

**Evidence** [shift_type.py L121–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L121-L139) `ShiftType.process_auto_attendance`; [background_jobs.py L167–173](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/background_jobs.py#L167-L173) `enqueue`

**Tests cited** `TestShiftType.test_bg_job_creation_for_large_checkins`

---

<a id="h-attend-170"></a>

### H-ATTEND-170 · Group punches by nominal shift

`state` · trigger `called-by:ShiftType.process_auto_attendance` · applies to Shift Type, Employee Checkin, Attendance · confidence high

Stably sort fetched logs by employee and nominal start and group on that pair, retaining time order within each group. Use the nominal start date for attendance and leave ineligible holiday groups untouched. Take overtime type from the first log. Pass the group, computed status, date, hours, late and early flags, endpoints, shift name and overtime type to [H-ATTEND-077](/kb/rules/h-attend-1/#h-attend-077).

**Conditions**

- The shift is configured and the group passes the holiday test.

**Steps**

1. Stably sort fetched logs by employee and nominal start and group on that pair, retaining time order within each group.
2. Use the nominal start date for attendance and leave ineligible holiday groups untouched.
3. Take overtime type from the first log.
4. Pass the group, computed status, date, hours, late and early flags, endpoints, shift name and overtime type to [H-ATTEND-077](/kb/rules/h-attend-1/#h-attend-077).

**Edge cases**

- Logs skipped for a holiday are neither linked nor flagged. They are fetched again on every run and keep the shift start time locked under [H-ATTEND-166](/kb/rules/h-attend-2/#h-attend-166).

**Evidence** [shift_type.py L148–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L148-L156) `ShiftType._process`; [shift_type.py L165–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L165-L188) `ShiftType._process`

**Tests cited** `TestShiftType.test_mark_attendance`, `TestShiftType.test_mark_attendance_with_different_shift_start_time`, `TestShiftType.test_attendance_date_for_different_start_and_actual_start_date`

---

<a id="h-attend-171"></a>

### H-ATTEND-171 · Holiday eligibility for punches

`validation` · trigger `called-by:ShiftType._process` · applies to Shift Type · confidence high

When holiday marking is enabled accept every date. Otherwise use the shift's holiday list, or else resolve the employee's list on the attendance date from submitted Holiday List Assignments: the latest one effective for the employee, then for the company, then the earliest of the employee, then of the company. Exclude the date only if that list has a holiday on it with `is_half_day` equal to 0. No list and a half holiday alone do not exclude it.

**Conditions**

- Exclusion requires holiday marking disabled and a full holiday on the effective list.

**Settings**

- Shift Type `mark_auto_attendance_on_holidays` bypasses full-day exclusion and `holiday_list` overrides the employee list.

**Evidence** [shift_type.py L402–404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L402-L404) `ShiftType.get_holiday_list`; [shift_type.py L406–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L406-L416) `ShiftType.should_mark_attendance`; [holiday_list.py L207–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L207-L218) `is_holiday`; [holiday_list.py L260–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L260-L278) `get_holiday_list_for_employee`; [holiday_list.py L225–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L225-L234) `resolve_holiday_list_assignment`

**Tests cited** `TestShiftType.test_mark_auto_attendance_on_holiday_enabled`, `TestShiftType.test_mark_auto_attendance_on_holiday_disabled`

---

<a id="h-attend-172"></a>

### H-ATTEND-172 · Scale hour cutoffs on half holidays

`calculation` · trigger `called-by:ShiftType._process` · applies to Shift Type · confidence high

Take the shift's holiday list, or the employee's list on that date as in [H-ATTEND-171](/kb/rules/h-attend-2/#h-attend-171), and test for a holiday on the day with `is_half_day` equal to 1. Convert both hour thresholds to floats, with missing or unreadable values becoming zero. On a half holiday divide both by 2 without rounding. Otherwise, including when there is no list, keep them unchanged.

**Conditions**

- The group passed holiday eligibility.
- A matching half holiday halves both thresholds.

**Steps**

1. Use the shift list or dated employee list and check cached holiday existence for that list and day with `is_half_day` equal to 1.
2. Parse both thresholds as floats, stripping commas and treating missing or invalid values as zero.
3. Halve both without rounding on a half holiday.
4. Otherwise, including no list, keep both unchanged.

**Formula**

Effective cutoff = configured hours divided by 2 on half holidays, otherwise configured hours.

**Evidence** [shift_type.py L158–164](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L158-L164) `ShiftType._process`; [shift_type.py L205–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L205-L209) `ShiftType.is_half_holiday`; [shift_type.py L402–404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L402-L404) `ShiftType.get_holiday_list`; [holiday_list.py L221–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L221-L232) `is_half_holiday`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestShiftType.test_working_hours_threshold_for_half_day_holiday`

---

<a id="h-attend-173"></a>

### H-ATTEND-173 · Determine late entry

`calculation` · trigger `called-by:ShiftType._process` · applies to Shift Type · confidence high

Calculate hours and endpoints under [H-ATTEND-082](/kb/rules/h-attend-1/#h-attend-082) through [H-ATTEND-084](/kb/rules/h-attend-1/#h-attend-084) using the shift's direction and hours modes. Mark late only with marking enabled, a known entry and an entry strictly after the first log's nominal start plus grace. Integer settings truncate through numeric conversion and default to zero on failure.

**Conditions**

- Late marking is enabled, entry exists and exceeds the grace boundary.

**Settings**

- Shift Type `enable_late_entry_marking` and `late_entry_grace_period` govern lateness. The modes are `determine_check_in_and_check_out` and `working_hours_calculation_based_on`.

**Formula**

Latest punctual entry = nominal start + integer grace minutes.

**Evidence** [shift_type.py L238–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L238-L254) `ShiftType.get_attendance`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestShiftType.test_entry_and_exit_grace`

---

<a id="h-attend-174"></a>

### H-ATTEND-174 · Determine early exit

`calculation` · trigger `called-by:ShiftType._process` · applies to Shift Type · confidence high

Initialize the early flag to false. Only set it for enabled marking with a known exit strictly before the first log's nominal end less grace. Integer settings fall back to truncating a float and then zero. Equality stays punctual.

**Conditions**

- Early marking is enabled, exit exists and falls before the boundary.

**Settings**

- Shift Type `enable_early_exit_marking` and `early_exit_grace_period` govern early departures.

**Formula**

Earliest punctual exit = nominal end − integer grace minutes.

**Evidence** [shift_type.py L245–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L245-L261) `ShiftType.get_attendance`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestShiftType.test_entry_and_exit_grace`

---

<a id="h-attend-175"></a>

### H-ATTEND-175 · Prioritize absence over a half day

`state` · trigger `called-by:ShiftType._process` · applies to Shift Type · confidence high

Return Absent when the absence cutoff is truthy and working hours are strictly lower. Otherwise return Half Day when its cutoff is truthy and hours are strictly lower. Return Present otherwise. Always include hours, late and early flags and both punch times. No additional rounding is applied here.

**Conditions**

- Each cutoff requires a nonzero value and hours below it.
- The half-day test requires the absence test to fail.

**Evidence** [shift_type.py L263–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L263-L272) `ShiftType.get_attendance`

**Tests cited** `TestShiftType.test_working_hours_threshold_for_half_day`, `TestShiftType.test_working_hours_threshold_for_absent`, `TestShiftType.test_working_hours_threshold_for_absent_and_half_day_1`, `TestShiftType.test_working_hours_threshold_for_absent_and_half_day_2`, `TestShiftType.test_precision_for_working_hours_threshold`

---

<a id="h-attend-176"></a>

### H-ATTEND-176 · Commit marks and backfill in batches

`automation` · trigger `called-by:ShiftType.process_auto_attendance` · applies to Shift Type · confidence high

Outside tests commit after the group phase. Even with no logs, find assigned employees from the processing start including default shifts. In batches of 50, process missing dates then unresolved half days for each employee. Commit each batch outside tests.

**Conditions**

- The automatic worker finishes group processing.
- Explicit commits require `in_test` to be false.

**Steps**

1. Outside tests commit after the group phase.
2. Even with no logs, find assigned employees from the processing start including default shifts.
3. In batches of 50, process missing dates then unresolved half days for each employee.
4. Commit each batch outside tests.

**Edge cases**

- Neither the group loop nor the backfill loop traps errors. An unexpected failure for one employee ends the run for the rest of that shift.

**Evidence** [shift_type.py L190–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L190-L203) `ShiftType._process`; [shift_type.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L40-L40) `<module>`

**Tests cited** `TestShiftType.test_mark_absent_for_dates_with_no_attendance`

---

<a id="h-attend-177"></a>

### H-ATTEND-177 · Find backfill employees

`report` · trigger `called-by:ShiftType._process` · applies to Shift Type · confidence high

Take employees on submitted Active assignments for this shift with end unset or at least the supplied start, without testing assignment start. If requested, union Active employees having this default shift. Remove all Inactive employees and deduplicate without preserving order. Default inclusion is off unless requested.

**Conditions**

- Assignment matches or default inclusion is requested and the active employee default matches.
- Inactive employees are always removed.

**Edge cases**

- Only the status Inactive removes an employee. Other non-active statuses remain in the list when an assignment qualifies.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [shift_type.py L379–400](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L379-L400) `ShiftType.get_assigned_employees`

**Tests cited** `TestShiftType.test_skip_absent_marking_for_a_fallback_default_shift`, `TestShiftType.test_skip_absent_marking_for_inactive_employee`

---

<a id="h-attend-178"></a>

### H-ATTEND-178 · Bound the absence period

`calculation` · trigger `called-by:ShiftType.get_dates_for_attendance` · applies to Shift Type · confidence high

Use the later of processing start and cached joining date, substituting employee creation date if joining is absent. Resolve the type at sync, take buffered end or sync itself if unresolved, subtract one day and seek a shift there allowing defaults and reverse search. If another type wins, prefer the first valid assignment of this type at that reference instant if available. Without a resulting match to this type return two null bounds. Otherwise use its nominal start date capped by any relieving date.

**Conditions**

- The employee is considered for backfill and this type must resolve at the prior reference to yield bounds.

**Steps**

1. Use the later of processing start and cached joining date, substituting employee creation date if joining is absent.
2. Resolve the type at sync, take buffered end or sync itself if unresolved, subtract one day and seek a shift there allowing defaults and reverse search.
3. If another type wins, prefer the first valid assignment of this type at that reference instant if available.
4. Without a resulting match to this type return two null bounds.
5. Otherwise use its nominal start date capped by any relieving date.

**Edge cases**

- If the reference lookup resolves to a different type, for example the default shift after an assignment of this type has ended, and no assignment of this type is valid at that instant, no dates are returned at all. Earlier unmarked days of the ended assignment are then not backfilled. This follows from the code and was not executed.

**Formula**

Start = max(processing start, joining or creation date). End = min(resolved nominal start date, relieving date when present).

**Evidence** [shift_type.py L322–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L322-L359) `ShiftType.get_start_and_end_dates`; [shift_type.py L361–364](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L361-L364) `ShiftType.get_scheduled_shift_at`; [shift_assignment.py L456–459](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment.py#L456-L459) `get_employee_shift`

**Tests cited** `TestShiftType.test_mark_absent_for_dates_with_no_attendance_for_midnight_shift`, `TestShiftType.test_do_not_mark_absent_before_shift_actual_end_time`, `TestShiftType.test_do_not_mark_absent_before_shift_actual_end_time_for_midnight_shift`, `TestShiftType.test_mark_absent_with_multiple_overlapping_shift_assignments`, `TestShiftType.test_get_start_and_end_dates`

---

<a id="h-attend-179"></a>

### H-ATTEND-179 · Remove holidays and marked dates from absence candidates

`report` · trigger `called-by:ShiftType.mark_absent_for_dates_with_no_attendance` · applies to Shift Type · confidence high

Return no dates without a resolved start. Generate the inclusive period and subtract all holidays, including weekly and half holidays, using the shift list or changing employee lists under [H-ATTEND-031](/kb/rules/h-attend-1/#h-attend-031) without failing on missing assignments. Subtract attendance dates for this employee within bounds with document status below 2 and shift null or equal to this type. Return sorted unique dates. This exclusion is independent of punch holiday marking.

**Conditions**

- A start exists and the day has neither a holiday nor a qualifying mark.

**Steps**

1. Return no dates without a resolved start.
2. Generate the inclusive period and subtract all holidays, including weekly and half holidays, using the shift list or changing employee lists under [H-ATTEND-031](/kb/rules/h-attend-1/#h-attend-031) without failing on missing assignments.
3. Subtract attendance dates for this employee within bounds with document status below 2 and shift null or equal to this type.
4. Return sorted unique dates.
5. This exclusion is independent of punch holiday marking.

**Evidence** [shift_type.py L301–320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L301-L320) `ShiftType.get_dates_for_attendance`; [shift_type.py L366–377](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L366-L377) `ShiftType.get_marked_attendance_dates_between`; [__init__.py L33–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L33-L36) `get_date_range`; [holiday_list.py L8–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L8-L36) `get_holiday_dates_between`; [holiday_list.py L39–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L39-L57) `get_holiday_dates_between_range`

**Tests cited** `TestShiftType.test_mark_absent_for_dates_with_no_attendance`, `TestShiftType.test_skip_marking_absent_on_a_holiday`

---

<a id="h-attend-180"></a>

### H-ATTEND-180 · Insert absence for a missing day

`state` · trigger `called-by:ShiftType._process` · applies to Shift Type, Attendance · confidence high

For each remaining date resolve the employee shift at its nominal start with default fallback. Only for this type call [H-ATTEND-032](/kb/rules/h-attend-1/#h-attend-032) to create an Absent mark. If no name returns continue. Otherwise insert a comment bypassing permissions that attributes absence to missing punches.

**Conditions**

- The date survived [H-ATTEND-179](/kb/rules/h-attend-2/#h-attend-179) and the shift resolves to this type.
- Only a created mark receives a comment.

**Steps**

1. For each remaining date resolve the employee shift at its nominal start with default fallback.
2. Only for this type call [H-ATTEND-032](/kb/rules/h-attend-1/#h-attend-032) to create an Absent mark.
3. If no name returns continue.
4. Otherwise insert a comment bypassing permissions that attributes absence to missing punches.

**Evidence** [shift_type.py L274–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L274-L299) `ShiftType.mark_absent_for_dates_with_no_attendance`

**Tests cited** `TestShiftType.test_mark_absent_for_dates_with_no_attendance`, `TestShiftType.test_mark_absent_for_dates_with_no_attendance_for_midnight_shift`, `TestShiftType.test_skip_absent_marking_for_a_fallback_default_shift`, `TestShiftType.test_mark_attendance_for_default_shift_when_shift_assignment_is_not_overlapping`

---

<a id="h-attend-181"></a>

### H-ATTEND-181 · Close unresolved half days

`state` · trigger `called-by:ShiftType._process` · applies to Shift Type, Attendance · confidence high

Fetch all employee Half Day marks still editable dated through the sync date, without lower bound, leave, document status or shift filter. Resolve the employee shift at this type's nominal start on each date, allowing defaults. Only if the type matches and its buffered end strictly precedes sync, directly set this shift, mark the other half Absent and disable editing. Insert a comment ignoring permissions explaining the missing punches. Leave unfinished shifts untouched.

**Conditions**

- The employee has an editable half day by sync date and this type resolves with buffered end strictly before sync.

**Steps**

1. Fetch all employee Half Day marks still editable dated through the sync date, without lower bound, leave, document status or shift filter.
2. Resolve the employee shift at this type's nominal start on each date, allowing defaults.
3. Only if the type matches and its buffered end strictly precedes sync, directly set this shift, mark the other half Absent and disable editing.
4. Insert a comment ignoring permissions explaining the missing punches.
5. Leave unfinished shifts untouched.

**Porting notes**

- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to standard list calls. Raw query-builder selections have only the explicit constraints shown.

**Evidence** [shift_type.py L418–454](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L418-L454) `ShiftType.mark_absent_for_half_day_dates`

**Tests cited** `TestAttendanceRequest.test_half_day_with_shift_auto_absent`, `TestEmployeeCheckin.test_modifying_half_day_attendance_when_checkins_are_absent`, `TestEmployeeCheckin.test_half_day_attendance_not_closed_before_shift_actually_ends`

---

<a id="h-attend-182"></a>

### H-ATTEND-182 · Advance automatic sync time

`automation` · trigger `scheduler:hourly_long` · applies to Shift Type · confidence high

The long hourly job `update_last_sync_of_checkin` moves the last check-in sync time (`last_sync_of_checkin`) of each Shift Type that has both `enable_auto_attendance` and `auto_update_last_sync` set to 1. It takes one current time for the whole run (the `current_datetime` flag when set, otherwise the present date and time in the system time zone) and, per shift, the buffered shift end of [H-ATTEND-361](/kb/rules/h-attend-3/#h-attend-361). When a sync time is already stored, it is replaced only if it is strictly earlier than that end and that end is strictly earlier than the current time. When no sync time is stored, it is set only if that end is strictly earlier than the current time. The new value is the buffered end plus one minute, written directly to the Shift Type; in every other case the shift is left unchanged.

**Conditions**

- `enable_auto_attendance` is 1 and `auto_update_last_sync` is 1; other shifts are not read.
- The buffered shift end is strictly before the current time.
- A stored sync time, when present, is strictly before the buffered shift end.

**Steps**

1. Read name, `last_sync_of_checkin`, `start_time` and `end_time` of every qualifying shift type, with no explicit ordering.
2. Fix the current time once for the run.
3. For each shift compute the buffered end ([H-ATTEND-361](/kb/rules/h-attend-3/#h-attend-361)).
4. Apply the strict comparisons, which differ only in whether a stored sync time exists.
5. If they pass, write the buffered end plus one minute into `last_sync_of_checkin`.

**Settings**

- Shift Type `enable_auto_attendance` (must be 1).
- Shift Type `auto_update_last_sync` (must be 1; its default is 0, and then the job never touches the shift).

**Edge cases**

- The value never moves backwards: a stored time equal to or later than the buffered end, for example one entered by hand, is kept until a later shift end passes it.
- A buffered end equal to the current time is not yet written.
- After missed runs the value jumps straight to the single latest end that the run computes; intermediate ends are not written one by one.
- The job does not look at `process_attendance_after`, holidays, assignments or existing punches, so the time advances even when no one worked.
- The direct write updates the modification timestamp and clears the cached document but runs no validation or document events.
- Turning automatic sync on in the form clears the stored value ([H-ATTEND-212](/kb/rules/h-attend-2/#h-attend-212)); automatic marking is then skipped until this job writes one ([H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167)).

**Porting notes**

- The job is queued on the long queue at the start of each hour, and is not queued again while a previous run of the same job is still queued or running.
- The whole run is one transaction: the scheduled job wrapper commits after success and rolls back on any exception, so a failure on one shift discards the writes for all shifts of that run and marks the job failed.
- This job and the marking job ([H-ATTEND-183](/kb/rules/h-attend-2/#h-attend-183)) are queued as separate jobs in shuffled order, so marking in a given hour may still see the previous sync time.
- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to the list of shift types.

**Formula**

new last_sync_of_checkin = buffered shift end + 1 minute, only when (stored value is empty or stored value &lt; buffered shift end) and buffered shift end &lt; current time

**Evidence** [shift_type.py L457–476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L457-L476) `update_last_sync_of_checkin`; [shift_type.json L192–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.json#L192-L198) `<module>`; [shift_type.js L43–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.js#L43-L47) `<module>`; [shift_type.py L141–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L141-L146) `ShiftType.has_incorrect_shift_config`; [data.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L166) `get_datetime`; [data.py L372–374](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L372-L374) `now_datetime`; [database.py L966–1023](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L966-L1023) `Database.set_value`; [hooks.py L266–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L266-L269) `<module>`; [scheduled_job_type.py L107–129](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L107-L129) `ScheduledJobType.get_next_execution`; [scheduled_job_type.py L71–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L71-L86) `ScheduledJobType.enqueue`; [scheduled_job_type.py L146–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L146-L164) `ScheduledJobType.execute`; [scheduler.py L133–150](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/scheduler.py#L133-L150) `enqueue_events`; [scheduled_job_type.py L190–191](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L190-L191) `ScheduledJobType.get_queue_name`

**Tests cited** `TestShiftType.test_auto_update_last_sync_of_checkin_for_single_day_shift`, `TestShiftType.test_auto_update_last_sync_of_checkin_for_shifts_spanning_two_days_due_to_buffer`, `TestShiftType.test_auto_update_last_sync_of_checkin_for_two_day_shift`, `TestShiftType.test_auto_update_last_sync_of_checkin_when_when_job_runs_on_the_next_day`, `TestShiftType.test_auto_update_last_sync_of_checkin_for_shift_ending_at_midnight`, `TestShiftType.test_auto_update_last_sync_of_checkin_for_shift_with_check_in_before_midnight`

---

<a id="h-attend-183"></a>

### H-ATTEND-183 · Run automatic shifts

`automation` · trigger `scheduler:hourly_long` · applies to Shift Type · confidence high

The long hourly job `process_auto_attendance_for_all_shifts` reads the names of all Shift Types with `enable_auto_attendance` set to 1, loads each from the document cache and calls `process_auto_attendance` ([H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167)) on it without the manual flag. A shift lacking `process_attendance_after` or `last_sync_of_checkin` is passed over silently. Every other shift is processed immediately inside this job: there is no hand-off to a separate background job whatever the number of punches, no returned message, and no error handling per shift. Processing, including backfill when there are no punches, follows [H-ATTEND-170](/kb/rules/h-attend-2/#h-attend-170) and [H-ATTEND-176](/kb/rules/h-attend-2/#h-attend-176).

**Conditions**

- `enable_auto_attendance` is 1 on the shift type.
- `process_attendance_after` and `last_sync_of_checkin` are both filled, otherwise the shift is skipped.
- The session user running the job must have write permission on the shift type.

**Steps**

1. Read the qualifying shift type names with no explicit ordering.
2. For each, load the cached document and call the marking method with the manual flag left false.
3. The method checks write permission, then the configuration, fetches the punches and marks attendance directly.

**Refused when**

- The call is refused for a shift when the session user lacks write permission on it; the exception stops the whole run.

**Edge cases**

- An exception on one shift leaves all shifts after it unprocessed in this run.
- Work that the marking of earlier groups or batches already committed stays; only uncommitted changes are rolled back and the job is recorded as failed.
- The threshold of more than 1000 punches that queues a job applies only to manual triggering ([H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167)), not to this run.

**Porting notes**

- Queued on the long queue at the start of each hour, not again while the same job is still queued or running.
- The order relative to the sync-time job ([H-ATTEND-182](/kb/rules/h-attend-2/#h-attend-182)) is not guaranteed because due jobs are queued in shuffled order.
- Apply [H-ATTEND-334](/kb/rules/h-attend-3/#h-attend-334) to the list of shift types.

**Evidence** [shift_type.py L489–494](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L489-L494) `process_auto_attendance_for_all_shifts`; [shift_type.py L115–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L115-L139) `ShiftType.process_auto_attendance`; [shift_type.py L141–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L141-L146) `ShiftType.has_incorrect_shift_config`; [shift_type.py L190–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L190-L203) `ShiftType._process`; [hooks.py L266–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L266-L269) `<module>`; [scheduled_job_type.py L107–129](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L107-L129) `ScheduledJobType.get_next_execution`; [scheduled_job_type.py L71–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L71-L86) `ScheduledJobType.enqueue`; [scheduled_job_type.py L146–164](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L146-L164) `ScheduledJobType.execute`; [scheduler.py L133–150](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/scheduler.py#L133-L150) `enqueue_events`; [scheduled_job_type.py L190–191](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/scheduled_job_type/scheduled_job_type.py#L190-L191) `ScheduledJobType.get_queue_name`

---

<a id="h-attend-184"></a>

### H-ATTEND-184 · Attendance form shortcuts

`defaulting` · trigger `client` · applies to Attendance · confidence high

On refresh set today only for a new local mark lacking a date. Only submitted Absent records offer a new Attendance Request populated with employee and both endpoints set to the attendance date.

**Conditions**

- Defaulting requires a local undated mark.
- The correction shortcut requires submitted Absent attendance.

**Evidence** [attendance.js L4–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.js#L4-L28) `<module>`

---

<a id="h-attend-185"></a>

### H-ATTEND-185 · Employee picker eligibility

`report` · trigger `client` · applies to Attendance, Shift Request · confidence high

Attendance, bulk marking and shift requests search Active or Suspended employees with document status below 2. Match the supplied search field or any distinct name, display name, configured search or title field by substring and apply supplied filters and user match conditions. Omit match conditions only for the Employee permission-bypass flag with select access for select-only users or read otherwise. Order by match position after stripping percent signs first in name then display name, using 99999 for no position, then descending index, name and display name. Apply requested offset and page length.

**Conditions**

- The browser requests an employee link search.
- Permission bypass needs both the correct flag and access.

**Evidence** [attendance.js L10–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.js#L10-L14) `<module>`; [attendance_list.js L27–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance_list.js#L27-L37) `<module>`; [shift_request.js L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.js#L15-L16) `<module>`; [queries.js L176–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L176-L178) `<module>`; [queries.py L30–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L30-L74) `employee_query`; [queries.py L1173–1182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1173-L1182) `get_fields`

---

<a id="h-attend-186"></a>

### H-ATTEND-186 · Suggest a shift without overwriting edits

`defaulting` · trigger `client` · applies to Attendance, Attendance Request · confidence high

On employee or date changes in attendance, or employee or start changes on a request, call [H-ATTEND-039](/kb/rules/h-attend-1/#h-attend-039) only when employee and relevant date exist and shift is empty. Request default consideration. Use a truthy response only if shift is still empty when it arrives.

**Conditions**

- Both inputs exist, shift is blank and remains blank when a shift returns.

**Evidence** [attendance.js L31–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.js#L31-L60) `<module>`; [attendance_request.js L32–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.js#L32-L61) `<module>`

---

<a id="h-attend-187"></a>

### H-ATTEND-187 · Calendar and list status signaling

`report` · trigger `client` · applies to Attendance · confidence high

The monthly calendar uses [H-ATTEND-030](/kb/rules/h-attend-1/#h-attend-030) with the attendance date as both endpoints and a neutral holiday class. Absent and On Leave show danger, Half Day warning and remaining attendance success. List filters use exact status, with red for absence or leave, orange for half days and green for Present or Work From Home.

**Evidence** [attendance_calendar.js L3–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance_calendar.js#L3-L30) `<module>`; [attendance_list.js L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance_list.js#L1-L12) `<module>`

---

<a id="h-attend-188"></a>

### H-ATTEND-188 · Open bulk marking

`defaulting` · trigger `client` · applies to Attendance · confidence high

Offer bulk marking only with create permission. Require an employee, start, end and one of Present, Absent, Half Day or Work From Home. Default end to today and start to this month's first day except on the first, when it starts the previous month. Shift and holiday exclusion are optional. Hide the date and day sections initially.

**Conditions**

- Attendance creation is permitted.

**Evidence** [attendance_list.js L13–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance_list.js#L13-L97) `<module>`

---

<a id="h-attend-189"></a>

### H-ATTEND-189 · Populate selectable dates

`defaulting` · trigger `client` · applies to Attendance · confidence high

An employee change toggles the period section, hides and clears day options, resets exhaustion and holiday exclusion, and caps the end picker at today. Requery synchronously on reset, date or holiday-option change with employee and both dates populated. Show status and holiday choices, preselect all returned dates with day-month-year labels and original values, and record whether the list is empty.

**Conditions**

- Employee, start and end exist for lookup.

**Steps**

1. An employee change toggles the period section, hides and clears day options, resets exhaustion and holiday exclusion, and caps the end picker at today.
2. Requery synchronously on reset, date or holiday-option change with employee and both dates populated.
3. Show status and holiday choices, preselect all returned dates with day-month-year labels and original values, and record whether the list is empty.

**Evidence** [attendance_list.js L132–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance_list.js#L132-L189) `<module>`; [attendance_list.js L44–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance_list.js#L44-L89) `<module>`

---

<a id="h-attend-190"></a>

### H-ATTEND-190 · Confirm bulk marking

`state` · trigger `client` · applies to Attendance · confidence high

When the dialog is confirmed with no unmarked day left, the user is told that the period is already marked for the employee and nothing is sent. Otherwise the browser asks for confirmation of the status and employee and sends the dialog data only if the user agrees. In both cases the dialog is hidden and the list is refreshed immediately, without waiting for the confirmation answer or the server response.

**Conditions**

- The server request is sent only when unmarked days remain and the user confirms.

**Steps**

1. If no unmarked day is left, show the already-marked message.
2. Otherwise ask for confirmation and call `mark_bulk_attendance` with the dialog data only when confirmed.
3. In both branches hide the dialog and refresh the list at once.

**Refused when**

- An exhausted period prevents submission and identifies the employee and dates.

**Evidence** [attendance_list.js L98–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance_list.js#L98-L128) `<module>`

---

<a id="h-attend-191"></a>

### H-ATTEND-191 · Draft request warnings

`report` · trigger `client` · applies to Attendance Request · confidence high

On refreshing a saved draft clear the headline, display any supplied shift warning with its severity and fetch [H-ATTEND-051](/kb/rules/h-attend-1/#h-attend-051). For nonempty results reset the dashboard and display the warning table. New and nondraft records skip this flow. The warning block says the listed dates will be skipped or overwritten on submission and shows one row per warning with the date in the user date format, the action, the reason and the existing record (`record`).

**Conditions**

- The request is saved with document status 0.

**Steps**

1. On refreshing a saved draft clear the headline, display any supplied shift warning with its severity and fetch [H-ATTEND-051](/kb/rules/h-attend-1/#h-attend-051).
2. For nonempty results reset the dashboard and display the warning table.
3. New and nondraft records skip this flow.

**Evidence** [attendance_request.js L3–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.js#L3-L30) `<module>`; [attendance_warnings.html L1–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_warnings.html#L1-L25) `<module>`

---

<a id="h-attend-192"></a>

### H-ATTEND-192 · Initialize the attendance tool

`defaulting` · trigger `client` · applies to Employee Attendance Tool · confidence high

Set today on load. On refresh clear main status, shift and other-half status and zero late and early flags. Refresh and date changes both hide selection and marked groups, disable saving and prioritize employee retrieval. Server save, list, count, statistics, database insert, update and delete methods perform no operation.

**Steps**

1. Set today on load.
2. On refresh clear main status, shift and other-half status and zero late and early flags.
3. Refresh and date changes both hide selection and marked groups, disable saving and prioritize employee retrieval.
4. Server save, list, count, statistics, database insert, update and delete methods perform no operation.

**Evidence** [employee_attendance_tool.js L1–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.js#L1-L35) `<module>`; [employee_attendance_tool.py L39–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L39-L40) `EmployeeAttendanceTool.save`; [employee_attendance_tool.py L43–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L43-L44) `EmployeeAttendanceTool.get_list`; [employee_attendance_tool.py L47–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L47-L48) `EmployeeAttendanceTool.get_count`; [employee_attendance_tool.py L51–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L51-L52) `EmployeeAttendanceTool.get_stats`; [employee_attendance_tool.py L54–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L54-L55) `EmployeeAttendanceTool.db_insert`; [employee_attendance_tool.py L57–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L57-L58) `EmployeeAttendanceTool.db_update`; [employee_attendance_tool.py L60–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L60-L61) `EmployeeAttendanceTool.delete`

---

<a id="h-attend-193"></a>

### H-ATTEND-193 · Display selectable attendance groups

`report` · trigger `client` · applies to Employee Attendance Tool · confidence high

With a date, request [H-ATTEND-059](/kb/rules/h-attend-1/#h-attend-059) using date, organizational filters, shift and shift-filter flag. Show existing marks only when available. When either selectable group exists, show status controls and headings for populated groups and the separator only for both. Build initially unchecked select-all controls with escaped employee identifier and name and offer marking. If neither has entries report that marking is complete.

**Conditions**

- The user requests employees and the date is populated.

**Steps**

1. With a date, request [H-ATTEND-059](/kb/rules/h-attend-1/#h-attend-059) using date, organizational filters, shift and shift-filter flag.
2. Show existing marks only when available.
3. When either selectable group exists, show status controls and headings for populated groups and the separator only for both.
4. Build initially unchecked select-all controls with escaped employee identifier and name and offer marking.
5. If neither has entries report that marking is complete.

**Edge cases**

- A selection control is rebuilt only when its new list is non-empty. If one group becomes empty after an earlier fetch, its old checkboxes are not cleared, only its status field and heading are hidden, so entries still checked there can be read when marking is attempted.
- When both groups are empty the function only shows the completion message; it does not hide a selection section or remove a mark button left from an earlier fetch.

**Evidence** [employee_attendance_tool.js L37–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.js#L37-L136) `<module>`

---

<a id="h-attend-194"></a>

### H-ATTEND-194 · Marked employee table

`report` · trigger `client` · applies to Employee Attendance Tool · confidence high

Show or refresh a read-only, filterable, unsortable table with escaped employee identifier and display name, status, escaped shift and leave type. Use green for Present and Work From Home, red for Absent, orange for Half Day and blue for On Leave.

**Evidence** [employee_attendance_tool.js L138–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.js#L138-L221) `<module>`

---

<a id="h-attend-195"></a>

### H-ATTEND-195 · Require selections and matching statuses

`validation` · trigger `client` · applies to Employee Attendance Tool · confidence high

When marking, collect checked employee identifiers separately for unmarked and partially marked groups, treating absent controls as empty. Check selection first and require the corresponding status for each nonempty list.

**Conditions**

- Marking is requested and each selected group must have its own status.

**Refused when**

- No selection prompts for employees.
- An unmarked selection without main status requires one.
- A half-marked selection without other-half status requires one.

**Evidence** [employee_attendance_tool.js L222–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.js#L222-L261) `<module>`

---

<a id="h-attend-196"></a>

### H-ATTEND-196 · Send the selected attendance groups

`state` · trigger `client` · applies to Employee Attendance Tool · confidence high

Send both lists, both statuses, date, late and early flags and shift. Enable half marking only for a nonempty half list. The payload omits the company filter. On a response without an exception show success and refresh the form. The form refresh after success runs the reset described in [H-ATTEND-192](/kb/rules/h-attend-2/#h-attend-192), which clears the chosen statuses, shift and flags and hides both groups.

**Conditions**

- Group validation succeeds.
- Success feedback requires no returned exception.

**Steps**

1. Send both lists, both statuses, date, late and early flags and shift.
2. Enable half marking only for a nonempty half list.
3. The payload omits the company filter.
4. On a response without an exception show success and refresh the form.

**Evidence** [employee_attendance_tool.js L263–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.js#L263-L291) `<module>`

---

<a id="h-attend-197"></a>

### H-ATTEND-197 · Refresh check-in shifts

`state` · trigger `client` · applies to Employee Checkin · confidence high

Warn that off-shift punches are excluded and mark them yellow in the list. Offer form recalculation only on saved unlinked logs. On response announce either the shift or its absence, mark dirty and save in both cases. The list action sends all checked names to [H-ATTEND-075](/kb/rules/h-attend-1/#h-attend-075) without that form guard.

**Conditions**

- Form recalculation requires a saved unlinked log.
- List recalculation uses the checked rows.

**Steps**

1. Warn that off-shift punches are excluded and mark them yellow in the list.
2. Offer form recalculation only on saved unlinked logs.
3. On response announce either the shift or its absence, mark dirty and save in both cases.
4. The list action sends all checked names to [H-ATTEND-075](/kb/rules/h-attend-1/#h-attend-075) without that form guard.

**Evidence** [employee_checkin.js L4–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.js#L4-L57) `<module>`; [employee_checkin_list.js L1–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin_list.js#L1-L18) `<module>`

---

<a id="h-attend-198"></a>

### H-ATTEND-198 · Read browser coordinates on forms

`defaulting` · trigger `client` · applies to Employee Checkin, Shift Location · confidence high

Hide location controls on both check-in and workplace forms, including the workplace radius, when HR tracking is disabled. The location action freezes the form and requests browser coordinates with a 10000 millisecond timeout. Set latitude then longitude then invoke the document geometry method. Always unfreeze after completion.

**Conditions**

- The location action is invoked.

**Steps**

1. Hide location controls on both check-in and workplace forms, including the workplace radius, when HR tracking is disabled.
2. The location action freezes the form and requests browser coordinates with a 10000 millisecond timeout.
3. Set latitude then longitude then invoke the document geometry method.
4. Always unfreeze after completion.

**Settings**

- HR Settings `allow_geolocation_tracking` controls visibility.

**Refused when**

- An unsupported browser hides the map and reports the missing capability.
- Denied access prompts the user to enable location.
- Other failures show the error code and escaped detail or an unknown failure.

**Evidence** [employee_checkin.js L16–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.js#L16-L26) `<module>`; [shift_location.js L5–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.js#L5-L26) `<module>`; [index.js L182–242](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L182-L242) `<module>`; [__init__.py L102–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L102-L110) `get_hr_settings`

---

<a id="h-attend-199"></a>

### H-ATTEND-199 · Choose the next self-service punch

`defaulting` · trigger `client` · applies to Employee Checkin · confidence high

Resolve an Active employee for the session user or open a new document on the primary action without one. For a match, offer another-employee entry only with create rights and use tracking settings for self-service. On setup and before rendering, read the latest visible employee log by descending time, limited to one. Offer OUT after IN and IN otherwise, even without a log. Use the first-punch empty state only without active list filters.

**Conditions**

- A current Active employee enables self-service.
- The additional employee button requires create access.

**Steps**

1. Resolve an Active employee for the session user or open a new document on the primary action without one.
2. For a match, offer another-employee entry only with create rights and use tracking settings for self-service.
3. On setup and before rendering, read the latest visible employee log by descending time, limited to one.
4. Offer OUT after IN and IN otherwise, even without a log.
5. Use the first-punch empty state only without active list filters.

**Evidence** [employee_checkin_list.js L20–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin_list.js#L20-L117) `<module>`; [__init__.py L43–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L43-L60) `get_current_employee_info`

---

<a id="h-attend-200"></a>

### H-ATTEND-200 · Confirm punch location

`state` · trigger `client` · applies to Employee Checkin · confidence high

Capture the current timestamp immediately. Without tracking submit directly. With tracking freeze while obtaining position with a 10000 millisecond timeout and loading map assets, then unfreeze. Require confirmation showing read-only time and coordinates at precision 7 and a disabled map with longitude first. Submit the originally captured values and close only on success.

**Conditions**

- Tracking is enabled for confirmation.
- Only confirmed coordinates proceed.

**Steps**

1. Capture the current timestamp immediately.
2. Without tracking submit directly.
3. With tracking freeze while obtaining position with a 10000 millisecond timeout and loading map assets, then unfreeze.
4. Require confirmation showing read-only time and coordinates at precision 7 and a disabled map with longitude first.
5. Submit the originally captured values and close only on success.

**Refused when**

- Position or map loading failure stops insertion, displays a location error and offers retry with a fresh capture.

**Edge cases**

- For a user whose roles give no write access at permission level 1, the server replaces the captured time on insert, as described in [H-ATTEND-348](/kb/rules/h-attend-3/#h-attend-348).

**Evidence** [employee_checkin_list.js L120–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin_list.js#L120-L217) `<module>`; [index.js L182–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L182-L220) `<module>`

---

<a id="h-attend-201"></a>

### H-ATTEND-201 · Prevent concurrent browser submissions

`state` · trigger `client` · applies to Employee Checkin · confidence high

Ignore repeated submissions while a punch is in progress. Insert the resolved employee, chosen direction, captured time and any coordinates. Announce off-shift exclusion in orange or success in green, refresh direction and list, then return the check-in. Catch errors without returning a document and always release the busy flag.

**Conditions**

- No submission is already in progress.

**Steps**

1. Ignore repeated submissions while a punch is in progress.
2. Insert the resolved employee, chosen direction, captured time and any coordinates.
3. Announce off-shift exclusion in orange or success in green, refresh direction and list, then return the check-in.
4. Catch errors without returning a document and always release the busy flag.

**Edge cases**

- The captured time sent by the browser is kept only if the user may write the `time` field, see [H-ATTEND-348](/kb/rules/h-attend-3/#h-attend-348).

**Evidence** [employee_checkin_list.js L219–251](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin_list.js#L219-L251) `<module>`

---

<a id="h-attend-202"></a>

### H-ATTEND-202 · Fetch overtime from the draft form

`defaulting` · trigger `client` · applies to Overtime Slip · confidence high

Employee or posting-date changes call date derivation only when both exist. The detail action appears only in draft and requires employee, posting date and company. Call [H-ATTEND-092](/kb/rules/h-attend-1/#h-attend-092) for eligible drafts and refresh after either server operation. The date derivation method is `get_frequency_and_dates` ([H-ATTEND-089](/kb/rules/h-attend-1/#h-attend-089)).

**Conditions**

- The user changes the employee or posting date and both values exist.
- Draft detail fetch additionally needs company.

**Refused when**

- Missing employee, posting date or company prevents detail fetch and prompts for all three.

**Evidence** [overtime_slip.js L4–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.js#L4-L51) `<module>`

---

<a id="h-attend-203"></a>

### H-ATTEND-203 · Bind the shift calendar

`report` · trigger `client` · applies to Shift Assignment · confidence high

The Shift Assignment calendar takes its events from `get_events` ([H-ATTEND-116](/kb/rules/h-attend-1/#h-attend-116)). It maps `start_date` to the event start, `end_date` to the event end and `name` to the event identifier, maps the all-day and user-time-zone conversion keys (`allDay`, `convertToUserTz`) to the same names, and sets the `docstatus` entry of the field map to 1.

**Evidence** [shift_assignment_calendar.js L4–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment_calendar.js#L4-L14) `<module>`

---

<a id="h-attend-204"></a>

### H-ATTEND-204 · Launch tools from shift lists

`defaulting` · trigger `client` · applies to Shift Assignment, Shift Location, Shift Request, Shift Schedule, Shift Schedule Assignment, Shift Type · confidence high

Shift assignment, location and type lists open the assignment tool for direct shifts. Schedule and schedule assignment lists select schedule mode and request lists select processing. Initialize a new tool with default company and Active status. Also offer the roster at `/hr/roster` through the HR route.

**Evidence** [shift_assignment_list.js L1–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment/shift_assignment_list.js#L1-L3) `<module>`; [shift_location_list.js L1–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location_list.js#L1-L3) `<module>`; [shift_request_list.js L1–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request_list.js#L1-L4) `<module>`; [shift_schedule_list.js L1–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule_list.js#L1-L3) `<module>`; [shift_schedule_assignment_list.js L1–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule_assignment/shift_schedule_assignment_list.js#L1-L3) `<module>`; [shift_type_list.js L1–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type_list.js#L1-L3) `<module>`; [index.js L261–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L261-L281) `<module>`; [hooks.py L88–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L88-L88) `<module>`

---

<a id="h-attend-205"></a>

### H-ATTEND-205 · Launch tools from shift forms

`defaulting` · trigger `client` · applies to Shift Location, Shift Schedule, Shift Type · confidence high

Offer the roster and a new assignment tool on saved shift types and locations, preselecting direct assignment and the source type or location. Only submitted schedules offer the corresponding schedule action seeded with that schedule. Set the default company and Active status.

**Conditions**

- The type or location is saved, or the schedule is submitted.

**Evidence** [shift_location.js L17–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.js#L17-L21) `<module>`; [shift_schedule.js L4–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_schedule/shift_schedule.js#L4-L12) `<module>`; [shift_type.js L4–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.js#L4-L11) `<module>`; [index.js L283–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L283-L302) `<module>`

---

<a id="h-attend-206"></a>

### H-ATTEND-206 · Refresh assignment candidates

`defaulting` · trigger `client` · applies to Shift Assignment Tool · confidence high

Configure Employee advanced filters, retaining field, operator and value only for truthy values. Refresh, action changes, quick and advanced filters, assignment fields, approver and request filters requery candidates. If editing either date pair reverses it, clear the opposite date. Show an empty table instead of querying for direct or recurring actions missing their type or schedule respectively or missing start. Otherwise send advanced filters or an empty list.

**Conditions**

- Direct searches require type and start.
- Recurring searches require schedule and start.
- Request processing bypasses those prerequisites.

**Steps**

1. Configure Employee advanced filters, retaining field, operator and value only for truthy values.
2. Refresh, action changes, quick and advanced filters, assignment fields, approver and request filters requery candidates.
3. If editing either date pair reverses it, clear the opposite date.
4. Show an empty table instead of querying for direct or recurring actions missing their type or schedule respectively or missing start.
5. Otherwise send advanced filters or an empty list.

**Evidence** [shift_assignment_tool.js L4–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.js#L4-L99) `<module>`; [shift_assignment_tool.js L138–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.js#L138-L153) `<module>`; [index.js L52–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L52-L74) `<module>`

---

<a id="h-attend-207"></a>

### H-ATTEND-207 · Switch assignment tool modes

`report` · trigger `client` · applies to Shift Assignment Tool · confidence high

Clear prior actions. Offer the relevant assignment action with employee identifier, name, branch, department and default shift. Otherwise offer Approve and Reject for request rows showing request link, employee, type and date bounds. Provide filterable checkbox tables with noneditable columns and clear checked rows on refresh.

**Evidence** [shift_assignment_tool.js L101–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.js#L101-L136) `<module>`; [shift_assignment_tool.js L155–248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.js#L155-L248) `<module>`; [index.js L76–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L76-L113) `<module>`

---

<a id="h-attend-208"></a>

### H-ATTEND-208 · Confirm checked shifts and requests

`validation` · trigger `client` · applies to Shift Assignment Tool · confidence high

Extract checked employee identifiers for assignments or request name and employee pairs for decisions. Test all currently required fields except the new-name control before testing selection. Confirm the count and action or decision, then invoke the matching bulk method with the form frozen only on confirmation.

**Conditions**

- Required values and checked rows exist and the user confirms.

**Steps**

1. Extract checked employee identifiers for assignments or request name and employee pairs for decisions.
2. Test all currently required fields except the new-name control before testing selection.
3. Confirm the count and action or decision, then invoke the matching bulk method with the form frozen only on confirmation.

**Refused when**

- Falsy required values stop the action with their labels.
- Empty selections prompt for at least one employee or request.

**Evidence** [shift_assignment_tool.js L251–308](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.js#L251-L308) `<module>`; [index.js L29–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L29-L50) `<module>`

---

<a id="h-attend-209"></a>

### H-ATTEND-209 · Show bulk results

`integration` · trigger `client` · applies to Shift Assignment Tool · confidence high

Disable saving and replace listeners for direct assignment, recurring assignment and decision completion. Show failures with an error-log link and successes with employee and document links. Use red for failures alone, orange for mixed results and green otherwise. Refresh when the success property is truthy, including an empty array in the browser.

**Conditions**

- A subscribed completion event arrives.

**Evidence** [shift_assignment_tool.js L9–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_assignment_tool/shift_assignment_tool.js#L9-L30) `<module>`; [index.js L115–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L115-L180) `<module>`

---

<a id="h-attend-210"></a>

### H-ATTEND-210 · Search approvers for shift requests

`permission` · trigger `client` · applies to Shift Request · confidence high

Supply the employee and request type. Include the employee's enabled personal shift approver regardless of search text. Walk enabled departments enclosing the employee department including itself by descending left boundary, adding enabled shift approvers whose user names contain the search text. Return distinct user, first-name and last-name tuples without explicit pagination. Ancestor suggestions can fail [H-ATTEND-148](/kb/rules/h-attend-2/#h-attend-148).

**Conditions**

- The employee exists.
- The user is the employee user, can read that employee, is a personal leave, expense or shift approver or is among the returned approvers.

**Steps**

1. Supply the employee and request type.
2. Include the employee's enabled personal shift approver regardless of search text.
3. Walk enabled departments enclosing the employee department including itself by descending left boundary, adding enabled shift approvers whose user names contain the search text.
4. Return distinct user, first-name and last-name tuples without explicit pagination.
5. Ancestor suggestions can fail [H-ATTEND-148](/kb/rules/h-attend-2/#h-attend-148).

**Refused when**

- Missing selection requires an employee first.
- A missing employee record is refused as unknown.
- Users outside the permitted group receive a permission failure.
- No results prompt configuration of employee or department approvers.

**Evidence** [shift_request.js L4–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.js#L4-L16) `<module>`; [department_approver.py L16–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L16-L60) `<module>`; [department_approver.py L76–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L76-L138) `get_approvers`

---

<a id="h-attend-211"></a>

### H-ATTEND-211 · Start manual automatic marking

`validation` · trigger `client` · applies to Shift Type · confidence high

Only saved types offer marking. Check automatic marking, processing start and last sync in order, scrolling to the first missing setting. If complete, call [H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167) in manual mode with the form frozen and display the response.

**Conditions**

- The type is saved and all three settings are populated.

**Steps**

1. Only saved types offer marking.
2. Check automatic marking, processing start and last sync in order, scrolling to the first missing setting.
3. If complete, call [H-ATTEND-167](/kb/rules/h-attend-2/#h-attend-167) in manual mode with the form frozen and display the response.

**Refused when**

- Disabled automation requires setup.
- Missing processing start prompts for a date.
- Absent synchronization time prompts for the last sync.

**Evidence** [shift_type.js L4–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.js#L4-L41) `<module>`

---

<a id="h-attend-212"></a>

### H-ATTEND-212 · Clear dependent shift values

`state` · trigger `client` · applies to Shift Type · confidence high

Turning automatic sync on clears the last check-in sync field. Turning overtime off clears the overtime type. The opposite changes do not repopulate either field.

**Conditions**

- The sync switch becomes true or overtime becomes false.

**Evidence** [shift_type.js L43–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.js#L43-L54) `<module>`

---

<a id="h-attend-213"></a>

### H-ATTEND-213 · Attendance identity and lifecycle

`naming` · trigger `before_insert` · applies to Attendance · confidence high

Attendance is a submittable document. Use the required naming series field with pattern `HR-ATT-.YYYY.-`. The definition enables import, bulk editing, change tracking. Default ordering uses `creation` descending.

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L1–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L1-L40) `<module>`; [attendance.json L259–331](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L259-L331) `<module>`; [attendance.json L41–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L41-L63) `<module>`

---

<a id="h-attend-214"></a>

### H-ATTEND-214 · Attendance fields from Series through Employee Name

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Series (`naming_series`) is a selection from `HR-ATT-.YYYY.-` (required, excluded from copying, set only once). Employee (`employee`) is a link to Employee (required). Employee Name (`employee_name`) is a Data field (read-only, fetched from `employee.employee_name`).

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L48–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L48-L58) `<module>`; [attendance.json L59–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L59-L70) `<module>`; [attendance.json L71–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L71-L80) `<module>`

---

<a id="h-attend-215"></a>

### H-ATTEND-215 · Attendance Working Hours field

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Working Hours (`working_hours`) is a Float field (read-only, precision 2). The form shows `working_hours` when `working_hours` is truthy.

**Conditions**

- The form shows `working_hours` when `working_hours` is truthy.

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L81–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L81-L88) `<module>`

---

<a id="h-attend-216"></a>

### H-ATTEND-216 · Attendance Status field

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Status (`status`) is a selection from blank, Present, Absent, On Leave, Half Day, Work From Home (required, excluded from copying, default `Present`).

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L89–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L89-L101) `<module>`

---

<a id="h-attend-217"></a>

### H-ATTEND-217 · Attendance Leave Type field

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Leave Type (`leave_type`) is a link to Leave Type. The form shows and requires `leave_type` when `status` is On Leave or Half Day.

**Conditions**

- The form shows and requires `leave_type` when `status` is On Leave or Half Day.

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L102–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L102-L112) `<module>`

---

<a id="h-attend-218"></a>

### H-ATTEND-218 · Attendance fields from Leave Application through Department

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Leave Application (`leave_application`) is a link to Leave Application (read-only, excluded from copying). Attendance Date (`attendance_date`) is a Date field (required). Company (`company`) is a link to Company (required, read-only, configured to remember the last selection, fetched from `employee.company`). Department (`department`) is a link to Department (read-only, fetched from `employee.department`).

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L113–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L113-L120) `<module>`; [attendance.json L127–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L127-L136) `<module>`; [attendance.json L137–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L137-L148) `<module>`; [attendance.json L149–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L149-L156) `<module>`

---

<a id="h-attend-219"></a>

### H-ATTEND-219 · Attendance Attendance Request field

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Attendance Request (`attendance_request`) is a link to Attendance Request (read-only, excluded from copying).

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L163–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L163-L170) `<module>`

---

<a id="h-attend-220"></a>

### H-ATTEND-220 · Attendance Status for Other Half field

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Status for Other Half (`half_day_status`) is a selection from blank, Present, Absent (excluded from copying). The form shows `half_day_status` when `status` equals "Half Day".

**Conditions**

- The form shows `half_day_status` when `status` equals "Half Day".

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L216–223](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L216-L223) `<module>`

---

<a id="h-attend-221"></a>

### H-ATTEND-221 · Attendance Shift field

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

The optional shift field (`shift`) on Attendance links the mark to a Shift Type.

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L157–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L157-L162) `<module>`

---

<a id="h-attend-222"></a>

### H-ATTEND-222 · Attendance In Time field

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, In Time (`in_time`) is a Datetime field (read-only). The form shows `in_time` when `shift` is truthy.

**Conditions**

- The form shows `in_time` when `shift` is truthy.

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L198–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L198-L204) `<module>`

---

<a id="h-attend-223"></a>

### H-ATTEND-223 · Attendance Out Time field

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Out Time (`out_time`) is a Datetime field (read-only). The form shows `out_time` when `shift` is truthy.

**Conditions**

- The form shows `out_time` when `shift` is truthy.

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L205–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L205-L211) `<module>`

---

<a id="h-attend-224"></a>

### H-ATTEND-224 · Attendance fields from Late Entry through modify_half_day_status

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Late Entry (`late_entry`) is a checkbox (default `0`). Early Exit (`early_exit`) is a checkbox (default `0`). Amended From (`amended_from`) is a link to Attendance (read-only, excluded from copying, exempt from user permission filters, hidden in print). modify_half_day_status (`modify_half_day_status`) is a checkbox (hidden, default `0`).

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L181–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L181-L186) `<module>`; [attendance.json L187–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L187-L192) `<module>`; [attendance.json L171–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L171-L180) `<module>`; [attendance.json L224–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L224-L230) `<module>`

---

<a id="h-attend-225"></a>

### H-ATTEND-225 · Attendance Overtime field

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Overtime (`overtime_section`) is a section. The form shows `overtime_section` when `overtime_type` is truthy.

**Conditions**

- The form shows `overtime_section` when `overtime_type` is truthy.

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L231–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L231-L236) `<module>`

---

<a id="h-attend-226"></a>

### H-ATTEND-226 · Attendance fields from Overtime Type through Standard Working Hours

`data-model` · trigger `document metadata` · applies to Attendance · confidence high

On Attendance, Overtime Type (`overtime_type`) is a link to Overtime Type (read-only). Actual Overtime Duration (`actual_overtime_duration`) is a Float field (read-only). Standard Working Hours (`standard_working_hours`) is a Float field (read-only).

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L237–243](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L237-L243) `<module>`; [attendance.json L254–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L254-L259) `<module>`; [attendance.json L248–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L248-L253) `<module>`

---

<a id="h-attend-227"></a>

### H-ATTEND-227 · Attendance role grants

`permission` · trigger `permission check` · applies to Attendance · confidence high

At permission level 0, Attendance grants cancel, create, delete, email, print, read, report, share, submit, write rights to System Manager and HR Manager. At permission level 0, Attendance grants cancel, create, delete, email, export, import, print, read, report, share, submit, write rights to HR User. At permission level 0, Attendance grants email, export, print, read, report, select, share rights to Employee. None of these role rows grants amend, so although Attendance is submittable no listed role is given the right to amend a cancelled record.

**Evidence** [attendance.py L42–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L42-L42) `Attendance`; [attendance.json L271–331](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L271-L331) `<module>`; [attendance.json L267–271](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.json#L267-L271) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-228"></a>

### H-ATTEND-228 · Attendance Request identity and lifecycle

`naming` · trigger `before_insert` · applies to Attendance Request · confidence high

Attendance Request is a submittable document. Use the series expression `HR-ARQ-.YY.-.MM.-.#####`. The definition enables import, renaming, change tracking. Default ordering uses `creation` descending.

**Evidence** [attendance_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L20-L20) `AttendanceRequest`; [attendance_request.json L1–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L1-L28) `<module>`; [attendance_request.json L136–213](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L136-L213) `<module>`

---

<a id="h-attend-229"></a>

### H-ATTEND-229 · Attendance Request fields from Employee through Company

`data-model` · trigger `document metadata` · applies to Attendance Request · confidence high

On Attendance Request, Employee (`employee`) is a link to Employee (required). Employee Name (`employee_name`) is a Data field (read-only, fetched from `employee.employee_name`). Department (`department`) is a link to Department (read-only, fetched from `employee.department`). Company (`company`) is a link to Company (required, configured to remember the last selection, fetched from `employee.company`).

**Evidence** [attendance_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L20-L20) `AttendanceRequest`; [attendance_request.json L30–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L30-L37) `<module>`; [attendance_request.json L38–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L38-L44) `<module>`; [attendance_request.json L45–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L45-L52) `<module>`; [attendance_request.json L53–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L53-L61) `<module>`

---

<a id="h-attend-230"></a>

### H-ATTEND-230 · Attendance Request fields from From Date through Half Day

`data-model` · trigger `document metadata` · applies to Attendance Request · confidence high

On Attendance Request, From Date (`from_date`) is a Date field (required). To Date (`to_date`) is a Date field (required). Half Day (`half_day`) is a checkbox (default `0`).

**Evidence** [attendance_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L20-L20) `AttendanceRequest`; [attendance_request.json L66–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L66-L72) `<module>`; [attendance_request.json L73–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L73-L79) `<module>`; [attendance_request.json L80–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L80-L85) `<module>`

---

<a id="h-attend-231"></a>

### H-ATTEND-231 · Attendance Request Half Day Date field

`data-model` · trigger `document metadata` · applies to Attendance Request · confidence high

On Attendance Request, Half Day Date (`half_day_date`) is a Date field. The form shows and requires `half_day_date` when `half_day` is truthy.

**Conditions**

- The form shows and requires `half_day_date` when `half_day` is truthy.

**Evidence** [attendance_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L20-L20) `AttendanceRequest`; [attendance_request.json L86–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L86-L92) `<module>`

---

<a id="h-attend-232"></a>

### H-ATTEND-232 · Attendance Request fields from Include Holidays through Explanation

`data-model` · trigger `document metadata` · applies to Attendance Request · confidence high

On Attendance Request, Include Holidays (`include_holidays`) is a checkbox (default `0`). Shift (`shift`) is a link to Shift Type. Reason (`reason`) is a selection from Work From Home, On Duty (required). Explanation (`explanation`) is a Small Text field.

**Evidence** [attendance_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L20-L20) `AttendanceRequest`; [attendance_request.json L131–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L131-L137) `<module>`; [attendance_request.json L124–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L124-L130) `<module>`; [attendance_request.json L98–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L98-L105) `<module>`; [attendance_request.json L110–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L110-L114) `<module>`

---

<a id="h-attend-233"></a>

### H-ATTEND-233 · Attendance Request Amended From field

`data-model` · trigger `document metadata` · applies to Attendance Request · confidence high

On Attendance Request, Amended From (`amended_from`) is a link to Attendance Request (read-only, excluded from copying, hidden in print).

**Evidence** [attendance_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L20-L20) `AttendanceRequest`; [attendance_request.json L115–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L115-L123) `<module>`

---

<a id="h-attend-234"></a>

### H-ATTEND-234 · Attendance Request role grants

`permission` · trigger `permission check` · applies to Attendance Request · confidence high

At permission level 0, Attendance Request grants amend, cancel, create, delete, email, export, print, read, report, share, submit, write rights to System Manager and HR Manager and HR User. At permission level 0, Attendance Request grants create, delete, email, export, print, read, report, share, write rights to Employee.

**Evidence** [attendance_request.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L20-L20) `AttendanceRequest`; [attendance_request.json L148–213](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L148-L213) `<module>`; [attendance_request.json L144–148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.json#L144-L148) `<module>`; [docperm.json L64–73](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/docperm/docperm.json#L64-L73) `<module>`

---

<a id="h-attend-235"></a>

### H-ATTEND-235 · Employee Attendance Tool identity and lifecycle

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

Employee Attendance Tool is a virtual singleton.  The definition enables copying. Default ordering uses `creation` descending.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L1–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L1-L34) `<module>`; [employee_attendance_tool.json L186–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L186-L209) `<module>`

---

<a id="h-attend-236"></a>

### H-ATTEND-236 · Employee Attendance Tool Date field

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

On Employee Attendance Tool, Date (`date`) is a Date field (default `Today`).

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L36–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L36-L41) `<module>`

---

<a id="h-attend-237"></a>

### H-ATTEND-237 · Employee Attendance Tool Shift field

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

On Employee Attendance Tool, Shift (`shift`) is a link to Shift Type. The form makes `shift` required when `filter_by_shift` is truthy.

**Conditions**

- The form makes `shift` required when `filter_by_shift` is truthy.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L103–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L103-L109) `<module>`

---

<a id="h-attend-238"></a>

### H-ATTEND-238 · Employee Attendance Tool fields from Late Entry through Branch

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

On Employee Attendance Tool, Late Entry (`late_entry`) is a checkbox (default `0`). Early Exit (`early_exit`) is a checkbox (default `0`). Company (`company`) is a link to Company. Branch (`branch`) is a link to Branch.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L91–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L91-L96) `<module>`; [employee_attendance_tool.json L97–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L97-L102) `<module>`; [employee_attendance_tool.json L54–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L54-L59) `<module>`; [employee_attendance_tool.json L48–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L48-L53) `<module>`

---

<a id="h-attend-239"></a>

### H-ATTEND-239 · Employee Attendance Tool fields from Department through Designation

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

On Employee Attendance Tool, Department (`department`) is a link to Department. Filter by Shift (`filter_by_shift`) is a checkbox (default `0`). Employment Type (`employment_type`) is a link to Employment Type. Designation (`designation`) is a link to Designation.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L42–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L42-L47) `<module>`; [employee_attendance_tool.json L179–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L179-L184) `<module>`; [employee_attendance_tool.json L110–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L110-L115) `<module>`; [employee_attendance_tool.json L116–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L116-L121) `<module>`

---

<a id="h-attend-240"></a>

### H-ATTEND-240 · Employee Attendance Tool fields from Employee Grade through Status

`data-model` · trigger `document metadata` · applies to Employee Attendance Tool · confidence high

On Employee Attendance Tool, Employee Grade (`employee_grade`) is a link to Employee Grade. Get Employees (`get_employees`) is a Button field. Unmarked Employee Header (`unmarked_employee_header`) is an HTML control. Status (`status`) is a selection from blank, Present, Absent, Half Day, Work From Home.

**Evidence** [employee_attendance_tool.py L15–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.py#L15-L15) `EmployeeAttendanceTool`; [employee_attendance_tool.json L122–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L122-L127) `<module>`; [employee_attendance_tool.json L149–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L149-L153) `<module>`; [employee_attendance_tool.json L161–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L161-L166) `<module>`; [employee_attendance_tool.json L72–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_attendance_tool/employee_attendance_tool.json#L72-L78) `<module>`

---
