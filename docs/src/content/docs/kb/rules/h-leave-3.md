---
title: "H-LEAVE: rules 241 to 360"
description: "Rule catalogue for Leave management and holidays, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Leave management and holidays](/kb/hr/h-leave/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-leave-241"></a>

### H-LEAVE-241 · Missing calendar

`validation` · trigger `called-by:get_holiday_list_for_employee / get_holiday_list_ranges_for_employees` · applies to Holiday List Assignment, Holiday List · confidence high

When required resolution fails, refuse and identify employee, company and requested date with a link for assigning a holiday list.

**Conditions**

- When required resolution fails, refuse and identify employee, company and requested date with a link for assigning a holiday list.

**Refused when**

- When required resolution fails, refuse and identify employee, company and requested date with a link for assigning a holiday list.

**Evidence** [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`

---

<a id="h-leave-242"></a>

### H-LEAVE-242 · Direct target calendar

`integration` · trigger `called-by:get_upcoming_holidays` · applies to Holiday List Assignment, Holiday List · confidence high

Use only the named target’s assignments. Take the last starting on or before parsed `as_on` or today. Without a match return null, otherwise return name of list or list and start if `as_dict`.

**Conditions**

- Use only the named target’s assignments.
- Take the last starting on or before parsed `as_on` or today.
- Without a match return null, otherwise return name of list or list and start if `as_dict`.

**Steps**

1. Use only the named target’s assignments.
2. Take the last starting on or before parsed `as_on` or today.
3. Without a match return null, otherwise return name of list or list and start if `as_dict`.

**Edge cases**

- Without a match return null, otherwise return name of list or list and start if `as_dict`.

**Evidence** [holiday_list.py L294–306](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L294-L306) `get_assigned_holiday_list`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `getdate`

**Tests cited** `IntegrationTestHolidayListAssignment.test_fetch_correct_holiday_list_assignment`

---

<a id="h-leave-243"></a>

### H-LEAVE-243 · Assignment intervals

`calculation` · trigger `called-by:get_holiday_list_ranges_for_employees` · applies to Holiday List Assignment, Holiday List · confidence high

For each target in assignment order, begin at the later of assignment start and requested start. End at the earlier of requested end and day before next assignment, using requested end alone for the last. Keep nonreversed intervals only and omit empty targets. List expiry itself does not end assignment coverage.

**Conditions**

- For each target in assignment order, begin at the later of assignment start and requested start.
- End at the earlier of requested end and day before next assignment, using requested end alone for the last.
- Keep nonreversed intervals only and omit empty targets.

**Steps**

1. For each target in assignment order, begin at the later of assignment start and requested start.
2. End at the earlier of requested end and day before next assignment, using requested end alone for the last.
3. Keep nonreversed intervals only and omit empty targets.
4. List expiry itself does not end assignment coverage.

**Edge cases**

- Keep nonreversed intervals only and omit empty targets.

**Formula**

interval = intersection of requested bounds and assignment through eve of next assignment

**Evidence** [holiday_list.py L309–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L339) `build_effective_date_ranges_for_holiday_assignments`

**Tests cited** `IntegrationTestHolidayListAssignment.test_holiday_list_ranges_split_on_assignment_change`, `IntegrationTestHolidayListAssignment.test_holiday_list_ranges_include_assignments_inside_the_range`, `IntegrationTestHolidayListAssignment.test_holiday_list_ranges_after_holiday_list_expiry`

---

<a id="h-leave-244"></a>

### H-LEAVE-244 · Company gap coverage

`calculation` · trigger `called-by:get_holiday_list_ranges_for_employees` · applies to Holiday List Assignment, Holiday List · confidence high

Return the other ranges unchanged if either set is empty. Otherwise walk primary employee intervals by start and append intersections of company ranges with each uncovered gap, then the primary interval. Advance to day after its end. Fill the final gap through requested end likewise and sort by start.

**Conditions**

- Return the other ranges unchanged if either set is empty.
- Otherwise walk primary employee intervals by start and append intersections of company ranges with each uncovered gap, then the primary interval.
- Advance to day after its end.

**Steps**

1. Return the other ranges unchanged if either set is empty.
2. Otherwise walk primary employee intervals by start and append intersections of company ranges with each uncovered gap, then the primary interval.
3. Advance to day after its end.
4. Fill the final gap through requested end likewise and sort by start.

**Edge cases**

- Return the other ranges unchanged if either set is empty.
- Otherwise walk primary employee intervals by start and append intersections of company ranges with each uncovered gap, then the primary interval.

**Formula**

gap intersection = later start through earlier end when nonempty

**Evidence** [holiday_list.py L342–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L342-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`

**Tests cited** `IntegrationTestHolidayListAssignment.test_bulk_holiday_list_ranges_fall_back_to_company`

---

<a id="h-leave-245"></a>

### H-LEAVE-245 · Complete calendar coverage

`state` · trigger `called-by:get_holiday_list_ranges_for_employees` · applies to Holiday List Assignment, Holiday List · confidence high

Scan ranges by start from requested start, resolving each gap at its first date with employee then company assignment priority, including any trailing gap through requested end. Add a gap only on successful resolution, then add each existing range with parsed bounds and resume next day. Merge exactly adjacent equal lists by extending the prior end.

**Conditions**

- Scan ranges by start from requested start, resolving each gap at its first date with employee then company assignment priority, including any trailing gap through requested end.
- Add a gap only on successful resolution, then add each existing range with parsed bounds and resume next day.

**Steps**

1. Scan ranges by start from requested start, resolving each gap at its first date with employee then company assignment priority, including any trailing gap through requested end.
2. Add a gap only on successful resolution, then add each existing range with parsed bounds and resume next day.
3. Merge exactly adjacent equal lists by extending the prior end.

**Evidence** [holiday_list.py L179–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L215) `fill_uncovered_dates_with_assigned_holiday_list`; [holiday_list.py L192–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L192-L197) `fill_uncovered_dates_with_assigned_holiday_list.add_range`

**Tests cited** `IntegrationTestHolidayListAssignment.test_bulk_and_scalar_resolution_agree_for_backdated_periods`, `IntegrationTestHolidayListAssignment.test_holiday_list_ranges_split_on_assignment_change`, `IntegrationTestHolidayListAssignment.test_bulk_holiday_list_ranges_fall_back_to_company`

---

<a id="h-leave-246"></a>

### H-LEAVE-246 · Resolve many calendars

`integration` · trigger `called-by:get_holiday_list_ranges_for_employee / get_holidays_for_employee / get_holiday_dates_between_range` · applies to Holiday List Assignment, Holiday List · confidence high

Return an empty mapping for no employees. Parse dates, fetch assignments for employee keys and distinct nonempty companies together and construct effective intervals. For each employee fill employee gaps from company then resolve remaining gaps. Retain only nonempty results, raising for missing coverage at start only if requested, default false. The single employee wrapper looks up company, defaults errors on and returns that employee’s ranges or empty list.

**Conditions**

- Return an empty mapping for no employees.
- For each employee fill employee gaps from company then resolve remaining gaps.
- Retain only nonempty results, raising for missing coverage at start only if requested, default false.
- The single employee wrapper looks up company, defaults errors on and returns that employee’s ranges or empty list.

**Steps**

1. Return an empty mapping for no employees.
2. Parse dates, fetch assignments for employee keys and distinct nonempty companies together and construct effective intervals.
3. For each employee fill employee gaps from company then resolve remaining gaps.
4. Retain only nonempty results, raising for missing coverage at start only if requested, default false.
5. The single employee wrapper looks up company, defaults errors on and returns that employee’s ranges or empty list.

**Edge cases**

- Return an empty mapping for no employees.
- Parse dates, fetch assignments for employee keys and distinct nonempty companies together and construct effective intervals.
- Retain only nonempty results, raising for missing coverage at start only if requested, default false.
- The single employee wrapper looks up company, defaults errors on and returns that employee’s ranges or empty list.

**Porting notes**

- Related rules are [H-LEAVE-238](/kb/rules/h-leave-2/#h-leave-238), [H-LEAVE-243](/kb/rules/h-leave-3/#h-leave-243), [H-LEAVE-244](/kb/rules/h-leave-3/#h-leave-244), [H-LEAVE-245](/kb/rules/h-leave-3/#h-leave-245).

**Evidence** [holiday_list.py L137–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L137-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L120–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L120-L134) `get_holiday_list_ranges_for_employee`

**Tests cited** `IntegrationTestHolidayListAssignment.test_bulk_and_scalar_resolution_agree_for_backdated_periods`, `IntegrationTestHolidayListAssignment.test_holiday_list_ranges_include_assignments_inside_the_range`, `IntegrationTestHolidayListAssignment.test_bulk_holiday_list_ranges_fall_back_to_company`

---

<a id="h-leave-247"></a>

### H-LEAVE-247 · Clip calendar windows

`calculation` · trigger `called-by:get_employees_with_unmarked_attendance` · applies to Holiday List Assignment, Holiday List · confidence high

Parse dates and intersect each window with requested bounds. Preserve input order and list identity, omitting results whose start exceeds end.

**Conditions**

- Parse dates and intersect each window with requested bounds.

**Steps**

1. Parse dates and intersect each window with requested bounds.
2. Preserve input order and list identity, omitting results whose start exceeds end.

**Formula**

intersection = maximum start through minimum end

**Evidence** [holiday_list.py L396–409](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L396-L409) `clip_holiday_list_ranges`

**Tests cited** `IntegrationTestHolidayListAssignment.test_holiday_list_ranges_split_on_assignment_change`

---

<a id="h-leave-248"></a>

### H-LEAVE-248 · Single list holiday query

`integration` · trigger `called-by:get_dates_for_attendance / get_half_day_holidays_for_employee` · applies to Holiday List Assignment, Holiday List · confidence high

Select dates for one parent and inclusive range, adding weekly flag if `select_weekly_off`. When requested exclude weekly days by requiring `weekly_off` zero or require `is_half_day` one, combining both restrictions if both set. Default flags off. Return dictionaries if requested or pluck dates without explicit ordering.

**Conditions**

- Select dates for one parent and inclusive range, adding weekly flag if `select_weekly_off`.
- When requested exclude weekly days by requiring `weekly_off` zero or require `is_half_day` one, combining both restrictions if both set.
- Return dictionaries if requested or pluck dates without explicit ordering.

**Steps**

1. Select dates for one parent and inclusive range, adding weekly flag if `select_weekly_off`.
2. When requested exclude weekly days by requiring `weekly_off` zero or require `is_half_day` one, combining both restrictions if both set.
3. Default flags off.
4. Return dictionaries if requested or pluck dates without explicit ordering.

**Edge cases**

- When requested exclude weekly days by requiring `weekly_off` zero or require `is_half_day` one, combining both restrictions if both set.
- Return dictionaries if requested or pluck dates without explicit ordering.

**Evidence** [holiday_list.py L8–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L8-L36) `get_holiday_dates_between`

---

<a id="h-leave-249"></a>

### H-LEAVE-249 · Bulk holiday fetch

`integration` · trigger `called-by:get_holidays_in_ranges` · applies to Holiday List Assignment, Holiday List · confidence high

Flatten all keys’ ranges and return an empty mapping if none. Fetch holiday name, parent, date, description and weekly flag for distinct lists between minimum start and maximum end inclusive ordered by holiday date. Require `weekly_off` zero only when skipping weekly days. Group results by list.

**Conditions**

- Flatten all keys’ ranges and return an empty mapping if none.
- Require `weekly_off` zero only when skipping weekly days.

**Steps**

1. Flatten all keys’ ranges and return an empty mapping if none.
2. Fetch holiday name, parent, date, description and weekly flag for distinct lists between minimum start and maximum end inclusive ordered by holiday date.
3. Require `weekly_off` zero only when skipping weekly days.
4. Group results by list.

**Edge cases**

- Flatten all keys’ ranges and return an empty mapping if none.
- Require `weekly_off` zero only when skipping weekly days.

**Evidence** [holiday_list.py L67–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L102) `get_holidays_in_ranges_map`

**Tests cited** `IntegrationTestHolidayListAssignment.test_holidays_in_ranges_map_restricts_each_key_to_its_ranges`

---

<a id="h-leave-250"></a>

### H-LEAVE-250 · Partition holiday results

`integration` · trigger `called-by:get_holidays_in_ranges` · applies to Holiday List Assignment, Holiday List · confidence high

For each key walk its ranges sorted by start and retain holidays of each corresponding list inside that range inclusively. Omit empty keys and keep duplicates across overlapping windows. Single-range-list callers use a null key and return empty list for absent results.

**Conditions**

- For each key walk its ranges sorted by start and retain holidays of each corresponding list inside that range inclusively.

**Steps**

1. For each key walk its ranges sorted by start and retain holidays of each corresponding list inside that range inclusively.
2. Omit empty keys and keep duplicates across overlapping windows.
3. Single-range-list callers use a null key and return empty list for absent results.

**Edge cases**

- Omit empty keys and keep duplicates across overlapping windows.
- Single-range-list callers use a null key and return empty list for absent results.

**Evidence** [holiday_list.py L104–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L104-L117) `get_holidays_in_ranges_map`; [holiday_list.py L60–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L60-L64) `get_holidays_in_ranges`

**Tests cited** `IntegrationTestHolidayListAssignment.test_holidays_in_ranges_map_restricts_each_key_to_its_ranges`, `TestLeaveApplication.test_leave_days_across_two_holiday_lists`

---

<a id="h-leave-251"></a>

### H-LEAVE-251 · Holiday dates across assignments

`integration` · trigger `called-by:get_holidays; called-by:get_unmarked_days; called-by:ShiftType; called-by:OvertimeSlip; api (hrms.api holiday calendar)` · applies to Holiday List Assignment, Holiday List · confidence high

Resolve employee intervals with missing-list exceptions enabled by default. Pass `skip_weekly_offs` to the holiday lookup. Return rows with `as_dict` or dates otherwise. The `select_weekly_offs` argument does not alter the query.

**Conditions**

- Resolve employee intervals with missing-list exceptions enabled by default.
- Pass `skip_weekly_offs` to the holiday lookup.
- Return rows with `as_dict` or dates otherwise.

**Steps**

1. Resolve employee intervals with missing-list exceptions enabled by default.
2. Pass `skip_weekly_offs` to the holiday lookup.
3. Return rows with `as_dict` or dates otherwise.
4. The `select_weekly_offs` argument does not alter the query.

**Edge cases**

- Resolve employee intervals with missing-list exceptions enabled by default.
- Return rows with `as_dict` or dates otherwise.

**Porting notes**

- Related rules are [H-LEAVE-246](/kb/rules/h-leave-3/#h-leave-246), [H-LEAVE-249](/kb/rules/h-leave-3/#h-leave-249), [H-LEAVE-250](/kb/rules/h-leave-3/#h-leave-250).

**Evidence** [holiday_list.py L39–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L39-L57) `get_holiday_dates_between_range`; [attendance.py L466–468](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L466-L468) `get_unmarked_days`; [shift_type.py L314–316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_type/shift_type.py#L314-L316) `ShiftType.get_dates_for_attendance`; [overtime_slip.py L352–354](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L352-L354) `OvertimeSlip.get_holiday_map`; [__init__.py L177–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L177-L179) `get_holidays_for_calendar`

**Tests cited** `TestLeaveApplication.test_leave_days_across_two_holiday_lists`

---

<a id="h-leave-252"></a>

### H-LEAVE-252 · HR holiday rows and strings

`integration` · trigger `called-by:CompensatoryLeaveRequest.validate_holidays; called-by:LeaveApplication attendance update; called-by:add_holidays; called-by:get_payroll_period_days; called-by:attendance calendar; called-by:employee holiday reminders` · applies to Holiday List Assignment, Holiday List · confidence high

Resolve employee ranges with `raise_exception` default true and skip weekly days only for `only_non_weekly`, default false. Return holiday rows. The date-only wrapper uses those defaults and converts each date to a string.

**Conditions**

- Resolve employee ranges with `raise_exception` default true and skip weekly days only for `only_non_weekly`, default false.
- The date-only wrapper uses those defaults and converts each date to a string.

**Steps**

1. Resolve employee ranges with `raise_exception` default true and skip weekly days only for `only_non_weekly`, default false.
2. Return holiday rows.
3. The date-only wrapper uses those defaults and converts each date to a string.

**Edge cases**

- The calendar caller and the reminder caller may override the default refusal for a missing list; the date-only wrapper always keeps it and includes weekly offs.

**Porting notes**

- Related rules are [H-LEAVE-246](/kb/rules/h-leave-3/#h-leave-246), [H-LEAVE-250](/kb/rules/h-leave-3/#h-leave-250).

**Evidence** [utils.py L740–745](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L740-L745) `get_holiday_dates_for_employee`; [utils.py L748–764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L748-L764) `get_holidays_for_employee`; [payroll_period.py L74–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L74-L77) `get_payroll_period_days`; [leave_application.py L1498–1498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1498-L1498) `add_holidays`; [compensatory_leave_request.py L61–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L61-L62) `CompensatoryLeaveRequest.validate_holidays`; [attendance.py L296–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L296-L297) `add_holidays`; [employee_reminders.py L52–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L52-L54) `send_advance_holiday_reminders`

**Tests cited** `TestLeaveApplication.test_attendance_update_for_exclude_holidays`, `TestLeaveApplication.test_leave_days_across_two_holiday_lists`

---

<a id="h-leave-253"></a>

### H-LEAVE-253 · Holiday cache cleanup

`automation` · trigger `on_update / on_trash` · applies to Holiday List Assignment, Holiday List · confidence high

Updating or trashing a Holiday List deletes the salary slip `HOLIDAYS_BETWEEN_DATES` cache key.

**Evidence** [holiday_list.py L412–415](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L412-L415) `invalidate_cache`; [hooks.py L191–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L191-L194) `<module>`

---

<a id="h-leave-254"></a>

### H-LEAVE-254 · Employee display fallback

`defaulting` · trigger `validate` · applies to Leave Encashment, Leave Allocation, Leave Application, Expense Claim · confidence high

Fetch `employee_name` from Employee only when an employee is set and the existing name is missing. Otherwise preserve the given name.

**Conditions**

- Fetch `employee_name` from Employee only when an employee is set and the existing name is missing.
- Otherwise preserve the given name.

**Steps**

1. Fetch `employee_name` from Employee only when an employee is set and the existing name is missing.
2. Otherwise preserve the given name.

**Edge cases**

- Fetch `employee_name` from Employee only when an employee is set and the existing name is missing.
- Otherwise preserve the given name.

**Evidence** [utils.py L55–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L55-L57) `set_employee_name`; [leave_encashment.py L23–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L23-L23) `LeaveEncashment.validate`; [leave_allocation.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L45-L45) `LeaveAllocation.validate`; [leave_application.py L79–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L79-L79) `LeaveApplication.validate`; [expense_claim.py L58–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L58-L58) `ExpenseClaim.validate`

---

<a id="h-leave-255"></a>

### H-LEAVE-255 · Apply work history changes

`state` · trigger `called-by:EmployeeTransfer.on_submit / EmployeeTransfer.on_cancel / EmployeePromotion.on_submit / EmployeePromotion.on_cancel` · applies to Employee, Employee Transfer, Employee Promotion · confidence high

Given a list of property changes, the system updates an Employee record in memory. With no changes it returns the record untouched. When not cancelling and the employee has no internal work history, it first appends a row holding the current branch, designation and department, starting at the joining date. For each change whose field exists on Employee it sets the field to the formatted new value, or to the formatted old (`current`) value when cancelling. When not cancelling and a department, designation or branch change is present, it appends a history row dated with the supplied date holding the raw new values. When cancelling it removes history rows instead ([H-LEAVE-257](/kb/rules/h-leave-3/#h-leave-257)). It finally recomputes row end dates ([H-LEAVE-258](/kb/rules/h-leave-3/#h-leave-258)) and returns the record; the caller saves it.

**Conditions**

- The list of changes is not empty.

**Steps**

1. Return the employee unchanged for empty details.
2. On ordinary changes with empty history seed branch, designation and department from joining.
3. For each detail with known Employee field metadata assign its formatted new value or current value on cancellation.
4. Append a dated row of raw changed department, designation and branch values only when any exist and not cancelling.
5. On cancellation run history deletion instead.
6. Recompute ends then return the employee.

**Edge cases**

- The new history row holds only the properties that changed; unchanged department, designation or branch are left blank on it.
- Changes naming a field that does not exist on Employee are ignored.
- Promotion cancellation passes no date.

**Porting notes**

- Related rules are [H-LEAVE-256](/kb/rules/h-leave-3/#h-leave-256), [H-LEAVE-257](/kb/rules/h-leave-3/#h-leave-257), [H-LEAVE-258](/kb/rules/h-leave-3/#h-leave-258).

**Evidence** [utils.py L60–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L60-L97) `update_employee_work_history`; [employee_promotion.py L180–185](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L180-L185) `EmployeePromotion.on_cancel`; [employee_transfer.py L44–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L44-L48) `EmployeeTransfer.on_submit`

---

<a id="h-leave-256"></a>

### H-LEAVE-256 · Work history coercion

`defaulting` · trigger `called-by:update_employee_work_history; called-by:EmployeePromotion (employee preview)` · applies to Employee · confidence high

Falsy values become null. Parse Date and Datetime accordingly. For Currency or Float read default `number_format` or comma grouping with decimal point. If grouping is point and decimal is comma swap them before floating conversion, otherwise convert directly. Preserve other values.

**Conditions**

- For Currency or Float read default `number_format` or comma grouping with decimal point.
- If grouping is point and decimal is comma swap them before floating conversion, otherwise convert directly.

**Steps**

1. Falsy values become null.
2. Parse Date and Datetime accordingly.
3. For Currency or Float read default `number_format` or comma grouping with decimal point.
4. If grouping is point and decimal is comma swap them before floating conversion, otherwise convert directly.
5. Preserve other values.

**Edge cases**

- A value of zero is falsy and also becomes null.
- Only the format with point grouping and comma decimals is converted; a comma decimal format with another grouping character is passed to the float conversion, which removes commas and can misread the value.

**Evidence** [utils.py L100–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L100-L125) `get_formatted_value`

---

<a id="h-leave-257"></a>

### H-LEAVE-257 · Work history deletion

`state` · trigger `called-by:update_employee_work_history` · applies to Employee · confidence high

On cancellation the system builds one set of delete filters from the changes and the employee's history rows. For each change whose `property` is Department, Designation or Branch, if any history row has that column equal to the change's new value, the value is added as a filter. If a date was supplied and some history row starts on it, `from_date` is added too. When at least one filter exists, all Employee Internal Work History rows matching every filter are deleted directly from the database and the employee is saved.

**Conditions**

- For each detail and existing history row accumulate filters where Department, Designation or Branch equals that detail’s new value and independently include date if supplied and matching any start.
- If any filters exist delete Employee Internal Work History matching their conjunction then save employee.
- No parent constraint is added.

**Steps**

1. For each detail and existing history row accumulate filters where Department, Designation or Branch equals that detail’s new value and independently include date if supplied and matching any start.
2. If any filters exist delete Employee Internal Work History matching their conjunction then save employee.
3. No parent constraint is added.

**Edge cases**

- No parent filter is applied, so matching rows of other employees are deleted as well.
- If only the date matches (a transfer that changes none of the three properties), every history row of any employee starting on that date is deleted.
- With no date (promotion cancellation) the start date is not restricted.
- The deleted rows stay in the in-memory employee record; the later end date step ([H-LEAVE-258](/kb/rules/h-leave-3/#h-leave-258)) works on that list and clears the end of its last row, which may be a deleted one, leaving the surviving previous row still ended.

**Porting notes**

- Different changes and rows can each add filters that are combined with AND. The statement about the stale in-memory list relies on the framework updating, not re-inserting, rows that already have names.

**Open questions**

- The effect of the stale in-memory rows was derived from framework code and not observed in a test.

**Evidence** [utils.py L128–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L128-L145) `delete_employee_work_history`; [document.py L2958–2963](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2958-L2963) `Document.db_update`; [utils.py L92–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L92-L95) `update_employee_work_history`

---

<a id="h-leave-258"></a>

### H-LEAVE-258 · Work history bounds

`state` · trigger `called-by:update_employee_work_history` · applies to Employee · confidence high

Skip empty history. In row order skip first or undated rows. If the preceding row lacks an end, set it one day before this row starts. On cancellation clear the last end.

**Conditions**

- Skip empty history.
- In row order skip first or undated rows.
- If the preceding row lacks an end, set it one day before this row starts.
- On cancellation clear the last end.

**Steps**

1. Skip empty history.
2. In row order skip first or undated rows.
3. If the preceding row lacks an end, set it one day before this row starts.
4. On cancellation clear the last end.

**Edge cases**

- Skip empty history.

**Evidence** [utils.py L148–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L148-L161) `update_to_date_in_work_history`

---

<a id="h-leave-259"></a>

### H-LEAVE-259 · Employee field inspection

`permission` · trigger `api:hrms.hr.utils.get_employee_field_property` · applies to Employee · confidence high

Return nothing without both employee and field or if metadata is missing. Deny unauthorized document reads. Apply field-level read permissions, format Date or Datetime only if unmasked and return value with type, label and options.

**Conditions**

- Return nothing without both employee and field or if metadata is missing.
- Apply field-level read permissions, format Date or Datetime only if unmasked and return value with type, label and options.

**Steps**

1. Return nothing without both employee and field or if metadata is missing.
2. Deny unauthorized document reads.
3. Apply field-level read permissions, format Date or Datetime only if unmasked and return value with type, label and options.

**Refused when**

- Refuse field inspection without document read access and signal a permission error.

**Edge cases**

- Return nothing without both employee and field or if metadata is missing.

**Evidence** [utils.py L165–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L165-L188) `get_employee_field_property`

---

<a id="h-leave-260"></a>

### H-LEAVE-260 · Work date order

`validation` · trigger `validate` · applies to Compensatory Leave Request, Attendance Request · confidence high

Fetch joining and relieving dates. Reject a parsed start after the end and request ordered dates.

**Conditions**

- Reject a parsed start after the end and request ordered dates.

**Refused when**

- Reject a parsed start after the end and request ordered dates.

**Evidence** [utils.py L191–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L191-L196) `validate_dates`; [attendance_request.py L23–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L23-L23) `AttendanceRequest.validate`

---

<a id="h-leave-261"></a>

### H-LEAVE-261 · Future work

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

The shared work date check refuses a start date later than today when `restrict_future_dates` is true, which is its default. Compensatory Leave Request uses the default. Attendance Request passes false and so accepts a future start. The end date is not compared with today.

**Conditions**

- The start is not after the end.
- `restrict_future_dates` is true.

**Refused when**

- When `restrict_future_dates` is enabled, refuse a future start and explain that the work cannot start after today.

**Edge cases**

- Attendance Request switches this guard off.

**Evidence** [utils.py L197–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L197-L198) `validate_dates`; [utils.py L191–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L191-L191) `validate_dates`; [attendance_request.py L23–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L23-L23) `AttendanceRequest.validate`; [compensatory_leave_request.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L24-L24) `CompensatoryLeaveRequest.validate`

---

<a id="h-leave-262"></a>

### H-LEAVE-262 · Employment bounds

`validation` · trigger `validate` · applies to Compensatory Leave Request, Attendance Request · confidence high

After the order and future date checks pass, the system refuses a start before the employee's joining date (`date_of_joining`) when one is recorded. It then refuses an end after the relieving date (`relieving_date`) when one is recorded. Both checks apply independently, and dates equal to either bound are accepted.

**Conditions**

- The earlier order and future date checks did not refuse.

**Refused when**

- The start is before the joining date.
- The end is after the relieving date.

**Edge cases**

- A missing joining or relieving date skips the corresponding check.

**Evidence** [utils.py L199–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L199-L202) `validate_dates`; [attendance_request.py L23–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L23-L23) `AttendanceRequest.validate`

---

<a id="h-leave-263"></a>

### H-LEAVE-263 · Date range maximum

`validation` · trigger `validate (Attendance Request); called-by:AttendanceRequest.get_attendance_warnings; called-by:get_unmarked_days; api:hrms.api.get_attendance_calendar_events` · applies to Attendance Request, Attendance · confidence high

Reject inclusive day count above `max_days`, default 366, reporting both dates and limit. Equal length is allowed.

**Conditions**

- Reject inclusive day count above `max_days`, default 366, reporting both dates and limit.

**Refused when**

- Reject inclusive day count above `max_days`, default 366, reporting both dates and limit.

**Edge cases**

- In the unmarked days lookup the range is first clipped to the joining and relieving dates.

**Formula**

duration = `to_date` − `from_date` + 1

**Evidence** [utils.py L205–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L205-L212) `validate_date_range_length`; [attendance_request.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L24-L24) `AttendanceRequest.validate`; [attendance_request.py L381–381](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance_request/attendance_request.py#L381-L381) `AttendanceRequest.get_attendance_warnings`; [attendance.py L448–450](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/attendance/attendance.py#L448-L450) `get_unmarked_days`; [__init__.py L145–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/api/__init__.py#L145-L147) `get_attendance_calendar_events`

---

<a id="h-leave-264"></a>

### H-LEAVE-264 · Shared overlap guard

`validation` · trigger `validate` · applies to Compensatory Leave Request, Leave Period · confidence high

For unnamed records prefix the type with New and a space. Search other names of that type. For Compensatory Leave Request require same employee, status below cancelled and work interval intersecting inclusively. For Leave Period require same company and inclusive intersection even for inactive rows. Include enclosing rows and add no condition for other types. Refuse any result with first returned link, dates and employee or overriding company. If neither employee nor company is available, the overlap message target can be uninitialized.

**Conditions**

- For unnamed records prefix the type with New and a space.
- For Compensatory Leave Request require same employee, status below cancelled and work interval intersecting inclusively.
- For Leave Period require same company and inclusive intersection even for inactive rows.
- Include enclosing rows and add no condition for other types.
- Refuse any result with first returned link, dates and employee or overriding company.

**Refused when**

- Refuse an overlapping record in the applicable scope and link the first match with its dates and employee or company.

**Edge cases**

- Include enclosing rows and add no condition for other types.
- If neither employee nor company is available, the overlap message target can be uninitialized.

**Evidence** [utils.py L215–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L215-L234) `validate_overlap`; [utils.py L237–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L237-L253) `get_doc_condition`; [utils.py L256–264](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L256-L264) `throw_overlap_error`

---

<a id="h-leave-265"></a>

### H-LEAVE-265 · Duplicate exemption document

`validation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

Reject another document of the supplied type for the same employee and payroll period with status below cancelled, reporting the duplicate type and period.

**Conditions**

- Reject another document of the supplied type for the same employee and payroll period with status below cancelled, reporting the duplicate type and period.

**Refused when**

- Reject another document of the supplied type for the same employee and payroll period with status below cancelled, reporting the duplicate type and period.

**Evidence** [utils.py L267–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L267-L281) `validate_duplicate_exemption_for_payroll_period`; [employee_tax_exemption_declaration.py L23–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L23-L25) `EmployeeTaxExemptionDeclaration.validate`; [employee_tax_exemption_proof_submission.py L24–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L24-L26) `EmployeeTaxExemptionProofSubmission.validate`

---

<a id="h-leave-266"></a>

### H-LEAVE-266 · Exemption subcategory uniqueness

`validation` · trigger `validate` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

Walk declarations in order and reject the first repeated `exemption_sub_category` identifying the duplicate selection.

**Conditions**

- Walk declarations in order and reject the first repeated `exemption_sub_category` identifying the duplicate selection.

**Refused when**

- Walk declarations in order and reject the first repeated `exemption_sub_category` identifying the duplicate selection.

**Evidence** [utils.py L284–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L284-L289) `validate_tax_declaration`; [employee_tax_exemption_declaration.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L22-L22) `EmployeeTaxExemptionDeclaration.validate`; [employee_tax_exemption_proof_submission.py L20–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L20-L20) `EmployeeTaxExemptionProofSubmission.validate`

---

<a id="h-leave-267"></a>

### H-LEAVE-267 · Tax exemption aggregation

`calculation` · trigger `called-by:set_total_exemption_amount (validate of both documents)` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission · confidence high

For each declaration overwrite category and maximum from the linked subcategory if found. Group by resulting category, fetching the category maximum when not already truthy. Limit each amount to a truthy subcategory maximum when exceeded as floats. Add the floating result to the running category total, clipping after each addition to a truthy category maximum. Sum floating category totals without explicit precision.

**Conditions**

- For each declaration overwrite category and maximum from the linked subcategory if found.
- Group by resulting category, fetching the category maximum when not already truthy.
- Limit each amount to a truthy subcategory maximum when exceeded as floats.
- Add the floating result to the running category total, clipping after each addition to a truthy category maximum.
- Sum floating category totals without explicit precision.

**Steps**

1. For each declaration overwrite category and maximum from the linked subcategory if found.
2. Group by resulting category, fetching the category maximum when not already truthy.
3. Limit each amount to a truthy subcategory maximum when exceeded as floats.
4. Add the floating result to the running category total, clipping after each addition to a truthy category maximum.
5. Sum floating category totals without explicit precision.

**Edge cases**

- The aggregation itself rounds nothing. The declaration rounds the result to the precision of `total_exemption_amount`; the proof submission rounds it to the precision of `exemption_amount`.
- The category and maximum written onto each declaration row persist with the document.

**Formula**

total = sum of category totals capped after each capped contribution

**Evidence** [utils.py L292–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L292-L325) `get_total_exemption_amount`; [employee_tax_exemption_declaration.py L36–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L36-L38) `EmployeeTaxExemptionDeclaration.set_total_exemption_amount`; [employee_tax_exemption_proof_submission.py L34–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L34-L36) `EmployeeTaxExemptionProofSubmission.set_total_exemption_amount`

---

<a id="h-leave-268"></a>

### H-LEAVE-268 · Leave period query access

`permission` · trigger `api:hrms.hr.utils.get_leave_period; client (leave balance and leave ledger report filters); called-by:CompensatoryLeaveRequest.on_submit; called-by:LeaveAllocation validation; called-by:LeaveApplication` · applies to Leave Period · confidence high

Refuse if neither Leave Period nor Leave Application read permission exists. Then refuse without select permission on the specified Company.

**Conditions**

- Refuse if neither Leave Period nor Leave Application read permission exists.
- Then refuse without select permission on the specified Company.

**Steps**

1. Refuse if neither Leave Period nor Leave Application read permission exists.
2. Then refuse without select permission on the specified Company.

**Refused when**

- Refuse if neither Leave Period nor Leave Application read permission exists.
- Then refuse without select permission on the specified Company.

**Edge cases**

- The same permission checks run when server code calls the lookup, so the session user of a submit or validation needs these permissions.

**Evidence** [utils.py L329–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L329-L334) `get_leave_period`; [compensatory_leave_request.py L80–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L80-L80) `CompensatoryLeaveRequest.on_submit`; [leave_allocation.py L62–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L62-L62) `LeaveAllocation.validate_leave_allocation_days`; [leave_application.py L659–659](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L659-L659) `LeaveApplication.validate_optional_leave`

---

<a id="h-leave-269"></a>

### H-LEAVE-269 · Active periods

`integration` · trigger `api:hrms.hr.utils.get_leave_period` · applies to Leave Period · confidence high

Return all active periods of the company with either endpoint inside the supplied dates inclusively or strictly enclosing them. Include name and bounds with no explicit order or limit. Return null if none.

**Conditions**

- Return all active periods of the company with either endpoint inside the supplied dates inclusively or strictly enclosing them.
- Include name and bounds with no explicit order or limit.
- Return null if none.

**Steps**

1. Return all active periods of the company with either endpoint inside the supplied dates inclusively or strictly enclosing them.
2. Include name and bounds with no explicit order or limit.
3. Return null if none.

**Edge cases**

- Include name and bounds with no explicit order or limit.

**Porting notes**

- Related rules are [H-LEAVE-268](/kb/rules/h-leave-3/#h-leave-268).

**Evidence** [utils.py L336–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L336-L352) `get_leave_period`

**Tests cited** `TestCompensatoryLeaveRequest.test_request_on_leave_period_boundary`, `TestLeaveApplication.test_optional_leave`

---

<a id="h-leave-270"></a>

### H-LEAVE-270 · Salary assignment timeline

`integration` · trigger `called-by:calculate_annual_eligible_hra_exemption` · applies to Salary Structure Assignment · confidence high

Read payroll period bounds and list all submitted employee assignments starting inside them inclusively by ascending start. If empty or first starts later than period start, prepend the latest submitted assignment starting strictly before the period if one exists, descending by start limited to one.

**Conditions**

- If empty or first starts later than period start, prepend the latest submitted assignment starting strictly before the period if one exists, descending by start limited to one.

**Steps**

1. Read payroll period bounds and list all submitted employee assignments starting inside them inclusively by ascending start.
2. If empty or first starts later than period start, prepend the latest submitted assignment starting strictly before the period if one exists, descending by start limited to one.

**Edge cases**

- If empty or first starts later than period start, prepend the latest submitted assignment starting strictly before the period if one exists, descending by start limited to one.

**Evidence** [utils.py L677–701](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L677-L701) `get_salary_assignments`

---

<a id="h-leave-271"></a>

### H-LEAVE-271 · Flexible benefits paid

`calculation` · trigger `no caller in the scanned applications (library helper get_sal_slip_total_benefit_given)` · applies to Salary Slip · confidence high

Sum amounts of flexible benefit Salary Detail earnings belonging to submitted employee Salary Slips overlapping the payroll period inclusively including enclosing slips. Restrict to salary component if supplied. Return raw sum only if positive as float, otherwise zero.

**Conditions**

- Restrict to salary component if supplied.
- Return raw sum only if positive as float, otherwise zero.

**Steps**

1. Sum amounts of flexible benefit Salary Detail earnings belonging to submitted employee Salary Slips overlapping the payroll period inclusively including enclosing slips.
2. Restrict to salary component if supplied.
3. Return raw sum only if positive as float, otherwise zero.

**Edge cases**

- Return raw sum only if positive as float, otherwise zero.

**Open questions**

- No caller was found in hrms, erpnext or lending; whether anything outside calls it cannot be established.

**Formula**

given = positive aggregate or zero

**Evidence** [utils.py L704–737](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L704-L737) `get_sal_slip_total_benefit_given`

---

<a id="h-leave-272"></a>

### H-LEAVE-272 · Benefits claimed

`calculation` · trigger `no caller in the scanned applications (library helper get_previous_claimed_amount)` · applies to Employee Benefit Claim · confidence high

Sum submitted employee claimed amounts dated within payroll period inclusively. If `non_pro_rata` require `pay_against_benefit_claim` enabled. If component supplied match earning component. Return raw sum only when floating value is positive, otherwise zero.

**Conditions**

- If `non_pro_rata` require `pay_against_benefit_claim` enabled.
- If component supplied match earning component.
- Return raw sum only when floating value is positive, otherwise zero.

**Steps**

1. Sum submitted employee claimed amounts dated within payroll period inclusively.
2. If `non_pro_rata` require `pay_against_benefit_claim` enabled.
3. If component supplied match earning component.
4. Return raw sum only when floating value is positive, otherwise zero.

**Settings**

- If `non_pro_rata` require `pay_against_benefit_claim` enabled.

**Edge cases**

- Return raw sum only when floating value is positive, otherwise zero.

**Open questions**

- No caller was found in hrms, erpnext or lending; whether anything outside calls it cannot be established.

**Formula**

claimed = positive aggregate or zero

**Evidence** [utils.py L788–808](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L788-L808) `get_previous_claimed_amount`

---

<a id="h-leave-273"></a>

### H-LEAVE-273 · Approver document sharing

`permission` · trigger `on_update` · applies to Leave Application, Expense Claim, Shift Request · confidence high

Without a new user return before removing any old share. If the user lacks submit access on this document, add submit sharing ignoring share permission and alert. With a previous version and changed approver remove its old share. Compare `leave_approver` for Leave Application, `expense_approver` for Expense Claim and approver for Shift Request.

**Conditions**

- Without a new user return before removing any old share.
- If the user lacks submit access on this document, add submit sharing ignoring share permission and alert.
- With a previous version and changed approver remove its old share.

**Steps**

1. Without a new user return before removing any old share.
2. If the user lacks submit access on this document, add submit sharing ignoring share permission and alert.
3. With a previous version and changed approver remove its old share.
4. Compare `leave_approver` for Leave Application, `expense_approver` for Expense Claim and approver for Shift Request.

**Edge cases**

- Without a new user return before removing any old share.

**Evidence** [utils.py L811–836](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L811-L836) `share_doc_with_approver`

**Tests cited** `TestLeaveApplication.test_leave_approver_perms`

---

<a id="h-leave-274"></a>

### H-LEAVE-274 · Employee self-service restriction

`permission` · trigger `called-by:EmployeePerformanceFeedback.validate_employee / EmployeeGrievance.validate` · applies to Employee · confidence high

Allow acting for others if a session role has base-level write in document metadata after excluding Employee and Employee Self Service roles. Otherwise reject a missing employee or one whose user differs from the session and identify the field that must refer to the caller.

**Conditions**

- Allow acting for others if a session role has base-level write in document metadata after excluding Employee and Employee Self Service roles.
- Otherwise reject a missing employee or one whose user differs from the session and identify the field that must refer to the caller.

**Steps**

1. Allow acting for others if a session role has base-level write in document metadata after excluding Employee and Employee Self Service roles.
2. Otherwise reject a missing employee or one whose user differs from the session and identify the field that must refer to the caller.

**Refused when**

- Without a qualifying role, refuse a missing employee or an employee belonging to another user. Identify the field that must refer to the caller.

**Edge cases**

- Otherwise reject a missing employee or one whose user differs from the session and identify the field that must refer to the caller.

**Evidence** [utils.py L839–848](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L839-L848) `validate_own_employee`; [utils.py L851–855](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L851-L855) `can_act_for_other_employees`; [employee_master.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L13-L13) `<module>`

---

<a id="h-leave-275"></a>

### H-LEAVE-275 · Inactive employee

`validation` · trigger `validate` · applies to Timesheet, Leave Application, Leave Encashment, Compensatory Leave Request, Attendance, Attendance Request, Shift Assignment, Shift Request, Employee Checkin, Expense Claim, Employee Advance, Travel Request, Additional Salary, Salary Slip, Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, other HR and payroll documents that call this check · confidence high

Accept an employee identifier or take employee from a mapping or document, including Timesheet validation. For a populated identifier reject exactly Inactive status with an employee link. Missing identifiers and other statuses pass.

**Conditions**

- For a populated identifier reject exactly Inactive status with an employee link.
- Missing identifiers and other statuses pass.

**Refused when**

- For a populated identifier reject exactly Inactive status with an employee link.

**Edge cases**

- Missing identifiers and other statuses pass.

**Evidence** [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`; [hooks.py L195–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L195-L195) `<module>`

---

<a id="h-leave-276"></a>

### H-LEAVE-276 · Salary loan prerequisites

`validation` · trigger `validate` · applies to Loan · confidence high

On Loan validation for Employee applicant type with `repay_from_salary` enabled, check applicant then company. Reject missing applicant and require selection. Reject missing company and require selection.

**Conditions**

- On Loan validation for Employee applicant type with `repay_from_salary` enabled, check applicant then company.
- Reject missing applicant and require selection.
- Reject missing company and require selection.

**Settings**

- On Loan validation for Employee applicant type with `repay_from_salary` enabled, check applicant then company.

**Refused when**

- Reject missing applicant and require selection.
- Reject missing company and require selection.

**Edge cases**

- Reject missing applicant and require selection.
- Reject missing company and require selection.

**Evidence** [utils.py L871–881](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L871-L881) `validate_loan_repay_from_salary`; [hooks.py L219–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L219-L219) `<module>`

---

<a id="h-leave-277"></a>

### H-LEAVE-277 · Loan payroll currency

`validation` · trigger `validate` · applies to Loan · confidence high

Only for Employee applicants requesting salary repayment, compare latest submitted employee assignment currency by descending start to cached company default currency. Refuse without Employee read access. When salary currency is absent require a salary assignment. Reject mismatch and identify the employee and salary currency preventing deduction.

**Conditions**

- Refuse without Employee read access.
- When salary currency is absent require a salary assignment.
- Reject mismatch and identify the employee and salary currency preventing deduction.

**Refused when**

- Refuse without Employee read access.
- When salary currency is absent require a salary assignment.
- Reject mismatch and identify the employee and salary currency preventing deduction.

**Edge cases**

- Refuse without Employee read access.
- When salary currency is absent require a salary assignment.
- The currency lookup has no date condition, so a submitted assignment starting in the future decides the salary currency.

**Evidence** [utils.py L883–890](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L883-L890) `validate_loan_repay_from_salary`; [salary_structure_assignment.py L591–605](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L591-L605) `get_employee_currency`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`; [utils.py L871–875](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L871-L875) `validate_loan_repay_from_salary`

---

<a id="h-leave-278"></a>

### H-LEAVE-278 · Loan term restriction

`validation` · trigger `validate` · applies to Loan · confidence high

For any applicant reject salary repayment on a nonterm loan and explain the term requirement.

**Conditions**

- For any applicant reject salary repayment on a nonterm loan and explain the term requirement.

**Refused when**

- For any applicant reject salary repayment on a nonterm loan and explain the term requirement.

**Evidence** [utils.py L892–893](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L892-L893) `validate_loan_repay_from_salary`

---

<a id="h-leave-279"></a>

### H-LEAVE-279 · Bank match hook

`integration` · trigger `called-by:get_matching_queries` · applies to Expense Claim, Bank Transaction · confidence high

Return one expense claim query only for positive withdrawal with `expense_claim` among requested document types, otherwise an empty list. Pass account, company, exact match, date bounds and common filters. Account direction and reference date arguments are unused.

**Conditions**

- Return one expense claim query only for positive withdrawal with `expense_claim` among requested document types, otherwise an empty list.

**Steps**

1. Return one expense claim query only for positive withdrawal with `expense_claim` among requested document types, otherwise an empty list.
2. Pass account, company, exact match, date bounds and common filters.
3. Account direction and reference date arguments are unused.

**Edge cases**

- Return one expense claim query only for positive withdrawal with `expense_claim` among requested document types, otherwise an empty list.

**Porting notes**

- Related rules are [H-LEAVE-280](/kb/rules/h-leave-3/#h-leave-280).

**Evidence** [utils.py L896–919](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L896-L919) `get_matching_queries`; [hooks.py L315–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L315-L315) `<module>`

---

<a id="h-leave-280"></a>

### H-LEAVE-280 · Expense claim reconciliation

`integration` · trigger `called-by:get_matching_queries` · applies to Expense Claim, Bank Transaction · confidence high

Collect payment mode parents with bank account as default. Require submitted paid claims with null clearance and restrict mode only for a nonempty list. With common filters require total reimbursed equal to amount for exact mode or strictly greater otherwise, ranking matching employee party two and others one. Without common filters rank one and omit amount test. Only with both dates constrain posting inclusively and order by posting date. Return query projecting rank, type, name, sanctioned total as paid amount, blank reference number and date, employee party and type, posting date and cached company currency without company filtering.

**Conditions**

- Collect payment mode parents with bank account as default.
- Require submitted paid claims with null clearance and restrict mode only for a nonempty list.
- With common filters require total reimbursed equal to amount for exact mode or strictly greater otherwise, ranking matching employee party two and others one.
- Without common filters rank one and omit amount test.
- Only with both dates constrain posting inclusively and order by posting date.
- Return query projecting rank, type, name, sanctioned total as paid amount, blank reference number and date, employee party and type, posting date and cached company currency without company filtering.

**Steps**

1. Collect payment mode parents with bank account as default.
2. Require submitted paid claims with null clearance and restrict mode only for a nonempty list.
3. With common filters require total reimbursed equal to amount for exact mode or strictly greater otherwise, ranking matching employee party two and others one.
4. Without common filters rank one and omit amount test.
5. Only with both dates constrain posting inclusively and order by posting date.
6. Return query projecting rank, type, name, sanctioned total as paid amount, blank reference number and date, employee party and type, posting date and cached company currency without company filtering.

**Edge cases**

- Require submitted paid claims with null clearance and restrict mode only for a nonempty list.
- With common filters require total reimbursed equal to amount for exact mode or strictly greater otherwise, ranking matching employee party two and others one.
- Without common filters rank one and omit amount test.
- Return query projecting rank, type, name, sanctioned total as paid amount, blank reference number and date, employee party and type, posting date and cached company currency without company filtering.

**Evidence** [utils.py L922–976](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L922-L976) `get_ec_matching_query`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

---

<a id="h-leave-281"></a>

### H-LEAVE-281 · Bulk status feedback

`automation` · trigger `no server caller in the scanned applications (helper notify_bulk_action_status); the browser has its own function of the same name` · applies to HR transactions · confidence high

Clear messages. Include failures with filtered log link and successes when present in a minimizable message. Use orange partial success for both, red failure for only failures, otherwise green success even for empty lists.

**Conditions**

- Include failures with filtered log link and successes when present in a minimizable message.
- Use orange partial success for both, red failure for only failures, otherwise green success even for empty lists.

**Steps**

1. Clear messages.
2. Include failures with filtered log link and successes when present in a minimizable message.
3. Use orange partial success for both, red failure for only failures, otherwise green success even for empty lists.

**Edge cases**

- Use orange partial success for both, red failure for only failures, otherwise green success even for empty lists.

**Open questions**

- No Python caller was found in hrms, erpnext or lending.

**Evidence** [utils.py L994–1030](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L994-L1030) `notify_bulk_action_status`

---

<a id="h-leave-282"></a>

### H-LEAVE-282 · Geolocation field

`state` · trigger `validate (Employee Checkin, Shift Location); api:hrms.hr.utils.set_geolocation_from_coordinates; api (document method set_geolocation)` · applies to Employee Checkin, Shift Location · confidence high

Only when HR Settings `allow_geolocation_tracking` is enabled, default off, and latitude and longitude are both truthy, assign serialized GeoJSON FeatureCollection with one Point, empty properties and longitude before latitude. Zero coordinates leave the field unchanged.

**Conditions**

- Only when HR Settings `allow_geolocation_tracking` is enabled, default off, and latitude and longitude are both truthy, assign serialized GeoJSON FeatureCollection with one Point, empty properties and longitude before latitude.

**Steps**

1. Only when HR Settings `allow_geolocation_tracking` is enabled, default off, and latitude and longitude are both truthy, assign serialized GeoJSON FeatureCollection with one Point, empty properties and longitude before latitude.
2. Zero coordinates leave the field unchanged.

**Settings**

- Only when HR Settings `allow_geolocation_tracking` is enabled, default off, and latitude and longitude are both truthy, assign serialized GeoJSON FeatureCollection with one Point, empty properties and longitude before latitude.

**Edge cases**

- A latitude or longitude of zero is treated as missing, and the existing value of the field is left as it is.
- When tracking is off the field is not cleared.
- The routine itself checks no permission and only changes the object in memory.

**Evidence** [utils.py L1034–1053](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1034-L1053) `set_geolocation_from_coordinates`; [hr_settings.json L295–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L295-L299) `<module>`; [employee_checkin.py L61–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_checkin/employee_checkin.py#L61-L63) `EmployeeCheckin.set_geolocation`; [shift_location.py L11–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_location/shift_location.py#L11-L16) `ShiftLocation`

---

<a id="h-leave-283"></a>

### H-LEAVE-283 · Coordinate distance

`calculation` · trigger `called-by:validate_distance_from_shift_location` · applies to Employee Checkin · confidence high

Convert input degree angles to radians. Start with half minus half the cosine of the latitude difference. Add the product of both latitude cosines times half of the quantity obtained by subtracting the cosine of the longitude difference from one. Return twice radius times arcsine of the square root in meters without clipping or rounding.

**Conditions**

- Return twice radius times arcsine of the square root in meters without clipping or rounding.

**Steps**

1. Convert input degree angles to radians.
2. Start with half minus half the cosine of the latitude difference. Add the product of both latitude cosines times half of the quantity obtained by subtracting the cosine of the longitude difference from one.
3. Return twice radius times arcsine of the square root in meters without clipping or rounding.

**Edge cases**

- Return twice radius times arcsine of the square root in meters without clipping or rounding.

**Formula**

p = pi / 180. Distance = 2 × 6371 × 1000 × asin(square root of the angular sum).

**Evidence** [utils.py L1056–1063](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1056-L1063) `get_distance_between_coordinates`

---

<a id="h-leave-284"></a>

### H-LEAVE-284 · App screen visibility

`permission` · trigger `called-by:add_to_apps_screen` · applies to HR transactions · confidence high

Always show the app to Administrator. Otherwise deny cached Website User type, then allow exactly users with Employee read permission.

**Conditions**

- Always show the app to Administrator.
- Otherwise deny cached Website User type, then allow exactly users with Employee read permission.

**Steps**

1. Always show the app to Administrator.
2. Otherwise deny cached Website User type, then allow exactly users with Employee read permission.

**Edge cases**

- Otherwise deny cached Website User type, then allow exactly users with Employee read permission.

**Evidence** [utils.py L1066–1080](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1066-L1080) `check_app_permission`; [hooks.py L12–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L12-L21) `<module>`

---

<a id="h-leave-285"></a>

### H-LEAVE-285 · Inclusive month count

`calculation` · trigger `called-by:get_period_factor` · applies to HR transactions · confidence high

Parse both dates. Count calendar month difference plus one when ending day number is at least the starting day, with no short-month exception.

**Conditions**

- Count calendar month difference plus one when ending day number is at least the starting day, with no short-month exception.

**Steps**

1. Parse both dates.
2. Count calendar month difference plus one when ending day number is at least the starting day, with no short-month exception.

**Edge cases**

- Count calendar month difference plus one when ending day number is at least the starting day, with no short-month exception.

**Formula**

months = 12 × year difference + month difference + qualifying day flag

**Evidence** [utils.py L1083–1094](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1083-L1094) `get_exact_month_diff`

---

<a id="h-leave-286"></a>

### H-LEAVE-286 · Restricted HR alerts

`automation` · trigger `called-by:BankDetailsChangeRequest.after_insert / AssetRequest.after_insert` · applies to HR transactions · confidence high

Union distinct enabled HR User and HR Manager users excluding Administrator, retaining only those with document read permission. Skip an empty set. Look up their email addresses and enqueue an Alert with document type and name, supplied subject, optional content and document owner as sender.

**Conditions**

- Union distinct enabled HR User and HR Manager users excluding Administrator, retaining only those with document read permission.
- Skip an empty set.
- Look up their email addresses and enqueue an Alert with document type and name, supplied subject, optional content and document owner as sender.

**Steps**

1. Union distinct enabled HR User and HR Manager users excluding Administrator, retaining only those with document read permission.
2. Skip an empty set.
3. Look up their email addresses and enqueue an Alert with document type and name, supplied subject, optional content and document owner as sender.

**Edge cases**

- Skip an empty set.

**Evidence** [utils.py L1133–1157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1133-L1157) `notify_hr`; [user.py L465–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L465-L481) `get_users_with_role`

---

<a id="h-leave-287"></a>

### H-LEAVE-287 · Browser batch prerequisites

`validation` · trigger `client` · applies to Leave Control Panel · confidence high

Before asking for confirmation of a bulk action, the browser collects the labels of form fields that are flagged mandatory and have a falsy value, ignoring `__newname`, and refuses the action if there are any. It then refuses an empty employee selection.

**Conditions**

- The check runs before the confirmation of a bulk action.

**Refused when**

- A mandatory form field has a falsy value: the action is stopped and the missing field labels are listed.
- No row is selected: the user is asked to select at least one row.

**Edge cases**

- A numeric zero in a mandatory field counts as missing.

**Evidence** [leave_control_panel.js L203–216](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L203-L216) `<module>`; [index.js L29–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L29-L50) `<module>`

---

<a id="h-leave-288"></a>

### H-LEAVE-288 · Advanced employee filters

`defaulting` · trigger `client` · applies to Leave Control Panel · confidence high

On filter group changes retain only filters with truthy values. Send field, operator and value without the type and reload employees.

**Conditions**

- On filter group changes retain only filters with truthy values.
- Send field, operator and value without the type and reload employees.

**Steps**

1. On filter group changes retain only filters with truthy values.
2. Send field, operator and value without the type and reload employees.

**Edge cases**

- Send field, operator and value without the type and reload employees.

**Evidence** [leave_control_panel.js L5–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L5-L9) `<module>`; [index.js L52–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L52-L74) `<module>`

---

<a id="h-leave-289"></a>

### H-LEAVE-289 · Current employee identity

`defaulting` · trigger `client` · applies to Leave Application · confidence high

When application employee is missing, use one Employee name linked by `user_id` to the session user. Do not fill if no match.

**Conditions**

- When application employee is missing, use one Employee name linked by `user_id` to the session user.
- Do not fill if no match.

**Steps**

1. When application employee is missing, use one Employee name linked by `user_id` to the session user.
2. Do not fill if no match.

**Edge cases**

- When application employee is missing, use one Employee name linked by `user_id` to the session user.
- Do not fill if no match.

**Evidence** [leave_application.js L119–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L119-L126) `<module>`; [index.js L21–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L21-L27) `<module>`

---

<a id="h-leave-290"></a>

### H-LEAVE-290 · India regional dispatch

`integration` · trigger `called-by:calculate_hra_exemption / calculate_tax_by_tax_slab` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, Salary Slip · India-specific · confidence high

For regional payroll calls use cached country of the flagged company if present, otherwise country flag or system country. Resolve `regional_overrides` for the full function path and invoke the last installed match. India registers annual and period housing exemption and marginal relief handlers. Without a matching override the housing functions return empty mappings and tax relief returns null.

**Conditions**

- For regional payroll calls use cached country of the flagged company if present, otherwise country flag or system country.
- Without a matching override the housing functions return empty mappings and tax relief returns null.

**Steps**

1. For regional payroll calls use cached country of the flagged company if present, otherwise country flag or system country.
2. Resolve `regional_overrides` for the full function path and invoke the last installed match.
3. India registers annual and period housing exemption and marginal relief handlers.
4. Without a matching override the housing functions return empty mappings and tax relief returns null.

**Edge cases**

- For regional payroll calls use cached country of the flagged company if present, otherwise country flag or system country.
- Without a matching override the housing functions return empty mappings and tax relief returns null.

**Evidence** [utils.py L767–771](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L767-L771) `calculate_annual_eligible_hra_exemption`; [utils.py L774–778](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L774-L778) `calculate_hra_exemption_for_period`; [utils.py L781–785](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L781-L785) `calculate_tax_with_marginal_relief`; [hooks.py L317–323](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L317-L323) `<module>`; [__init__.py L121–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L155) `<module>`

---

<a id="h-leave-291"></a>

### H-LEAVE-291 · India housing prerequisites

`validation` · trigger `called-by:calculate_hra_exemption / calculate_hra_exemption_for_period` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, Salary Slip · India-specific · confidence high

For Indian annual housing relief reject a company missing `basic_component` or `hra_component` and link company setup. When submitted with no salary assignments covering the payroll timeline require a submitted salary structure.

**Conditions**

- For Indian annual housing relief reject a company missing `basic_component` or `hra_component` and link company setup.
- When submitted with no salary assignments covering the payroll timeline require a submitted salary structure.

**Refused when**

- For Indian annual housing relief reject a company missing `basic_component` or `hra_component` and link company setup.
- When submitted with no salary assignments covering the payroll timeline require a submitted salary structure.

**Edge cases**

- For Indian annual housing relief reject a company missing `basic_component` or `hra_component` and link company setup.
- When submitted with no salary assignments covering the payroll timeline require a submitted salary structure.

**Evidence** [utils.py L768–771](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L768-L771) `calculate_annual_eligible_hra_exemption`; [utils.py L11–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L11-L31) `calculate_annual_eligible_hra_exemption`

---

<a id="h-leave-292"></a>

### H-LEAVE-292 · India annual salary base

`calculation` · trigger `called-by:calculate_hra_exemption / calculate_hra_exemption_for_period` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, Salary Slip · India-specific · confidence medium

Clamp assignment starts to payroll start and end each the day before the next or on payroll end. Only for structures with housing component in Salary Detail earnings, preview salary ignoring permissions at adjusted start. Scan earnings for basic then housing component amounts default zero until both truthy or exhausted. Accumulate each amount times inclusive days for Daily, floor of days divided by 7 for Weekly or 14 for Fortnightly, inclusive calendar month count for Monthly or half that count for Bimonthly.

**Conditions**

- Clamp assignment starts to payroll start and end each the day before the next or on payroll end.
- Only for structures with housing component in Salary Detail earnings, preview salary ignoring permissions at adjusted start.
- Scan earnings for basic then housing component amounts default zero until both truthy or exhausted.

**Steps**

1. Clamp assignment starts to payroll start and end each the day before the next or on payroll end.
2. Only for structures with housing component in Salary Detail earnings, preview salary ignoring permissions at adjusted start.
3. Scan earnings for basic then housing component amounts default zero until both truthy or exhausted.
4. Accumulate each amount times inclusive days for Daily, floor of days divided by 7 for Weekly or 14 for Fortnightly, inclusive calendar month count for Monthly or half that count for Bimonthly.

**Edge cases**

- Scan earnings for basic then housing component amounts default zero until both truthy or exhausted.

**Porting notes**

- Related rules are [H-LEAVE-270](/kb/rules/h-leave-3/#h-leave-270).

**Open questions**

- How do salary structure formulas and rounding determine preview earnings for a particular employee?

**Formula**

inclusive months = year difference × 12 + month difference + 1

**Evidence** [utils.py L768–771](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L768-L771) `calculate_annual_eligible_hra_exemption`; [utils.py L31–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L31-L54) `calculate_annual_eligible_hra_exemption`; [utils.py L79–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L79-L123) `<module>`; [utils.py L145–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L145-L157) `get_component_pay`; [data.py L350–354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L350-L354) `month_diff`

---

<a id="h-leave-293"></a>

### H-LEAVE-293 · India annual housing relief

`calculation` · trigger `called-by:calculate_hra_exemption / calculate_hra_exemption_for_period` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, Salary Slip · India-specific · confidence high

With nonzero housing amount and monthly rent compute the minimum of housing pay, floating annual rent less floating tenth of basic pay and half basic in metro cities or four tenths elsewhere. Return housing pay with positive annual relief and its twelfth monthly, otherwise both relief amounts zero.

**Conditions**

- With nonzero housing amount and monthly rent compute the minimum of housing pay, floating annual rent less floating tenth of basic pay and half basic in metro cities or four tenths elsewhere.
- Return housing pay with positive annual relief and its twelfth monthly, otherwise both relief amounts zero.

**Steps**

1. With nonzero housing amount and monthly rent compute the minimum of housing pay, floating annual rent less floating tenth of basic pay and half basic in metro cities or four tenths elsewhere.
2. Return housing pay with positive annual relief and its twelfth monthly, otherwise both relief amounts zero.

**Edge cases**

- With nonzero housing amount and monthly rent compute the minimum of housing pay, floating annual rent less floating tenth of basic pay and half basic in metro cities or four tenths elsewhere.
- Return housing pay with positive annual relief and its twelfth monthly, otherwise both relief amounts zero.
- The relief itself is not rounded. On a declaration, which calls it only when `monthly_house_rent` is filled, the annual relief is added to `total_exemption_amount` and the total and the three housing figures are each rounded to their field precision; the three figures are reset to zero first.
- Outside the India regional override the base routine returns an empty mapping and the declaration adds nothing ([H-LEAVE-290](/kb/rules/h-leave-3/#h-leave-290)).

**Formula**

annual = max(0, min(housing, rent × 12 − basic × 0.1, basic × metro factor))

**Evidence** [utils.py L768–771](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L768-L771) `calculate_annual_eligible_hra_exemption`; [utils.py L23–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L23-L23) `<module>`; [utils.py L56–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L56-L76) `<module>`; [utils.py L126–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L126-L142) `calculate_hra_exemption`; [employee_tax_exemption_declaration.py L40–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L40-L57) `EmployeeTaxExemptionDeclaration.calculate_hra_exemption`

---

<a id="h-leave-294"></a>

### H-LEAVE-294 · India rent proof dates

`validation` · trigger `called-by:calculate_hra_exemption` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, Salary Slip · India-specific · confidence high

For truthy house rent payment check both dates. Reject missing rental boundaries and require both. Reject a difference below 14 days as insufficient duration. Reject the first submitted proof for employee and payroll period with either rent endpoint inside this interval inclusively and identify the conflict. There is no self exclusion or enclosing test.

**Conditions**

- Reject missing rental boundaries and require both.
- Reject a difference below 14 days as insufficient duration.
- Reject the first submitted proof for employee and payroll period with either rent endpoint inside this interval inclusively and identify the conflict.
- There is no self exclusion or enclosing test.

**Refused when**

- Reject missing rental boundaries and require both.
- Reject a difference below 14 days as insufficient duration.
- Reject the first submitted proof for employee and payroll period with either rent endpoint inside this interval inclusively and identify the conflict.

**Edge cases**

- Reject missing rental boundaries and require both.
- There is no self exclusion or enclosing test.

**Evidence** [utils.py L775–778](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L775-L778) `calculate_hra_exemption_for_period`; [utils.py L160–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L160-L183) `validate_house_rent_dates`; [utils.py L186–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L189) `<module>`

---

<a id="h-leave-295"></a>

### H-LEAVE-295 · India rent period relief

`calculation` · trigger `called-by:calculate_hra_exemption` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, Salary Slip · India-specific · confidence high

Without payment return nothing. After date checks divide inclusive days by 30 and round to nearest half with ties to even in doubled units. Divide payment by that factor and store `monthly_house_rent`. Compute annual relief and augment its result with monthly rent and monthly relief times factor, zero if monthly relief is falsy.

**Conditions**

- Without payment return nothing.
- After date checks divide inclusive days by 30 and round to nearest half with ties to even in doubled units.
- Compute annual relief and augment its result with monthly rent and monthly relief times factor, zero if monthly relief is falsy.

**Steps**

1. Without payment return nothing.
2. After date checks divide inclusive days by 30 and round to nearest half with ties to even in doubled units.
3. Divide payment by that factor and store `monthly_house_rent`.
4. Compute annual relief and augment its result with monthly rent and monthly relief times factor, zero if monthly relief is falsy.

**Edge cases**

- Without payment return nothing.
- Compute annual relief and augment its result with monthly rent and monthly relief times factor, zero if monthly relief is falsy.
- The proof submission calls this only when `house_rent_payment_amount` is filled. It first resets its three housing fields to zero, then adds the period relief to `exemption_amount` and rounds that total and the monthly and period figures to their field precision.

**Porting notes**

- Related rules are [H-LEAVE-291](/kb/rules/h-leave-3/#h-leave-291), [H-LEAVE-292](/kb/rules/h-leave-3/#h-leave-292), [H-LEAVE-293](/kb/rules/h-leave-3/#h-leave-293), [H-LEAVE-294](/kb/rules/h-leave-3/#h-leave-294).

**Formula**

factor = round(2 × inclusive days / 30) / 2

**Evidence** [utils.py L775–778](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L775-L778) `calculate_hra_exemption_for_period`; [utils.py L186–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L204) `calculate_hra_exemption_for_period`; [employee_tax_exemption_proof_submission.py L38–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L38-L54) `EmployeeTaxExemptionProofSubmission.calculate_hra_exemption`

---

<a id="h-leave-296"></a>

### H-LEAVE-296 · India marginal relief

`calculation` · trigger `called-by:calculate_tax_by_tax_slab` · applies to Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, Salary Slip · India-specific · confidence high

Only with a truthy marginal relief ceiling and earnings strictly between tax relief threshold and that ceiling, reduce tax to income excess if lower. The threshold comparison defaults missing values to zero but subtraction uses the raw threshold. Otherwise return input tax.

**Conditions**

- Only with a truthy marginal relief ceiling and earnings strictly between tax relief threshold and that ceiling, reduce tax to income excess if lower.
- The threshold comparison defaults missing values to zero but subtraction uses the raw threshold.
- Otherwise return input tax.

**Steps**

1. Only with a truthy marginal relief ceiling and earnings strictly between tax relief threshold and that ceiling, reduce tax to income excess if lower.
2. The threshold comparison defaults missing values to zero but subtraction uses the raw threshold.
3. Otherwise return input tax.

**Edge cases**

- The threshold comparison defaults missing values to zero but subtraction uses the raw threshold.
- Otherwise return input tax.

**Formula**

adjusted tax = min(tax, earnings − threshold) within the open interval

**Evidence** [utils.py L782–785](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L782-L785) `calculate_tax_with_marginal_relief`; [utils.py L207–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L207-L222) `calculate_tax_with_marginal_relief`

---

<a id="h-leave-297"></a>

### H-LEAVE-297 · Compensatory Leave Request • identity and lifecycle

`naming` · trigger `document metadata` · applies to Compensatory Leave Request · confidence high

Compensatory Leave Request can be submitted and cancelled. Its name is generated from the pattern `HR-CMP-.YY.-.MM.-.#####`. The record title is taken from `employee_name`. It allows data import. Changes to it are version tracked. Lists are sorted by creation time, newest first.

**Evidence** [compensatory_leave_request.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L21-L21) `<module>`; [compensatory_leave_request.json L117–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L117-L117) `<module>`; [compensatory_leave_request.json L122–122](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L122-L122) `<module>`; [compensatory_leave_request.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L4-L4) `<module>`; [compensatory_leave_request.json L180–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L180-L180) `<module>`; [compensatory_leave_request.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L3-L3) `<module>`; [compensatory_leave_request.json L181–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L181-L181) `<module>`; [compensatory_leave_request.json L177–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L177-L177) `<module>`; [compensatory_leave_request.json L178–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L178-L178) `<module>`

---

<a id="h-leave-298"></a>

### H-LEAVE-298 · Compensatory Leave Request • role grants

`permission` · trigger `document metadata` · applies to Compensatory Leave Request · confidence high

The Compensatory Leave Request permission table lists System Manager and Employee at base level with create, delete, email, export, print, read, report, share and write rights. The Compensatory Leave Request permission table lists HR Manager at base level with cancel, create, delete, email, export, print, read, report, share, submit and write rights. The Compensatory Leave Request permission table lists HR User at base level with create, delete, email, export, print, read, report, share, submit and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [compensatory_leave_request.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L21-L21) `<module>`; [compensatory_leave_request.json L124–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L124-L176) `<module>`

---

<a id="h-leave-299"></a>

### H-LEAVE-299 · Compensatory Leave Request • fields from employee

`data-model` · trigger `document metadata` · applies to Compensatory Leave Request · confidence high

The field `employee` of Compensatory Leave Request is a Link field pointing to Employee. It is mandatory. The field `employee_name` of Compensatory Leave Request is a Data field. It is read-only and is filled from `employee.employee_name` of the linked record. The field `department` of Compensatory Leave Request is a Link field pointing to Department. It is read-only and is filled from `employee.department` of the linked record. The field `leave_type` of Compensatory Leave Request is a Link field pointing to Leave Type.

**Evidence** [compensatory_leave_request.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L21-L21) `<module>`; [compensatory_leave_request.json L27–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L27-L34) `<module>`; [compensatory_leave_request.json L35–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L35-L41) `<module>`; [compensatory_leave_request.json L42–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L42-L49) `<module>`; [compensatory_leave_request.json L54–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L54-L59) `<module>`

---

<a id="h-leave-300"></a>

### H-LEAVE-300 · Compensatory Leave Request • fields from leave allocation

`data-model` · trigger `document metadata` · applies to Compensatory Leave Request · confidence high

The field `leave_allocation` of Compensatory Leave Request is a Link field pointing to Leave Allocation. It is read-only. The field `work_from_date` of Compensatory Leave Request is a Date field. It is mandatory. The field `work_end_date` of Compensatory Leave Request is a Date field. It is mandatory. The field `half_day` of Compensatory Leave Request is a Check field. It defaults to `0`.

**Settings**

- The Compensatory Leave Request field `half_day` uses Check and is defaulted to `0`.

**Evidence** [compensatory_leave_request.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L21-L21) `<module>`; [compensatory_leave_request.json L60–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L60-L66) `<module>`; [compensatory_leave_request.json L72–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L72-L77) `<module>`; [compensatory_leave_request.json L78–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L78-L83) `<module>`; [compensatory_leave_request.json L84–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L84-L89) `<module>`

---

<a id="h-leave-301"></a>

### H-LEAVE-301 · Compensatory Leave Request • fields from half day date

`data-model` · trigger `document metadata` · applies to Compensatory Leave Request · confidence high

The field `half_day_date` of Compensatory Leave Request is a Date field. It is shown only when `half_day` is ticked. The field `reason` of Compensatory Leave Request is a Small Text field. It is mandatory. The field `amended_from` of Compensatory Leave Request is a Link field pointing to Compensatory Leave Request. It is read-only, is not carried into a duplicated record and is left out of printed output.

**Evidence** [compensatory_leave_request.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L21-L21) `<module>`; [compensatory_leave_request.json L90–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L90-L95) `<module>`; [compensatory_leave_request.json L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L100-L105) `<module>`; [compensatory_leave_request.json L106–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L106-L114) `<module>`

---

<a id="h-leave-302"></a>

### H-LEAVE-302 · Earned Leave Schedule • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Earned Leave Schedule · confidence high

Earned Leave Schedule is a child table whose rows live inside a parent document and are not submitted on their own. It allows renaming. Lists are sorted by creation time, newest first.

**Evidence** [earned_leave_schedule.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.py#L8-L8) `<module>`; [earned_leave_schedule.json L92–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L92-L92) `<module>`; [earned_leave_schedule.json L97–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L97-L97) `<module>`; [earned_leave_schedule.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L3-L3) `<module>`; [earned_leave_schedule.json L101–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L101-L101) `<module>`; [earned_leave_schedule.json L102–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L102-L102) `<module>`

---

<a id="h-leave-303"></a>

### H-LEAVE-303 · Earned Leave Schedule • fields from allocation date

`data-model` · trigger `document metadata` · applies to Earned Leave Schedule · confidence high

The field `allocation_date` of Earned Leave Schedule is a Date field. It is read-only. The field `number_of_leaves` of Earned Leave Schedule is a Float field. It is read-only. The field `is_allocated` of Earned Leave Schedule is a Check field. It is read-only and defaults to `0`. The field `failure_reason` of Earned Leave Schedule is a Small Text field. It is read-only.

**Settings**

- The Earned Leave Schedule field `is_allocated` uses Check and is read-only and defaulted to `0`.

**Evidence** [earned_leave_schedule.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.py#L8-L8) `<module>`; [earned_leave_schedule.json L20–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L20-L27) `<module>`; [earned_leave_schedule.json L28–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L28-L35) `<module>`; [earned_leave_schedule.json L36–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L36-L44) `<module>`; [earned_leave_schedule.json L53–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L53-L58) `<module>`

---

<a id="h-leave-304"></a>

### H-LEAVE-304 · Earned Leave Schedule • fields from allocated via

`data-model` · trigger `document metadata` · applies to Earned Leave Schedule · confidence high

The field `allocated_via` of Earned Leave Schedule is a Select field with the choices `Scheduler`, `Leave Policy Assignment` and `Manually` or blank. It is read-only. The field `attempted` of Earned Leave Schedule is a Check field. It is read-only, is hidden and defaults to `0`. The field `failed` of Earned Leave Schedule is a Check field. It is read-only, is hidden and defaults to `0`.

**Settings**

- The Earned Leave Schedule field `attempted` uses Check and is read-only, initially hidden and defaulted to `0`.
- The Earned Leave Schedule field `failed` uses Check and is read-only, initially hidden and defaulted to `0`.

**Evidence** [earned_leave_schedule.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.py#L8-L8) `<module>`; [earned_leave_schedule.json L59–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L59-L68) `<module>`; [earned_leave_schedule.json L73–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L73-L80) `<module>`; [earned_leave_schedule.json L81–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L81-L88) `<module>`

---

<a id="h-leave-305"></a>

### H-LEAVE-305 · Holiday List Assignment • identity and lifecycle

`naming` · trigger `document metadata` · applies to Holiday List Assignment · confidence high

Holiday List Assignment can be submitted and cancelled. Its name comes from the series chosen in `naming_series`. The record title is taken from `assigned_to`. It allows data import. Lists are sorted by creation time, newest first.

**Evidence** [holiday_list_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L12-L12) `<module>`; [holiday_list_assignment.json L111–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L111-L111) `<module>`; [holiday_list_assignment.json L116–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L116-L116) `<module>`; [holiday_list_assignment.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L4-L4) `<module>`; [holiday_list_assignment.json L117–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L117-L117) `<module>`; [holiday_list_assignment.json L155–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L155-L155) `<module>`; [holiday_list_assignment.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L3-L3) `<module>`; [holiday_list_assignment.json L152–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L152-L152) `<module>`; [holiday_list_assignment.json L153–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L153-L153) `<module>`

---

<a id="h-leave-306"></a>

### H-LEAVE-306 · Holiday List Assignment • role grants

`permission` · trigger `document metadata` · applies to Holiday List Assignment · confidence high

The Holiday List Assignment permission table lists System Manager and HR Manager at base level with cancel, create, delete, email, export, print, read, report, select, share, submit and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [holiday_list_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L12-L12) `<module>`; [holiday_list_assignment.json L119–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L119-L150) `<module>`

---

<a id="h-leave-307"></a>

### H-LEAVE-307 · Holiday List Assignment • fields from amended from

`data-model` · trigger `document metadata` · applies to Holiday List Assignment · confidence high

The field `amended_from` of Holiday List Assignment is a Link field pointing to Holiday List Assignment. It is read-only, is not carried into a duplicated record, is left out of printed output and is indexed in the database. The field `holiday_list` of Holiday List Assignment is a Link field pointing to Holiday List. It is mandatory. The field `naming_series` of Holiday List Assignment is a Select field with the choices `HR-HLA-.YYYY.-`. It is mandatory. The field `employee_name` of Holiday List Assignment is a Data field. It is read-only, is hidden and is filled from `employee.employee_name` of the linked record.

**Evidence** [holiday_list_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L12-L12) `<module>`; [holiday_list_assignment.json L28–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L28-L37) `<module>`; [holiday_list_assignment.json L38–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L38-L45) `<module>`; [holiday_list_assignment.json L46–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L46-L53) `<module>`; [holiday_list_assignment.json L54–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L54-L61) `<module>`

---

<a id="h-leave-308"></a>

### H-LEAVE-308 · Holiday List Assignment • fields from assigned to

`data-model` · trigger `document metadata` · applies to Holiday List Assignment · confidence high

The field `assigned_to` of Holiday List Assignment is a Dynamic Link field whose target document type is taken from `applicable_for`. It is mandatory. The field `employee_company` of Holiday List Assignment is a Link field pointing to Company. It is read-only and is hidden. The field `applicable_for` of Holiday List Assignment is a Select field with the choices `Employee` and `Company`. It is mandatory. The field `holiday_list_start` of Holiday List Assignment is a Date field. It is virtual, so it is not stored.

**Evidence** [holiday_list_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L12-L12) `<module>`; [holiday_list_assignment.json L66–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L66-L73) `<module>`; [holiday_list_assignment.json L74–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L74-L81) `<module>`; [holiday_list_assignment.json L82–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L82-L88) `<module>`; [holiday_list_assignment.json L89–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L89-L94) `<module>`

---

<a id="h-leave-309"></a>

### H-LEAVE-309 · Holiday List Assignment • fields from holiday list end

`data-model` · trigger `document metadata` · applies to Holiday List Assignment · confidence high

The field `holiday_list_end` of Holiday List Assignment is a Date field. It is virtual, so it is not stored. The field `from_date` of Holiday List Assignment is a Date field. It is mandatory.

**Evidence** [holiday_list_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L12-L12) `<module>`; [holiday_list_assignment.json L95–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L95-L100) `<module>`; [holiday_list_assignment.json L101–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L101-L106) `<module>`

---

<a id="h-leave-310"></a>

### H-LEAVE-310 · Leave Adjustment • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Adjustment · confidence high

Leave Adjustment can be submitted and cancelled. Its name comes from the series chosen in `naming_series`. It allows renaming. Lists are sorted by creation time, newest first.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L166–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L166-L166) `<module>`; [leave_adjustment.json L171–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L171-L171) `<module>`; [leave_adjustment.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L4-L4) `<module>`; [leave_adjustment.json L172–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L172-L172) `<module>`; [leave_adjustment.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L3-L3) `<module>`; [leave_adjustment.json L205–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L205-L205) `<module>`; [leave_adjustment.json L206–206](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L206-L206) `<module>`

---

<a id="h-leave-311"></a>

### H-LEAVE-311 · Leave Adjustment • role grants

`permission` · trigger `document metadata` · applies to Leave Adjustment · confidence high

The Leave Adjustment permission table lists HR User and HR Manager at base level with cancel, create, delete, email, export, print, read, report, share, submit and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L174–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L174-L203) `<module>`

---

<a id="h-leave-312"></a>

### H-LEAVE-312 · Leave Adjustment • fields from amended from

`data-model` · trigger `document metadata` · applies to Leave Adjustment · confidence high

The field `amended_from` of Leave Adjustment is a Link field pointing to Leave Adjustment. It is read-only, is not carried into a duplicated record, is left out of printed output and is indexed in the database. The field `employee` of Leave Adjustment is a Link field pointing to Employee. It is mandatory. The field `employee_name` of Leave Adjustment is a Data field. It is read-only and is filled from `employee.employee_name` of the linked record. The field `leave_type` of Leave Adjustment is a Link field pointing to Leave Type. It is mandatory.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L36–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L36-L45) `<module>`; [leave_adjustment.json L46–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L46-L52) `<module>`; [leave_adjustment.json L57–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L57-L63) `<module>`; [leave_adjustment.json L64–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L64-L70) `<module>`

---

<a id="h-leave-313"></a>

### H-LEAVE-313 · Leave Adjustment • fields from leave allocation

`data-model` · trigger `document metadata` · applies to Leave Adjustment · confidence high

The field `leave_allocation` of Leave Adjustment is a Link field pointing to Leave Allocation. It is mandatory and is read-only. The field `from_date` of Leave Adjustment is a Date field. It is read-only and is filled from `leave_allocation.from_date` of the linked record. The field `naming_series` of Leave Adjustment is a Select field with the choices `HR-LAD-.YYYY.-`. It is mandatory. The field `to_date` of Leave Adjustment is a Date field. It is read-only and is filled from `leave_allocation.to_date` of the linked record.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L71–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L71-L78) `<module>`; [leave_adjustment.json L79–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L79-L85) `<module>`; [leave_adjustment.json L86–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L86-L93) `<module>`; [leave_adjustment.json L94–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L94-L100) `<module>`

---

<a id="h-leave-314"></a>

### H-LEAVE-314 · Leave Adjustment • fields from allocated leaves

`data-model` · trigger `document metadata` · applies to Leave Adjustment · confidence high

The field `allocated_leaves` of Leave Adjustment is a Float field. It is read-only and is filled from `leave_allocation.total_leaves_allocated` of the linked record. The field `posting_date` of Leave Adjustment is a Date field. It is mandatory and defaults to `Today`. The field `leaves_to_adjust` of Leave Adjustment is a Float field. It is mandatory and may not be negative. The field `adjustment_type` of Leave Adjustment is a Select field with the choices `Allocate` and `Reduce` or blank. It is mandatory.

**Settings**

- The Leave Adjustment field `posting_date` uses Date and is required and defaulted to `Today`.

**Refused when**

- A negative `leaves_to_adjust` is rejected by the field's non-negative constraint.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L101–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L101-L107) `<module>`; [leave_adjustment.json L108–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L108-L114) `<module>`; [leave_adjustment.json L120–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L120-L126) `<module>`; [leave_adjustment.json L127–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L127-L133) `<module>`

---

<a id="h-leave-315"></a>

### H-LEAVE-315 · Leave Adjustment • fields from leaves after adjustment

`data-model` · trigger `document metadata` · applies to Leave Adjustment · confidence high

The field `leaves_after_adjustment` of Leave Adjustment is a Float field. It is read-only. The field `reason_for_adjustment` of Leave Adjustment is a Small Text field. It is shown only when `leave_allocation` has a value. The field `company` of Leave Adjustment is a Link field pointing to Company. It is read-only and is filled from `employee.company` of the linked record.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L134–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L134-L139) `<module>`; [leave_adjustment.json L148–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L148-L153) `<module>`; [leave_adjustment.json L154–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L154-L161) `<module>`

---

<a id="h-leave-316"></a>

### H-LEAVE-316 · Leave Allocation • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Allocation · confidence high

Leave Allocation can be submitted and cancelled. Its name comes from the series chosen in `naming_series`. The record title is taken from `employee_name`. Link search also looks at and shows `employee`, `employee_name`, `leave_type` and `total_leaves_allocated`. Its activity is also shown on the timeline of the record in `employee`. Its name is shown in global search. It allows data import. Changes to it are version tracked. Lists are sorted by creation time, newest first. The form section `notes` can be collapsed.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L261–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L261-L261) `<module>`; [leave_allocation.json L266–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L266-L266) `<module>`; [leave_allocation.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L4-L4) `<module>`; [leave_allocation.json L267–267](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L267-L267) `<module>`; [leave_allocation.json L308–308](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L308-L308) `<module>`; [leave_allocation.json L302–302](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L302-L302) `<module>`; [leave_allocation.json L307–307](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L307-L307) `<module>`; [leave_allocation.json L303–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L303-L303) `<module>`; [leave_allocation.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L3-L3) `<module>`; [leave_allocation.json L309–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L309-L309) `<module>`; [leave_allocation.json L304–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L304-L304) `<module>`; [leave_allocation.json L305–305](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L305-L305) `<module>`; [leave_allocation.json L202–207](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L202-L207) `<module>`

---

<a id="h-leave-317"></a>

### H-LEAVE-317 · Leave Allocation • role grants

`permission` · trigger `document metadata` · applies to Leave Allocation · confidence high

The Leave Allocation permission table lists HR User at base level with amend, cancel, create, delete, email, print, read, report, share, submit and write rights. The Leave Allocation permission table lists HR Manager at base level with amend, cancel, create, delete, email, export, import, print, read, report, share, submit and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L269–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L269-L300) `<module>`

---

<a id="h-leave-318"></a>

### H-LEAVE-318 · Leave Allocation • fields from naming series

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The field `naming_series` of Leave Allocation is a Select field with the choices `HR-LAL-.YYYY.-`. It is mandatory, cannot be changed once first saved, is not carried into a duplicated record and is left out of printed output. The field `employee` of Leave Allocation is a Link field pointing to Employee. It is mandatory, is indexed in the database and is included in global search. The field `employee_name` of Leave Allocation is a Data field. It is read-only, is filled from `employee.employee_name` of the linked record, is indexed in the database and is included in global search. The field `department` of Leave Allocation is a Link field pointing to Department. It is read-only and is filled from `employee.department` of the linked record.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L41–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L41-L50) `<module>`; [leave_allocation.json L51–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L51-L63) `<module>`; [leave_allocation.json L64–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L64-L73) `<module>`; [leave_allocation.json L74–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L74-L81) `<module>`

---

<a id="h-leave-319"></a>

### H-LEAVE-319 · Leave Allocation • fields from leave type

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The field `leave_type` of Leave Allocation is a Link field pointing to Leave Type. It is mandatory and is indexed in the database. The field `from_date` of Leave Allocation is a Date field. It is mandatory. The field `to_date` of Leave Allocation is a Date field. It is mandatory. The field `new_leaves_allocated` of Leave Allocation is a Float field. It may not be negative and can still be changed after submission.

**Refused when**

- A negative `new_leaves_allocated` is rejected by the field's non-negative constraint.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L87–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L87-L98) `<module>`; [leave_allocation.json L99–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L99-L104) `<module>`; [leave_allocation.json L105–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L105-L110) `<module>`; [leave_allocation.json L116–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L116-L123) `<module>`

---

<a id="h-leave-320"></a>

### H-LEAVE-320 · Leave Allocation • fields from carry forward

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The field `carry_forward` of Leave Allocation is a Check field. It defaults to `0`. The field `unused_leaves` of Leave Allocation is a Float field. It is read-only. It is shown only when `carry_forward` is ticked. The field `total_leaves_allocated` of Leave Allocation is a Float field. It is mandatory, is read-only and can still be changed after submission. The field `total_leaves_encashed` of Leave Allocation is a Float field. It is read-only. It is shown only when `total_leaves_encashed` is above 0.

**Settings**

- The Leave Allocation field `carry_forward` uses Check and is defaulted to `0`.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L124–129](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L124-L129) `<module>`; [leave_allocation.json L130–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L130-L136) `<module>`; [leave_allocation.json L137–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L137-L144) `<module>`; [leave_allocation.json L145–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L145-L151) `<module>`

---

<a id="h-leave-321"></a>

### H-LEAVE-321 · Leave Allocation • fields from compensatory request

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The field `compensatory_request` of Leave Allocation is a Link field pointing to Compensatory Leave Request. It is read-only. The field `leave_period` of Leave Allocation is a Link field pointing to Leave Period. It is read-only. The field `leave_policy` of Leave Allocation is a Link field pointing to Leave Policy. It is read-only, is hidden and is filled from `leave_policy_assignment.leave_policy` of the linked record. The field `expired` of Leave Allocation is a Check field. It is read-only, is hidden and defaults to `0`.

**Settings**

- The Leave Allocation field `expired` uses Check and is read-only, initially hidden and defaulted to `0`.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L156–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L156-L162) `<module>`; [leave_allocation.json L163–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L163-L170) `<module>`; [leave_allocation.json L171–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L171-L180) `<module>`; [leave_allocation.json L181–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L181-L189) `<module>`

---

<a id="h-leave-322"></a>

### H-LEAVE-322 · Leave Allocation • fields from amended from

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The field `amended_from` of Leave Allocation is a Link field pointing to Leave Allocation. It is read-only, is not carried into a duplicated record, is left out of printed output and is not restricted by user permissions. The field `description` of Leave Allocation is a Small Text field. The field `carry_forwarded_leaves_count` of Leave Allocation is a Float field. It is read-only. It is shown only when `carry_forwarded_leaves_count` is non-zero. The field `leave_policy_assignment` of Leave Allocation is a Link field pointing to Leave Policy Assignment. It is read-only.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L190–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L190-L201) `<module>`; [leave_allocation.json L208–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L208-L215) `<module>`; [leave_allocation.json L216–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L216-L222) `<module>`; [leave_allocation.json L223–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L223-L229) `<module>`

---

<a id="h-leave-323"></a>

### H-LEAVE-323 · Leave Allocation • fields from company

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The field `company` of Leave Allocation is a Link field pointing to Company. It is mandatory, is read-only and is filled from `employee.company` of the linked record. The field `earned_leave_schedule_section` of Leave Allocation is a Section Break field. It is shown only when the `earned_leave_schedule` table has at least one row. The field `earned_leave_schedule` of Leave Allocation is a Table field holding Earned Leave Schedule rows. It is read-only. The field `retry_failed_allocations` of Leave Allocation is a Button field. It is hidden.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L230–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L230-L238) `<module>`; [leave_allocation.json L239–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L239-L244) `<module>`; [leave_allocation.json L245–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L245-L250) `<module>`; [leave_allocation.json L251–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L251-L256) `<module>`

---

<a id="h-leave-324"></a>

### H-LEAVE-324 · Leave Application • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Application · confidence high

Leave Application can be submitted and cancelled. Its name comes from the series chosen in `naming_series`. The record title is taken from `employee_name`. Link search also looks at and shows `employee`, `employee_name`, `leave_type`, `from_date`, `to_date` and `total_leave_days`. Its activity is also shown on the timeline of the record in `employee`. It allows data import. At most 3 files can be attached. Lists are sorted by creation time, newest first. The form section `sb_other_details` can be collapsed.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L256–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L256-L256) `<module>`; [leave_application.json L262–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L262-L262) `<module>`; [leave_application.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L4-L4) `<module>`; [leave_application.json L263–263](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L263-L263) `<module>`; [leave_application.json L354–354](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L354-L354) `<module>`; [leave_application.json L349–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L349-L349) `<module>`; [leave_application.json L353–353](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L353-L353) `<module>`; [leave_application.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L3-L3) `<module>`; [leave_application.json L258–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L258-L258) `<module>`; [leave_application.json L350–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L350-L350) `<module>`; [leave_application.json L351–351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L351-L351) `<module>`; [leave_application.json L247–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L247-L252) `<module>`

---

<a id="h-leave-325"></a>

### H-LEAVE-325 · Leave Application • role grants

`permission` · trigger `document metadata` · applies to Leave Application · confidence high

The Leave Application permission table lists Employee at base level with create, email, print, read, report, share and write rights. The Leave Application permission table lists HR Manager at base level with amend, cancel, create, delete, email, export, print, read, report, share, submit and write rights. The Leave Application permission table lists All at permission level 1 with read rights. The Leave Application permission table lists HR User at base level with amend, cancel, create, delete, email, print, read, report, share, submit and write rights. The Leave Application permission table lists Leave Approver at base level with cancel, delete, email, print, read, report, share, submit and write rights. The Leave Application permission table lists Leave Approver and HR User at permission level 1 with read, report and write rights. The Leave Application permission table lists HR Manager at permission level 1 with email, export, print, read, report, share and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L265–347](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L265-L347) `<module>`

---

<a id="h-leave-326"></a>

### H-LEAVE-326 · Leave Application • fields from naming series

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The field `naming_series` of Leave Application is a Select field with the choices `HR-LAP-.YYYY.-`. It is mandatory, cannot be changed once first saved, is not carried into a duplicated record and is left out of printed output. The field `employee` of Leave Application is a Link field pointing to Employee. It is mandatory, is indexed in the database and is included in global search. The field `employee_name` of Leave Application is a Data field. It is read-only, is filled from `employee.employee_name` of the linked record and is included in global search. The field `leave_type` of Leave Application is a Link field pointing to Leave Type. It is mandatory, is not restricted by user permissions and is indexed in the database.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L43–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L43-L52) `<module>`; [leave_application.json L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L53-L62) `<module>`; [leave_application.json L63–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L63-L70) `<module>`; [leave_application.json L75–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L75-L84) `<module>`

---

<a id="h-leave-327"></a>

### H-LEAVE-327 · Leave Application • fields from department

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The field `department` of Leave Application is a Link field pointing to Department. It is read-only and is filled from `employee.department` of the linked record. The field `leave_balance` of Leave Application is a Float field. It is read-only and is not carried into a duplicated record. The field `from_date` of Leave Application is a Date field. It is mandatory and is indexed in the database. The field `to_date` of Leave Application is a Date field. It is mandatory and is indexed in the database.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L85–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L85-L92) `<module>`; [leave_application.json L93–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L93-L99) `<module>`; [leave_application.json L105–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L105-L112) `<module>`; [leave_application.json L113–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L113-L119) `<module>`

---

<a id="h-leave-328"></a>

### H-LEAVE-328 · Leave Application • fields from half day

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The field `half_day` of Leave Application is a Check field. It defaults to `0`. The field `half_day_date` of Leave Application is a Date field. It is shown only when `half_day` is ticked, `from_date` and `to_date` are both filled and they differ. The field `total_leave_days` of Leave Application is a Float field. It is read-only, has precision 1 and is not carried into a duplicated record. The field `description` of Leave Application is a Small Text field.

**Settings**

- The Leave Application field `half_day` uses Check and is defaulted to `0`.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L120–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L120-L125) `<module>`; [leave_application.json L126–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L126-L131) `<module>`; [leave_application.json L132–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L132-L140) `<module>`; [leave_application.json L147–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L147-L151) `<module>`

---

<a id="h-leave-329"></a>

### H-LEAVE-329 · Leave Application • fields from leave approver

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The field `leave_approver` of Leave Application is a Link field pointing to User. The field `leave_approver_name` of Leave Application is a Data field. It is read-only. The field `status` of Leave Application is a Select field with the choices `Open`, `Approved`, `Rejected` and `Cancelled`. It is mandatory, defaults to `Open`, sits at permission level 1 and is not carried into a duplicated record. The field `posting_date` of Leave Application is a Date field. It is mandatory, defaults to `Today` and is not carried into a duplicated record.

**Settings**

- The Leave Application field `status` uses Select and is required, excluded from copies, at permission level 1, defaulted to `Open` and limited to `Open`, `Approved`, `Rejected` and `Cancelled`.
- The Leave Application field `posting_date` uses Date and is required, excluded from copies and defaulted to `Today`.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L157–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L157-L162) `<module>`; [leave_application.json L163–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L163-L168) `<module>`; [leave_application.json L173–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L173-L183) `<module>`; [leave_application.json L184–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L184-L191) `<module>`

---

<a id="h-leave-330"></a>

### H-LEAVE-330 · Leave Application • fields from company

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The field `company` of Leave Application is a Link field pointing to Company. It is mandatory, is read-only, is filled from `employee.company` of the linked record and pre-fills the value the user chose last. The field `follow_via_email` of Leave Application is a Check field. It defaults to `1`, can still be changed after submission and is left out of printed output. The field `salary_slip` of Leave Application is a Link field pointing to Salary Slip. It is left out of printed output. The field `letter_head` of Leave Application is a Link field pointing to Letter Head. It can still be changed after submission, is left out of printed output and is not restricted by user permissions.

**Settings**

- The Leave Application field `follow_via_email` uses Check and is updatable after submission and defaulted to `1`.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L192–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L192-L201) `<module>`; [leave_application.json L202–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L202-L209) `<module>`; [leave_application.json L214–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L214-L220) `<module>`; [leave_application.json L221–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L221-L229) `<module>`

---

<a id="h-leave-331"></a>

### H-LEAVE-331 · Leave Application • fields from color

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The field `color` of Leave Application is a Color field. It can still be changed after submission and is left out of printed output. The field `amended_from` of Leave Application is a Link field pointing to Leave Application. It is read-only, is not carried into a duplicated record, is left out of printed output and is not restricted by user permissions.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L230–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L230-L236) `<module>`; [leave_application.json L237–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L237-L246) `<module>`

---

<a id="h-leave-332"></a>

### H-LEAVE-332 · Leave Block List • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Block List · confidence high

Leave Block List has no submit or cancel step. Its name is the value of `leave_block_list_name`. It allows data import. Lists are sorted by creation time, oldest first. Section help text says that the listed days block Leave Applications and that the listed users may approve applications for blocked days.

**Evidence** [leave_block_list.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L13-L13) `<module>`; [leave_block_list.json L96–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L96-L96) `<module>`; [leave_block_list.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L4-L4) `<module>`; [leave_block_list.json L97–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L97-L97) `<module>`; [leave_block_list.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L3-L3) `<module>`; [leave_block_list.json L121–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L121-L121) `<module>`; [leave_block_list.json L122–122](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L122-L122) `<module>`; [leave_block_list.json L49–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L49-L54) `<module>`; [leave_block_list.json L62–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L62-L67) `<module>`

---

<a id="h-leave-333"></a>

### H-LEAVE-333 · Leave Block List • role grants

`permission` · trigger `document metadata` · applies to Leave Block List · confidence high

The Leave Block List permission table lists HR User at base level with create, email, print, read, share and write rights. The Leave Block List permission table lists HR Manager at base level with create, email, print, read, report, share and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_block_list.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L13-L13) `<module>`; [leave_block_list.json L99–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L99-L119) `<module>`

---

<a id="h-leave-334"></a>

### H-LEAVE-334 · Leave Block List • fields from leave block list name

`data-model` · trigger `document metadata` · applies to Leave Block List · confidence high

The field `leave_block_list_name` of Leave Block List is a Data field. It is mandatory and must be unique. The field `company` of Leave Block List is a Link field pointing to Company. It is mandatory and pre-fills the value the user chose last. The field `applies_to_all_departments` of Leave Block List is a Check field. It defaults to `0`. Its help text says that an unticked list has to be attached to each Department where it should apply. The field `leave_block_list_dates` of Leave Block List is a Table field holding Leave Block List Date rows. It is mandatory.

**Settings**

- The Leave Block List field `applies_to_all_departments` uses Check and is defaulted to `0`.

**Refused when**

- A second record with the same `leave_block_list_name` is rejected as a duplicate.

**Evidence** [leave_block_list.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L13-L13) `<module>`; [leave_block_list.json L24–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L24-L31) `<module>`; [leave_block_list.json L32–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L32-L40) `<module>`; [leave_block_list.json L41–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L41-L48) `<module>`; [leave_block_list.json L55–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L55-L61) `<module>`

---

<a id="h-leave-335"></a>

### H-LEAVE-335 · Leave Block List • fields from leave block list allowed

`data-model` · trigger `document metadata` · applies to Leave Block List · confidence high

The field `leave_block_list_allowed` of Leave Block List is a Table field holding Leave Block List Allow rows. The field `leave_type` of Leave Block List is a Link field pointing to Leave Type. The field `add_day_wise_dates` of Leave Block List is a Button field.

**Evidence** [leave_block_list.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L13-L13) `<module>`; [leave_block_list.json L68–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L68-L73) `<module>`; [leave_block_list.json L78–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L78-L83) `<module>`; [leave_block_list.json L84–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L84-L88) `<module>`

---

<a id="h-leave-336"></a>

### H-LEAVE-336 · Leave Block List Allow • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Block List Allow · confidence high

Leave Block List Allow is a child table whose rows live inside a parent document and are not submitted on their own. Lists are sorted by creation time, newest first.

**Evidence** [leave_block_list_allow.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.py#L10-L10) `<module>`; [leave_block_list_allow.json L23–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.json#L23-L23) `<module>`; [leave_block_list_allow.json L28–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.json#L28-L28) `<module>`; [leave_block_list_allow.json L31–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.json#L31-L31) `<module>`; [leave_block_list_allow.json L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.json#L32-L32) `<module>`

---

<a id="h-leave-337"></a>

### H-LEAVE-337 · Leave Block List Allow • fields from allow user

`data-model` · trigger `document metadata` · applies to Leave Block List Allow · confidence high

The field `allow_user` of Leave Block List Allow is a Link field pointing to User. It is mandatory.

**Evidence** [leave_block_list_allow.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.py#L10-L10) `<module>`; [leave_block_list_allow.json L11–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.json#L11-L20) `<module>`

---

<a id="h-leave-338"></a>

### H-LEAVE-338 · Leave Block List Date • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Block List Date · confidence high

Leave Block List Date is a child table whose rows live inside a parent document and are not submitted on their own. Lists are sorted by creation time, newest first.

**Evidence** [leave_block_list_date.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.py#L10-L10) `<module>`; [leave_block_list_date.json L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L32-L32) `<module>`; [leave_block_list_date.json L37–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L37-L37) `<module>`; [leave_block_list_date.json L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L40-L40) `<module>`; [leave_block_list_date.json L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L41-L41) `<module>`

---

<a id="h-leave-339"></a>

### H-LEAVE-339 · Leave Block List Date • fields from block date

`data-model` · trigger `document metadata` · applies to Leave Block List Date · confidence high

The field `block_date` of Leave Block List Date is a Date field. It is mandatory. The field `reason` of Leave Block List Date is a Text field. It is mandatory.

**Evidence** [leave_block_list_date.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.py#L10-L10) `<module>`; [leave_block_list_date.json L12–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L12-L20) `<module>`; [leave_block_list_date.json L21–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L21-L29) `<module>`

---

<a id="h-leave-340"></a>

### H-LEAVE-340 · Leave Control Panel • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

Leave Control Panel is a single settings-style record without a submission cycle. It allows copying. The form toolbar is hidden. Lists are sorted by creation time, newest first. The form sections `advanced_filters_section` and `quick_filters_section` can be collapsed.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L190–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L190-L190) `<module>`; [leave_control_panel.json L195–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L195-L195) `<module>`; [leave_control_panel.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L3-L3) `<module>`; [leave_control_panel.json L187–187](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L187-L187) `<module>`; [leave_control_panel.json L212–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L212-L212) `<module>`; [leave_control_panel.json L213–213](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L213-L213) `<module>`; [leave_control_panel.json L169–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L169-L174) `<module>`; [leave_control_panel.json L180–185](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L180-L185) `<module>`

---

<a id="h-leave-341"></a>

### H-LEAVE-341 · Leave Control Panel • role grants

`permission` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The Leave Control Panel permission table lists HR Manager and HR User at base level with create, read and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L197–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L197-L210) `<module>`

---

<a id="h-leave-342"></a>

### H-LEAVE-342 · Leave Control Panel • fields from company

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The field `company` of Leave Control Panel is a Link field pointing to Company. It pre-fills the value the user chose last. The field `employment_type` of Leave Control Panel is a Link field pointing to Employment Type. The field `branch` of Leave Control Panel is a Link field pointing to Branch. The field `department` of Leave Control Panel is a Link field pointing to Department.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L35–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L35-L41) `<module>`; [leave_control_panel.json L42–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L42-L48) `<module>`; [leave_control_panel.json L49–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L49-L55) `<module>`; [leave_control_panel.json L56–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L56-L62) `<module>`

---

<a id="h-leave-343"></a>

### H-LEAVE-343 · Leave Control Panel • fields from designation

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The field `designation` of Leave Control Panel is a Link field pointing to Designation. The field `employee_grade` of Leave Control Panel is a Link field pointing to Employee Grade. The field `from_date` of Leave Control Panel is a Date field. It defaults to `Today`. It is shown only when `dates_based_on` is not Joining Date. It becomes mandatory when `dates_based_on` is Custom Range. It becomes read-only when `dates_based_on` is Leave Period. The field `to_date` of Leave Control Panel is a Date field. It becomes mandatory when `dates_based_on` is not Leave Period. It becomes read-only when `dates_based_on` is Leave Period.

**Settings**

- The Leave Control Panel field `from_date` uses Date and is defaulted to `Today`.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L63–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L63-L69) `<module>`; [leave_control_panel.json L70–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L70-L75) `<module>`; [leave_control_panel.json L81–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L81-L89) `<module>`; [leave_control_panel.json L90–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L90-L96) `<module>`

---

<a id="h-leave-344"></a>

### H-LEAVE-344 · Leave Control Panel • fields from leave policy

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The field `leave_policy` of Leave Control Panel is a Link field pointing to Leave Policy. It is shown only when `allocate_based_on_leave_policy` is ticked. It becomes mandatory when `allocate_based_on_leave_policy` is ticked. The field `leave_type` of Leave Control Panel is a Link field pointing to Leave Type. It is shown only when `allocate_based_on_leave_policy` is not ticked. It becomes mandatory when `allocate_based_on_leave_policy` is not ticked. The field `carry_forward` of Leave Control Panel is a Check field. It defaults to `1`. Its help text says it adds the unused leave of the previous leave period to the new allocation. The field `no_of_days` of Leave Control Panel is a Float field. It may not be negative. It is shown only when `allocate_based_on_leave_policy` is not ticked. It becomes mandatory when `allocate_based_on_leave_policy` is not ticked.

**Settings**

- The Leave Control Panel field `carry_forward` uses Check and is defaulted to `1`.

**Refused when**

- A negative `no_of_days` is rejected by the field's non-negative constraint.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L97–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L97-L104) `<module>`; [leave_control_panel.json L105–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L105-L112) `<module>`; [leave_control_panel.json L113–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L113-L119) `<module>`; [leave_control_panel.json L120–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L120-L127) `<module>`

---

<a id="h-leave-345"></a>

### H-LEAVE-345 · Leave Control Panel • fields from employees html

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The field `employees_html` of Leave Control Panel is a HTML field. It is read-only. The field `dates_based_on` of Leave Control Panel is a Select field with the choices `Leave Period`, `Joining Date` and `Custom Range`. It defaults to `Leave Period`. The field `leave_period` of Leave Control Panel is a Link field pointing to Leave Period. It is shown only when `dates_based_on` is Leave Period. It becomes mandatory when `dates_based_on` is Leave Period. The field `allocate_based_on_leave_policy` of Leave Control Panel is a Check field. It defaults to `1`.

**Settings**

- The Leave Control Panel field `dates_based_on` uses Select and is defaulted to `Leave Period` and limited to `Leave Period`, `Joining Date` and `Custom Range`.
- The Leave Control Panel field `allocate_based_on_leave_policy` uses Check and is defaulted to `1`.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L142–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L142-L147) `<module>`; [leave_control_panel.json L148–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L148-L154) `<module>`; [leave_control_panel.json L155–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L155-L162) `<module>`; [leave_control_panel.json L163–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L163-L168) `<module>`

---

<a id="h-leave-346"></a>

### H-LEAVE-346 · Leave Control Panel • fields from filter list

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The field `filter_list` of Leave Control Panel is a HTML field.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L175–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L175-L179) `<module>`

---

<a id="h-leave-347"></a>

### H-LEAVE-347 · Leave Encashment • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Encashment · confidence high

Leave Encashment can be submitted and cancelled. Its name is generated from the pattern `HR-ENC-.YYYY.-.#####`. The record title is taken from `employee_name`. Link search also looks at and shows `employee` and `employee_name`. It allows renaming and data import. Changes to it are version tracked. Its dashboard lists Payment Entry records that reference it through `reference_name` in Payment Entry Reference rows. Status indicator colours are Red for Draft, Green for Paid, Orange for Unpaid and Red for Cancelled. Lists are sorted by creation time, newest first.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L262–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L262-L262) `<module>`; [leave_encashment.json L276–276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L276-L276) `<module>`; [leave_encashment.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L5-L5) `<module>`; [leave_encashment.json L277–277](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L277-L277) `<module>`; [leave_encashment.json L360–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L360-L360) `<module>`; [leave_encashment.json L339–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L339-L339) `<module>`; [leave_encashment.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L4-L4) `<module>`; [leave_encashment.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L3-L3) `<module>`; [leave_encashment.json L361–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L361-L361) `<module>`; [leave_encashment.json L263–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L263-L272) `<module>`; [leave_encashment.json L342–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L342-L359) `<module>`; [leave_encashment.json L340–340](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L340-L340) `<module>`; [leave_encashment.json L341–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L341-L341) `<module>`

---

<a id="h-leave-348"></a>

### H-LEAVE-348 · Leave Encashment • role grants

`permission` · trigger `document metadata` · applies to Leave Encashment · confidence high

The Leave Encashment permission table lists System Manager, HR Manager and HR User at base level with amend, cancel, create, delete, email, export, print, read, report, share, submit and write rights. The Leave Encashment permission table lists Employee at base level with create, delete, email, export, print, read, report, share and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L279–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L279-L337) `<module>`

---

<a id="h-leave-349"></a>

### H-LEAVE-349 · Leave Encashment • fields from leave period

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The field `leave_period` of Leave Encashment is a Link field pointing to Leave Period. It is mandatory. The field `employee` of Leave Encashment is a Link field pointing to Employee. It is mandatory. The field `employee_name` of Leave Encashment is a Data field. It is read-only and is filled from `employee.employee_name` of the linked record. The field `department` of Leave Encashment is a Link field pointing to Department. It is read-only and is filled from `employee.department` of the linked record.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L45–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L45-L52) `<module>`; [leave_encashment.json L53–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L53-L60) `<module>`; [leave_encashment.json L61–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L61-L67) `<module>`; [leave_encashment.json L68–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L68-L75) `<module>`

---

<a id="h-leave-350"></a>

### H-LEAVE-350 · Leave Encashment • fields from leave type

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The field `leave_type` of Leave Encashment is a Link field pointing to Leave Type. It is mandatory. The field `leave_allocation` of Leave Encashment is a Link field pointing to Leave Allocation. It is read-only and is not carried into a duplicated record. The field `leave_balance` of Leave Encashment is a Float field. It is read-only and is not carried into a duplicated record. The field `amended_from` of Leave Encashment is a Link field pointing to Leave Encashment. It is read-only, is not carried into a duplicated record and is left out of printed output.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L76–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L76-L83) `<module>`; [leave_encashment.json L88–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L88-L95) `<module>`; [leave_encashment.json L96–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L96-L102) `<module>`; [leave_encashment.json L103–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L103-L111) `<module>`

---

<a id="h-leave-351"></a>

### H-LEAVE-351 · Leave Encashment • fields from payroll

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The field `payroll` of Leave Encashment is a Section Break field. It is shown only when `pay_via_payment_entry` is 0. The field `encashment_amount` of Leave Encashment is a Currency field in the currency held in `currency`. It is read-only and is not carried into a duplicated record. The field `encashment_date` of Leave Encashment is a Date field. It defaults to `Today`. The field `additional_salary` of Leave Encashment is a Link field pointing to Additional Salary. It is read-only and is not carried into a duplicated record.

**Settings**

- The Leave Encashment field `encashment_date` uses Date and is defaulted to `Today`.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L112–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L112-L117) `<module>`; [leave_encashment.json L118–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L118-L126) `<module>`; [leave_encashment.json L127–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L127-L132) `<module>`; [leave_encashment.json L133–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L133-L140) `<module>`

---

<a id="h-leave-352"></a>

### H-LEAVE-352 · Leave Encashment • fields from currency

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The field `currency` of Leave Encashment is a Link field pointing to Currency. It is mandatory, is read-only and is left out of printed output. It is shown only when the record is submitted (`docstatus` 1) or `employee` is filled. The field `company` of Leave Encashment is a Link field pointing to Company. It is mandatory and is filled from `employee.company` of the linked record. The field `encashment_days` of Leave Encashment is a Float field. It may not be negative and is not carried into a duplicated record. The field `actual_encashable_days` of Leave Encashment is a Float field. It is read-only and is not carried into a duplicated record. Its help text says it is the number of days eligible for encashment under the leave type settings.

**Refused when**

- A negative `encashment_days` is rejected by the field's non-negative constraint.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L141–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L141-L150) `<module>`; [leave_encashment.json L155–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L155-L162) `<module>`; [leave_encashment.json L163–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L163-L169) `<module>`; [leave_encashment.json L170–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L170-L177) `<module>`

---

<a id="h-leave-353"></a>

### H-LEAVE-353 · Leave Encashment • fields from payable account

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The field `payable_account` of Leave Encashment is a Link field pointing to Account. It is shown only when `pay_via_payment_entry` is ticked. It becomes mandatory when `pay_via_payment_entry` is ticked. The field `pay_via_payment_entry` of Leave Encashment is a Check field. It defaults to `0`. Its help text says it settles the encashment through a separate Payment Entry instead of a Salary Slip. The field `paid_amount` of Leave Encashment is a Currency field. It is read-only, defaults to `0.0` and is not carried into a duplicated record. It is shown only when `pay_via_payment_entry` is ticked. It records the amount paid against the encashment. The field `status` of Leave Encashment is a Select field with the choices `Draft`, `Unpaid`, `Paid`, `Submitted` and `Cancelled`. It is read-only.

**Settings**

- The Leave Encashment field `pay_via_payment_entry` uses Check and is defaulted to `0`.
- The Leave Encashment field `paid_amount` uses Currency and is read-only, excluded from copies and defaulted to `0.0`.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L182–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L182-L189) `<module>`; [leave_encashment.json L195–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L195-L201) `<module>`; [leave_encashment.json L211–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L211-L220) `<module>`; [leave_encashment.json L221–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L221-L227) `<module>`

---

<a id="h-leave-354"></a>

### H-LEAVE-354 · Leave Encashment • fields from posting date

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The field `posting_date` of Leave Encashment is a Date field. It defaults to `Today`. It is shown only when `pay_via_payment_entry` is ticked. The field `expense_account` of Leave Encashment is a Link field pointing to Account. It is shown only when `pay_via_payment_entry` is ticked. It becomes mandatory when `pay_via_payment_entry` is ticked. The field `accounting_dimensions_section` of Leave Encashment is a Section Break field. It is shown only when `pay_via_payment_entry` is ticked. The field `cost_center` of Leave Encashment is a Link field pointing to Cost Center. It becomes mandatory when `pay_via_payment_entry` is ticked.

**Settings**

- The Leave Encashment field `posting_date` uses Date and is defaulted to `Today`.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L228–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L228-L234) `<module>`; [leave_encashment.json L235–242](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L235-L242) `<module>`; [leave_encashment.json L243–248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L243-L248) `<module>`; [leave_encashment.json L249–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L249-L255) `<module>`

---

<a id="h-leave-355"></a>

### H-LEAVE-355 · Leave Ledger Entry • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

Leave Ledger Entry can be submitted and cancelled. The definition sets no naming pattern. The record title is taken from `employee`. Users cannot create it from the standard interface (`in_create`). Lists are sorted by creation time, oldest first.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L129–129](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L129-L129) `<module>`; [leave_ledger_entry.json L134–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L134-L134) `<module>`; [leave_ledger_entry.json L188–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L188-L188) `<module>`; [leave_ledger_entry.json L127–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L127-L127) `<module>`; [leave_ledger_entry.json L185–185](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L185-L185) `<module>`; [leave_ledger_entry.json L186–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L186-L186) `<module>`

---

<a id="h-leave-356"></a>

### H-LEAVE-356 · Leave Ledger Entry • role grants

`permission` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

The Leave Ledger Entry permission table lists System Manager and HR User at base level with create, delete, email, export, print, read, report, share, submit and write rights. The Leave Ledger Entry permission table lists HR Manager at base level with cancel, create, delete, email, export, print, read, report, share, submit and write rights. The Leave Ledger Entry permission table lists All at base level for owned records only with print, read and report rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L136–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L136-L184) `<module>`

**Tests cited** `TestLeaveLedgerEntry.test_ledger_entry_cannot_be_created_directly`

---

<a id="h-leave-357"></a>

### H-LEAVE-357 · Leave Ledger Entry • fields from employee

`data-model` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

The field `employee` of Leave Ledger Entry is a Link field pointing to Employee. It is indexed in the database. The field `employee_name` of Leave Ledger Entry is a Data field. It is filled from `employee.employee_name` of the linked record. The field `leave_type` of Leave Ledger Entry is a Link field pointing to Leave Type. The field `amended_from` of Leave Ledger Entry is a Link field pointing to Leave Ledger Entry. It is read-only, is not carried into a duplicated record and is left out of printed output.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L25–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L25-L33) `<module>`; [leave_ledger_entry.json L34–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L34-L39) `<module>`; [leave_ledger_entry.json L40–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L40-L47) `<module>`; [leave_ledger_entry.json L48–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L48-L56) `<module>`

---

<a id="h-leave-358"></a>

### H-LEAVE-358 · Leave Ledger Entry • fields from transaction type

`data-model` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

The field `transaction_type` of Leave Ledger Entry is a Link field pointing to DocType. It is indexed in the database. The field `transaction_name` of Leave Ledger Entry is a Dynamic Link field whose target document type is taken from `transaction_type`. It is indexed in the database. The field `leaves` of Leave Ledger Entry is a Float field. The field `from_date` of Leave Ledger Entry is a Date field.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L57–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L57-L64) `<module>`; [leave_ledger_entry.json L65–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L65-L71) `<module>`; [leave_ledger_entry.json L72–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L72-L77) `<module>`; [leave_ledger_entry.json L78–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L78-L82) `<module>`

---

<a id="h-leave-359"></a>

### H-LEAVE-359 · Leave Ledger Entry • fields from to date

`data-model` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

The field `to_date` of Leave Ledger Entry is a Date field. The field `is_carry_forward` of Leave Ledger Entry is a Check field. It defaults to `0`. The field `is_expired` of Leave Ledger Entry is a Check field. It defaults to `0`. The field `is_lwp` of Leave Ledger Entry is a Check field. It defaults to `0`.

**Settings**

- The Leave Ledger Entry field `is_carry_forward` uses Check and is defaulted to `0`.
- The Leave Ledger Entry field `is_expired` uses Check and is defaulted to `0`.
- The Leave Ledger Entry field `is_lwp` uses Check and is defaulted to `0`.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L83–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L83-L87) `<module>`; [leave_ledger_entry.json L88–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L88-L93) `<module>`; [leave_ledger_entry.json L94–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L94-L99) `<module>`; [leave_ledger_entry.json L104–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L104-L109) `<module>`

---

<a id="h-leave-360"></a>

### H-LEAVE-360 · Leave Ledger Entry • fields from holiday list

`data-model` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

The field `holiday_list` of Leave Ledger Entry is a Link field pointing to Holiday List. The field `company` of Leave Ledger Entry is a Link field pointing to Company. It is mandatory, is read-only and is filled from `employee.company` of the linked record.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L110–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L110-L115) `<module>`; [leave_ledger_entry.json L116–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L116-L124) `<module>`

---
