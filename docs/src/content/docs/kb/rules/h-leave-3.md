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

`integration` · trigger `called-by:get_holidays` · applies to Holiday List Assignment, Holiday List · confidence high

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

**Evidence** [holiday_list.py L39–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L39-L57) `get_holiday_dates_between_range`

**Tests cited** `TestLeaveApplication.test_leave_days_across_two_holiday_lists`

---

<a id="h-leave-252"></a>

### H-LEAVE-252 · HR holiday rows and strings

`integration` · trigger `called-by:validate_holidays / update_attendance / add_holidays` · applies to Holiday List Assignment, Holiday List · confidence high

Resolve employee ranges with `raise_exception` default true and skip weekly days only for `only_non_weekly`, default false. Return holiday rows. The date-only wrapper uses those defaults and converts each date to a string.

**Conditions**

- Resolve employee ranges with `raise_exception` default true and skip weekly days only for `only_non_weekly`, default false.
- The date-only wrapper uses those defaults and converts each date to a string.

**Steps**

1. Resolve employee ranges with `raise_exception` default true and skip weekly days only for `only_non_weekly`, default false.
2. Return holiday rows.
3. The date-only wrapper uses those defaults and converts each date to a string.

**Porting notes**

- Related rules are [H-LEAVE-246](/kb/rules/h-leave-3/#h-leave-246), [H-LEAVE-250](/kb/rules/h-leave-3/#h-leave-250).

**Evidence** [utils.py L740–745](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L740-L745) `get_holiday_dates_for_employee`; [utils.py L748–764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L748-L764) `get_holidays_for_employee`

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

`defaulting` · trigger `called-by:validate` · applies to Employee · confidence high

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

**Evidence** [utils.py L55–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L55-L57) `set_employee_name`

---

<a id="h-leave-255"></a>

### H-LEAVE-255 · Apply work history changes

`state` · trigger `called-by:EmployeeTransfer.on_submit / EmployeeTransfer.on_cancel / EmployeePromotion.on_submit / EmployeePromotion.on_cancel` · applies to Employee · confidence high

Return the employee unchanged for empty details. On ordinary changes with empty history seed branch, designation and department from joining. For each detail with known Employee field metadata assign its formatted new value or current value on cancellation. Append a dated row of raw changed department, designation and branch values only when any exist and not cancelling. On cancellation run history deletion instead. Recompute ends then return the employee.

**Conditions**

- On ordinary changes with empty history seed branch, designation and department from joining.
- For each detail with known Employee field metadata assign its formatted new value or current value on cancellation.
- Append a dated row of raw changed department, designation and branch values only when any exist and not cancelling.
- On cancellation run history deletion instead.

**Steps**

1. Return the employee unchanged for empty details.
2. On ordinary changes with empty history seed branch, designation and department from joining.
3. For each detail with known Employee field metadata assign its formatted new value or current value on cancellation.
4. Append a dated row of raw changed department, designation and branch values only when any exist and not cancelling.
5. On cancellation run history deletion instead.
6. Recompute ends then return the employee.

**Edge cases**

- Return the employee unchanged for empty details.
- On ordinary changes with empty history seed branch, designation and department from joining.
- On cancellation run history deletion instead.

**Porting notes**

- Related rules are [H-LEAVE-256](/kb/rules/h-leave-3/#h-leave-256), [H-LEAVE-257](/kb/rules/h-leave-3/#h-leave-257), [H-LEAVE-258](/kb/rules/h-leave-3/#h-leave-258).

**Evidence** [utils.py L60–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L60-L97) `update_employee_work_history`

---

<a id="h-leave-256"></a>

### H-LEAVE-256 · Work history coercion

`defaulting` · trigger `called-by:update_employee_work_history` · applies to Employee · confidence high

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

- If grouping is point and decimal is comma swap them before floating conversion, otherwise convert directly.

**Evidence** [utils.py L100–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L100-L125) `get_formatted_value`

---

<a id="h-leave-257"></a>

### H-LEAVE-257 · Work history deletion

`state` · trigger `called-by:update_employee_work_history` · applies to Employee · confidence high

For each detail and existing history row accumulate filters where Department, Designation or Branch equals that detail’s new value and independently include date if supplied and matching any start. If any filters exist delete Employee Internal Work History matching their conjunction then save employee. No parent constraint is added.

**Conditions**

- For each detail and existing history row accumulate filters where Department, Designation or Branch equals that detail’s new value and independently include date if supplied and matching any start.
- If any filters exist delete Employee Internal Work History matching their conjunction then save employee.
- No parent constraint is added.

**Steps**

1. For each detail and existing history row accumulate filters where Department, Designation or Branch equals that detail’s new value and independently include date if supplied and matching any start.
2. If any filters exist delete Employee Internal Work History matching their conjunction then save employee.
3. No parent constraint is added.

**Edge cases**

- No parent constraint is added.

**Porting notes**

- Different rows can supply different filters and the deletion may affect other employees.

**Evidence** [utils.py L128–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L128-L145) `delete_employee_work_history`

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

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

Fetch joining and relieving dates. Reject a parsed start after the end and request ordered dates.

**Conditions**

- Reject a parsed start after the end and request ordered dates.

**Refused when**

- Reject a parsed start after the end and request ordered dates.

**Evidence** [utils.py L191–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L191-L196) `validate_dates`

---

<a id="h-leave-261"></a>

### H-LEAVE-261 · Future work

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

Reject a start later than today when `restrict_future_dates` is enabled by default. This guard does not compare the end.

**Conditions**

- Reject a start later than today when `restrict_future_dates` is enabled by default.

**Refused when**

- When `restrict_future_dates` is enabled, refuse a future start and explain that the work cannot start after today.

**Evidence** [utils.py L197–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L197-L198) `validate_dates`; [utils.py L191–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L191-L191) `validate_dates`

---

<a id="h-leave-262"></a>

### H-LEAVE-262 · Employment bounds

`validation` · trigger `validate` · applies to Compensatory Leave Request · confidence high

With joining date reject a start before joining and identify the lower bound. Otherwise with relieving date reject an end after relief and identify the upper bound. Equal endpoints pass.

**Conditions**

- With joining date reject a start before joining and identify the lower bound.
- Otherwise with relieving date reject an end after relief and identify the upper bound.

**Refused when**

- With joining date reject a start before joining and identify the lower bound.
- Otherwise with relieving date reject an end after relief and identify the upper bound.

**Edge cases**

- Otherwise with relieving date reject an end after relief and identify the upper bound.

**Evidence** [utils.py L199–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L199-L202) `validate_dates`

---

<a id="h-leave-263"></a>

### H-LEAVE-263 · Date range maximum

`validation` · trigger `validate` · applies to HR transactions · confidence high

Reject inclusive day count above `max_days`, default 366, reporting both dates and limit. Equal length is allowed.

**Conditions**

- Reject inclusive day count above `max_days`, default 366, reporting both dates and limit.

**Refused when**

- Reject inclusive day count above `max_days`, default 366, reporting both dates and limit.

**Formula**

duration = `to_date` − `from_date` + 1

**Evidence** [utils.py L205–212](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L205-L212) `validate_date_range_length`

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

`validation` · trigger `validate` · applies to Employee Tax Exemption Declaration · confidence high

Reject another document of the supplied type for the same employee and payroll period with status below cancelled, reporting the duplicate type and period.

**Conditions**

- Reject another document of the supplied type for the same employee and payroll period with status below cancelled, reporting the duplicate type and period.

**Refused when**

- Reject another document of the supplied type for the same employee and payroll period with status below cancelled, reporting the duplicate type and period.

**Evidence** [utils.py L267–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L267-L281) `validate_duplicate_exemption_for_payroll_period`

---

<a id="h-leave-266"></a>

### H-LEAVE-266 · Exemption subcategory uniqueness

`validation` · trigger `validate` · applies to Employee Tax Exemption Declaration · confidence high

Walk declarations in order and reject the first repeated `exemption_sub_category` identifying the duplicate selection.

**Conditions**

- Walk declarations in order and reject the first repeated `exemption_sub_category` identifying the duplicate selection.

**Refused when**

- Walk declarations in order and reject the first repeated `exemption_sub_category` identifying the duplicate selection.

**Evidence** [utils.py L284–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L284-L289) `validate_tax_declaration`

---

<a id="h-leave-267"></a>

### H-LEAVE-267 · Tax exemption aggregation

`calculation` · trigger `called-by:set_total_exemption_amount` · applies to Employee Tax Exemption Declaration · confidence high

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

- Sum floating category totals without explicit precision.

**Formula**

total = sum of category totals capped after each capped contribution

**Evidence** [utils.py L292–325](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L292-L325) `get_total_exemption_amount`

---

<a id="h-leave-268"></a>

### H-LEAVE-268 · Leave period query access

`permission` · trigger `api:hrms.hr.utils.get_leave_period` · applies to Leave Period · confidence high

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

- Then refuse without select permission on the specified Company.

**Evidence** [utils.py L329–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L329-L334) `get_leave_period`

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

`calculation` · trigger `called-by:get_sal_slip_total_benefit_given` · applies to Salary Slip · confidence high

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

**Formula**

given = positive aggregate or zero

**Evidence** [utils.py L704–737](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L704-L737) `get_sal_slip_total_benefit_given`

---

<a id="h-leave-272"></a>

### H-LEAVE-272 · Benefits claimed

`calculation` · trigger `called-by:get_previous_claimed_amount` · applies to Employee Benefit Claim · confidence high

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

`validation` · trigger `validate` · applies to Timesheet, Leave Application, Leave Encashment, Compensatory Leave Request · confidence high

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

`automation` · trigger `called-by:notify_bulk_action_status` · applies to HR transactions · confidence high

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

**Evidence** [utils.py L994–1030](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L994-L1030) `notify_bulk_action_status`

---

<a id="h-leave-282"></a>

### H-LEAVE-282 · Geolocation field

`state` · trigger `api:hrms.hr.utils.set_geolocation_from_coordinates` · applies to HR transactions · confidence high

Only when HR Settings `allow_geolocation_tracking` is enabled, default off, and latitude and longitude are both truthy, assign serialized GeoJSON FeatureCollection with one Point, empty properties and longitude before latitude. Zero coordinates leave the field unchanged.

**Conditions**

- Only when HR Settings `allow_geolocation_tracking` is enabled, default off, and latitude and longitude are both truthy, assign serialized GeoJSON FeatureCollection with one Point, empty properties and longitude before latitude.

**Steps**

1. Only when HR Settings `allow_geolocation_tracking` is enabled, default off, and latitude and longitude are both truthy, assign serialized GeoJSON FeatureCollection with one Point, empty properties and longitude before latitude.
2. Zero coordinates leave the field unchanged.

**Settings**

- Only when HR Settings `allow_geolocation_tracking` is enabled, default off, and latitude and longitude are both truthy, assign serialized GeoJSON FeatureCollection with one Point, empty properties and longitude before latitude.

**Edge cases**

- Only when HR Settings `allow_geolocation_tracking` is enabled, default off, and latitude and longitude are both truthy, assign serialized GeoJSON FeatureCollection with one Point, empty properties and longitude before latitude.
- Zero coordinates leave the field unchanged.

**Evidence** [utils.py L1034–1053](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1034-L1053) `set_geolocation_from_coordinates`; [hr_settings.json L295–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L295-L299) `<module>`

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

Before confirmation refuse any falsy required form fields except `__newname` and list their labels. Then reject an empty selection and request at least one employee.

**Conditions**

- Before confirmation refuse any falsy required form fields except `__newname` and list their labels.
- Then reject an empty selection and request at least one employee.

**Refused when**

- Before confirmation refuse any falsy required form fields except `__newname` and list their labels.
- Then reject an empty selection and request at least one employee.

**Edge cases**

- Then reject an empty selection and request at least one employee.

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

**Formula**

annual = max(0, min(housing, rent × 12 − basic × 0.1, basic × metro factor))

**Evidence** [utils.py L768–771](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L768-L771) `calculate_annual_eligible_hra_exemption`; [utils.py L23–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L23-L23) `<module>`; [utils.py L56–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L56-L76) `<module>`; [utils.py L126–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L126-L142) `calculate_hra_exemption`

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

**Porting notes**

- Related rules are [H-LEAVE-291](/kb/rules/h-leave-3/#h-leave-291), [H-LEAVE-292](/kb/rules/h-leave-3/#h-leave-292), [H-LEAVE-293](/kb/rules/h-leave-3/#h-leave-293), [H-LEAVE-294](/kb/rules/h-leave-3/#h-leave-294).

**Formula**

factor = round(2 × inclusive days / 30) / 2

**Evidence** [utils.py L775–778](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L775-L778) `calculate_hra_exemption_for_period`; [utils.py L186–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/utils.py#L186-L204) `calculate_hra_exemption_for_period`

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

Compensatory Leave Request supports submission and cancellation. Generate names from pattern `HR-CMP-.YY.-.MM.-.#####`. The definition enables import. Track changes to the document. Default sorting uses creation time descending.

**Evidence** [compensatory_leave_request.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L21-L21) `<module>`; [compensatory_leave_request.json L122–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L122-L182) `<module>`; [compensatory_leave_request.json L117–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L117-L117) `<module>`; [compensatory_leave_request.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L3-L3) `<module>`; [compensatory_leave_request.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L4-L4) `<module>`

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

The Compensatory Leave Request field `employee` uses Link and is required and linked to Employee. The Compensatory Leave Request field `employee_name` uses Data and is read-only and fetched from `employee.employee_name`. The Compensatory Leave Request field `department` uses Link and is read-only, fetched from `employee.department` and linked to Department. The Compensatory Leave Request field `leave_type` uses Link and is linked to Leave Type.

**Evidence** [compensatory_leave_request.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L21-L21) `<module>`; [compensatory_leave_request.json L27–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L27-L34) `<module>`; [compensatory_leave_request.json L35–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L35-L41) `<module>`; [compensatory_leave_request.json L42–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L42-L49) `<module>`; [compensatory_leave_request.json L54–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L54-L59) `<module>`

---

<a id="h-leave-300"></a>

### H-LEAVE-300 · Compensatory Leave Request • fields from leave allocation

`data-model` · trigger `document metadata` · applies to Compensatory Leave Request · confidence high

The Compensatory Leave Request field `leave_allocation` uses Link and is read-only and linked to Leave Allocation. The Compensatory Leave Request field `work_from_date` uses Date and is required. The Compensatory Leave Request field `work_end_date` uses Date and is required. The Compensatory Leave Request field `half_day` uses Check and is defaulted to `0`.

**Settings**

- The Compensatory Leave Request field `half_day` uses Check and is defaulted to `0`.

**Evidence** [compensatory_leave_request.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L21-L21) `<module>`; [compensatory_leave_request.json L60–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L60-L66) `<module>`; [compensatory_leave_request.json L72–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L72-L77) `<module>`; [compensatory_leave_request.json L78–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L78-L83) `<module>`; [compensatory_leave_request.json L84–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L84-L89) `<module>`

---

<a id="h-leave-301"></a>

### H-LEAVE-301 · Compensatory Leave Request • fields from half day date

`data-model` · trigger `document metadata` · applies to Compensatory Leave Request · confidence high

The Compensatory Leave Request field `half_day_date` uses Date. Display `half_day_date` when `half_day`. The Compensatory Leave Request field `reason` uses Small Text and is required. The Compensatory Leave Request field `amended_from` uses Link and is read-only, excluded from copies and linked to Compensatory Leave Request.

**Conditions**

- Display `half_day_date` when `half_day`.

**Evidence** [compensatory_leave_request.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L21-L21) `<module>`; [compensatory_leave_request.json L90–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L90-L95) `<module>`; [compensatory_leave_request.json L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L100-L105) `<module>`; [compensatory_leave_request.json L106–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.json#L106-L114) `<module>`

---

<a id="h-leave-302"></a>

### H-LEAVE-302 · Earned Leave Schedule • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Earned Leave Schedule · confidence high

The framework treats Earned Leave Schedule as a child table without independent submission. The definition specifies no explicit naming pattern. The definition permits renaming. Default sorting uses creation time descending.

**Evidence** [earned_leave_schedule.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.py#L8-L8) `<module>`; [earned_leave_schedule.json L97–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L97-L104) `<module>`; [earned_leave_schedule.json L92–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L92-L92) `<module>`; [earned_leave_schedule.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L3-L3) `<module>`

---

<a id="h-leave-303"></a>

### H-LEAVE-303 · Earned Leave Schedule • fields from allocation date

`data-model` · trigger `document metadata` · applies to Earned Leave Schedule · confidence high

The Earned Leave Schedule field `allocation_date` uses Date and is read-only. The Earned Leave Schedule field `number_of_leaves` uses Float and is read-only. The Earned Leave Schedule field `is_allocated` uses Check and is read-only and defaulted to `0`. The Earned Leave Schedule field `failure_reason` uses Small Text and is read-only.

**Settings**

- The Earned Leave Schedule field `is_allocated` uses Check and is read-only and defaulted to `0`.

**Evidence** [earned_leave_schedule.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.py#L8-L8) `<module>`; [earned_leave_schedule.json L20–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L20-L27) `<module>`; [earned_leave_schedule.json L28–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L28-L35) `<module>`; [earned_leave_schedule.json L36–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L36-L44) `<module>`; [earned_leave_schedule.json L53–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L53-L58) `<module>`

---

<a id="h-leave-304"></a>

### H-LEAVE-304 · Earned Leave Schedule • fields from allocated via

`data-model` · trigger `document metadata` · applies to Earned Leave Schedule · confidence high

The Earned Leave Schedule field `allocated_via` uses Select and is read-only and limited to blank, `Scheduler`, `Leave Policy Assignment` and `Manually`. The Earned Leave Schedule field `attempted` uses Check and is read-only, initially hidden and defaulted to `0`. The Earned Leave Schedule field `failed` uses Check and is read-only, initially hidden and defaulted to `0`.

**Settings**

- The Earned Leave Schedule field `attempted` uses Check and is read-only, initially hidden and defaulted to `0`.
- The Earned Leave Schedule field `failed` uses Check and is read-only, initially hidden and defaulted to `0`.

**Evidence** [earned_leave_schedule.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.py#L8-L8) `<module>`; [earned_leave_schedule.json L59–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L59-L68) `<module>`; [earned_leave_schedule.json L73–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L73-L80) `<module>`; [earned_leave_schedule.json L81–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/earned_leave_schedule/earned_leave_schedule.json#L81-L88) `<module>`

---

<a id="h-leave-305"></a>

### H-LEAVE-305 · Holiday List Assignment • identity and lifecycle

`naming` · trigger `document metadata` · applies to Holiday List Assignment · confidence high

Holiday List Assignment supports submission and cancellation. Name each record by `naming_series` with pattern `HR-HLA-.YYYY.-`. The definition enables import. Default sorting uses creation time descending.

**Evidence** [holiday_list_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L12-L12) `<module>`; [holiday_list_assignment.json L116–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L116-L156) `<module>`; [holiday_list_assignment.json L111–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L111-L111) `<module>`; [holiday_list_assignment.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L3-L3) `<module>`; [holiday_list_assignment.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L4-L4) `<module>`; [holiday_list_assignment.json L46–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L46-L53) `<module>`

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

The Holiday List Assignment field `amended_from` uses Link and is read-only, excluded from copies and linked to Holiday List Assignment. The Holiday List Assignment field `holiday_list` uses Link and is required and linked to Holiday List. The Holiday List Assignment field `naming_series` uses Select and is required and limited to `HR-HLA-.YYYY.-`. The Holiday List Assignment field `employee_name` uses Data and is read-only, initially hidden and fetched from `employee.employee_name`.

**Evidence** [holiday_list_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L12-L12) `<module>`; [holiday_list_assignment.json L28–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L28-L37) `<module>`; [holiday_list_assignment.json L38–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L38-L45) `<module>`; [holiday_list_assignment.json L46–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L46-L53) `<module>`; [holiday_list_assignment.json L54–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L54-L61) `<module>`

---

<a id="h-leave-308"></a>

### H-LEAVE-308 · Holiday List Assignment • fields from assigned to

`data-model` · trigger `document metadata` · applies to Holiday List Assignment · confidence high

The Holiday List Assignment field `assigned_to` uses Dynamic Link and is required and targeted by `applicable_for`. The Holiday List Assignment field `employee_company` uses Link and is read-only, initially hidden and linked to Company. The Holiday List Assignment field `applicable_for` uses Select and is required and limited to `Employee` and `Company`. The Holiday List Assignment field `holiday_list_start` uses Date and is virtual.

**Evidence** [holiday_list_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L12-L12) `<module>`; [holiday_list_assignment.json L66–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L66-L73) `<module>`; [holiday_list_assignment.json L74–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L74-L81) `<module>`; [holiday_list_assignment.json L82–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L82-L88) `<module>`; [holiday_list_assignment.json L89–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L89-L94) `<module>`

---

<a id="h-leave-309"></a>

### H-LEAVE-309 · Holiday List Assignment • fields from holiday list end

`data-model` · trigger `document metadata` · applies to Holiday List Assignment · confidence high

The Holiday List Assignment field `holiday_list_end` uses Date and is virtual. The Holiday List Assignment field `from_date` uses Date and is required.

**Evidence** [holiday_list_assignment.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.py#L12-L12) `<module>`; [holiday_list_assignment.json L95–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L95-L100) `<module>`; [holiday_list_assignment.json L101–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/holiday_list_assignment/holiday_list_assignment.json#L101-L106) `<module>`

---

<a id="h-leave-310"></a>

### H-LEAVE-310 · Leave Adjustment • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Adjustment · confidence high

Leave Adjustment supports submission and cancellation. Name each record by `naming_series` with pattern `HR-LAD-.YYYY.-`. The definition permits renaming. Default sorting uses creation time descending.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L171–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L171-L208) `<module>`; [leave_adjustment.json L166–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L166-L166) `<module>`; [leave_adjustment.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L3-L3) `<module>`; [leave_adjustment.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L4-L4) `<module>`; [leave_adjustment.json L86–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L86-L93) `<module>`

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

The Leave Adjustment field `amended_from` uses Link and is read-only, excluded from copies and linked to Leave Adjustment. The Leave Adjustment field `employee` uses Link and is required and linked to Employee. The Leave Adjustment field `employee_name` uses Data and is read-only and fetched from `employee.employee_name`. The Leave Adjustment field `leave_type` uses Link and is required and linked to Leave Type.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L36–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L36-L45) `<module>`; [leave_adjustment.json L46–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L46-L52) `<module>`; [leave_adjustment.json L57–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L57-L63) `<module>`; [leave_adjustment.json L64–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L64-L70) `<module>`

---

<a id="h-leave-313"></a>

### H-LEAVE-313 · Leave Adjustment • fields from leave allocation

`data-model` · trigger `document metadata` · applies to Leave Adjustment · confidence high

The Leave Adjustment field `leave_allocation` uses Link and is required, read-only and linked to Leave Allocation. The Leave Adjustment field `from_date` uses Date and is read-only and fetched from `leave_allocation.from_date`. The Leave Adjustment field `naming_series` uses Select and is required and limited to `HR-LAD-.YYYY.-`. The Leave Adjustment field `to_date` uses Date and is read-only and fetched from `leave_allocation.to_date`.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L71–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L71-L78) `<module>`; [leave_adjustment.json L79–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L79-L85) `<module>`; [leave_adjustment.json L86–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L86-L93) `<module>`; [leave_adjustment.json L94–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L94-L100) `<module>`

---

<a id="h-leave-314"></a>

### H-LEAVE-314 · Leave Adjustment • fields from allocated leaves

`data-model` · trigger `document metadata` · applies to Leave Adjustment · confidence high

The Leave Adjustment field `allocated_leaves` uses Float and is read-only and fetched from `leave_allocation.total_leaves_allocated`. The Leave Adjustment field `posting_date` uses Date and is required and defaulted to `Today`. The Leave Adjustment field `leaves_to_adjust` uses Float and is required and nonnegative. The Leave Adjustment field `adjustment_type` uses Select and is required and limited to blank, `Allocate` and `Reduce`.

**Settings**

- The Leave Adjustment field `posting_date` uses Date and is required and defaulted to `Today`.

**Refused when**

- The nonnegative field constraint disallows a negative value for `leaves_to_adjust`.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L101–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L101-L107) `<module>`; [leave_adjustment.json L108–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L108-L114) `<module>`; [leave_adjustment.json L120–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L120-L126) `<module>`; [leave_adjustment.json L127–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L127-L133) `<module>`

---

<a id="h-leave-315"></a>

### H-LEAVE-315 · Leave Adjustment • fields from leaves after adjustment

`data-model` · trigger `document metadata` · applies to Leave Adjustment · confidence high

The Leave Adjustment field `leaves_after_adjustment` uses Float and is read-only. The Leave Adjustment field `reason_for_adjustment` uses Small Text. Display `reason_for_adjustment` when `leave_allocation`. The Leave Adjustment field `company` uses Link and is read-only, fetched from `employee.company` and linked to Company.

**Conditions**

- Display `reason_for_adjustment` when `leave_allocation`.

**Evidence** [leave_adjustment.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L14-L14) `<module>`; [leave_adjustment.json L134–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L134-L139) `<module>`; [leave_adjustment.json L148–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L148-L153) `<module>`; [leave_adjustment.json L154–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.json#L154-L161) `<module>`

---

<a id="h-leave-316"></a>

### H-LEAVE-316 · Leave Allocation • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Allocation · confidence high

Leave Allocation supports submission and cancellation. Name each record by `naming_series` with pattern `HR-LAL-.YYYY.-`. The definition enables import. Track changes to the document. Default sorting uses creation time descending.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L266–310](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L266-L310) `<module>`; [leave_allocation.json L261–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L261-L261) `<module>`; [leave_allocation.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L3-L3) `<module>`; [leave_allocation.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L4-L4) `<module>`; [leave_allocation.json L41–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L41-L50) `<module>`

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

The Leave Allocation field `naming_series` uses Select and is required, excluded from copies, set only once and limited to `HR-LAL-.YYYY.-`. The Leave Allocation field `employee` uses Link and is required and linked to Employee. The Leave Allocation field `employee_name` uses Data and is read-only and fetched from `employee.employee_name`. The Leave Allocation field `department` uses Link and is read-only, fetched from `employee.department` and linked to Department.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L41–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L41-L50) `<module>`; [leave_allocation.json L51–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L51-L63) `<module>`; [leave_allocation.json L64–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L64-L73) `<module>`; [leave_allocation.json L74–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L74-L81) `<module>`

---

<a id="h-leave-319"></a>

### H-LEAVE-319 · Leave Allocation • fields from leave type

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The Leave Allocation field `leave_type` uses Link and is required and linked to Leave Type. The Leave Allocation field `from_date` uses Date and is required. The Leave Allocation field `to_date` uses Date and is required. The Leave Allocation field `new_leaves_allocated` uses Float and is nonnegative and updatable after submission.

**Refused when**

- The nonnegative field constraint disallows a negative value for `new_leaves_allocated`.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L87–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L87-L98) `<module>`; [leave_allocation.json L99–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L99-L104) `<module>`; [leave_allocation.json L105–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L105-L110) `<module>`; [leave_allocation.json L116–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L116-L123) `<module>`

---

<a id="h-leave-320"></a>

### H-LEAVE-320 · Leave Allocation • fields from carry forward

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The Leave Allocation field `carry_forward` uses Check and is defaulted to `0`. The Leave Allocation field `unused_leaves` uses Float and is read-only. Display `unused_leaves` when `carry_forward`. The Leave Allocation field `total_leaves_allocated` uses Float and is required, read-only and updatable after submission. The Leave Allocation field `total_leaves_encashed` uses Float and is read-only. Display `total_leaves_encashed` when `total_leaves_encashed` exceeds 0.

**Conditions**

- Display `unused_leaves` when `carry_forward`.
- Display `total_leaves_encashed` when `total_leaves_encashed` exceeds 0.

**Settings**

- The Leave Allocation field `carry_forward` uses Check and is defaulted to `0`.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L124–129](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L124-L129) `<module>`; [leave_allocation.json L130–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L130-L136) `<module>`; [leave_allocation.json L137–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L137-L144) `<module>`; [leave_allocation.json L145–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L145-L151) `<module>`

---

<a id="h-leave-321"></a>

### H-LEAVE-321 · Leave Allocation • fields from compensatory request

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The Leave Allocation field `compensatory_request` uses Link and is read-only and linked to Compensatory Leave Request. The Leave Allocation field `leave_period` uses Link and is read-only and linked to Leave Period. The Leave Allocation field `leave_policy` uses Link and is read-only, initially hidden, fetched from `leave_policy_assignment.leave_policy` and linked to Leave Policy. The Leave Allocation field `expired` uses Check and is read-only, initially hidden and defaulted to `0`.

**Settings**

- The Leave Allocation field `expired` uses Check and is read-only, initially hidden and defaulted to `0`.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L156–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L156-L162) `<module>`; [leave_allocation.json L163–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L163-L170) `<module>`; [leave_allocation.json L171–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L171-L180) `<module>`; [leave_allocation.json L181–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L181-L189) `<module>`

---

<a id="h-leave-322"></a>

### H-LEAVE-322 · Leave Allocation • fields from amended from

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The Leave Allocation field `amended_from` uses Link and is read-only, excluded from copies, exempt from user permission filtering and linked to Leave Allocation. The Leave Allocation field `description` uses Small Text. The Leave Allocation field `carry_forwarded_leaves_count` uses Float and is read-only. Display `carry_forwarded_leaves_count` when `carry_forwarded_leaves_count`. The Leave Allocation field `leave_policy_assignment` uses Link and is read-only and linked to Leave Policy Assignment.

**Conditions**

- Display `carry_forwarded_leaves_count` when `carry_forwarded_leaves_count`.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L190–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L190-L201) `<module>`; [leave_allocation.json L208–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L208-L215) `<module>`; [leave_allocation.json L216–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L216-L222) `<module>`; [leave_allocation.json L223–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L223-L229) `<module>`

---

<a id="h-leave-323"></a>

### H-LEAVE-323 · Leave Allocation • fields from company

`data-model` · trigger `document metadata` · applies to Leave Allocation · confidence high

The Leave Allocation field `company` uses Link and is required, read-only, fetched from `employee.company` and linked to Company. The Leave Allocation field `earned_leave_schedule_section` uses Section Break. Display `earned_leave_schedule_section` when the schedule (`earned_leave_schedule`) exists and has rows. The Leave Allocation field `earned_leave_schedule` uses Table and is read-only and linked to Earned Leave Schedule. The Leave Allocation field `retry_failed_allocations` uses Button and is initially hidden.

**Conditions**

- Display `earned_leave_schedule_section` when the schedule (`earned_leave_schedule`) exists and has rows.

**Evidence** [leave_allocation.py L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L40-L40) `<module>`; [leave_allocation.json L230–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L230-L238) `<module>`; [leave_allocation.json L239–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L239-L244) `<module>`; [leave_allocation.json L245–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L245-L250) `<module>`; [leave_allocation.json L251–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L251-L256) `<module>`

---

<a id="h-leave-324"></a>

### H-LEAVE-324 · Leave Application • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Application · confidence high

Leave Application supports submission and cancellation. Name each record by `naming_series` with pattern `HR-LAP-.YYYY.-`. The definition enables import. Limit attachments to 3. Default sorting uses creation time descending.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L262–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L262-L355) `<module>`; [leave_application.json L256–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L256-L256) `<module>`; [leave_application.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L3-L3) `<module>`; [leave_application.json L258–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L258-L258) `<module>`; [leave_application.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L4-L4) `<module>`; [leave_application.json L43–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L43-L52) `<module>`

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

The Leave Application field `naming_series` uses Select and is required, excluded from copies, set only once and limited to `HR-LAP-.YYYY.-`. The Leave Application field `employee` uses Link and is required and linked to Employee. The Leave Application field `employee_name` uses Data and is read-only and fetched from `employee.employee_name`. The Leave Application field `leave_type` uses Link and is required, exempt from user permission filtering and linked to Leave Type.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L43–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L43-L52) `<module>`; [leave_application.json L53–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L53-L62) `<module>`; [leave_application.json L63–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L63-L70) `<module>`; [leave_application.json L75–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L75-L84) `<module>`

---

<a id="h-leave-327"></a>

### H-LEAVE-327 · Leave Application • fields from department

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The Leave Application field `department` uses Link and is read-only, fetched from `employee.department` and linked to Department. The Leave Application field `leave_balance` uses Float and is read-only and excluded from copies. The Leave Application field `from_date` uses Date and is required. The Leave Application field `to_date` uses Date and is required.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L85–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L85-L92) `<module>`; [leave_application.json L93–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L93-L99) `<module>`; [leave_application.json L105–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L105-L112) `<module>`; [leave_application.json L113–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L113-L119) `<module>`

---

<a id="h-leave-328"></a>

### H-LEAVE-328 · Leave Application • fields from half day

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The Leave Application field `half_day` uses Check and is defaulted to `0`. The Leave Application field `half_day_date` uses Date. Display `half_day_date` when `half_day` is selected, both dates are present and `from_date` differs from `to_date`. The Leave Application field `total_leave_days` uses Float and is read-only, excluded from copies and at precision 1. The Leave Application field `description` uses Small Text.

**Conditions**

- Display `half_day_date` when `half_day` is selected, both dates are present and `from_date` differs from `to_date`.

**Settings**

- The Leave Application field `half_day` uses Check and is defaulted to `0`.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L120–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L120-L125) `<module>`; [leave_application.json L126–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L126-L131) `<module>`; [leave_application.json L132–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L132-L140) `<module>`; [leave_application.json L147–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L147-L151) `<module>`

---

<a id="h-leave-329"></a>

### H-LEAVE-329 · Leave Application • fields from leave approver

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The Leave Application field `leave_approver` uses Link and is linked to User. The Leave Application field `leave_approver_name` uses Data and is read-only. The Leave Application field `status` uses Select and is required, excluded from copies, at permission level 1, defaulted to `Open` and limited to `Open`, `Approved`, `Rejected` and `Cancelled`. The Leave Application field `posting_date` uses Date and is required, excluded from copies and defaulted to `Today`.

**Settings**

- The Leave Application field `status` uses Select and is required, excluded from copies, at permission level 1, defaulted to `Open` and limited to `Open`, `Approved`, `Rejected` and `Cancelled`.
- The Leave Application field `posting_date` uses Date and is required, excluded from copies and defaulted to `Today`.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L157–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L157-L162) `<module>`; [leave_application.json L163–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L163-L168) `<module>`; [leave_application.json L173–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L173-L183) `<module>`; [leave_application.json L184–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L184-L191) `<module>`

---

<a id="h-leave-330"></a>

### H-LEAVE-330 · Leave Application • fields from company

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The Leave Application field `company` uses Link and is required, read-only, configured to remember the last selection, fetched from `employee.company` and linked to Company. The Leave Application field `follow_via_email` uses Check and is updatable after submission and defaulted to `1`. The Leave Application field `salary_slip` uses Link and is linked to Salary Slip. The Leave Application field `letter_head` uses Link and is updatable after submission, exempt from user permission filtering and linked to Letter Head.

**Settings**

- The Leave Application field `follow_via_email` uses Check and is updatable after submission and defaulted to `1`.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L192–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L192-L201) `<module>`; [leave_application.json L202–209](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L202-L209) `<module>`; [leave_application.json L214–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L214-L220) `<module>`; [leave_application.json L221–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L221-L229) `<module>`

---

<a id="h-leave-331"></a>

### H-LEAVE-331 · Leave Application • fields from color

`data-model` · trigger `document metadata` · applies to Leave Application · confidence high

The Leave Application field `color` uses Color and is updatable after submission. The Leave Application field `amended_from` uses Link and is read-only, excluded from copies, exempt from user permission filtering and linked to Leave Application.

**Evidence** [leave_application.py L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L70-L70) `<module>`; [leave_application.json L230–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L230-L236) `<module>`; [leave_application.json L237–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.json#L237-L246) `<module>`

---

<a id="h-leave-332"></a>

### H-LEAVE-332 · Leave Block List • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Block List · confidence high

Leave Block List has no separate submission state. Use the value of `leave_block_list_name` as the record name. The definition enables import. Default sorting uses creation time ascending.

**Evidence** [leave_block_list.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L13-L13) `<module>`; [leave_block_list.json L96–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L96-L124) `<module>`; [leave_block_list.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L3-L3) `<module>`; [leave_block_list.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L4-L4) `<module>`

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

The Leave Block List field `leave_block_list_name` uses Data and is required and unique. The Leave Block List field `company` uses Link and is required, configured to remember the last selection and linked to Company. The Leave Block List field `applies_to_all_departments` uses Check and is defaulted to `0`. The Leave Block List field `leave_block_list_dates` uses Table and is required and linked to Leave Block List Date.

**Settings**

- The Leave Block List field `applies_to_all_departments` uses Check and is defaulted to `0`.

**Refused when**

- The uniqueness constraint disallows another record with the same `leave_block_list_name`.

**Evidence** [leave_block_list.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L13-L13) `<module>`; [leave_block_list.json L24–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L24-L31) `<module>`; [leave_block_list.json L32–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L32-L40) `<module>`; [leave_block_list.json L41–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L41-L48) `<module>`; [leave_block_list.json L55–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L55-L61) `<module>`

---

<a id="h-leave-335"></a>

### H-LEAVE-335 · Leave Block List • fields from leave block list allowed

`data-model` · trigger `document metadata` · applies to Leave Block List · confidence high

The Leave Block List field `leave_block_list_allowed` uses Table and is linked to Leave Block List Allow. The Leave Block List field `leave_type` uses Link and is linked to Leave Type. The Leave Block List field `add_day_wise_dates` uses Button.

**Evidence** [leave_block_list.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.py#L13-L13) `<module>`; [leave_block_list.json L68–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L68-L73) `<module>`; [leave_block_list.json L78–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L78-L83) `<module>`; [leave_block_list.json L84–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list/leave_block_list.json#L84-L88) `<module>`

---

<a id="h-leave-336"></a>

### H-LEAVE-336 · Leave Block List Allow • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Block List Allow · confidence high

The framework treats Leave Block List Allow as a child table without independent submission. The definition specifies no explicit naming pattern. Default sorting uses creation time descending.

**Evidence** [leave_block_list_allow.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.py#L10-L10) `<module>`; [leave_block_list_allow.json L28–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.json#L28-L34) `<module>`; [leave_block_list_allow.json L23–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.json#L23-L23) `<module>`

---

<a id="h-leave-337"></a>

### H-LEAVE-337 · Leave Block List Allow • fields from allow user

`data-model` · trigger `document metadata` · applies to Leave Block List Allow · confidence high

The Leave Block List Allow field `allow_user` uses Link and is required and linked to User.

**Evidence** [leave_block_list_allow.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.py#L10-L10) `<module>`; [leave_block_list_allow.json L11–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_allow/leave_block_list_allow.json#L11-L20) `<module>`

---

<a id="h-leave-338"></a>

### H-LEAVE-338 · Leave Block List Date • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Block List Date · confidence high

The framework treats Leave Block List Date as a child table without independent submission. The definition specifies no explicit naming pattern. Default sorting uses creation time descending.

**Evidence** [leave_block_list_date.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.py#L10-L10) `<module>`; [leave_block_list_date.json L37–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L37-L43) `<module>`; [leave_block_list_date.json L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L32-L32) `<module>`

---

<a id="h-leave-339"></a>

### H-LEAVE-339 · Leave Block List Date • fields from block date

`data-model` · trigger `document metadata` · applies to Leave Block List Date · confidence high

The Leave Block List Date field `block_date` uses Date and is required. The Leave Block List Date field `reason` uses Text and is required.

**Evidence** [leave_block_list_date.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.py#L10-L10) `<module>`; [leave_block_list_date.json L12–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L12-L20) `<module>`; [leave_block_list_date.json L21–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_block_list_date/leave_block_list_date.json#L21-L29) `<module>`

---

<a id="h-leave-340"></a>

### H-LEAVE-340 · Leave Control Panel • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The framework stores Leave Control Panel as a singleton without a submission cycle. The definition specifies no explicit naming pattern. Default sorting uses creation time descending.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L195–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L195-L215) `<module>`; [leave_control_panel.json L190–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L190-L190) `<module>`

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

The Leave Control Panel field `company` uses Link and is configured to remember the last selection and linked to Company. The Leave Control Panel field `employment_type` uses Link and is linked to Employment Type. The Leave Control Panel field `branch` uses Link and is linked to Branch. The Leave Control Panel field `department` uses Link and is linked to Department.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L35–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L35-L41) `<module>`; [leave_control_panel.json L42–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L42-L48) `<module>`; [leave_control_panel.json L49–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L49-L55) `<module>`; [leave_control_panel.json L56–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L56-L62) `<module>`

---

<a id="h-leave-343"></a>

### H-LEAVE-343 · Leave Control Panel • fields from designation

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The Leave Control Panel field `designation` uses Link and is linked to Designation. The Leave Control Panel field `employee_grade` uses Link and is linked to Employee Grade. The Leave Control Panel field `from_date` uses Date and is defaulted to `Today`. Display `from_date` when `dates_based_on` differs from 'Joining Date'. Require `from_date` when `dates_based_on` equals 'Custom Range'. Lock `from_date` when `dates_based_on` equals 'Leave Period'. The Leave Control Panel field `to_date` uses Date. Require `to_date` when `dates_based_on` differs from 'Leave Period'. Lock `to_date` when `dates_based_on` equals 'Leave Period'.

**Conditions**

- Display `from_date` when `dates_based_on` differs from 'Joining Date'.
- Require `from_date` when `dates_based_on` equals 'Custom Range'.
- Lock `from_date` when `dates_based_on` equals 'Leave Period'.
- Require `to_date` when `dates_based_on` differs from 'Leave Period'.
- Lock `to_date` when `dates_based_on` equals 'Leave Period'.

**Settings**

- The Leave Control Panel field `from_date` uses Date and is defaulted to `Today`.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L63–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L63-L69) `<module>`; [leave_control_panel.json L70–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L70-L75) `<module>`; [leave_control_panel.json L81–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L81-L89) `<module>`; [leave_control_panel.json L90–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L90-L96) `<module>`

---

<a id="h-leave-344"></a>

### H-LEAVE-344 · Leave Control Panel • fields from leave policy

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The Leave Control Panel field `leave_policy` uses Link and is linked to Leave Policy. Display `leave_policy` when `allocate_based_on_leave_policy`. Require `leave_policy` when `allocate_based_on_leave_policy`. The Leave Control Panel field `leave_type` uses Link and is linked to Leave Type. Display `leave_type` when not `allocate_based_on_leave_policy`. Require `leave_type` when not `allocate_based_on_leave_policy`. The Leave Control Panel field `carry_forward` uses Check and is defaulted to `1`. The Leave Control Panel field `no_of_days` uses Float and is nonnegative. Display `no_of_days` when not `allocate_based_on_leave_policy`. Require `no_of_days` when not `allocate_based_on_leave_policy`.

**Conditions**

- Display `leave_policy` when `allocate_based_on_leave_policy`.
- Require `leave_policy` when `allocate_based_on_leave_policy`.
- Display `leave_type` when not `allocate_based_on_leave_policy`.
- Require `leave_type` when not `allocate_based_on_leave_policy`.
- Display `no_of_days` when not `allocate_based_on_leave_policy`.
- Require `no_of_days` when not `allocate_based_on_leave_policy`.

**Settings**

- The Leave Control Panel field `carry_forward` uses Check and is defaulted to `1`.

**Refused when**

- The nonnegative field constraint disallows a negative value for `no_of_days`.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L97–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L97-L104) `<module>`; [leave_control_panel.json L105–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L105-L112) `<module>`; [leave_control_panel.json L113–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L113-L119) `<module>`; [leave_control_panel.json L120–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L120-L127) `<module>`

---

<a id="h-leave-345"></a>

### H-LEAVE-345 · Leave Control Panel • fields from employees html

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The Leave Control Panel field `employees_html` uses HTML and is read-only. The Leave Control Panel field `dates_based_on` uses Select and is defaulted to `Leave Period` and limited to `Leave Period`, `Joining Date` and `Custom Range`. The Leave Control Panel field `leave_period` uses Link and is linked to Leave Period. Display `leave_period` when `dates_based_on` equals 'Leave Period'. Require `leave_period` when `dates_based_on` equals 'Leave Period'. The Leave Control Panel field `allocate_based_on_leave_policy` uses Check and is defaulted to `1`.

**Conditions**

- Display `leave_period` when `dates_based_on` equals 'Leave Period'.
- Require `leave_period` when `dates_based_on` equals 'Leave Period'.

**Settings**

- The Leave Control Panel field `dates_based_on` uses Select and is defaulted to `Leave Period` and limited to `Leave Period`, `Joining Date` and `Custom Range`.
- The Leave Control Panel field `allocate_based_on_leave_policy` uses Check and is defaulted to `1`.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L142–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L142-L147) `<module>`; [leave_control_panel.json L148–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L148-L154) `<module>`; [leave_control_panel.json L155–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L155-L162) `<module>`; [leave_control_panel.json L163–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L163-L168) `<module>`

---

<a id="h-leave-346"></a>

### H-LEAVE-346 · Leave Control Panel • fields from filter list

`data-model` · trigger `document metadata` · applies to Leave Control Panel · confidence high

The Leave Control Panel defines `filter_list` as an HTML field for the advanced filter controls.

**Evidence** [leave_control_panel.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L14-L14) `<module>`; [leave_control_panel.json L175–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.json#L175-L179) `<module>`; [leave_control_panel.js L5–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L5-L9) `<module>`; [index.js L52–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L52-L74) `<module>`

---

<a id="h-leave-347"></a>

### H-LEAVE-347 · Leave Encashment • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Encashment · confidence high

Leave Encashment supports submission and cancellation. Generate names from pattern `HR-ENC-.YYYY.-.#####`. The definition permits renaming. The definition enables import. Track changes to the document. Default sorting uses creation time descending.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L276–362](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L276-L362) `<module>`; [leave_encashment.json L262–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L262-L262) `<module>`; [leave_encashment.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L4-L4) `<module>`; [leave_encashment.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L3-L3) `<module>`; [leave_encashment.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L5-L5) `<module>`; [leave_encashment.json L1–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L1-L42) `<module>`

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

The Leave Encashment field `leave_period` uses Link and is required and linked to Leave Period. The Leave Encashment field `employee` uses Link and is required and linked to Employee. The Leave Encashment field `employee_name` uses Data and is read-only and fetched from `employee.employee_name`. The Leave Encashment field `department` uses Link and is read-only, fetched from `employee.department` and linked to Department.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L45–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L45-L52) `<module>`; [leave_encashment.json L53–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L53-L60) `<module>`; [leave_encashment.json L61–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L61-L67) `<module>`; [leave_encashment.json L68–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L68-L75) `<module>`

---

<a id="h-leave-350"></a>

### H-LEAVE-350 · Leave Encashment • fields from leave type

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The Leave Encashment field `leave_type` uses Link and is required and linked to Leave Type. The Leave Encashment field `leave_allocation` uses Link and is read-only, excluded from copies and linked to Leave Allocation. The Leave Encashment field `leave_balance` uses Float and is read-only and excluded from copies. The Leave Encashment field `amended_from` uses Link and is read-only, excluded from copies and linked to Leave Encashment.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L76–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L76-L83) `<module>`; [leave_encashment.json L88–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L88-L95) `<module>`; [leave_encashment.json L96–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L96-L102) `<module>`; [leave_encashment.json L103–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L103-L111) `<module>`

---

<a id="h-leave-351"></a>

### H-LEAVE-351 · Leave Encashment • fields from payroll

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The Leave Encashment field `payroll` uses Section Break. Display `payroll` when `pay_via_payment_entry` equals 0. The Leave Encashment field `encashment_amount` uses Currency and is read-only, excluded from copies and denominated by `currency`. The Leave Encashment field `encashment_date` uses Date and is defaulted to `Today`. The Leave Encashment field `additional_salary` uses Link and is read-only, excluded from copies and linked to Additional Salary.

**Conditions**

- Display `payroll` when `pay_via_payment_entry` equals 0.

**Settings**

- The Leave Encashment field `encashment_date` uses Date and is defaulted to `Today`.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L112–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L112-L117) `<module>`; [leave_encashment.json L118–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L118-L126) `<module>`; [leave_encashment.json L127–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L127-L132) `<module>`; [leave_encashment.json L133–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L133-L140) `<module>`

---

<a id="h-leave-352"></a>

### H-LEAVE-352 · Leave Encashment • fields from currency

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The Leave Encashment field `currency` uses Link and is required, read-only and linked to Currency. Display `currency` when `docstatus` equals 1 or an employee is selected. The Leave Encashment field `company` uses Link and is required, fetched from `employee.company` and linked to Company. The Leave Encashment field `encashment_days` uses Float and is nonnegative and excluded from copies. The Leave Encashment field `actual_encashable_days` uses Float and is read-only and excluded from copies.

**Conditions**

- Display `currency` when `docstatus` equals 1 or an employee is selected.

**Refused when**

- The nonnegative field constraint disallows a negative value for `encashment_days`.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L141–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L141-L150) `<module>`; [leave_encashment.json L155–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L155-L162) `<module>`; [leave_encashment.json L163–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L163-L169) `<module>`; [leave_encashment.json L170–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L170-L177) `<module>`

---

<a id="h-leave-353"></a>

### H-LEAVE-353 · Leave Encashment • fields from payable account

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The Leave Encashment field `payable_account` uses Link and is linked to Account. Display `payable_account` when `pay_via_payment_entry`. Require `payable_account` when `pay_via_payment_entry`. The Leave Encashment field `pay_via_payment_entry` uses Check and is defaulted to `0`. The Leave Encashment field `paid_amount` uses Currency and is read-only, excluded from copies and defaulted to `0.0`. Display `paid_amount` when `pay_via_payment_entry`. The Leave Encashment field `status` uses Select and is read-only and limited to `Draft`, `Unpaid`, `Paid`, `Submitted` and `Cancelled`.

**Conditions**

- Display `payable_account` when `pay_via_payment_entry`.
- Require `payable_account` when `pay_via_payment_entry`.
- Display `paid_amount` when `pay_via_payment_entry`.

**Settings**

- The Leave Encashment field `pay_via_payment_entry` uses Check and is defaulted to `0`.
- The Leave Encashment field `paid_amount` uses Currency and is read-only, excluded from copies and defaulted to `0.0`.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L182–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L182-L189) `<module>`; [leave_encashment.json L195–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L195-L201) `<module>`; [leave_encashment.json L211–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L211-L220) `<module>`; [leave_encashment.json L221–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L221-L227) `<module>`

---

<a id="h-leave-354"></a>

### H-LEAVE-354 · Leave Encashment • fields from posting date

`data-model` · trigger `document metadata` · applies to Leave Encashment · confidence high

The Leave Encashment field `posting_date` uses Date and is defaulted to `Today`. Display `posting_date` when `pay_via_payment_entry`. The Leave Encashment field `expense_account` uses Link and is linked to Account. Display `expense_account` when `pay_via_payment_entry`. Require `expense_account` when `pay_via_payment_entry`. The Leave Encashment field `accounting_dimensions_section` uses Section Break. Display `accounting_dimensions_section` when `pay_via_payment_entry`. The Leave Encashment field `cost_center` uses Link and is linked to Cost Center. Require `cost_center` when `pay_via_payment_entry`.

**Conditions**

- Display `posting_date` when `pay_via_payment_entry`.
- Display `expense_account` when `pay_via_payment_entry`.
- Require `expense_account` when `pay_via_payment_entry`.
- Display `accounting_dimensions_section` when `pay_via_payment_entry`.
- Require `cost_center` when `pay_via_payment_entry`.

**Settings**

- The Leave Encashment field `posting_date` uses Date and is defaulted to `Today`.

**Evidence** [leave_encashment.py L21–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L21-L21) `<module>`; [leave_encashment.json L228–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L228-L234) `<module>`; [leave_encashment.json L235–242](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L235-L242) `<module>`; [leave_encashment.json L243–248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L243-L248) `<module>`; [leave_encashment.json L249–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L249-L255) `<module>`

---

<a id="h-leave-355"></a>

### H-LEAVE-355 · Leave Ledger Entry • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

Leave Ledger Entry supports submission and cancellation. The definition specifies no explicit naming pattern. Default sorting uses creation time ascending.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L134–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L134-L189) `<module>`; [leave_ledger_entry.json L129–129](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L129-L129) `<module>`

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

The Leave Ledger Entry field `employee` uses Link and is linked to Employee. The Leave Ledger Entry field `employee_name` uses Data and is fetched from `employee.employee_name`. The Leave Ledger Entry field `leave_type` uses Link and is linked to Leave Type. The Leave Ledger Entry field `amended_from` uses Link and is read-only, excluded from copies and linked to Leave Ledger Entry.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L25–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L25-L33) `<module>`; [leave_ledger_entry.json L34–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L34-L39) `<module>`; [leave_ledger_entry.json L40–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L40-L47) `<module>`; [leave_ledger_entry.json L48–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L48-L56) `<module>`

---

<a id="h-leave-358"></a>

### H-LEAVE-358 · Leave Ledger Entry • fields from transaction type

`data-model` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

The Leave Ledger Entry field `transaction_type` uses Link and is linked to DocType. The Leave Ledger Entry field `transaction_name` uses Dynamic Link and is targeted by `transaction_type`. The Leave Ledger Entry field `leaves` uses Float. The Leave Ledger Entry field `from_date` uses Date.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L57–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L57-L64) `<module>`; [leave_ledger_entry.json L65–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L65-L71) `<module>`; [leave_ledger_entry.json L72–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L72-L77) `<module>`; [leave_ledger_entry.json L78–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L78-L82) `<module>`

---

<a id="h-leave-359"></a>

### H-LEAVE-359 · Leave Ledger Entry • fields from to date

`data-model` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

The Leave Ledger Entry field `to_date` uses Date. The Leave Ledger Entry field `is_carry_forward` uses Check and is defaulted to `0`. The Leave Ledger Entry field `is_expired` uses Check and is defaulted to `0`. The Leave Ledger Entry field `is_lwp` uses Check and is defaulted to `0`.

**Settings**

- The Leave Ledger Entry field `is_carry_forward` uses Check and is defaulted to `0`.
- The Leave Ledger Entry field `is_expired` uses Check and is defaulted to `0`.
- The Leave Ledger Entry field `is_lwp` uses Check and is defaulted to `0`.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L83–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L83-L87) `<module>`; [leave_ledger_entry.json L88–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L88-L93) `<module>`; [leave_ledger_entry.json L94–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L94-L99) `<module>`; [leave_ledger_entry.json L104–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L104-L109) `<module>`

---

<a id="h-leave-360"></a>

### H-LEAVE-360 · Leave Ledger Entry • fields from holiday list

`data-model` · trigger `document metadata` · applies to Leave Ledger Entry · confidence high

The Leave Ledger Entry field `holiday_list` uses Link and is linked to Holiday List. The Leave Ledger Entry field `company` uses Link and is required, read-only, fetched from `employee.company` and linked to Company.

**Evidence** [leave_ledger_entry.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L17-L17) `<module>`; [leave_ledger_entry.json L110–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L110-L115) `<module>`; [leave_ledger_entry.json L116–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.json#L116-L124) `<module>`

---
