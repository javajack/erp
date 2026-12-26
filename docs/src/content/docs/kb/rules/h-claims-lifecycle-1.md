---
title: "H-CLAIMS-LIFECYCLE: rules 001 to 120"
description: "Rule catalogue for Expense claims, advances, full and final settlement and employee lifecycle, part 1 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 6 for [Expense claims, advances, full and final settlement and employee lifecycle](/kb/hr/h-claims-lifecycle/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-claims-lifecycle-001"></a>

### H-CLAIMS-LIFECYCLE-001 · Clear inherited tasks

`state` · trigger `validate` · applies to Employee Onboarding, Employee Separation · confidence high

If an amendment identifies its predecessor, validation blanks the task link on every activity. Original documents keep their links.

**Conditions**

- If an amendment identifies its predecessor, validation blanks the task link on every activity.

**Evidence** [employee_boarding_controller.py L20–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L20-L24) `EmployeeBoardingController.validate`

---

<a id="h-claims-lifecycle-002"></a>

### H-CLAIMS-LIFECYCLE-002 · Start boarding project

`automation` · trigger `on_submit` · applies to Employee Onboarding, Employee Separation · confidence high

On submission insert a Project even without create permission or mandatory values. Combine the translated document type, a spaced colon and the applicant identifier falling back to employee name for onboarding, or employee identifier for separation. Copy department and company and use joining date for onboarding or resignation letter date otherwise. Persist project link and Pending boarding status, reload and generate tasks.

**Conditions**

- On submission insert a Project even without create permission or mandatory values.
- Copy department and company and use joining date for onboarding or resignation letter date otherwise.

**Steps**

1. On submission insert a Project even without create permission or mandatory values.
2. Combine the translated document type, a spaced colon and the applicant identifier falling back to employee name for onboarding, or employee identifier for separation.
3. Copy department and company and use joining date for onboarding or resignation letter date otherwise.
4. Persist project link and Pending boarding status, reload and generate tasks.

**Edge cases**

- Copy department and company and use joining date for onboarding or resignation letter date otherwise.

**Evidence** [employee_boarding_controller.py L26–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L26-L49) `EmployeeBoardingController.on_submit`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`, `TestEmployeeSeparation.test_employee_separation`

---

<a id="h-claims-lifecycle-003"></a>

### H-CLAIMS-LIFECYCLE-003 · Build missing project tasks

`automation` · trigger `on_submit` · applies to Employee Onboarding, Employee Separation · confidence high

Resolve the holiday list even if all activities already have tasks. Skip linked activities and insert a Task for every other row ignoring permissions. Join activity and employee names with a spaced colon for the subject, copy project, description, department, company and weight, supply calculated expected dates and persist the task link on the activity.

**Conditions**

- Submission or a change after submission requests generation of missing tasks.
- Resolve the holiday list even if all activities already have tasks.
- Skip linked activities and insert a Task for every other row ignoring permissions.

**Steps**

1. Resolve the holiday list even if all activities already have tasks.
2. Skip linked activities and insert a Task for every other row ignoring permissions.
3. Join activity and employee names with a spaced colon for the subject, copy project, description, department, company and weight, supply calculated expected dates and persist the task link on the activity.

**Edge cases**

- Skip linked activities and insert a Task for every other row ignoring permissions.

**Evidence** [employee_boarding_controller.py L51–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L51-L74) `EmployeeBoardingController.create_task_and_notify_user`; [employee_boarding_controller.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L46-L49) `EmployeeBoardingController.on_submit`; [employee_onboarding.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L53-L54) `EmployeeOnboarding.on_submit`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [employee_separation.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L12-L13) `EmployeeSeparation.on_submit`; [employee_separation.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L15-L16) `EmployeeSeparation.on_update_after_submit`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`, `TestEmployeeSeparation.test_employee_separation`

---

<a id="h-claims-lifecycle-004"></a>

### H-CLAIMS-LIFECYCLE-004 · Assign task participants

`automation` · trigger `called-by:create_task_and_notify_user` · applies to Employee Onboarding, Employee Separation · confidence high

Start with the explicit user if present, even without an enabled check. When a role is specified, append distinct enabled Users with that Has Role record under User and deduplicate. Remove Administrator and create one assignment per remaining user with task type and name, description falling back to subject and notification controlled by `notify_users_by_email`. Empty lists create no assignments.

**Conditions**

- Submission or a change after submission requests generation of missing tasks.
- Start with the explicit user if present, even without an enabled check.
- When a role is specified, append distinct enabled Users with that Has Role record under User and deduplicate.

**Steps**

1. Start with the explicit user if present, even without an enabled check.
2. When a role is specified, append distinct enabled Users with that Has Role record under User and deduplicate.
3. Remove Administrator and create one assignment per remaining user with task type and name, description falling back to subject and notification controlled by `notify_users_by_email`.
4. Empty lists create no assignments.

**Settings**

- The boarding document controls mail through `notify_users_by_email`.

**Edge cases**

- Empty lists create no assignments.

**Evidence** [employee_boarding_controller.py L76–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L76-L100) `EmployeeBoardingController.create_task_and_notify_user`; [employee_boarding_controller.py L132–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L132-L141) `EmployeeBoardingController.assign_task_to_users`; [employee_boarding_controller.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L46-L49) `EmployeeBoardingController.on_submit`; [employee_onboarding.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L53-L54) `EmployeeOnboarding.on_submit`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [employee_separation.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L12-L13) `EmployeeSeparation.on_submit`; [employee_separation.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L15-L16) `EmployeeSeparation.on_update_after_submit`

---

<a id="h-claims-lifecycle-005"></a>

### H-CLAIMS-LIFECYCLE-005 · Resolve boarding calendar

`defaulting` · trigger `called-by:create_task_and_notify_user` · applies to Employee Onboarding, Employee Separation · confidence high

For separation or onboarding with an employee, resolve the calendar on `boarding_begins_on`. With the HR override last, order submitted assignments by assignee then start date. Take the last starting by that day for the employee, next for the company, otherwise the first available employee assignment then company assignment. Onboarding without an employee uses its own holiday list.

**Conditions**

- Submission or a change after submission requests generation of missing tasks.
- Take the last starting by that day for the employee, next for the company, otherwise the first available employee assignment then company assignment.
- Onboarding without an employee uses its own holiday list.

**Steps**

1. For separation or onboarding with an employee, resolve the calendar on `boarding_begins_on`.
2. With the HR override last, order submitted assignments by assignee then start date.
3. Take the last starting by that day for the employee, next for the company, otherwise the first available employee assignment then company assignment.
4. Onboarding without an employee uses its own holiday list.

**Refused when**

- When neither employee nor company has an assignment, request a holiday assignment for that date.
- When employee and explicit calendar are absent on onboarding, require a holiday list.

**Edge cases**

- Take the last starting by that day for the employee, next for the company, otherwise the first available employee assignment then company assignment.

**Evidence** [employee_boarding_controller.py L102–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L102-L112) `EmployeeBoardingController.get_holiday_list`; [employee.py L427–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L427-L431) `get_holiday_list_for_employee`; [hooks.py L416–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L416-L416) `<module>`; [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L260–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L260-L278) `get_holiday_list_for_employee`; [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`; [employee_boarding_controller.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L46-L49) `EmployeeBoardingController.on_submit`; [employee_onboarding.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L53-L54) `EmployeeOnboarding.on_submit`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [employee_separation.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L12-L13) `EmployeeSeparation.on_submit`; [employee_separation.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L15-L16) `EmployeeSeparation.on_update_after_submit`

---

<a id="h-claims-lifecycle-006"></a>

### H-CLAIMS-LIFECYCLE-006 · Schedule activity dates independently

`calculation` · trigger `called-by:create_task_and_notify_user` · applies to Employee Onboarding, Employee Separation · confidence high

Without a begin offset both dates remain null. Otherwise add the offset in days to boarding start and, only for a non-null duration, add offset plus duration to the original boarding start for the end. Advance each date separately by one day while a cached full-day Holiday exists on that list and date. Half days do not move dates and zero offsets count.

**Conditions**

- Submission or a change after submission requests generation of missing tasks.
- Without a begin offset both dates remain null.
- Otherwise add the offset in days to boarding start and, only for a non-null duration, add offset plus duration to the original boarding start for the end.
- Advance each date separately by one day while a cached full-day Holiday exists on that list and date.

**Steps**

1. Without a begin offset both dates remain null.
2. Otherwise add the offset in days to boarding start and, only for a non-null duration, add offset plus duration to the original boarding start for the end.
3. Advance each date separately by one day while a cached full-day Holiday exists on that list and date.
4. Half days do not move dates and zero offsets count.

**Edge cases**

- Otherwise add the offset in days to boarding start and, only for a non-null duration, add offset plus duration to the original boarding start for the end.
- Half days do not move dates and zero offsets count.

**Formula**

Start = next available day(origin + `begin_on`). End = next available day(origin + `begin_on` + duration).

**Evidence** [employee_boarding_controller.py L114–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L114-L125) `EmployeeBoardingController.get_task_dates`; [employee_boarding_controller.py L127–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L127-L130) `EmployeeBoardingController.update_if_holiday`; [holiday_list.py L207–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L207-L218) `is_holiday`; [employee_boarding_controller.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L46-L49) `EmployeeBoardingController.on_submit`; [employee_onboarding.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L53-L54) `EmployeeOnboarding.on_submit`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [employee_separation.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L12-L13) `EmployeeSeparation.on_submit`; [employee_separation.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L15-L16) `EmployeeSeparation.on_update_after_submit`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-007"></a>

### H-CLAIMS-LIFECYCLE-007 · Remove project on cancellation

`state` · trigger `on_cancel` · applies to Employee Onboarding, Employee Separation · confidence high

Force delete every Task matching the project, including tasks outside the activity table, then force delete the Project. Persist blank project and activity task links and display a deletion alert.

**Evidence** [employee_boarding_controller.py L143–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L143-L155) `EmployeeBoardingController.on_cancel`

---

<a id="h-claims-lifecycle-008"></a>

### H-CLAIMS-LIFECYCLE-008 · Read template activities

`permission` · trigger `api:hrms.controllers.employee_boarding_controller.get_onboarding_details` · applies to Employee Onboarding, Employee Separation · confidence high

Require read access on the supplied parent type and name. Return all matching activity rows ordered by idx with activity name, role, user, employee creation requirement, description, weight, offset and duration. Task links are excluded.

**Conditions**

- The caller has read permission for the specified parent.

**Refused when**

- If the caller cannot read the parent, deny the lookup.

**Evidence** [employee_boarding_controller.py L158–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L158-L175) `get_onboarding_details`

---

<a id="h-claims-lifecycle-009"></a>

### H-CLAIMS-LIFECYCLE-009 · Propagate project progress

`state` · trigger `validate` · applies to Employee Onboarding, Employee Separation · confidence high

On Project validation look up one onboarding and one separation by project without a status filter. Write only the onboarding if both exist, otherwise the separation if found. Numeric completion strictly between zero and one hundred means In Process, exactly one hundred means Completed and everything else means Pending. Task update runs the same lookup on its cached Project only with a project link and without `from_project`.

**Conditions**

- On Project validation look up one onboarding and one separation by project without a status filter.
- Write only the onboarding if both exist, otherwise the separation if found.
- Task update runs the same lookup on its cached Project only with a project link and without `from_project`.

**Steps**

1. On Project validation look up one onboarding and one separation by project without a status filter.
2. Write only the onboarding if both exist, otherwise the separation if found.
3. Numeric completion strictly between zero and one hundred means In Process, exactly one hundred means Completed and everything else means Pending.
4. Task update runs the same lookup on its cached Project only with a project link and without `from_project`.

**Edge cases**

- Write only the onboarding if both exist, otherwise the separation if found.
- Numeric completion strictly between zero and one hundred means In Process, exactly one hundred means Completed and everything else means Pending.

**Evidence** [employee_boarding_controller.py L178–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L178-L194) `update_employee_boarding_status`; [employee_boarding_controller.py L197–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L197-L199) `update_task`; [hooks.py L234–235](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L234-L235) `<module>`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`, `TestEmployeeSeparation.test_employee_separation`

---

<a id="h-claims-lifecycle-010"></a>

### H-CLAIMS-LIFECYCLE-010 · Weekly holiday horizon

`automation` · trigger `scheduler:weekly` · applies to Employee · confidence high

When the integer holiday switch is nonzero and frequency is Weekly, select today through seven days ahead. Otherwise the weekly job exits.

**Conditions**

- When the integer holiday switch is nonzero and frequency is Weekly, select today through seven days ahead.
- Otherwise the weekly job exits.

**Settings**

- HR Settings enables `send_holiday_reminders` by default and requires frequency when enabled, defaulting to Weekly.

**Edge cases**

- Otherwise the weekly job exits.

**Evidence** [employee_reminders.py L18–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L18-L24) `send_reminders_in_advance_weekly`; [employee_reminders.py L36–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L36-L48) `send_advance_holiday_reminders`; [hooks.py L284–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L284-L284) `<module>`; [hr_settings.json L157–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L157-L177) `<module>`

---

<a id="h-claims-lifecycle-011"></a>

### H-CLAIMS-LIFECYCLE-011 · Monthly holiday horizon

`automation` · trigger `scheduler:monthly` · applies to Employee · confidence high

When the integer holiday switch is nonzero and frequency is Monthly, select today through one month ahead. Otherwise the monthly job exits. The shared dispatcher ignores other frequencies except Weekly.

**Conditions**

- When the integer holiday switch is nonzero and frequency is Monthly, select today through one month ahead.
- Otherwise the monthly job exits.
- The shared dispatcher ignores other frequencies except Weekly.

**Steps**

1. When the integer holiday switch is nonzero and frequency is Monthly, select today through one month ahead.
2. Otherwise the monthly job exits.
3. The shared dispatcher ignores other frequencies except Weekly.

**Settings**

- HR Settings enables `send_holiday_reminders` by default but frequency defaults to Weekly.

**Edge cases**

- Otherwise the monthly job exits.

**Evidence** [employee_reminders.py L27–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L27-L33) `send_reminders_in_advance_monthly`; [employee_reminders.py L36–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L36-L48) `send_advance_holiday_reminders`; [hooks.py L285–285](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L285-L285) `<module>`; [hr_settings.json L157–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L157-L177) `<module>`

---

<a id="h-claims-lifecycle-012"></a>

### H-CLAIMS-LIFECYCLE-012 · Select upcoming holidays

`automation` · trigger `called-by:send_advance_holiday_reminders` · applies to Employee · confidence high

For every Active employee take submitted calendar assignments ordered by assignee then start. Clip each to the inclusive window and the day before its successor. Employee coverage overrides company coverage, with earlier gaps resolved by earliest employee then earliest company assignment. Merge adjacent identical calendars. Return holidays by range start then date with `weekly_off` zero, including half days, or nothing without assignments. Missing assignments do not raise here.

**Conditions**

- Clip each to the inclusive window and the day before its successor.
- Return holidays by range start then date with `weekly_off` zero, including half days, or nothing without assignments.

**Steps**

1. For every Active employee take submitted calendar assignments ordered by assignee then start.
2. Clip each to the inclusive window and the day before its successor.
3. Employee coverage overrides company coverage, with earlier gaps resolved by earliest employee then earliest company assignment.
4. Merge adjacent identical calendars.
5. Return holidays by range start then date with `weekly_off` zero, including half days, or nothing without assignments.
6. Missing assignments do not raise here.

**Edge cases**

- Return holidays by range start then date with `weekly_off` zero, including half days, or nothing without assignments.
- Missing assignments do not raise here.

**Evidence** [employee_reminders.py L50–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L50-L56) `send_advance_holiday_reminders`; [utils.py L748–764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L748-L764) `get_holidays_for_employee`; [holiday_list.py L60–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L60-L64) `get_holidays_in_ranges`; [holiday_list.py L67–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L117) `get_holidays_in_ranges_map`; [holiday_list.py L120–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L120-L134) `get_holiday_list_ranges_for_employee`; [holiday_list.py L137–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L137-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L179–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L257) `<module>`; [holiday_list.py L309–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L339) `build_effective_date_ranges_for_holiday_assignments`; [holiday_list.py L342–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L342-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`

---

<a id="h-claims-lifecycle-013"></a>

### H-CLAIMS-LIFECYCLE-013 · Deliver holiday lists

`automation` · trigger `called-by:send_advance_holiday_reminders` · applies to Employee · confidence high

Skip an empty list. Otherwise address `holiday_reminder` to the employee user identifier, then personal then company email in fallback order, without another missing-address check. Include first name, advance flag, holidays and frequency stripped of its last two characters. Use a monthly header for Monthly and weekly otherwise.

**Conditions**

- Skip an empty list.
- Otherwise address `holiday_reminder` to the employee user identifier, then personal then company email in fallback order, without another missing-address check.
- Use a monthly header for Monthly and weekly otherwise.

**Steps**

1. Skip an empty list.
2. Otherwise address `holiday_reminder` to the employee user identifier, then personal then company email in fallback order, without another missing-address check.
3. Include first name, advance flag, holidays and frequency stripped of its last two characters.
4. Use a monthly header for Monthly and weekly otherwise.

**Settings**

- HR Settings supplies `sender_email` from the selected sender when empty and frequency is read again.

**Edge cases**

- Skip an empty list.
- Otherwise address `holiday_reminder` to the employee user identifier, then personal then company email in fallback order, without another missing-address check.
- Use a monthly header for Monthly and weekly otherwise.

**Evidence** [employee_reminders.py L59–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L59-L83) `send_holidays_reminder_in_advance`; [employee_reminders.py L283–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L283-L284) `get_sender_email`; [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`; [hr_settings.json L250–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L250-L258) `<module>`

---

<a id="h-claims-lifecycle-014"></a>

### H-CLAIMS-LIFECYCLE-014 · Select anniversary cohorts

`automation` · trigger `scheduler:daily` · applies to Employee · confidence high

For birthday use `date_of_birth` and for `work_anniversary` use `date_of_joining`. Other events return nothing. Group Active employees by company where month and day equal today and year is strictly earlier. Keep personal and company email, user, employee name, image and joining date without explicit ordering or limit.

**Conditions**

- Group Active employees by company where month and day equal today and year is strictly earlier.
- Keep personal and company email, user, employee name, image and joining date without explicit ordering or limit.
- The daily dispatchers apply their respective switches in [H-CLAIMS-LIFECYCLE-015](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-015) and [H-CLAIMS-LIFECYCLE-016](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-016).

**Steps**

1. For birthday use `date_of_birth` and for `work_anniversary` use `date_of_joining`.
2. Other events return nothing.
3. Group Active employees by company where month and day equal today and year is strictly earlier.
4. Keep personal and company email, user, employee name, image and joining date without explicit ordering or limit.

**Evidence** [employee_reminders.py L147–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L147-L149) `get_employees_who_are_born_today`; [employee_reminders.py L152–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L152-L195) `get_employees_having_an_event_today`; [employee_reminders.py L201–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L201-L208) `send_work_anniversary_reminders`; [hooks.py L271–273](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L271-L273) `<module>`

---

<a id="h-claims-lifecycle-015"></a>

### H-CLAIMS-LIFECYCLE-015 · Send birthday greetings

`automation` · trigger `scheduler:daily` · applies to Employee · confidence high

Only with the integer birthday switch enabled, send `birthday_reminder` per company to distinct nonempty Active employee addresses chosen by user, company then personal email minus celebrants chosen by user, personal then company email. For several celebrants also send each a greeting about the other unequal records using the latter address priority. Include celebrant records and a congratulatory message using the single name or comma-separated names joined finally by an ampersand. No empty-recipient guard precedes sending.

**Conditions**

- Only with the integer birthday switch enabled, send `birthday_reminder` per company to distinct nonempty Active employee addresses chosen by user, company then personal email minus celebrants chosen by user, personal then company email.

**Steps**

1. Only with the integer birthday switch enabled, send `birthday_reminder` per company to distinct nonempty Active employee addresses chosen by user, company then personal email minus celebrants chosen by user, personal then company email.
2. For several celebrants also send each a greeting about the other unequal records using the latter address priority.
3. Include celebrant records and a congratulatory message using the single name or comma-separated names joined finally by an ampersand.
4. No empty-recipient guard precedes sending.

**Settings**

- HR Settings defaults `send_birthday_reminders` on and supplies `sender_email`.

**Edge cases**

- No empty-recipient guard precedes sending.

**Evidence** [employee_reminders.py L89–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L89-L113) `send_birthday_reminders`; [employee_reminders.py L116–129](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L116-L129) `get_birthday_reminder_text_and_message`; [employee_reminders.py L132–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L132-L144) `send_birthday_reminder`; [employee_reminders.py L283–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L283-L284) `get_sender_email`; [hooks.py L272–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L272-L272) `<module>`; [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`; [employee.py L536–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L536-L551) `get_all_employee_emails`; [hr_settings.json L178–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L178-L183) `<module>`

---

<a id="h-claims-lifecycle-016"></a>

### H-CLAIMS-LIFECYCLE-016 · Send service anniversary mail

`automation` · trigger `scheduler:daily` · applies to Employee · confidence high

Only with the integer anniversary switch enabled, send `anniversary_reminder` per company to distinct nonempty Active addresses by user, company then personal email minus celebrants by user, personal then company email. For multiple celebrants also send each at the latter address priority a separate congratulations list excluding records equal to theirs. Pass the relevant people, service text and message even if recipients are empty.

**Conditions**

- Only with the integer anniversary switch enabled, send `anniversary_reminder` per company to distinct nonempty Active addresses by user, company then personal email minus celebrants by user, personal then company email.
- Pass the relevant people, service text and message even if recipients are empty.

**Steps**

1. Only with the integer anniversary switch enabled, send `anniversary_reminder` per company to distinct nonempty Active addresses by user, company then personal email minus celebrants by user, personal then company email.
2. For multiple celebrants also send each at the latter address priority a separate congratulations list excluding records equal to theirs.
3. Pass the relevant people, service text and message even if recipients are empty.

**Settings**

- HR Settings defaults `send_work_anniversary_reminders` on and supplies `sender_email`.

**Edge cases**

- Pass the relevant people, service text and message even if recipients are empty.

**Evidence** [employee_reminders.py L201–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L201-L228) `send_work_anniversary_reminders`; [employee_reminders.py L262–280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L262-L280) `send_work_anniversary_reminder`; [employee_reminders.py L283–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L283-L284) `get_sender_email`; [hooks.py L273–273](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L273-L273) `<module>`; [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`; [employee.py L536–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L536-L551) `get_all_employee_emails`; [hr_settings.json L163–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L163-L168) `<module>`

---

<a id="h-claims-lifecycle-017"></a>

### H-CLAIMS-LIFECYCLE-017 · Describe completed service

`calculation` · trigger `called-by:send_work_anniversary_reminders` · applies to Employee · confidence high

For a single anniversary give the employee name and elapsed calendar years. For several group names by elapsed years in encounter order. Join names and groups with commas and final ampersands, using singular only for one year.

**Conditions**

- Join names and groups with commas and final ampersands, using singular only for one year.

**Steps**

1. For a single anniversary give the employee name and elapsed calendar years.
2. For several group names by elapsed years in encounter order.
3. Join names and groups with commas and final ampersands, using singular only for one year.

**Formula**

Completed years = current year − joining year.

**Evidence** [employee_reminders.py L231–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L231-L255) `get_work_anniversary_reminder_text`; [employee_reminders.py L258–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L258-L259) `get_year_label`

---

<a id="h-claims-lifecycle-018"></a>

### H-CLAIMS-LIFECYCLE-018 · Check employee first

`validation` · trigger `validate` · applies to Asset Request, Bank Details Change Request · confidence high

When an employee identifier is supplied, reject exactly Inactive status before checking the decision. Other statuses pass this check. Then check returns only for Return requests and duplicate drafts for bank requests.

**Conditions**

- When an employee identifier is supplied, reject exactly Inactive status before checking the decision.
- Then check returns only for Return requests and duplicate drafts for bank requests.

**Steps**

1. When an employee identifier is supplied, reject exactly Inactive status before checking the decision.
2. Other statuses pass this check.
3. Then check returns only for Return requests and duplicate drafts for bank requests.

**Refused when**

- If the selected employee is Inactive, explain that transactions for that employee are blocked.

**Evidence** [asset_request.py L40–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L40-L44) `AssetRequest.validate`; [bank_details_change_request.py L36–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L36-L39) `BankDetailsChangeRequest.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-claims-lifecycle-019"></a>

### H-CLAIMS-LIFECYCLE-019 · Reserve cancellation for discard

`state` · trigger `validate` · applies to Asset Request, Bank Details Change Request · confidence high

Validation rejects direct selection of Cancelled. Discard instead persists Cancelled on the retained request.

**Conditions**

- A user tries to set the decision field to Cancelled during validation.

**Refused when**

- When an asset request is set to Cancelled manually, require reopening or discard.
- For manual bank request cancellation require reopening or discard.

**Edge cases**

- Discard instead persists Cancelled on the retained request.

**Evidence** [asset_request.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L46-L49) `AssetRequest.validate_status_change`; [asset_request.py L98–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L98-L99) `AssetRequest.on_discard`; [bank_details_change_request.py L41–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L41-L44) `BankDetailsChangeRequest.validate_status_change`; [bank_details_change_request.py L85–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L85-L86) `BankDetailsChangeRequest.on_discard`

**Tests cited** `TestBankDetailsChangeRequest.test_discarded_request_is_closed`

---

<a id="h-claims-lifecycle-020"></a>

### H-CLAIMS-LIFECYCLE-020 · Explain a rejection

`validation` · trigger `validate` · applies to Asset Request, Bank Details Change Request · confidence high

When status is Rejected require a rejection reason containing non-whitespace text. Other statuses bypass the requirement.

**Conditions**

- When status is Rejected require a rejection reason containing non-whitespace text.

**Refused when**

- If the asset rejection reason is blank, request an explanation for the employee.
- If the bank rejection reason is blank, request an explanation for the employee.

**Evidence** [asset_request.py L50–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L50-L56) `AssetRequest.validate_status_change`; [bank_details_change_request.py L45–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L45-L51) `BankDetailsChangeRequest.validate_status_change`

**Tests cited** `TestAssetRequest.test_employee_is_told_why_their_request_was_rejected`, `TestBankDetailsChangeRequest.test_rejection_leaves_the_employee`

---

<a id="h-claims-lifecycle-021"></a>

### H-CLAIMS-LIFECYCLE-021 · Restrict decisions

`permission` · trigger `validate` · applies to Asset Request, Bank Details Change Request · confidence high

Both Approved and Rejected require submit permission on the specific request even during validation. Open requires no such decision right.

**Conditions**

- Both Approved and Rejected require submit permission on the specific request even during validation.
- Open requires no such decision right.

**Refused when**

- If an asset decision lacks submit rights, restrict it to authorized HR staff.
- If a bank decision lacks submit rights, restrict it to authorized HR staff.

**Edge cases**

- Open requires no such decision right.

**Evidence** [asset_request.py L57–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L57-L60) `AssetRequest.validate_status_change`; [bank_details_change_request.py L52–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L52-L57) `BankDetailsChangeRequest.validate_status_change`

**Tests cited** `TestAssetRequest.test_employee_cannot_approve_their_own_request`, `TestBankDetailsChangeRequest.test_employee_cannot_approve_their_own_request`

---

<a id="h-claims-lifecycle-022"></a>

### H-CLAIMS-LIFECYCLE-022 · Require a decision

`validation` · trigger `on_submit` · applies to Asset Request, Bank Details Change Request · confidence high

Only Approved and Rejected requests can be submitted. An approved bank request then applies the employee changes, while a rejection leaves the account alone.

**Conditions**

- Only Approved and Rejected requests can be submitted.
- An approved bank request then applies the employee changes, while a rejection leaves the account alone.

**Refused when**

- If an asset request lacks a decision, require approval or rejection before submission.
- If a bank request lacks a decision, require approval or rejection before submission.

**Evidence** [asset_request.py L101–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L101-L103) `AssetRequest.on_submit`; [bank_details_change_request.py L88–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L88-L92) `BankDetailsChangeRequest.on_submit`

**Tests cited** `TestBankDetailsChangeRequest.test_approval_updates_the_employee`, `TestBankDetailsChangeRequest.test_rejection_leaves_the_employee`, `TestBankDetailsChangeRequest.test_open_request_cannot_be_submitted`

---

<a id="h-claims-lifecycle-023"></a>

### H-CLAIMS-LIFECYCLE-023 · Notify permitted reviewers

`automation` · trigger `after_insert` · applies to Asset Request, Bank Details Change Request · confidence high

After insertion combine enabled HR User and HR Manager users excluding Administrator, deduplicate and retain only readers of this request. If any remain, enqueue an Alert from the owner for their User emails linked to the request. Escape the employee name and reason, substituting a dash for absent reason. Include escaped new bank or dash for bank requests, category or empty for Issue and asset name falling back to asset then empty otherwise.

**Conditions**

- After insertion combine enabled HR User and HR Manager users excluding Administrator, deduplicate and retain only readers of this request.
- If any remain, enqueue an Alert from the owner for their User emails linked to the request.
- Include escaped new bank or dash for bank requests, category or empty for Issue and asset name falling back to asset then empty otherwise.

**Steps**

1. After insertion combine enabled HR User and HR Manager users excluding Administrator, deduplicate and retain only readers of this request.
2. If any remain, enqueue an Alert from the owner for their User emails linked to the request.
3. Escape the employee name and reason, substituting a dash for absent reason.
4. Include escaped new bank or dash for bank requests, category or empty for Issue and asset name falling back to asset then empty otherwise.

**Edge cases**

- Include escaped new bank or dash for bank requests, category or empty for Issue and asset name falling back to asset then empty otherwise.

**Evidence** [asset_request.py L87–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L87-L96) `AssetRequest.after_insert`; [bank_details_change_request.py L77–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L77-L83) `BankDetailsChangeRequest.after_insert`; [utils.py L1133–1157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1133-L1157) `notify_hr`; [user.py L465–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L465-L481) `get_users_with_role`

**Tests cited** `TestBankDetailsChangeRequest.test_hr_hears_only_of_requests_they_may_see`

---

<a id="h-claims-lifecycle-024"></a>

### H-CLAIMS-LIFECYCLE-024 · Check current custody

`validation` · trigger `validate` · applies to Asset Request · confidence high

Only for Return compare the stored Asset custodian with the requesting employee. An issue request skips custody checks.

**Conditions**

- Only for Return compare the stored Asset custodian with the requesting employee.

**Refused when**

- When custody differs, identify the employee and asset and deny the return.

**Evidence** [asset_request.py L43–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L43-L44) `AssetRequest.validate`; [asset_request.py L62–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L62-L69) `AssetRequest.validate_return`

**Tests cited** `TestAssetRequest.test_return_needs_the_asset_held`

---

<a id="h-claims-lifecycle-025"></a>

### H-CLAIMS-LIFECYCLE-025 · Exclude concurrent draft returns

`validation` · trigger `validate` · applies to Asset Request · confidence high

For Return look for another draft Return against the same asset excluding the current name or empty string. Any employee and any decision qualify. Otherwise allow the return.

**Conditions**

- Otherwise allow the return.
- The request is for a return.

**Steps**

1. For Return look for another draft Return against the same asset excluding the current name or empty string.
2. Any employee and any decision qualify.
3. Otherwise allow the return.

**Refused when**

- If a competing draft exists, show the asset and link the existing request.

**Edge cases**

- For Return look for another draft Return against the same asset excluding the current name or empty string.
- Otherwise allow the return.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Evidence** [asset_request.py L43–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L43-L44) `AssetRequest.validate`; [asset_request.py L70–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L70-L85) `AssetRequest.validate_return`

**Tests cited** `TestAssetRequest.test_one_open_return_per_asset`

---

<a id="h-claims-lifecycle-026"></a>

### H-CLAIMS-LIFECYCLE-026 · Navigate asset fulfilment

`integration` · trigger `client` · applies to Asset Request · confidence high

On load expose one movement referencing this request by type and name with document status other than cancelled. On refresh offer a movement action only for submitted Approved requests. Open the existing movement if present or invoke creation through the mapper.

**Conditions**

- On refresh offer a movement action only for submitted Approved requests.
- Open the existing movement if present or invoke creation through the mapper.

**Steps**

1. On load expose one movement referencing this request by type and name with document status other than cancelled.
2. On refresh offer a movement action only for submitted Approved requests.
3. Open the existing movement if present or invoke creation through the mapper.

**Evidence** [asset_request.py L37–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L37-L38) `AssetRequest.onload`; [asset_request.py L105–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L105-L110) `AssetRequest.get_asset_movement`; [asset_request.js L4–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.js#L4-L25) `<module>`

---

<a id="h-claims-lifecycle-027"></a>

### H-CLAIMS-LIFECYCLE-027 · Prepare an asset movement

`integration` · trigger `api:hrms.hr.doctype.asset_request.asset_request.make_asset_movement` · applies to Asset Request · confidence high

Map only a submitted Approved request into a new or supplied movement with the company, current date and time and reference type and name. For Issue append a destination employee row without choosing an asset. Otherwise use Receipt and append the selected asset and source employee. Return without saving. Apply the shared mapping and permission rules in [H-CLAIMS-LIFECYCLE-576](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-576) through [H-CLAIMS-LIFECYCLE-578](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-578).

**Conditions**

- Map only a submitted Approved request into a new or supplied movement with the company, current date and time and reference type and name.
- For Issue append a destination employee row without choosing an asset.
- Otherwise use Receipt and append the selected asset and source employee.
- Return without saving.
- The user must be able to read the source and create the target.

**Steps**

1. Map only a submitted Approved request into a new or supplied movement with the company, current date and time and reference type and name.
2. For Issue append a destination employee row without choosing an asset.
3. Otherwise use Receipt and append the selected asset and source employee.
4. Return without saving.
5. Apply the shared mapping and permission rules in [H-CLAIMS-LIFECYCLE-576](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-576) through [H-CLAIMS-LIFECYCLE-578](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-578).

**Refused when**

- If the request is unsubmitted or unapproved, reject mapping for the failed source condition.
- Deny mapping when source read permission is missing.
- Deny mapping when target creation permission is missing.

**Edge cases**

- Otherwise use Receipt and append the selected asset and source employee.

**Evidence** [asset_request.py L113–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L113-L140) `make_asset_movement`; [asset_request.py L118–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L118-L140) `make_asset_movement.set_missing_values`; [mapper.py L92–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L105) `get_mapped_doc`; [mapper.py L166–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L166-L175) `get_mapped_doc`

**Tests cited** `TestAssetRequest.test_issue_request_maps_to_an_issue_movement`, `TestAssetRequest.test_return_request_maps_to_a_receipt_movement`, `TestAssetRequest.test_only_an_approved_request_maps_to_a_movement`

---

<a id="h-claims-lifecycle-028"></a>

### H-CLAIMS-LIFECYCLE-028 · One bank draft per employee

`validation` · trigger `validate` · applies to Bank Details Change Request · confidence high

Check for any draft for the same employee excluding this name or an empty name. Submitted and discarded records do not block another request.

**Conditions**

- The duplicate search checks other draft requests for the selected employee.

**Refused when**

- If another draft exists, identify the employee and link the existing request.

**Edge cases**

- Check for any draft for the same employee excluding this name or an empty name.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Evidence** [bank_details_change_request.py L36–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L36-L39) `BankDetailsChangeRequest.validate`; [bank_details_change_request.py L59–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L59-L75) `BankDetailsChangeRequest.validate_open_request`

**Tests cited** `TestBankDetailsChangeRequest.test_one_open_request_per_employee`, `TestBankDetailsChangeRequest.test_discarded_request_is_closed`

---

<a id="h-claims-lifecycle-029"></a>

### H-CLAIMS-LIFECYCLE-029 · Apply salary account and optional IFSC

`state` · trigger `on_submit` · applies to Bank Details Change Request · India-specific · confidence high

Only for approval load the Employee, set salary mode to Bank and replace bank name, account number and IBAN even if the optional IBAN is empty. Copy `ifsc_code` only if regional metadata includes that field. Save as the current user with ordinary Employee permissions.

**Conditions**

- Only for approval load the Employee, set salary mode to Bank and replace bank name, account number and IBAN even if the optional IBAN is empty.
- Copy `ifsc_code` only if regional metadata includes that field.

**Steps**

1. Only for approval load the Employee, set salary mode to Bank and replace bank name, account number and IBAN even if the optional IBAN is empty.
2. Copy `ifsc_code` only if regional metadata includes that field.
3. Save as the current user with ordinary Employee permissions.

**Edge cases**

- Only for approval load the Employee, set salary mode to Bank and replace bank name, account number and IBAN even if the optional IBAN is empty.

**Evidence** [bank_details_change_request.py L91–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L91-L92) `BankDetailsChangeRequest.on_submit`; [bank_details_change_request.py L94–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L94-L105) `BankDetailsChangeRequest.update_employee`

**Tests cited** `TestBankDetailsChangeRequest.test_approval_updates_the_employee`, `TestBankDetailsChangeRequest.test_rejection_leaves_the_employee`

---

<a id="h-claims-lifecycle-030"></a>

### H-CLAIMS-LIFECYCLE-030 · Server numeric convention

`calculation` · trigger `called-by:flt` · applies to Employee Advance, Expense Claim, Employee Promotion · confidence high

Where these rules specify server numeric coercion, remove commas from strings and convert to floating point, using zero for null or conversion failure. Round only when precision is supplied. Legacy scales by ten to the precision and rounds to eight decimal places before nearest integer, breaking exact halves to even at zero precision and toward positive infinity otherwise, then unscales. Modern banker rounding scales magnitude, rounds to twelve places and treats fractions within strictly less than two raised to the binary logarithm of scaled magnitude minus fifty-two of half as ties to even if that tolerance is below half, otherwise taking nearest even on ties, then restores scale and sign. Commercial adds one floating-point spacing away from zero before rounding to precision, except finite values with spacing at least a quarter rounding step use exact decimal quantization with ties away from zero. Both newer modes preserve zero.

**Conditions**

- Where these rules specify server numeric coercion, remove commas from strings and convert to floating point, using zero for null or conversion failure.
- Round only when precision is supplied.
- Legacy scales by ten to the precision and rounds to eight decimal places before nearest integer, breaking exact halves to even at zero precision and toward positive infinity otherwise, then unscales.
- Modern banker rounding scales magnitude, rounds to twelve places and treats fractions within strictly less than two raised to the binary logarithm of scaled magnitude minus fifty-two of half as ties to even if that tolerance is below half, otherwise taking nearest even on ties, then restores scale and sign.
- Commercial adds one floating-point spacing away from zero before rounding to precision, except finite values with spacing at least a quarter rounding step use exact decimal quantization with ties away from zero.

**Steps**

1. Where these rules specify server numeric coercion, remove commas from strings and convert to floating point, using zero for null or conversion failure.
2. Round only when precision is supplied.
3. Legacy scales by ten to the precision and rounds to eight decimal places before nearest integer, breaking exact halves to even at zero precision and toward positive infinity otherwise, then unscales.
4. Modern banker rounding scales magnitude, rounds to twelve places and treats fractions within strictly less than two raised to the binary logarithm of scaled magnitude minus fifty-two of half as ties to even if that tolerance is below half, otherwise taking nearest even on ties, then restores scale and sign.
5. Commercial adds one floating-point spacing away from zero before rounding to precision, except finite values with spacing at least a quarter rounding step use exact decimal quantization with ties away from zero.
6. Both newer modes preserve zero.

**Settings**

- An explicit method overrides System Settings `rounding_method` which falls back to legacy banker rounding.

**Refused when**

- An unknown method propagates an invalid rounding method error instead of returning zero.

**Edge cases**

- Where these rules specify server numeric coercion, remove commas from strings and convert to floating point, using zero for null or conversion failure.
- Legacy scales by ten to the precision and rounds to eight decimal places before nearest integer, breaking exact halves to even at zero precision and toward positive infinity otherwise, then unscales.
- Modern banker rounding scales magnitude, rounds to twelve places and treats fractions within strictly less than two raised to the binary logarithm of scaled magnitude minus fifty-two of half as ties to even if that tolerance is below half, otherwise taking nearest even on ties, then restores scale and sign.
- Commercial adds one floating-point spacing away from zero before rounding to precision, except finite values with spacing at least a quarter rounding step use exact decimal quantization with ties away from zero.
- Both newer modes preserve zero.

**Formula**

Scale = 10 ^ precision. Commercial step = reciprocal scale.

**Evidence** [employee_advance.py L109–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L109-L110) `EmployeeAdvance.set_status`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

**Tests cited** `TestEmployeeAdvance.test_precision`, `TestExpenseClaim.test_rounding`

---

<a id="h-claims-lifecycle-031"></a>

### H-CLAIMS-LIFECYCLE-031 · Select decimal precision

`defaulting` · trigger `called-by:precision` · applies to Employee Advance, Expense Claim, Employee Promotion · confidence high

Cache precision by main or child table and field. For Currency, Float or Percent use explicit truthy field precision as integer. Otherwise Currency takes configured currency precision if non-null, then number format precision, preferring a configured currency format when enabled. Other numeric fields here use integer `float_precision` or three. Missing or unsupported fields retain null.

**Conditions**

- Otherwise Currency takes configured currency precision if non-null, then number format precision, preferring a configured currency format when enabled.

**Steps**

1. Cache precision by main or child table and field.
2. For Currency, Float or Percent use explicit truthy field precision as integer.
3. Otherwise Currency takes configured currency precision if non-null, then number format precision, preferring a configured currency format when enabled.
4. Other numeric fields here use integer `float_precision` or three.
5. Missing or unsupported fields retain null.

**Settings**

- System Settings `use_number_format_from_currency` enables currency format lookup.

**Edge cases**

- Otherwise Currency takes configured currency precision if non-null, then number format precision, preferring a configured currency format when enabled.
- Missing or unsupported fields retain null.

**Evidence** [employee_advance.py L109–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L109-L110) `EmployeeAdvance.set_status`; [document.py L3551–3576](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3576) `Document.precision`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`

---

<a id="h-claims-lifecycle-032"></a>

### H-CLAIMS-LIFECYCLE-032 · Initialize advance balances

`validation` · trigger `validate` · applies to Employee Advance · confidence high

Reject an Inactive employee when supplied. Check positive amount, currency then account type before zeroing paid, base paid, claimed and returned amounts unconditionally. Recompute status then pending amount in memory.

**Conditions**

- Reject an Inactive employee when supplied.
- Check positive amount, currency then account type before zeroing paid, base paid, claimed and returned amounts unconditionally.

**Steps**

1. Reject an Inactive employee when supplied.
2. Check positive amount, currency then account type before zeroing paid, base paid, claimed and returned amounts unconditionally.
3. Recompute status then pending amount in memory.

**Refused when**

- When the employee is Inactive, deny the transaction for that employee.

**Evidence** [employee_advance.py L23–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L23-L30) `EmployeeAdvance.validate`; [employee_advance.py L83–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L83-L84) `EmployeeAdvance.reset_settlement_amounts`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

**Tests cited** `TestEmployeeAdvance.test_advance_amount_must_be_greater_than_zero`

---

<a id="h-claims-lifecycle-033"></a>

### H-CLAIMS-LIFECYCLE-033 · Positive request

`validation` · trigger `validate` · applies to Employee Advance · confidence high

Require an advance amount strictly above zero after numeric coercion. Missing or invalid values also fail.

**Conditions**

- Require an advance amount strictly above zero after numeric coercion.

**Refused when**

- For a nonpositive result require a positive advance amount.

**Edge cases**

- Require an advance amount strictly above zero after numeric coercion.
- Missing or invalid values also fail.

**Evidence** [employee_advance.py L79–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L79-L81) `EmployeeAdvance.validate_advance_amount`

**Tests cited** `TestEmployeeAdvance.test_advance_amount_must_be_greater_than_zero`

---

<a id="h-claims-lifecycle-034"></a>

### H-CLAIMS-LIFECYCLE-034 · Match advance currency

`validation` · trigger `validate` · applies to Employee Advance · confidence high

Only when currency and account are both supplied compare the advance currency directly to stored account currency. There is no exchange conversion.

**Conditions**

- Only when currency and account are both supplied compare the advance currency directly to stored account currency.

**Refused when**

- When they differ request a matching account for the employee.

**Edge cases**

- There is no exchange conversion.

**Evidence** [employee_advance.py L98–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L98-L106) `EmployeeAdvance.validate_advance_account_currency`

**Tests cited** `TestEmployeeAdvance.test_employee_advance_when_different_advance_currency`

---

<a id="h-claims-lifecycle-035"></a>

### H-CLAIMS-LIFECYCLE-035 · Require a receivable

`validation` · trigger `validate` · applies to Employee Advance · confidence high

Skip a blank advance account. Otherwise read its account type and accept only Receivable.

**Conditions**

- Skip a blank advance account.
- Otherwise read its account type and accept only Receivable.

**Refused when**

- When type is absent or different identify the account and require Receivable.

**Edge cases**

- Skip a blank advance account.
- Otherwise read its account type and accept only Receivable.

**Evidence** [employee_advance.py L86–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L86-L96) `EmployeeAdvance.validate_advance_account_type`

**Tests cited** `TestExpenseClaim.test_advance_with_non_receivable_account`

---

<a id="h-claims-lifecycle-036"></a>

### H-CLAIMS-LIFECYCLE-036 · Default missing account

`defaulting` · trigger `before_submit` · applies to Employee Advance · confidence high

Leave an explicit account alone. Otherwise copy the company default and return only when the advance is in company currency and the default exists. This branch does not rerun earlier account checks.

**Conditions**

- Otherwise copy the company default and return only when the advance is in company currency and the default exists.

**Steps**

1. Leave an explicit account alone.
2. Otherwise copy the company default and return only when the advance is in company currency and the default exists.
3. This branch does not rerun earlier account checks.

**Settings**

- Company `default_employee_advance_account` supplies the domestic fallback.

**Refused when**

- If currency differs and the account is blank, request an account on the advance or employee.
- For company currency without either account, direct the user to configure the company default.

**Edge cases**

- Otherwise copy the company default and return only when the advance is in company currency and the default exists.

**Evidence** [employee_advance.py L32–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L32-L62) `EmployeeAdvance.before_submit`

---

<a id="h-claims-lifecycle-037"></a>

### H-CLAIMS-LIFECYCLE-037 · Classify advance settlement

`state` · trigger `called-by:set_status` · applies to Employee Advance · confidence high

Draft and cancelled document states produce Draft and Cancelled. For submitted records compare at `paid_amount` precision with unrounded positivity checks in this order. A positive claim matching paid means Claimed, then a positive return matching paid means Returned, then both positive with their sum rounded once matching paid means Partly Claimed and Returned. Otherwise positive paid matching requested means Paid, other positive paid means Partially Paid and the rest Unpaid. An unknown document state gives null. With update true persist status, publish and notify, otherwise set only in memory.

**Conditions**

- Otherwise positive paid matching requested means Paid, other positive paid means Partially Paid and the rest Unpaid.
- With update true persist status, publish and notify, otherwise set only in memory.

**Steps**

1. Draft and cancelled document states produce Draft and Cancelled.
2. For submitted records compare at `paid_amount` precision with unrounded positivity checks in this order.
3. A positive claim matching paid means Claimed, then a positive return matching paid means Returned, then both positive with their sum rounded once matching paid means Partly Claimed and Returned.
4. Otherwise positive paid matching requested means Paid, other positive paid means Partially Paid and the rest Unpaid.
5. An unknown document state gives null.
6. With update true persist status, publish and notify, otherwise set only in memory.

**Edge cases**

- Otherwise positive paid matching requested means Paid, other positive paid means Partially Paid and the rest Unpaid.
- With update true persist status, publish and notify, otherwise set only in memory.

**Evidence** [employee_advance.py L108–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L108-L146) `EmployeeAdvance.set_status`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_and_status`, `TestEmployeeAdvance.test_paid_amount_on_pe_cancellation`, `TestEmployeeAdvance.test_claimed_status`, `TestEmployeeAdvance.test_partly_claimed_and_returned_status`, `TestEmployeeAdvance.test_advance_return_on_payroll_submission`, `TestEmployeeAdvance.test_payment_entry_against_advance`

---

<a id="h-claims-lifecycle-038"></a>

### H-CLAIMS-LIFECYCLE-038 · Discard an advance

`state` · trigger `on_discard` · applies to Employee Advance · confidence high

Discard writes Cancelled directly to the advance status without computing settlement totals.

**Conditions**

- Discard writes Cancelled directly to the advance status without computing settlement totals.

**Evidence** [employee_advance.py L148–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L148-L149) `EmployeeAdvance.on_discard`

**Tests cited** `TestEmployeeAdvance.test_status_on_discard`

---

<a id="h-claims-lifecycle-039"></a>

### H-CLAIMS-LIFECYCLE-039 · Invalidate employee advance balance

`automation` · trigger `on_update` · applies to Employee Advance · confidence high

On update and after deletion publish a balance refetch event after commit. Address the cached employee user or fall back to the session user.

**Conditions**

- On update and after deletion publish a balance refetch event after commit.

**Evidence** [employee_advance.py L69–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L69-L70) `EmployeeAdvance.on_update`; [employee_advance.py L72–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L72-L73) `EmployeeAdvance.after_delete`; [employee_advance.py L75–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L75-L77) `EmployeeAdvance.publish_update`; [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`

---

<a id="h-claims-lifecycle-040"></a>

### H-CLAIMS-LIFECYCLE-040 · Interpret advance ledger signs

`integration` · trigger `called-by:set_total_advance_paid` · applies to Employee Advance · confidence high

When rebuilding payments, classify positive ledger amounts as paid and negative as returned for Receivable. For Payable reverse those signs. Zero belongs to neither set.

**Conditions**

- Advance payment reconciliation runs under the ledger update conditions in [H-CLAIMS-LIFECYCLE-319](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-319).
- When rebuilding payments, classify positive ledger amounts as paid and negative as returned for Receivable.

**Steps**

1. When rebuilding payments, classify positive ledger amounts as paid and negative as returned for Receivable.
2. For Payable reverse those signs.
3. Zero belongs to neither set.

**Refused when**

- Any other or absent type stops reconciliation and requests a receivable account.

**Edge cases**

- When rebuilding payments, classify positive ledger amounts as paid and negative as returned for Receivable.
- Zero belongs to neither set.

**Evidence** [employee_advance.py L151–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L151-L168) `EmployeeAdvance.set_total_advance_paid`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_and_status`, `TestEmployeeAdvance.test_payment_entry_against_advance`

---

<a id="h-claims-lifecycle-041"></a>

### H-CLAIMS-LIFECYCLE-041 · Accumulate advance movements

`calculation` · trigger `called-by:set_total_advance_paid` · applies to Employee Advance · confidence high

Take Advance Payment Ledger Entry rows for this company and against this document type and number. Exclude delinked rows from both sums. For the paid sign include only Submit events. For returns exclude Expense Claim vouchers with no event restriction. Use absolute values after aggregation and zero for missing amounts.

**Conditions**

- Advance payment reconciliation runs under the ledger update conditions in [H-CLAIMS-LIFECYCLE-319](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-319).
- For the paid sign include only Submit events.
- Use absolute values after aggregation and zero for missing amounts.
- The company and both against voucher fields must match and the ledger row must have `delinked` equal to zero.

**Steps**

1. Take Advance Payment Ledger Entry rows for this company and against this document type and number.
2. Exclude delinked rows from both sums.
3. For the paid sign include only Submit events.
4. For returns exclude Expense Claim vouchers with no event restriction.
5. Use absolute values after aggregation and zero for missing amounts.

**Edge cases**

- For returns exclude Expense Claim vouchers with no event restriction.
- Use absolute values after aggregation and zero for missing amounts.

**Formula**

Paid = absolute sum of paid amounts. Base paid = absolute sum of corresponding base amounts. Returned = absolute sum of return amounts.

**Evidence** [employee_advance.py L170–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L170-L196) `EmployeeAdvance.set_total_advance_paid`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_on_pe_cancellation`, `TestEmployeeAdvance.test_partly_claimed_and_returned_status`, `TestEmployeeAdvance.test_multicurrency_advance`

---

<a id="h-claims-lifecycle-042"></a>

### H-CLAIMS-LIFECYCLE-042 · Limit paid principal

`validation` · trigger `called-by:set_total_advance_paid` · applies to Employee Advance · confidence high

Round the aggregate payment and requested advance independently at `paid_amount` precision. Allow equality.

**Conditions**

- Advance payment reconciliation runs under the ledger update conditions in [H-CLAIMS-LIFECYCLE-319](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-319).
- The payment is compared after rounding at `paid_amount` precision.

**Refused when**

- If rounded payment exceeds rounded request, reject overpayment.

**Evidence** [employee_advance.py L198–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L198-L204) `EmployeeAdvance.set_total_advance_paid`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_and_status`

---

<a id="h-claims-lifecycle-043"></a>

### H-CLAIMS-LIFECYCLE-043 · Limit returns and save settlement

`validation` · trigger `called-by:set_total_advance_paid` · applies to Employee Advance · confidence high

Round returns at `return_amount` precision. For a positive result compare against already rounded paid less claimed, rounding the difference at return precision. Persist paid and returned, refresh stored status then pending, and finally write base paid or zero without additional rounding.

**Conditions**

- Advance payment reconciliation runs under the ledger update conditions in [H-CLAIMS-LIFECYCLE-319](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-319).
- Persist paid and returned, refresh stored status then pending, and finally write base paid or zero without additional rounding.

**Steps**

1. Round returns at `return_amount` precision.
2. For a positive result compare against already rounded paid less claimed, rounding the difference at return precision.
3. Persist paid and returned, refresh stored status then pending, and finally write base paid or zero without additional rounding.

**Refused when**

- When a positive return exceeds the rounded unclaimed amount, reject the excess.

**Edge cases**

- Persist paid and returned, refresh stored status then pending, and finally write base paid or zero without additional rounding.

**Evidence** [employee_advance.py L206–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L206-L218) `EmployeeAdvance.set_total_advance_paid`

**Tests cited** `TestEmployeeAdvance.test_partly_claimed_and_returned_status`, `TestEmployeeAdvance.test_precision`, `TestEmployeeAdvance.test_multicurrency_advance`

---

<a id="h-claims-lifecycle-044"></a>

### H-CLAIMS-LIFECYCLE-044 · Rebuild claimed balance

`calculation` · trigger `called-by:update_claimed_amount_in_employee_advance` · applies to Employee Advance · confidence high

Join submitted Approved expense claims to advance rows by parent. Include only positive allocations referencing this advance. Persist the numeric sum or zero, reload the advance and recompute stored status even after a claim cancellation.

**Conditions**

- Include only positive allocations referencing this advance.
- Persist the numeric sum or zero, reload the advance and recompute stored status even after a claim cancellation.

**Steps**

1. Join submitted Approved expense claims to advance rows by parent.
2. Include only positive allocations referencing this advance.
3. Persist the numeric sum or zero, reload the advance and recompute stored status even after a claim cancellation.

**Edge cases**

- Persist the numeric sum or zero, reload the advance and recompute stored status even after a claim cancellation.

**Formula**

Claimed = sum of qualifying `allocated_amount`.

**Evidence** [employee_advance.py L220–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L220-L238) `EmployeeAdvance.update_claimed_amount`

**Tests cited** `TestEmployeeAdvance.test_claimed_status`, `TestEmployeeAdvance.test_expense_claim_against_partially_paid_advance`

---

<a id="h-claims-lifecycle-045"></a>

### H-CLAIMS-LIFECYCLE-045 · Pending requests as of posting

`calculation` · trigger `called-by:set_pending_amount` · applies to Employee Advance · confidence high

Across this employee’s submitted Unpaid and Partially Paid requests dated on or before this posting date sum the unpaid portions. No company, currency or current-record exclusion applies. Default to zero and persist only when update is true, otherwise assign locally.

**Conditions**

- Across this employee’s submitted Unpaid and Partially Paid requests dated on or before this posting date sum the unpaid portions.
- Default to zero and persist only when update is true, otherwise assign locally.

**Steps**

1. Across this employee’s submitted Unpaid and Partially Paid requests dated on or before this posting date sum the unpaid portions.
2. No company, currency or current-record exclusion applies.
3. Default to zero and persist only when update is true, otherwise assign locally.

**Edge cases**

- No company, currency or current-record exclusion applies.
- Default to zero and persist only when update is true, otherwise assign locally.

**Formula**

Pending = sum of `advance_amount` − `paid_amount` per included request.

**Evidence** [employee_advance.py L240–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L240-L256) `EmployeeAdvance.set_pending_amount`

**Tests cited** `TestEmployeeAdvance.test_pending_amount`

---

<a id="h-claims-lifecycle-046"></a>

### H-CLAIMS-LIFECYCLE-046 · Unlink ledger references

`state` · trigger `on_cancel` · applies to Employee Advance · confidence high

Ignore links to general, payment and advance payment ledger entries. Only with unlinking enabled remove Payment Entry references first, clear general ledger against type and number, point still-linked payment ledger matches back to their own vouchers and delink active advance ledger rows matching on either side. Stamp modifications with current time and user. Refresh stored status regardless of the switch.

**Conditions**

- Only with unlinking enabled remove Payment Entry references first, clear general ledger against type and number, point still-linked payment ledger matches back to their own vouchers and delink active advance ledger rows matching on either side.

**Steps**

1. Ignore links to general, payment and advance payment ledger entries.
2. Only with unlinking enabled remove Payment Entry references first, clear general ledger against type and number, point still-linked payment ledger matches back to their own vouchers and delink active advance ledger rows matching on either side.
3. Stamp modifications with current time and user.
4. Refresh stored status regardless of the switch.

**Settings**

- HR Settings `unlink_payment_on_cancellation_of_employee_advance` defaults off.

**Evidence** [employee_advance.py L64–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L64-L67) `EmployeeAdvance.on_cancel`; [employee_advance.py L258–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L258-L266) `EmployeeAdvance.check_linked_payment_entry`; [hr_settings.json L306–311](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L306-L311) `<module>`; [utils.py L989–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L989-L1040) `update_accounting_ledgers_after_reference_removal`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_on_pe_cancellation`, `TestEmployeeAdvance.test_unlink_payment_entries`

---

<a id="h-claims-lifecycle-047"></a>

### H-CLAIMS-LIFECYCLE-047 · Release payment allocations

`state` · trigger `on_cancel` · applies to Employee Advance · confidence high

When unlinking is enabled select all noncancelled Payment Entry child references to the advance. If a payment request, original advance type and number and nonzero allocation coexist, restore allocation to the first matching submitted original reference on that payment and request or insert one with the same index, request, account and rate and allocation as outstanding. Use rounded total or grand total in base currency when party currency equals company currency, otherwise transaction currency, taking source currency for Receive and destination otherwise. Cancel request allocations on remaining rows, zero all selected allocations and recalculate each payment, temporarily restoring each old amount to reverse its advance postings. Clear unallocated rows, check payment direction, repost the advance ledger for submitted payments without separate advance accounting, stamp allocated, base allocated and unallocated totals and refresh distinct original voucher balances.

**Conditions**

- When unlinking is enabled select all noncancelled Payment Entry child references to the advance.
- If a payment request, original advance type and number and nonzero allocation coexist, restore allocation to the first matching submitted original reference on that payment and request or insert one with the same index, request, account and rate and allocation as outstanding.
- Use rounded total or grand total in base currency when party currency equals company currency, otherwise transaction currency, taking source currency for Receive and destination otherwise.
- Clear unallocated rows, check payment direction, repost the advance ledger for submitted payments without separate advance accounting, stamp allocated, base allocated and unallocated totals and refresh distinct original voucher balances.

**Steps**

1. When unlinking is enabled select all noncancelled Payment Entry child references to the advance.
2. If a payment request, original advance type and number and nonzero allocation coexist, restore allocation to the first matching submitted original reference on that payment and request or insert one with the same index, request, account and rate and allocation as outstanding.
3. Use rounded total or grand total in base currency when party currency equals company currency, otherwise transaction currency, taking source currency for Receive and destination otherwise.
4. Cancel request allocations on remaining rows, zero all selected allocations and recalculate each payment, temporarily restoring each old amount to reverse its advance postings.
5. Clear unallocated rows, check payment direction, repost the advance ledger for submitted payments without separate advance accounting, stamp allocated, base allocated and unallocated totals and refresh distinct original voucher balances.

**Refused when**

- If payment recalculation, reversal, cleanup or direction checking fails, ask for manual payment cancellation first.

**Edge cases**

- Use rounded total or grand total in base currency when party currency equals company currency, otherwise transaction currency, taking source currency for Receive and destination otherwise.
- Cancel request allocations on remaining rows, zero all selected allocations and recalculate each payment, temporarily restoring each old amount to reverse its advance postings.

**Evidence** [employee_advance.py L264–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L264-L266) `EmployeeAdvance.check_linked_payment_entry`; [utils.py L1109–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1205) `remove_ref_doc_link_from_pe`; [utils.py L1207–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1272) `remove_ref_doc_link_from_pe`

**Tests cited** `TestEmployeeAdvance.test_unlink_payment_entries`

---

<a id="h-claims-lifecycle-048"></a>

### H-CLAIMS-LIFECYCLE-048 · Draft a payroll deduction

`defaulting` · trigger `api:hrms.hr.doctype.employee_advance.employee_advance.create_return_through_additional_salary` · applies to Employee Advance · confidence high

Parse serialized input if necessary and require read permission on the named advance. Use supplied employee, currency, company, source type and name for an unsaved Additional Salary, disabling salary structure overwrite. Do not subtract prior returns or validate the sign here.

**Conditions**

- Parse serialized input if necessary and require read permission on the named advance.

**Steps**

1. Parse serialized input if necessary and require read permission on the named advance.
2. Use supplied employee, currency, company, source type and name for an unsaved Additional Salary, disabling salary structure overwrite.
3. Do not subtract prior returns or validate the sign here.

**Refused when**

- If advance read access fails deny deduction preparation.

**Formula**

Amount = `paid_amount` − `claimed_amount`.

**Evidence** [employee_advance.py L269–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L269-L287) `create_return_through_additional_salary`

**Tests cited** `TestEmployeeAdvance.test_additional_salary_based_advance_repayment_flow`, `TestEmployeeAdvance.test_return_through_additional_salary_needs_read_access_to_the_advance`

---

<a id="h-claims-lifecycle-049"></a>

### H-CLAIMS-LIFECYCLE-049 · Authorize return preparation

`permission` · trigger `api:hrms.hr.doctype.employee_advance.employee_advance.make_return_entry` · applies to Employee Advance · confidence high

Reload the named advance and require both advance read and Journal Entry create permission. Replace caller employee, company, currency, advance account and payment mode from that record, retaining the requested return amount and optional bank selection. Validate an explicit account before lookup.

**Conditions**

- Validate an explicit account before lookup.

**Refused when**

- Deny return preparation without read access to the advance.
- Deny return preparation without journal creation rights.

**Evidence** [employee_advance.py L290–311](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L290-L311) `make_return_entry`

**Tests cited** `TestEmployeeAdvance.test_return_entry_is_built_from_the_advance`

---

<a id="h-claims-lifecycle-050"></a>

### H-CLAIMS-LIFECYCLE-050 · Verify explicit return account

`validation` · trigger `called-by:make_return_entry` · applies to Employee Advance · confidence high

When supplied, require account selection permission and an existing non-group Bank or Cash account of the advance company in advance currency. Automatic choices bypass this explicit check.

**Conditions**

- When supplied, require account selection permission and an existing non-group Bank or Cash account of the advance company in advance currency.

**Refused when**

- Without account selection permission deny access.
- When absent from storage, grouped, wrong type, company or currency, require an eligible company bank or cash account in the stated currency.

**Evidence** [employee_advance.py L308–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L308-L309) `make_return_entry`; [employee_advance.py L365–381](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L365-L381) `validate_return_bank_account`

**Tests cited** `TestEmployeeAdvance.test_return_entry_is_built_from_the_advance`

---

<a id="h-claims-lifecycle-051"></a>

### H-CLAIMS-LIFECYCLE-051 · Domestic return funding

`defaulting` · trigger `called-by:make_return_entry` · applies to Employee Advance · confidence high

For company currency require company selection rights. Prefer the explicit account, otherwise a permitted payment mode’s company default, otherwise company default cash then the sole non-group Cash account of that company. Require access to a resolved account and fetch its currency, type and balance. If unresolved issue a warning to fill the journal or set a cash default and continue.

**Conditions**

- Prefer the explicit account, otherwise a permitted payment mode’s company default, otherwise company default cash then the sole non-group Cash account of that company.
- If unresolved issue a warning to fill the journal or set a cash default and continue.

**Steps**

1. For company currency require company selection rights.
2. Prefer the explicit account, otherwise a permitted payment mode’s company default, otherwise company default cash then the sole non-group Cash account of that company.
3. Require access to a resolved account and fetch its currency, type and balance.
4. If unresolved issue a warning to fill the journal or set a cash default and continue.

**Settings**

- Company `default_cash_account` supplies the cash fallback.

**Refused when**

- Deny lookup without company selection rights.
- Deny a disallowed payment mode.
- For an unmapped selected mode require its company account.
- Deny access to an unreadable resolved account.

**Edge cases**

- Prefer the explicit account, otherwise a permitted payment mode’s company default, otherwise company default cash then the sole non-group Cash account of that company.

**Evidence** [employee_advance.py L311–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L311-L322) `make_return_entry`; [employee_advance.py L384–392](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L384-L392) `get_same_currency_bank_cash_account`; [journal_entry.py L1387–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1387-L1444) `get_default_bank_cash_account`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`

---

<a id="h-claims-lifecycle-052"></a>

### H-CLAIMS-LIFECYCLE-052 · Foreign return funding

`defaulting` · trigger `called-by:make_return_entry` · applies to Employee Advance · confidence high

When advance currency differs from company currency take the explicit account or the mode’s company account. Only if still absent take one non-group Cash or Bank account matching company and currency without explicit ordering. Return cached name, currency and type. The mode mapping is not rechecked for currency here.

**Conditions**

- When advance currency differs from company currency take the explicit account or the mode’s company account.
- Only if still absent take one non-group Cash or Bank account matching company and currency without explicit ordering.

**Steps**

1. When advance currency differs from company currency take the explicit account or the mode’s company account.
2. Only if still absent take one non-group Cash or Bank account matching company and currency without explicit ordering.
3. Return cached name, currency and type.
4. The mode mapping is not rechecked for currency here.

**Refused when**

- An unmapped selected mode requires configuration.
- If the fallback search is empty, request a bank or cash account in that currency for the company.

**Evidence** [employee_advance.py L394–420](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L394-L420) `get_same_currency_bank_cash_account`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`

---

<a id="h-claims-lifecycle-053"></a>

### H-CLAIMS-LIFECYCLE-053 · Draft a return journal

`posting` · trigger `called-by:make_return_entry` · applies to Employee Advance · confidence high

Use today, advance company and an advance reference remark. Choose Bank Entry only for a mode with cached Bank type, otherwise Cash Entry. Enable multi-currency only when the advance account currency differs from company currency. Credit the employee advance with Employee party, advance flag and reference, then debit the selected bank or cash account with its type. Use each account currency and company default cost center on both rows. Return an unsaved dictionary without a rate conversion or sign check.

**Conditions**

- Choose Bank Entry only for a mode with cached Bank type, otherwise Cash Entry.
- Enable multi-currency only when the advance account currency differs from company currency.
- Return an unsaved dictionary without a rate conversion or sign check.

**Steps**

1. Use today, advance company and an advance reference remark.
2. Choose Bank Entry only for a mode with cached Bank type, otherwise Cash Entry.
3. Enable multi-currency only when the advance account currency differs from company currency.
4. Credit the employee advance with Employee party, advance flag and reference, then debit the selected bank or cash account with its type.
5. Use each account currency and company default cost center on both rows.
6. Return an unsaved dictionary without a rate conversion or sign check.

**Edge cases**

- Choose Bank Entry only for a mode with cached Bank type, otherwise Cash Entry.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Bank or cash account | Employee advance account | Numeric `return_amount` on each side in respective account currency | No posting occurs until the journal is submitted. |

**Evidence** [employee_advance.py L324–362](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L324-L362) `make_return_entry`; [employee_advance.py L423–431](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L423-L431) `get_voucher_type`

**Tests cited** `TestEmployeeAdvance.test_return_entry_is_built_from_the_advance`

---

<a id="h-claims-lifecycle-054"></a>

### H-CLAIMS-LIFECYCLE-054 · Outstanding scheduled deductions

`calculation` · trigger `api:hrms.hr.doctype.employee_advance.employee_advance.get_employee_advance_return` · applies to Employee Advance · confidence high

Require read access on the advance. Sum all submitted Additional Salary amounts referencing its type and name, subtract stored returns with numeric nulls treated as zero and floor at zero. Return the remainder as `total_return_scheduled` and its truth value as `has_return_scheduled`.

**Conditions**

- The requesting user can read the named advance.

**Steps**

1. Require read access on the advance.
2. Sum all submitted Additional Salary amounts referencing its type and name, subtract stored returns with numeric nulls treated as zero and floor at zero.
3. Return the remainder as `total_return_scheduled` and its truth value as `has_return_scheduled`.

**Refused when**

- Without advance read permission refuse the lookup.

**Edge cases**

- Sum all submitted Additional Salary amounts referencing its type and name, subtract stored returns with numeric nulls treated as zero and floor at zero.

**Formula**

Pending = max(zero, scheduled − returned).

**Evidence** [employee_advance.py L434–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L434-L456) `get_employee_advance_return`

---

<a id="h-claims-lifecycle-055"></a>

### H-CLAIMS-LIFECYCLE-055 · Advance navigation

`integration` · trigger `called-by:get_data` · applies to Employee Advance · confidence high

Link Expense Claim through `employee_advance` and group Journal Entry and Payment Entry separately using `reference_name`.

**Evidence** [employee_advance_dashboard.py L1–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance_dashboard.py#L1-L9) `get_data`

---

<a id="h-claims-lifecycle-056"></a>

### H-CLAIMS-LIFECYCLE-056 · Filter advance choices

`defaulting` · trigger `client` · applies to Employee Advance · confidence high

Offer Active employees only. Limit advance accounts to non-group Asset roots of type Receivable matching the selected company and currency.

**Conditions**

- Offer Active employees only.

**Evidence** [employee_advance.js L4–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.js#L4-L25) `<module>`

---

<a id="h-claims-lifecycle-057"></a>

### H-CLAIMS-LIFECYCLE-057 · Payment and claim actions

`integration` · trigger `client` · applies to Employee Advance · confidence high

On a submitted advance with payment creation rights offer payment if numeric paid is below requested unless salary recovery is enabled and paid is truthy. Independently offer a claim with creation permission when claimed is below paid less returned. Call the respective factories with type and name for payment or advance name for claim and open the first synchronized result.

**Conditions**

- On a submitted advance with payment creation rights offer payment if numeric paid is below requested unless salary recovery is enabled and paid is truthy.
- Independently offer a claim with creation permission when claimed is below paid less returned.

**Steps**

1. On a submitted advance with payment creation rights offer payment if numeric paid is below requested unless salary recovery is enabled and paid is truthy.
2. Independently offer a claim with creation permission when claimed is below paid less returned.
3. Call the respective factories with type and name for payment or advance name for claim and open the first synchronized result.

**Evidence** [employee_advance.js L27–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.js#L27-L55) `<module>`; [employee_advance.js L109–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.js#L109-L134) `<module>`

---

<a id="h-claims-lifecycle-058"></a>

### H-CLAIMS-LIFECYCLE-058 · Return action and amount

`calculation` · trigger `client` · applies to Employee Advance · confidence high

For submitted advances with claimed below paid less returned offer journal return when salary recovery is off and journal creation allowed. Restrict the optional account to non-group Bank or Cash matching company and currency. When recovery is on offer deduction with Additional Salary creation rights and send the full form instead. Open the first synchronized result.

**Conditions**

- For submitted advances with claimed below paid less returned offer journal return when salary recovery is off and journal creation allowed.
- When recovery is on offer deduction with Additional Salary creation rights and send the full form instead.

**Steps**

1. For submitted advances with claimed below paid less returned offer journal return when salary recovery is off and journal creation allowed.
2. Restrict the optional account to non-group Bank or Cash matching company and currency.
3. When recovery is on offer deduction with Additional Salary creation rights and send the full form instead.
4. Open the first synchronized result.

**Settings**

- `repay_unclaimed_amount_from_salary` selects payroll recovery.

**Edge cases**

- When recovery is on offer deduction with Additional Salary creation rights and send the full form instead.

**Formula**

Journal return = `paid_amount` − `claimed_amount` − `return_amount`.

**Evidence** [employee_advance.js L58–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.js#L58-L85) `<module>`; [employee_advance.js L96–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.js#L96-L107) `<module>`; [employee_advance.js L136–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.js#L136-L183) `<module>`

---

<a id="h-claims-lifecycle-059"></a>

### H-CLAIMS-LIFECYCLE-059 · Show pending deductions and foreign values

`integration` · trigger `client` · applies to Employee Advance · confidence high

Refresh and nonempty employee selection show base paid only for differing currencies and then label paid in advance currency and base paid in company currency. Refresh clears the headline for Returned, otherwise submitted documents request scheduled deductions. Clear on failure or nothing scheduled, else display the amount in advance currency and link submitted Additional Salary entries referencing this advance.

**Conditions**

- Refresh and nonempty employee selection show base paid only for differing currencies and then label paid in advance currency and base paid in company currency.
- Refresh clears the headline for Returned, otherwise submitted documents request scheduled deductions.

**Steps**

1. Refresh and nonempty employee selection show base paid only for differing currencies and then label paid in advance currency and base paid in company currency.
2. Refresh clears the headline for Returned, otherwise submitted documents request scheduled deductions.
3. Clear on failure or nothing scheduled, else display the amount in advance currency and link submitted Additional Salary entries referencing this advance.

**Edge cases**

- Refresh clears the headline for Returned, otherwise submitted documents request scheduled deductions.

**Evidence** [employee_advance.js L56–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.js#L56-L56) `<module>`; [employee_advance.js L86–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.js#L86-L93) `<module>`; [employee_advance.js L185–242](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.js#L185-L242) `<module>`

---

<a id="h-claims-lifecycle-060"></a>

### H-CLAIMS-LIFECYCLE-060 · One onboarding for an offer

`validation` · trigger `validate` · applies to Employee Onboarding · confidence high

After inherited validation fill an absent employee from one Employee matching the job offer. Find one noncancelled onboarding for that offer and compare the result to the current name. There is no blank-offer guard or explicit ordering.

**Conditions**

- After inherited validation fill an absent employee from one Employee matching the job offer.

**Steps**

1. After inherited validation fill an absent employee from one Employee matching the job offer.
2. Find one noncancelled onboarding for that offer and compare the result to the current name.
3. There is no blank-offer guard or explicit ordering.

**Refused when**

- When a different onboarding is found, reject and identify that record and offer.

**Edge cases**

- There is no blank-offer guard or explicit ordering.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Evidence** [employee_onboarding.py L18–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L18-L21) `EmployeeOnboarding.validate`; [employee_onboarding.py L23–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L23-L25) `EmployeeOnboarding.set_employee`; [employee_onboarding.py L27–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L27-L36) `EmployeeOnboarding.validate_duplicate_employee_onboarding`

---

<a id="h-claims-lifecycle-061"></a>

### H-CLAIMS-LIFECYCLE-061 · Gate employee creation

`validation` · trigger `called-by:make_employee` · applies to Employee Onboarding · confidence high

Require submitted onboarding, then inspect only activities required for employee creation. Each linked task must have status Completed or Cancelled. Missing status also fails.

**Conditions**

- Require submitted onboarding, then inspect only activities required for employee creation.
- Each linked task must have status Completed or Cancelled.
- The caller is preparing an employee or checking a linked onboarding under [H-CLAIMS-LIFECYCLE-273](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-273).

**Steps**

1. Require submitted onboarding, then inspect only activities required for employee creation.
2. Each linked task must have status Completed or Cancelled.
3. Missing status also fails.

**Refused when**

- For other document states request submission first.
- For an unfinished required task block creation until mandatory work is resolved.

**Edge cases**

- Missing status also fails.

**Evidence** [employee_onboarding.py L38–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L38-L51) `EmployeeOnboarding.validate_employee_creation`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-062"></a>

### H-CLAIMS-LIFECYCLE-062 · Complete onboarding directly

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.employee_onboarding.EmployeeOnboarding.mark_onboarding_as_completed` · applies to Employee Onboarding · confidence high

Require write permission for this POST action. Write Completed to every activity task and the project, then set boarding status to Completed and save. No state check occurs in this method.

**Conditions**

- The request uses POST and requires write permission.

**Steps**

1. Require write permission for this POST action.
2. Write Completed to every activity task and the project, then set boarding status to Completed and save.
3. No state check occurs in this method.

**Refused when**

- Without write permission deny completion.

**Edge cases**

- No state check occurs in this method.

**Evidence** [employee_onboarding.py L62–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L62-L69) `EmployeeOnboarding.mark_onboarding_as_completed`

**Tests cited** `TestEmployeeOnboarding.test_mark_onboarding_as_completed`

---

<a id="h-claims-lifecycle-063"></a>

### H-CLAIMS-LIFECYCLE-063 · Prepare employee from onboarding

`defaulting` · trigger `api:hrms.hr.doctype.employee_onboarding.employee_onboarding.make_employee` · applies to Employee Onboarding · confidence high

Check employee creation eligibility before mapping to an optional target Employee. Map `first_name` to `employee_name` and `employee_grade` to grade, copy the job offer and use its applicant email as personal email. Set Active and return the mapped record without inserting it. Apply the shared mapping and permission rules in [H-CLAIMS-LIFECYCLE-576](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-576) through [H-CLAIMS-LIFECYCLE-578](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-578).

**Conditions**

- Check employee creation eligibility before mapping to an optional target Employee.
- Set Active and return the mapped record without inserting it.
- The user must be able to read the source and create the target.

**Steps**

1. Check employee creation eligibility before mapping to an optional target Employee.
2. Map `first_name` to `employee_name` and `employee_grade` to grade, copy the job offer and use its applicant email as personal email.
3. Set Active and return the mapped record without inserting it.
4. Apply the shared mapping and permission rules in [H-CLAIMS-LIFECYCLE-576](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-576) through [H-CLAIMS-LIFECYCLE-578](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-578).

**Refused when**

- Deny mapping when source read permission is missing.
- Deny mapping when target creation permission is missing.

**Evidence** [employee_onboarding.py L72–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L72-L97) `make_employee`; [employee_onboarding.py L77–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L77-L97) `make_employee.set_missing_values`; [mapper.py L92–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L105) `get_mapped_doc`; [mapper.py L166–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L166-L175) `get_mapped_doc`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-064"></a>

### H-CLAIMS-LIFECYCLE-064 · Extend project after submission

`automation` · trigger `on_update_after_submit` · applies to Employee Onboarding, Employee Separation · confidence high

Onboarding and separation call the shared project controller on submit and cancel. Edits after submission generate tasks for newly unlinked rows only, leaving existing task details intact.

**Conditions**

- Edits after submission generate tasks for newly unlinked rows only, leaving existing task details intact.

**Evidence** [employee_onboarding.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L53-L54) `EmployeeOnboarding.on_submit`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [employee_onboarding.py L59–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L59-L60) `EmployeeOnboarding.on_cancel`; [employee_separation.py L8–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L10) `EmployeeSeparation.validate`; [employee_separation.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L12-L13) `EmployeeSeparation.on_submit`; [employee_separation.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L15-L16) `EmployeeSeparation.on_update_after_submit`; [employee_separation.py L18–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L18-L19) `EmployeeSeparation.on_cancel`; [employee_boarding_controller.py L51–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L51-L74) `EmployeeBoardingController.create_task_and_notify_user`

**Tests cited** `TestEmployeeSeparation.test_employee_separation`

---

<a id="h-claims-lifecycle-065"></a>

### H-CLAIMS-LIFECYCLE-065 · Onboarding form choices

`integration` · trigger `client` · applies to Employee Onboarding · confidence high

Limit offers to submitted Accepted offers. Offer changes set employee from a matching record or clear it when absent or unmatched. Refresh exposes linked employee and project with project-filtered tasks. Only submitted records without an employee offer employee creation, and only submitted Pending or In Process records offer completion with a frozen form and refresh on success.

**Conditions**

- Offer changes set employee from a matching record or clear it when absent or unmatched.
- Only submitted records without an employee offer employee creation, and only submitted Pending or In Process records offer completion with a frozen form and refresh on success.

**Steps**

1. Limit offers to submitted Accepted offers.
2. Offer changes set employee from a matching record or clear it when absent or unmatched.
3. Refresh exposes linked employee and project with project-filtered tasks.
4. Only submitted records without an employee offer employee creation, and only submitted Pending or In Process records offer completion with a frozen form and refresh on success.

**Evidence** [employee_onboarding.js L4–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.js#L4-L63) `<module>`; [employee_onboarding.js L86–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.js#L86-L105) `<module>`

---

<a id="h-claims-lifecycle-066"></a>

### H-CLAIMS-LIFECYCLE-066 · Replace activities from template

`defaulting` · trigger `client` · applies to Employee Onboarding, Employee Separation · confidence high

Changing either template clears the activities even when deselected. For a selected template append the ordered details returned for the corresponding template type. Separation additionally fetches company, department, designation and employee grade and offers linked employee, project and project task views when available.

**Conditions**

- Changing either template clears the activities even when deselected.
- Separation additionally fetches company, department, designation and employee grade and offers linked employee, project and project task views when available.

**Steps**

1. Changing either template clears the activities even when deselected.
2. For a selected template append the ordered details returned for the corresponding template type.
3. Separation additionally fetches company, department, designation and employee grade and offers linked employee, project and project task views when available.

**Evidence** [employee_onboarding.js L65–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.js#L65-L84) `<module>`; [employee_separation.js L4–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.js#L4-L64) `<module>`

---

<a id="h-claims-lifecycle-067"></a>

### H-CLAIMS-LIFECYCLE-067 · Default pending lists

`defaulting` · trigger `client` · applies to Employee Onboarding, Employee Separation · confidence high

Both lists default to Pending boarding status and provide a status indicator filtering by the selected status. Both fetch employee name and department and onboarding also fetches joining date.

**Evidence** [employee_onboarding_list.js L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding_list.js#L1-L11) `<module>`; [employee_separation_list.js L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation_list.js#L1-L11) `<module>`

---

<a id="h-claims-lifecycle-068"></a>

### H-CLAIMS-LIFECYCLE-068 · Filter onboarding departments

`defaulting` · trigger `client` · applies to Employee Onboarding Template · confidence high

Onboarding template setup limits the department lookup to the current company.

**Evidence** [employee_onboarding_template.js L4–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.js#L4-L14) `<module>`

---

<a id="h-claims-lifecycle-069"></a>

### H-CLAIMS-LIFECYCLE-069 · Template navigation

`integration` · trigger `called-by:get_data` · applies to Employee Onboarding Template, Employee Separation Template · confidence high

Each dashboard links to the matching onboarding or separation records through their respective template field.

**Evidence** [employee_onboarding_template_dashboard.py L1–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template_dashboard.py#L1-L7) `get_data`; [employee_separation_template_dashboard.py L1–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template_dashboard.py#L1-L7) `get_data`

---

<a id="h-claims-lifecycle-070"></a>

### H-CLAIMS-LIFECYCLE-070 · Replace designation skills

`defaulting` · trigger `client` · applies to Employee Skill Map · confidence high

Clear employee skills whenever designation changes. When nonempty load that designation and append one row per listed skill with proficiency one, then refresh.

**Conditions**

- Clear employee skills whenever designation changes.
- When nonempty load that designation and append one row per listed skill with proficiency one, then refresh.

**Evidence** [employee_skill_map.js L8–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.js#L8-L21) `<module>`

---

<a id="h-claims-lifecycle-071"></a>

### H-CLAIMS-LIFECYCLE-071 · Separate activity mixin from active onboarding

`integration` · trigger `called-by:OnboardingActivities` · applies to Employee Onboarding · confidence medium

The actual onboarding class inherits the project controller. The separate OnboardingActivities implementation depends on `get_template_activities` and a candidate role import. Its following rules describe declared methods only, without evidence that the active class exposes them.

**Conditions**

- Its following rules describe declared methods only, without evidence that the active class exposes them.

**Steps**

1. The actual onboarding class inherits the project controller.
2. The separate OnboardingActivities implementation depends on `get_template_activities` and a candidate role import.
3. Its following rules describe declared methods only, without evidence that the active class exposes them.

**Open questions**

- The controller lacks the imported template helper and the employee request module is missing. Which revision wires this mixin?

**Evidence** [onboarding_activities.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L15-L16) `<module>`; [onboarding_activities.py L84–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L84-L91) `OnboardingActivities.set_template`; [onboarding_activities.py L93–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L93-L96) `OnboardingActivities.set_activities`; [employee_onboarding.py L8–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L8-L21) `EmployeeOnboarding.validate`

---

<a id="h-claims-lifecycle-072"></a>

### H-CLAIMS-LIFECYCLE-072 · Find a boarding template

`defaulting` · trigger `called-by:set_template` · applies to Employee Onboarding · confidence high

Only without a template choose the most recently created Employee Boarding Template with an enabled activity under `onboarding_activities` of that parent type. Company, department, designation and grade must each be blank including null or match a supplied value, and must be blank for absent values. Take one without specificity ranking or leave empty. Any selected template replaces the email notification flag.

**Conditions**

- Only without a template choose the most recently created Employee Boarding Template with an enabled activity under `onboarding_activities` of that parent type.
- Company, department, designation and grade must each be blank including null or match a supplied value, and must be blank for absent values.
- Take one without specificity ranking or leave empty.

**Steps**

1. Only without a template choose the most recently created Employee Boarding Template with an enabled activity under `onboarding_activities` of that parent type.
2. Company, department, designation and grade must each be blank including null or match a supplied value, and must be blank for absent values.
3. Take one without specificity ranking or leave empty.
4. Any selected template replaces the email notification flag.

**Edge cases**

- Take one without specificity ranking or leave empty.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L51–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L51-L51) `<module>`; [onboarding_activities.py L85–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L85-L91) `OnboardingActivities.set_template`; [onboarding_activities.py L513–535](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L513-L535) `get_matching_template`

---

<a id="h-claims-lifecycle-073"></a>

### H-CLAIMS-LIFECYCLE-073 · Default checklist rows

`defaulting` · trigger `called-by:set_activities` · applies to Employee Onboarding · confidence medium

Populate an empty checklist from template activities and default all rows. Missing actions become Manual which clears reference type. Create User and Set Roles reference User, Appointment Letter references its own type and Create Employee references Employee. Clear progress unless unfinished with In Progress or Stuck. Only with a boarding start and missing due date add the begin offset or zero calendar days.

**Conditions**

- Clear progress unless unfinished with In Progress or Stuck.
- Only with a boarding start and missing due date add the begin offset or zero calendar days.

**Steps**

1. Populate an empty checklist from template activities and default all rows.
2. Missing actions become Manual which clears reference type.
3. Create User and Set Roles reference User, Appointment Letter references its own type and Create Employee references Employee.
4. Clear progress unless unfinished with In Progress or Stuck.
5. Only with a boarding start and missing due date add the begin offset or zero calendar days.

**Edge cases**

- Populate an empty checklist from template activities and default all rows.
- Missing actions become Manual which clears reference type.
- Only with a boarding start and missing due date add the begin offset or zero calendar days.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Open questions**

- The implementation supplying template activities is absent.

**Evidence** [onboarding_activities.py L39–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L39-L46) `<module>`; [onboarding_activities.py L93–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L93-L98) `OnboardingActivities.set_activities`; [onboarding_activities.py L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L100-L105) `OnboardingActivities.set_activity_defaults`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`; [onboarding_activities.py L538–543](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L538-L543) `set_action_defaults`

---

<a id="h-claims-lifecycle-074"></a>

### H-CLAIMS-LIFECYCLE-074 · Gate creation on checklist

`validation` · trigger `called-by:validate_employee_creation` · applies to Employee Onboarding · confidence high

Collect names of required activities neither completed nor skipped. An empty collection permits employee creation under this check.

**Conditions**

- Only unfinished required activities block employee creation.

**Refused when**

- For any pending required rows block creation and identify onboarding and activities to complete or skip.

**Edge cases**

- An empty collection permits employee creation under this check.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L110–122](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L110-L122) `OnboardingActivities.validate_employee_creation`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`; [onboarding_activities.py L501–502](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L501-L502) `is_pending_for_employee_creation`

---

<a id="h-claims-lifecycle-075"></a>

### H-CLAIMS-LIFECYCLE-075 · Explain activity locks

`state` · trigger `called-by:get_lock_reasons` · applies to Employee Onboarding · confidence high

For each row with a dependency action list every incomplete activity matching that action. The scan includes the row itself. Set Roles also needs every incomplete Create User, and Create Employee needs unfinished mandatory rows. Skipping clears the mandatory test but does not count as completion for named dependencies. Omit empty lists.

**Conditions**

- A named dependency requires a nonempty dependency action, a matching action and an incomplete prerequisite.
- The extra rules apply to Set Roles and Create Employee.

**Steps**

1. For each row with a dependency action list every incomplete activity matching that action.
2. The scan includes the row itself.
3. Set Roles also needs every incomplete Create User, and Create Employee needs unfinished mandatory rows.
4. Skipping clears the mandatory test but does not count as completion for named dependencies.
5. Omit empty lists.

**Edge cases**

- A skipped prerequisite does not satisfy a named dependency. A skipped mandatory row no longer blocks the Create Employee action.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L124–129](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L124-L129) `OnboardingActivities.get_lock_reasons`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`; [onboarding_activities.py L501–502](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L501-L502) `is_pending_for_employee_creation`; [onboarding_activities.py L505–510](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L505-L510) `is_needed_by`

---

<a id="h-claims-lifecycle-076"></a>

### H-CLAIMS-LIFECYCLE-076 · Reconcile automatic activities

`state` · trigger `called-by:save_activity_states` · applies to Employee Onboarding · confidence high

Preserve Manual and skipped rows. Otherwise infer completion from user presence for Create User, respective sent dates for letter and NDA, employee presence for Create Employee, roles date or assigned access for Set Roles and a matching assignment for Assign. Unknown actions remain incomplete. Keep a reference only to the created employee or assignment. Replace changed completion and reference pairs, clearing progress when changed to complete and returning changed rows.

**Conditions**

- Otherwise infer completion from user presence for Create User, respective sent dates for letter and NDA, employee presence for Create Employee, roles date or assigned access for Set Roles and a matching assignment for Assign.
- Keep a reference only to the created employee or assignment.
- Replace changed completion and reference pairs, clearing progress when changed to complete and returning changed rows.

**Steps**

1. Preserve Manual and skipped rows.
2. Otherwise infer completion from user presence for Create User, respective sent dates for letter and NDA, employee presence for Create Employee, roles date or assigned access for Set Roles and a matching assignment for Assign.
3. Unknown actions remain incomplete.
4. Keep a reference only to the created employee or assignment.
5. Replace changed completion and reference pairs, clearing progress when changed to complete and returning changed rows.

**Edge cases**

- Otherwise infer completion from user presence for Create User, respective sent dates for letter and NDA, employee presence for Create Employee, roles date or assigned access for Set Roles and a matching assignment for Assign.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L131–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L131-L140) `OnboardingActivities.reconcile_activities`; [onboarding_activities.py L142–164](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L142-L164) `OnboardingActivities.get_activity_state`

---

<a id="h-claims-lifecycle-077"></a>

### H-CLAIMS-LIFECYCLE-077 · Recognize configured access

`permission` · trigger `called-by:get_activity_state` · applies to Employee Onboarding · confidence medium

Without a user return false. Otherwise accept any role on that User outside automatic roles, Employee, Employee Self Service and the candidate role, or any User Role Profile under that User. The excluded automatic roles are Guest, All, Desk User and Administrator.

**Conditions**

- Without a user return false.
- Otherwise accept any role on that User outside automatic roles, Employee, Employee Self Service and the candidate role, or any User Role Profile under that User.

**Edge cases**

- Otherwise accept any role on that User outside automatic roles, Employee, Employee Self Service and the candidate role, or any User Role Profile under that User.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Open questions**

- The candidate role literal is unavailable.

**Evidence** [onboarding_activities.py L48–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L48-L49) `<module>`; [onboarding_activities.py L479–482](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L479-L482) `has_assigned_access`; [onboarding_activities.py L485–490](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L485-L490) `get_extra_roles`; [onboarding_activities.py L493–494](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L493-L494) `get_role_profiles`; [permissions.py L33–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L33-L40) `<module>`

---

<a id="h-claims-lifecycle-078"></a>

### H-CLAIMS-LIFECYCLE-078 · Resolve assignment references

`defaulting` · trigger `called-by:get_assignment` · applies to Employee Onboarding · confidence high

For the employee look up one Holiday List Assignment by `assigned_to` and applicability Employee, or Leave Policy, Salary Structure, Shift or Shift Schedule Assignment by employee. Use submitted status for submittable types and draft otherwise. Return no match without configuration or employee. Separately collect one draft per submittable type with the same filters, returning an empty mapping without an employee.

**Conditions**

- Use submitted status for submittable types and draft otherwise.
- Return no match without configuration or employee.
- Separately collect one draft per submittable type with the same filters, returning an empty mapping without an employee.

**Steps**

1. For the employee look up one Holiday List Assignment by `assigned_to` and applicability Employee, or Leave Policy, Salary Structure, Shift or Shift Schedule Assignment by employee.
2. Use submitted status for submittable types and draft otherwise.
3. Return no match without configuration or employee.
4. Separately collect one draft per submittable type with the same filters, returning an empty mapping without an employee.

**Edge cases**

- Use submitted status for submittable types and draft otherwise.
- Return no match without configuration or employee.
- Separately collect one draft per submittable type with the same filters, returning an empty mapping without an employee.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L18–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L18-L37) `<module>`; [onboarding_activities.py L166–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L166-L173) `OnboardingActivities.get_assignment`; [onboarding_activities.py L201–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L201-L210) `OnboardingActivities.get_draft_assignments`

---

<a id="h-claims-lifecycle-079"></a>

### H-CLAIMS-LIFECYCLE-079 · Offer assignment defaults

`defaulting` · trigger `called-by:get_offer_defaults` · applies to Employee Onboarding · confidence high

With an offer read holiday list, leave policy and salary structure. For each truthy field return the assignment type mapped to normalized master field name and offer value. Shifts supply none and missing offers yield an empty mapping.

**Conditions**

- For each truthy field return the assignment type mapped to normalized master field name and offer value.

**Steps**

1. With an offer read holiday list, leave policy and salary structure.
2. For each truthy field return the assignment type mapped to normalized master field name and offer value.
3. Shifts supply none and missing offers yield an empty mapping.

**Edge cases**

- Shifts supply none and missing offers yield an empty mapping.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L18–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L18-L37) `<module>`; [onboarding_activities.py L175–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L175-L188) `OnboardingActivities.get_offer_defaults`

---

<a id="h-claims-lifecycle-080"></a>

### H-CLAIMS-LIFECYCLE-080 · Synchronize checklist

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.sync_activities` · applies to Employee Onboarding · confidence high

POST requires write access with no lifecycle guard. Persist changed reconciled rows individually, update boarding status, synchronize assignments and expose lock reasons on load. Assignee information uses distinct nonempty row users. The separate change publisher updates modification time and notifies listeners.

**Conditions**

- POST requires write access with no lifecycle guard.

**Steps**

1. POST requires write access with no lifecycle guard.
2. Persist changed reconciled rows individually, update boarding status, synchronize assignments and expose lock reasons on load.
3. Assignee information uses distinct nonempty row users.
4. The separate change publisher updates modification time and notifies listeners.

**Refused when**

- Deny synchronization without write permission.

**Edge cases**

- POST requires write access with no lifecycle guard.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L450–453](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L450-L453) `OnboardingActivities.sync_activities`; [onboarding_activities.py L190–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L190-L195) `OnboardingActivities.save_activity_states`; [onboarding_activities.py L197–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L197-L199) `OnboardingActivities.publish_change`; [onboarding_activities.py L212–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L212-L215) `OnboardingActivities.get_assignee_info`

---

<a id="h-claims-lifecycle-081"></a>

### H-CLAIMS-LIFECYCLE-081 · Determine checklist status

`state` · trigger `called-by:update_boarding_status` · applies to Employee Onboarding · confidence high

Leave cancelled status unchanged, set drafts Pending and other documents Completed when all activities are completed or skipped including an empty set. Otherwise default In Process. Only with user and no employee look up one Employee Request by onboarding, using Details Submitted if it has a submission timestamp and Awaiting Employee Details otherwise. Missing request keeps the fallback. The update wrapper persists with notification.

**Conditions**

- Leave cancelled status unchanged, set drafts Pending and other documents Completed when all activities are completed or skipped including an empty set.
- Otherwise default In Process.
- Only with user and no employee look up one Employee Request by onboarding, using Details Submitted if it has a submission timestamp and Awaiting Employee Details otherwise.

**Steps**

1. Leave cancelled status unchanged, set drafts Pending and other documents Completed when all activities are completed or skipped including an empty set.
2. Otherwise default In Process.
3. Only with user and no employee look up one Employee Request by onboarding, using Details Submitted if it has a submission timestamp and Awaiting Employee Details otherwise.
4. Missing request keeps the fallback.
5. The update wrapper persists with notification.

**Edge cases**

- Leave cancelled status unchanged, set drafts Pending and other documents Completed when all activities are completed or skipped including an empty set.
- Otherwise default In Process.
- Only with user and no employee look up one Employee Request by onboarding, using Details Submitted if it has a submission timestamp and Awaiting Employee Details otherwise.
- Missing request keeps the fallback.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L217–226](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L217-L226) `OnboardingActivities.set_boarding_status`; [onboarding_activities.py L228–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L228-L236) `OnboardingActivities.get_preboarding_status`; [onboarding_activities.py L238–240](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L238-L240) `OnboardingActivities.update_boarding_status`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`

---

<a id="h-claims-lifecycle-082"></a>

### H-CLAIMS-LIFECYCLE-082 · Synchronize assigned work

`automation` · trigger `called-by:save_activity_states` · applies to Employee Onboarding · confidence high

Only for submitted onboarding, close a linked ToDo for finished rows or cancel it for unfinished rows without users and clear the link. For unfinished assigned rows without a link insert a ToDo ignoring permission with session assigner, row user, onboarding reference, translated activity and employee name and due date. Notify on assignment when enabled, store the link and grant document share ignoring share permission only if read access is missing.

**Conditions**

- Only for submitted onboarding, close a linked ToDo for finished rows or cancel it for unfinished rows without users and clear the link.
- For unfinished assigned rows without a link insert a ToDo ignoring permission with session assigner, row user, onboarding reference, translated activity and employee name and due date.
- Notify on assignment when enabled, store the link and grant document share ignoring share permission only if read access is missing.

**Steps**

1. Only for submitted onboarding, close a linked ToDo for finished rows or cancel it for unfinished rows without users and clear the link.
2. For unfinished assigned rows without a link insert a ToDo ignoring permission with session assigner, row user, onboarding reference, translated activity and employee name and due date.
3. Notify on assignment when enabled, store the link and grant document share ignoring share permission only if read access is missing.

**Settings**

- `notify_users_by_email` enables assignment notification.

**Edge cases**

- Notify on assignment when enabled, store the link and grant document share ignoring share permission only if read access is missing.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L242–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L242-L252) `OnboardingActivities.sync_todos`; [onboarding_activities.py L266–268](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L266-L268) `OnboardingActivities.share_with_assignee`; [onboarding_activities.py L291–307](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L291-L307) `OnboardingActivities.make_todo`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`

---

<a id="h-claims-lifecycle-083"></a>

### H-CLAIMS-LIFECYCLE-083 · Hand over checklist responsibility

`state` · trigger `called-by:assign_activity` · applies to Employee Onboarding · confidence high

An unchanged user does nothing. Otherwise cancel and clear an existing ToDo, store the new user and synchronize activity states after share cleanup. Only with a former user, no remaining row for that user and caller share rights, delete one matching DocShare granting read but no write, submit or share rights, bypassing permissions.

**Conditions**

- Otherwise cancel and clear an existing ToDo, store the new user and synchronize activity states after share cleanup.
- Only with a former user, no remaining row for that user and caller share rights, delete one matching DocShare granting read but no write, submit or share rights, bypassing permissions.

**Steps**

1. An unchanged user does nothing.
2. Otherwise cancel and clear an existing ToDo, store the new user and synchronize activity states after share cleanup.
3. Only with a former user, no remaining row for that user and caller share rights, delete one matching DocShare granting read but no write, submit or share rights, bypassing permissions.

**Edge cases**

- An unchanged user does nothing.
- Otherwise cancel and clear an existing ToDo, store the new user and synchronize activity states after share cleanup.
- Only with a former user, no remaining row for that user and caller share rights, delete one matching DocShare granting read but no write, submit or share rights, bypassing permissions.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L254–264](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L254-L264) `OnboardingActivities.hand_over_activity`; [onboarding_activities.py L270–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L270-L289) `OnboardingActivities.unshare_with_former_assignee`

---

<a id="h-claims-lifecycle-084"></a>

### H-CLAIMS-LIFECYCLE-084 · Close assigned work

`state` · trigger `called-by:close_todos` · applies to Employee Onboarding · confidence high

Bulk closure requests cancellation for every linked ToDo then clears each persisted link. Only Open tasks change status, saving without permissions and notifying the original parties only on cancellation when email is enabled. The separate clearing operation removes links in memory only.

**Conditions**

- Only Open tasks change status, saving without permissions and notifying the original parties only on cancellation when email is enabled.
- The separate clearing operation removes links in memory only.

**Steps**

1. Bulk closure requests cancellation for every linked ToDo then clears each persisted link.
2. Only Open tasks change status, saving without permissions and notifying the original parties only on cancellation when email is enabled.
3. The separate clearing operation removes links in memory only.

**Settings**

- `notify_users_by_email` controls cancellation messages.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L459–463](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L459-L463) `OnboardingActivities.close_todos`; [onboarding_activities.py L465–472](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L465-L472) `OnboardingActivities.close_todo`; [onboarding_activities.py L474–476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L474-L476) `OnboardingActivities.clear_todos`

---

<a id="h-claims-lifecycle-085"></a>

### H-CLAIMS-LIFECYCLE-085 · Resolve activity name

`validation` · trigger `called-by:get_activity` · applies to Employee Onboarding · confidence high

Return the first matching checklist child by record name, restricting operations to this onboarding.

**Conditions**

- The row name must occur on the current onboarding.

**Refused when**

- If no child matches reject the unknown identifier.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L309–313](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L309-L313) `OnboardingActivities.get_activity`

---

<a id="h-claims-lifecycle-086"></a>

### H-CLAIMS-LIFECYCLE-086 · Draft planning guard

`validation` · trigger `called-by:validate_draft` · applies to Employee Onboarding · confidence high

Planning operations require draft document status. Any other document status blocks planning.

**Conditions**

- The onboarding must be a draft.

**Refused when**

- For a non-draft explain that planning requires a draft onboarding.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L388–390](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L388-L390) `OnboardingActivities.validate_draft`

---

<a id="h-claims-lifecycle-087"></a>

### H-CLAIMS-LIFECYCLE-087 · Permission for work in progress

`permission` · trigger `called-by:validate_started` · applies to Employee Onboarding · confidence high

For actions using the activity permission check, require read rights for the assigned session user and write rights otherwise. The started check permits only submitted onboarding.

**Conditions**

- For actions using the activity permission check, require read rights for the assigned session user and write rights otherwise.
- The started check permits only submitted onboarding.

**Refused when**

- If required access is absent deny the action.
- If onboarding is not submitted require submission to begin.

**Edge cases**

- For actions using the activity permission check, require read rights for the assigned session user and write rights otherwise.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L392–397](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L392-L397) `OnboardingActivities.validate_started`; [onboarding_activities.py L399–400](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L399-L400) `OnboardingActivities.check_activity_permission`

---

<a id="h-claims-lifecycle-088"></a>

### H-CLAIMS-LIFECYCLE-088 · Prevent cancelled edits

`validation` · trigger `called-by:validate_not_cancelled` · applies to Employee Onboarding · confidence high

The cancellation guard permits draft and submitted onboarding and stops actions on cancelled records.

**Conditions**

- The onboarding must not be cancelled.

**Refused when**

- When cancelled, report that onboarding has been cancelled.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L402–404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L402-L404) `OnboardingActivities.validate_not_cancelled`

---

<a id="h-claims-lifecycle-089"></a>

### H-CLAIMS-LIFECYCLE-089 · Assign or release a row

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.assign_activity` · applies to Employee Onboarding · confidence high

POST requires write rights and noncancelled onboarding. Resolve the row, then on drafts persist the user or null and publish immediately. After submission require unfinished work and share permission for a new assignee lacking read rights. Hand over to the user or null.

**Conditions**

- POST requires write rights and noncancelled onboarding.
- After submission require unfinished work and share permission for a new assignee lacking read rights.

**Steps**

1. POST requires write rights and noncancelled onboarding.
2. Resolve the row, then on drafts persist the user or null and publish immediately.
3. After submission require unfinished work and share permission for a new assignee lacking read rights.
4. Hand over to the user or null.

**Refused when**

- Deny without write access or on cancellation.
- If completed or skipped after submission, report finished work.
- Without share permission refuse assignment to a nonreader.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L315–329](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L315-L329) `OnboardingActivities.assign_activity`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`

---

<a id="h-claims-lifecycle-090"></a>

### H-CLAIMS-LIFECYCLE-090 · Plan a deadline

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.set_activity_due_date` · applies to Employee Onboarding · confidence high

For a writable draft only, POST resolves the activity, persists a supplied due date or null and publishes the change.

**Conditions**

- For a writable draft only, POST resolves the activity, persists a supplied due date or null and publishes the change.

**Refused when**

- Reject lack of write access, non-draft status or an unknown activity.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L331–336](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L331-L336) `OnboardingActivities.set_activity_due_date`

---

<a id="h-claims-lifecycle-091"></a>

### H-CLAIMS-LIFECYCLE-091 · Insert checklist work

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.add_activity` · applies to Employee Onboarding · confidence high

POST on a writable draft validates the new name, appends a locally added activity, applies defaults, inserts the row directly and synchronizes activity states.

**Conditions**

- The caller can write the draft and submits a valid activity name.

**Refused when**

- Reject missing write rights or non-drafts and require a valid distinct name.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L338–346](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L338-L346) `OnboardingActivities.add_activity`

---

<a id="h-claims-lifecycle-092"></a>

### H-CLAIMS-LIFECYCLE-092 · Normalize an activity name

`validation` · trigger `called-by:add_activity` · applies to Employee Onboarding · confidence high

Collapse whitespace runs to one space and trim both ends. Check the normalized result against activity name metadata length or 140 and compare with existing names using case folding.

**Conditions**

- The name must be nonempty, within the limit and distinct after normalization.

**Refused when**

- For empty text request a name.
- For length above the limit report that limit.
- For a case-insensitive match report duplicate work.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L377–386](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L377-L386) `OnboardingActivities.validate_new_activity_name`

---

<a id="h-claims-lifecycle-093"></a>

### H-CLAIMS-LIFECYCLE-093 · Delete local activities

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.remove_activity` · applies to Employee Onboarding · confidence high

Only a writable draft accepts this POST. Resolve the named row and require the local addition flag, remove from memory and database, persist remaining indices without modifying timestamps and synchronize.

**Conditions**

- Only a writable draft accepts this POST.
- Resolve the named row and require the local addition flag, remove from memory and database, persist remaining indices without modifying timestamps and synchronize.

**Refused when**

- Deny missing rights, non-drafts and unknown rows.
- For an inherited activity require skipping instead of deletion.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L348–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L348-L360) `OnboardingActivities.remove_activity`

---

<a id="h-claims-lifecycle-094"></a>

### H-CLAIMS-LIFECYCLE-094 · Reorder the checklist

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.reorder_activities` · applies to Employee Onboarding · confidence high

On writable drafts parse the POST list as JSON if necessary and require its sorted contents to equal the sorted child names including multiplicities. Set changed indices to one-based positions without updating modification times, sort in memory and publish.

**Conditions**

- On writable drafts parse the POST list as JSON if necessary and require its sorted contents to equal the sorted child names including multiplicities.
- Set changed indices to one-based positions without updating modification times, sort in memory and publish.

**Refused when**

- Deny missing write rights or a non-draft.
- If membership or multiplicity differs require each current activity once.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L362–375](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L362-L375) `OnboardingActivities.reorder_activities`

---

<a id="h-claims-lifecycle-095"></a>

### H-CLAIMS-LIFECYCLE-095 · Finish manual work

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.complete_activity` · applies to Employee Onboarding · confidence high

POST resolves the activity and requires submitted onboarding with read rights for its assignee or write rights otherwise. Only Manual work may be completed this way. Set completed, clear skipped and progress and synchronize.

**Conditions**

- POST resolves the activity and requires submitted onboarding with read rights for its assignee or write rights otherwise.
- Only Manual work may be completed this way.

**Steps**

1. POST resolves the activity and requires submitted onboarding with read rights for its assignee or write rights otherwise.
2. Only Manual work may be completed this way.
3. Set completed, clear skipped and progress and synchronize.

**Refused when**

- Deny unknown work, missing activity access or an unsubmitted parent.
- For another action explain that a linked record controls completion.

**Edge cases**

- POST resolves the activity and requires submitted onboarding with read rights for its assignee or write rights otherwise.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L406–413](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L406-L413) `OnboardingActivities.complete_activity`; [onboarding_activities.py L455–457](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L455-L457) `OnboardingActivities.finish_activity`

---

<a id="h-claims-lifecycle-096"></a>

### H-CLAIMS-LIFECYCLE-096 · Reopen manual work

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.reopen_activity` · applies to Employee Onboarding · confidence high

POST resolves the activity and requires submitted onboarding with read rights for its assignee or write rights otherwise. Clear completion only on Manual rows and synchronize.

**Conditions**

- POST resolves the activity and requires submitted onboarding with read rights for its assignee or write rights otherwise.
- Clear completion only on Manual rows and synchronize.

**Refused when**

- Deny unknown work, missing activity access or an unsubmitted parent.
- For another action explain that a linked record controls completion.

**Edge cases**

- POST resolves the activity and requires submitted onboarding with read rights for its assignee or write rights otherwise.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L415–423](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L415-L423) `OnboardingActivities.reopen_activity`

---

<a id="h-claims-lifecycle-097"></a>

### H-CLAIMS-LIFECYCLE-097 · Skip checklist work

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.skip_activity` · applies to Employee Onboarding · confidence high

POST requires write permission and noncancelled onboarding. Resolve the row, set skipped, clear completion and progress then synchronize even in draft.

**Conditions**

- POST requires write permission and noncancelled onboarding.

**Refused when**

- Deny missing write rights, cancellation or an unknown row.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L425–429](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L425-L429) `OnboardingActivities.skip_activity`; [onboarding_activities.py L455–457](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L455-L457) `OnboardingActivities.finish_activity`

---

<a id="h-claims-lifecycle-098"></a>

### H-CLAIMS-LIFECYCLE-098 · Restore skipped work

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.unskip_activity` · applies to Employee Onboarding · confidence high

POST requires write permission and noncancelled onboarding. Resolve the row, clear skipped and synchronize, allowing automatic completion to be recalculated.

**Conditions**

- POST requires write permission and noncancelled onboarding.

**Refused when**

- Deny missing write rights, cancellation or an unknown row.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L431–436](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L431-L436) `OnboardingActivities.unskip_activity`

---

<a id="h-claims-lifecycle-099"></a>

### H-CLAIMS-LIFECYCLE-099 · Record checklist progress

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.set_activity_progress` · applies to Employee Onboarding · confidence high

POST requires a known activity on submitted onboarding with read rights for its assignee or write rights otherwise. Accept In Progress or Stuck or clear with a false value. Only unfinished rows can change. Persist and synchronize.

**Conditions**

- POST requires a known activity on submitted onboarding with read rights for its assignee or write rights otherwise.
- Only unfinished rows can change.

**Steps**

1. POST requires a known activity on submitted onboarding with read rights for its assignee or write rights otherwise.
2. Accept In Progress or Stuck or clear with a false value.
3. Only unfinished rows can change.
4. Persist and synchronize.

**Refused when**

- Deny unknown work, insufficient access or unsubmitted onboarding.
- For unsupported nonempty progress identify the two allowed statuses.
- Reject completed or skipped activities as finished.

**Edge cases**

- POST requires a known activity on submitted onboarding with read rights for its assignee or write rights otherwise.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L438–448](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L438-L448) `OnboardingActivities.set_activity_progress`; [onboarding_activities.py L46–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L46-L46) `<module>`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`

---

<a id="h-claims-lifecycle-100"></a>

### H-CLAIMS-LIFECYCLE-100 · Prevent repeated actions

`validation` · trigger `called-by:validate_unique_activities` · applies to Employee Onboarding · confidence high

Ignore Manual rows. For others compare action paired with its fixed target type when defined, otherwise the supplied reference type, in encounter order.

**Conditions**

- For others compare action paired with its fixed target type when defined, otherwise the supplied reference type, in encounter order.

**Refused when**

- On the first repeated pair identify the row, activity and checklist.

**Edge cases**

- For others compare action paired with its fixed target type when defined, otherwise the supplied reference type, in encounter order.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L107–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L107-L108) `OnboardingActivities.validate_unique_activities`; [onboarding_activities.py L546–554](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L546-L554) `validate_unique_actions`; [onboarding_activities.py L584–585](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L584-L585) `action_key`; [onboarding_activities.py L39–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L39-L44) `<module>`

---

<a id="h-claims-lifecycle-101"></a>

### H-CLAIMS-LIFECYCLE-101 · Check NDA format

`validation` · trigger `called-by:validate_nda_print_format` · applies to Employee Onboarding · confidence high

Look up the chosen print format and require an enabled record for Employee Onboarding.

**Conditions**

- The selected print format must be enabled for Employee Onboarding.

**Refused when**

- When absent, disabled or for another type request an enabled onboarding format.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L557–563](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L557-L563) `validate_nda_print_format`

---

<a id="h-claims-lifecycle-102"></a>

### H-CLAIMS-LIFECYCLE-102 · Avoid circular prerequisites

`validation` · trigger `called-by:validate_required_for_employee_creation` · applies to Employee Onboarding · confidence high

Inspect only rows required for employee creation. They may neither create the employee themselves nor directly depend on that action.

**Conditions**

- Inspect only rows required for employee creation.

**Refused when**

- If employee creation itself is required, identify the invalid row.
- If the row depends on employee creation explain that it cannot precede creation.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L566–581](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L566-L581) `validate_required_for_employee_creation`

---

<a id="h-claims-lifecycle-103"></a>

### H-CLAIMS-LIFECYCLE-103 · Merge standard activities

`defaulting` · trigger `called-by:add_standard_activities` · applies to Employee Onboarding · confidence high

Use action and fixed or specified reference type as identity. Standard order is user login, employee creation, roles, holiday list, leave policy, salary structure and shift type assignments, appointment letter and NDA. Roles, assignments and letter depend on employee creation. The presence check succeeds on any standard key. Starting at the front, move the insertion point just past the first existing match or insert a missing row there with the supplied disabled flag defaulting off and advance. Only if rows were added rebuild and renumber from one.

**Conditions**

- Only if rows were added rebuild and renumber from one.

**Steps**

1. Use action and fixed or specified reference type as identity.
2. Standard order is user login, employee creation, roles, holiday list, leave policy, salary structure and shift type assignments, appointment letter and NDA.
3. Roles, assignments and letter depend on employee creation.
4. The presence check succeeds on any standard key.
5. Starting at the front, move the insertion point just past the first existing match or insert a missing row there with the supplied disabled flag defaulting off and advance.
6. Only if rows were added rebuild and renumber from one.

**Edge cases**

- Starting at the front, move the insertion point just past the first existing match or insert a missing row there with the supplied disabled flag defaulting off and advance.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L39–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L39-L44) `<module>`; [onboarding_activities.py L54–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L54-L81) `make_assign_activity`; [onboarding_activities.py L584–585](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L584-L585) `action_key`; [onboarding_activities.py L588–592](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L588-L592) `has_standard_activities`; [onboarding_activities.py L595–614](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L595-L614) `add_standard_activities`

---

<a id="h-claims-lifecycle-104"></a>

### H-CLAIMS-LIFECYCLE-104 · Refresh promotion email

`defaulting` · trigger `validate` · applies to Employee Promotion · confidence high

Reject a supplied Inactive employee before assigning `employee_email` from `prefered_email`, then user identifier, company then personal email. Set current salary before revising compensation.

**Conditions**

- Reject a supplied Inactive employee before assigning `employee_email` from `prefered_email`, then user identifier, company then personal email.
- Set current salary before revising compensation.

**Refused when**

- An Inactive employee cannot transact.

**Evidence** [employee_promotion.py L25–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L25-L29) `EmployeePromotion.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`; [__init__.py L49–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L49-L62) `get_employee_email`

**Tests cited** `TestEmployeePromotion.test_employee_email_is_fetched_for_the_letter`

---

<a id="h-claims-lifecycle-105"></a>

### H-CLAIMS-LIFECYCLE-105 · Find existing compensation

`defaulting` · trigger `validate` · applies to Employee Promotion · confidence high

With a date take the latest starting submitted Salary Structure Assignment for the employee effective on or before promotion. Without a date or match use only Employee cost to company. Set current assignment, structure, base and cost from that result, leaving unavailable values null and filling proposed structure only if empty.

**Conditions**

- With a date take the latest starting submitted Salary Structure Assignment for the employee effective on or before promotion.
- Without a date or match use only Employee cost to company.
- Set current assignment, structure, base and cost from that result, leaving unavailable values null and filling proposed structure only if empty.

**Steps**

1. With a date take the latest starting submitted Salary Structure Assignment for the employee effective on or before promotion.
2. Without a date or match use only Employee cost to company.
3. Set current assignment, structure, base and cost from that result, leaving unavailable values null and filling proposed structure only if empty.

**Edge cases**

- Set current assignment, structure, base and cost from that result, leaving unavailable values null and filling proposed structure only if empty.

**Evidence** [employee_promotion.py L31–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L31-L38) `EmployeePromotion.set_current_salary`; [employee_promotion.py L289–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L289-L300) `get_salary_on`

**Tests cited** `TestEmployeePromotion.test_current_salary_comes_from_assignment`

---

<a id="h-claims-lifecycle-106"></a>

### H-CLAIMS-LIFECYCLE-106 · Read current salary

`permission` · trigger `api:hrms.hr.doctype.employee_promotion.employee_promotion.get_current_salary` · applies to Employee Promotion · confidence high

Require employee read access before finding the latest submitted assignment starting by the specified day. Check read rights on that assignment if present and return name, structure, base and cost. Without a date or match return only employee cost.

**Conditions**

- Require employee read access before finding the latest submitted assignment starting by the specified day.
- Check read rights on that assignment if present and return name, structure, base and cost.
- Without a date or match return only employee cost.

**Refused when**

- Refuse an unreadable employee.
- Deny disclosure of an unreadable assignment.

**Evidence** [employee_promotion.py L236–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L236-L244) `get_current_salary`; [employee_promotion.py L289–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L289-L300) `get_salary_on`

**Tests cited** `TestEmployeePromotion.test_current_salary_comes_from_assignment`

---

<a id="h-claims-lifecycle-107"></a>

### H-CLAIMS-LIFECYCLE-107 · Choose which revised value drives salary

`calculation` · trigger `validate` · applies to Employee Promotion · confidence high

Solve for base only with a structure and truthy revised cost when base is absent or cost changed without base changing. Simultaneous changes favor base. A solve replaces both values and alerts in salary currency when absolute deviation exceeds 0.01. Always replace the breakdown and overwrite revised cost only when salary was calculated, preserving manual cost otherwise.

**Conditions**

- Solve for base only with a structure and truthy revised cost when base is absent or cost changed without base changing.
- A solve replaces both values and alerts in salary currency when absolute deviation exceeds 0.01.
- Always replace the breakdown and overwrite revised cost only when salary was calculated, preserving manual cost otherwise.

**Steps**

1. Solve for base only with a structure and truthy revised cost when base is absent or cost changed without base changing.
2. Simultaneous changes favor base.
3. A solve replaces both values and alerts in salary currency when absolute deviation exceeds 0.01.
4. Always replace the breakdown and overwrite revised cost only when salary was calculated, preserving manual cost otherwise.

**Edge cases**

- Always replace the breakdown and overwrite revised cost only when salary was calculated, preserving manual cost otherwise.

**Formula**

Deviation = absolute value of achieved annual cost less numeric target cost.

**Evidence** [employee_promotion.py L40–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L40-L48) `EmployeePromotion.set_revised_salary`; [employee_promotion.py L50–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L50-L56) `EmployeePromotion.revised_base_follows_ctc`; [employee_promotion.py L58–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L58-L68) `EmployeePromotion.solve_revised_base_on_save`; [utils.py L182–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L182-L182) `<module>`

**Tests cited** `TestEmployeePromotion.test_revised_ctc_is_calculated_from_revised_base`, `TestEmployeePromotion.test_revised_base_is_solved_from_revised_ctc`, `TestEmployeePromotion.test_last_edited_revised_field_wins`, `TestEmployeePromotion.test_unreachable_revised_ctc_is_adjusted`, `TestEmployeePromotion.test_ctc_breakup_is_empty_without_revised_base`

---

<a id="h-claims-lifecycle-108"></a>

### H-CLAIMS-LIFECYCLE-108 · Simulate the promotion

`defaulting` · trigger `called-by:get_revised_salary` · applies to Employee Promotion · confidence high

Build a new assignment using an in-memory Employee with each recognized property replaced in order by its typed new value. Use proposed structure, company, cached structure currency and promotion date, carrying variable pay only from an existing current assignment. For forward calculation require both structure and nonzero revised base and use that base. Do not persist the simulation.

**Conditions**

- Use proposed structure, company, cached structure currency and promotion date, carrying variable pay only from an existing current assignment.

**Steps**

1. Build a new assignment using an in-memory Employee with each recognized property replaced in order by its typed new value.
2. Use proposed structure, company, cached structure currency and promotion date, carrying variable pay only from an existing current assignment.
3. For forward calculation require both structure and nonzero revised base and use that base.
4. Do not persist the simulation.

**Evidence** [employee_promotion.py L87–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L87-L94) `EmployeePromotion.get_revised_assignment`; [employee_promotion.py L96–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L96-L108) `EmployeePromotion.new_revised_assignment`; [employee_promotion.py L110–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L110-L117) `EmployeePromotion.get_promoted_employee`; [utils.py L100–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L100-L125) `get_formatted_value`

**Tests cited** `TestEmployeePromotion.test_revised_salary_details_follow_unsaved_inputs`, `TestEmployeePromotion.test_revised_ctc_uses_promoted_grade`

---

<a id="h-claims-lifecycle-109"></a>

### H-CLAIMS-LIFECYCLE-109 · Evaluate prospective annual pay

`calculation` · trigger `called-by:get_revised_assignment` · applies to Employee Promotion · confidence high

Without base or structure gross and cost are zero. Otherwise simulate full attendance with period end as posting date, zero absence, unpaid leave and unmarked days, using the calendar month for Monthly or blank, days through 15 or from 16 for Bimonthly, or a day, week or fortnight beginning on the effective date. Evaluate earnings, expose gross excluding statistical and excluded amounts, then deductions, employer contributions and regional adjustments in shared context. Failed conditions contribute zero and do not publish an abbreviation, otherwise use formula rounded to row amount precision if enabled and present or numeric fixed amount and expose by abbreviation. Annualize using Monthly 12, Fortnightly 26, Bimonthly 24, Weekly 52, Daily 365 or fallback 12. Round annual gross and cost separately at their own precision.

**Conditions**

- Without base or structure gross and cost are zero.
- Otherwise simulate full attendance with period end as posting date, zero absence, unpaid leave and unmarked days, using the calendar month for Monthly or blank, days through 15 or from 16 for Bimonthly, or a day, week or fortnight beginning on the effective date.
- Failed conditions contribute zero and do not publish an abbreviation, otherwise use formula rounded to row amount precision if enabled and present or numeric fixed amount and expose by abbreviation.

**Steps**

1. Without base or structure gross and cost are zero.
2. Otherwise simulate full attendance with period end as posting date, zero absence, unpaid leave and unmarked days, using the calendar month for Monthly or blank, days through 15 or from 16 for Bimonthly, or a day, week or fortnight beginning on the effective date.
3. Evaluate earnings, expose gross excluding statistical and excluded amounts, then deductions, employer contributions and regional adjustments in shared context.
4. Failed conditions contribute zero and do not publish an abbreviation, otherwise use formula rounded to row amount precision if enabled and present or numeric fixed amount and expose by abbreviation.
5. Annualize using Monthly 12, Fortnightly 26, Bimonthly 24, Weekly 52, Daily 365 or fallback 12.
6. Round annual gross and cost separately at their own precision.

**Refused when**

- Undefined names in formulas or conditions report missing fields.
- Invalid syntax causes a component syntax error.
- Other evaluation failures identify an invalid component formula or condition.

**Edge cases**

- Without base or structure gross and cost are zero.
- Otherwise simulate full attendance with period end as posting date, zero absence, unpaid leave and unmarked days, using the calendar month for Monthly or blank, days through 15 or from 16 for Bimonthly, or a day, week or fortnight beginning on the effective date.
- Failed conditions contribute zero and do not publish an abbreviation, otherwise use formula rounded to row amount precision if enabled and present or numeric fixed amount and expose by abbreviation.

**Formula**

Gross = payable earnings × periods. Cost = (gross per cycle + excluded nonstatistical earnings + nonstatistical employer contributions) × periods.

**Evidence** [employee_promotion.py L87–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L87-L94) `EmployeePromotion.get_revised_assignment`; [salary_structure_assignment.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L39-L45) `<module>`; [salary_structure_assignment.py L317–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L317-L350) `SalaryStructureAssignment.calculate_ctc_and_gross`; [salary_structure_assignment.py L352–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L383) `SalaryStructureAssignment._evaluate_all_components`; [salary_structure_assignment.py L386–392](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L386-L392) `SalaryStructureAssignment.apply_regional_ctc_components`; [salary_structure_assignment.py L438–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L438-L456) `SalaryStructureAssignment._get_component_eval_context`; [salary_structure_assignment.py L458–474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L458-L474) `SalaryStructureAssignment._get_full_cycle_dates`; [salary_structure_assignment.py L476–540](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L476-L540) `SalaryStructureAssignment._evaluate_component_table`; [payroll_entry.py L1625–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1625-L1634) `get_start_end_dates`

**Tests cited** `TestEmployeePromotion.test_revised_ctc_is_calculated_from_revised_base`, `TestEmployeePromotion.test_revised_ctc_uses_promoted_grade`

---

<a id="h-claims-lifecycle-110"></a>

### H-CLAIMS-LIFECYCLE-110 · Build salary breakdown

`calculation` · trigger `called-by:get_revised_salary` · applies to Employee Promotion · confidence high

Without an assignment return uncalculated zero cost and no rows. Otherwise return calculated cost with assignment currency rows for nonzero nonstatistical earnings, gross summary, nonzero nonstatistical employer contributions excluding regional omissions, total cost summary marked if contributions are hidden and take-home summary. Default omissions are empty. Return no rows when both earnings and contributions are empty. Divide annual gross and cost by periods before showing per-cycle figures.

**Conditions**

- Without an assignment return uncalculated zero cost and no rows.
- Otherwise return calculated cost with assignment currency rows for nonzero nonstatistical earnings, gross summary, nonzero nonstatistical employer contributions excluding regional omissions, total cost summary marked if contributions are hidden and take-home summary.
- Return no rows when both earnings and contributions are empty.
- Divide annual gross and cost by periods before showing per-cycle figures.

**Steps**

1. Without an assignment return uncalculated zero cost and no rows.
2. Otherwise return calculated cost with assignment currency rows for nonzero nonstatistical earnings, gross summary, nonzero nonstatistical employer contributions excluding regional omissions, total cost summary marked if contributions are hidden and take-home summary.
3. Default omissions are empty.
4. Return no rows when both earnings and contributions are empty.
5. Divide annual gross and cost by periods before showing per-cycle figures.

**Edge cases**

- Without an assignment return uncalculated zero cost and no rows.
- Otherwise return calculated cost with assignment currency rows for nonzero nonstatistical earnings, gross summary, nonzero nonstatistical employer contributions excluding regional omissions, total cost summary marked if contributions are hidden and take-home summary.
- Default omissions are empty.
- Return no rows when both earnings and contributions are empty.

**Formula**

Take-home = cycle gross − nonstatistical deductions included in totals. Yearly amount = cycle value × periods.

**Evidence** [employee_promotion.py L70–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L70-L82) `EmployeePromotion.get_revised_salary`; [utils.py L260–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L260-L309) `<module>`; [job_offer.py L287–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L287-L289) `get_components_left_out_of_offer`

**Tests cited** `TestEmployeePromotion.test_ctc_breakup_is_filled_from_revised_base`, `TestEmployeePromotion.test_ctc_breakup_is_empty_without_revised_base`

---

<a id="h-claims-lifecycle-111"></a>

### H-CLAIMS-LIFECYCLE-111 · Solve base for target cost

`calculation` · trigger `called-by:solve_revised_base` · applies to Employee Promotion · confidence high

For nonpositive numeric target return zeros. Round each tested base to two decimals before recalculating annual cost. Probe half and all of target divided by annual periods. For rising cost try positive-slope linear interpolation first, accepting a nonnegative rounded base within 0.01 of target, otherwise bisect. For flat or declining cost bisect first and if achieved cost differs from the high probe cost by at most 0.01 return the rounded low probe and its cost. Otherwise try interpolation between half the bisection result and that result, falling back to the latter.

**Conditions**

- Round each tested base to two decimals before recalculating annual cost.
- For rising cost try positive-slope linear interpolation first, accepting a nonnegative rounded base within 0.01 of target, otherwise bisect.
- For flat or declining cost bisect first and if achieved cost differs from the high probe cost by at most 0.01 return the rounded low probe and its cost.
- Otherwise try interpolation between half the bisection result and that result, falling back to the latter.

**Steps**

1. For nonpositive numeric target return zeros.
2. Round each tested base to two decimals before recalculating annual cost.
3. Probe half and all of target divided by annual periods.
4. For rising cost try positive-slope linear interpolation first, accepting a nonnegative rounded base within 0.01 of target, otherwise bisect.
5. For flat or declining cost bisect first and if achieved cost differs from the high probe cost by at most 0.01 return the rounded low probe and its cost.
6. Otherwise try interpolation between half the bisection result and that result, falling back to the latter.

**Edge cases**

- For rising cost try positive-slope linear interpolation first, accepting a nonnegative rounded base within 0.01 of target, otherwise bisect.
- Otherwise try interpolation between half the bisection result and that result, falling back to the latter.

**Formula**

Candidate = round(low base + (target − low cost) × (high base − low base) / (high cost − low cost), 2).

**Evidence** [employee_promotion.py L84–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L84-L85) `EmployeePromotion.solve_revised_base`; [utils.py L181–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L181-L257) `<module>`

**Tests cited** `TestEmployeePromotion.test_revised_base_is_solved_from_revised_ctc`, `TestEmployeePromotion.test_unreachable_revised_ctc_is_adjusted`

---

<a id="h-claims-lifecycle-112"></a>

### H-CLAIMS-LIFECYCLE-112 · Bracket a nonlinear salary

`calculation` · trigger `called-by:solve_revised_base` · applies to Employee Promotion · confidence high

Start at zero and a high of target per period or one. For up to 20 checks until high cost reaches target move low to high then double high. On exhaustion return rounded high and its cost. Otherwise take at most 60 midpoints while width exceeds 0.01, replacing low if midpoint cost is below target and high otherwise. Return high rounded to two places with recalculated cost.

**Conditions**

- For up to 20 checks until high cost reaches target move low to high then double high.
- Otherwise take at most 60 midpoints while width exceeds 0.01, replacing low if midpoint cost is below target and high otherwise.

**Steps**

1. Start at zero and a high of target per period or one.
2. For up to 20 checks until high cost reaches target move low to high then double high.
3. On exhaustion return rounded high and its cost.
4. Otherwise take at most 60 midpoints while width exceeds 0.01, replacing low if midpoint cost is below target and high otherwise.
5. Return high rounded to two places with recalculated cost.

**Edge cases**

- Start at zero and a high of target per period or one.
- Otherwise take at most 60 midpoints while width exceeds 0.01, replacing low if midpoint cost is below target and high otherwise.

**Formula**

Midpoint = (low + high) / 2.

**Evidence** [employee_promotion.py L84–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L84-L85) `EmployeePromotion.solve_revised_base`; [utils.py L181–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L181-L184) `<module>`; [utils.py L236–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L236-L257) `_bisect_base_for_ctc`

**Tests cited** `TestEmployeePromotion.test_unreachable_revised_ctc_is_adjusted`

---

<a id="h-claims-lifecycle-113"></a>

### H-CLAIMS-LIFECYCLE-113 · Authorize salary previews

`permission` · trigger `called-by:get_promotion_to_calculate` · applies to Employee Promotion · confidence high

Require promotion write permission, parse the supplied promotion forcing its type and require employee read rights. Resolve current salary and require read access to the resulting proposed structure and current assignment whenever present.

**Conditions**

- Resolve current salary and require read access to the resulting proposed structure and current assignment whenever present.

**Refused when**

- Deny preview without promotion write access.
- Deny access to an unreadable employee.
- Deny access to an unreadable structure.
- Deny access to an unreadable current assignment.

**Evidence** [employee_promotion.py L269–286](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L269-L286) `get_promotion_to_calculate`

**Tests cited** `TestEmployeePromotion.test_revised_salary_details_follow_unsaved_inputs`

---

<a id="h-claims-lifecycle-114"></a>

### H-CLAIMS-LIFECYCLE-114 · Preview proposed salary

`calculation` · trigger `api:hrms.hr.doctype.employee_promotion.employee_promotion.get_revised_salary_details` · applies to Employee Promotion · confidence high

Use the permission-checked unsaved promotion to return calculated flag, proposed cost and component rows. Without a revised assignment return false, zero and an empty list.

**Conditions**

- Without a revised assignment return false, zero and an empty list.

**Edge cases**

- Without a revised assignment return false, zero and an empty list.

**Formula**

Preview cost equals the simulated assignment cost when calculated and zero otherwise.

**Evidence** [employee_promotion.py L247–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L247-L249) `get_revised_salary_details`; [employee_promotion.py L70–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L70-L82) `EmployeePromotion.get_revised_salary`

**Tests cited** `TestEmployeePromotion.test_revised_salary_details_follow_unsaved_inputs`

---

<a id="h-claims-lifecycle-115"></a>

### H-CLAIMS-LIFECYCLE-115 · Preview target salary

`calculation` · trigger `api:hrms.hr.doctype.employee_promotion.employee_promotion.calculate_revised_base` · applies to Employee Promotion · confidence high

For an authorized unsaved promotion without structure or target cost return zero base and cost, empty components and no adjustment. Otherwise solve for base, recompute salary and return base, achieved cost and breakdown. Mark adjusted only if absolute difference from numeric target exceeds 0.01.

**Conditions**

- For an authorized unsaved promotion without structure or target cost return zero base and cost, empty components and no adjustment.
- Otherwise solve for base, recompute salary and return base, achieved cost and breakdown.
- Mark adjusted only if absolute difference from numeric target exceeds 0.01.

**Steps**

1. For an authorized unsaved promotion without structure or target cost return zero base and cost, empty components and no adjustment.
2. Otherwise solve for base, recompute salary and return base, achieved cost and breakdown.
3. Mark adjusted only if absolute difference from numeric target exceeds 0.01.

**Edge cases**

- For an authorized unsaved promotion without structure or target cost return zero base and cost, empty components and no adjustment.
- Otherwise solve for base, recompute salary and return base, achieved cost and breakdown.

**Formula**

Adjusted means the absolute difference between recalculated cost and requested cost exceeds 0.01.

**Evidence** [employee_promotion.py L252–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L252-L266) `calculate_revised_base`; [utils.py L182–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L182-L182) `<module>`

**Tests cited** `TestEmployeePromotion.test_revised_base_is_solved_from_revised_ctc`, `TestEmployeePromotion.test_unreachable_revised_ctc_is_adjusted`

---

<a id="h-claims-lifecycle-116"></a>

### H-CLAIMS-LIFECYCLE-116 · Promotion effective date

`validation` · trigger `before_submit` · applies to Employee Promotion · confidence high

Allow submission on the promotion date or later. Compare date values without time.

**Conditions**

- Compare date values without time.

**Refused when**

- For a future promotion deny submission until it takes effect.

**Evidence** [employee_promotion.py L119–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L119-L124) `EmployeePromotion.before_submit`

**Tests cited** `TestEmployeePromotion.test_submit_before_promotion_date`

---

<a id="h-claims-lifecycle-117"></a>

### H-CLAIMS-LIFECYCLE-117 · Apply promotion

`state` · trigger `on_submit` · applies to Employee Promotion · confidence high

Apply employee property and work history changes effective on promotion date, then replace employee cost only for a truthy revised cost and save. No assignment is created here.

**Conditions**

- Apply employee property and work history changes effective on promotion date, then replace employee cost only for a truthy revised cost and save.

**Edge cases**

- No assignment is created here.

**Evidence** [employee_promotion.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L145-L152) `EmployeePromotion.on_submit`

**Tests cited** `TestEmployeePromotion.test_employee_history`, `TestEmployeePromotion.test_submit_does_not_create_assignment`

---

<a id="h-claims-lifecycle-118"></a>

### H-CLAIMS-LIFECYCLE-118 · Expose linked assignment

`defaulting` · trigger `onload` · applies to Employee Promotion · confidence high

For saved promotions expose the first linked assignment name and document status below cancelled without explicit ordering or locking. For new promotions or absent matches expose null.

**Conditions**

- For saved promotions expose the first linked assignment name and document status below cancelled without explicit ordering or locking.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Evidence** [employee_promotion.py L154–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L154-L155) `EmployeePromotion.onload`; [employee_promotion.py L157–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L157-L161) `EmployeePromotion.get_salary_structure_assignment`; [salary_structure_assignment.py L574–587](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L574-L587) `get_promotion_assignments`

**Tests cited** `TestEmployeePromotion.test_form_knows_when_assignment_is_a_draft`, `TestEmployeePromotion.test_assignment_can_be_cancelled_on_its_own_and_created_again`

---

<a id="h-claims-lifecycle-119"></a>

### H-CLAIMS-LIFECYCLE-119 · Check assignment prerequisites

`validation` · trigger `called-by:make_salary_structure_assignment` · applies to Employee Promotion · confidence high

Before preparing an assignment require submitted promotion, structure and revised base, then absence of an existing linked assignment before checking effective dates.

**Conditions**

- Before preparing an assignment require submitted promotion, structure and revised base, then absence of an existing linked assignment before checking effective dates.

**Refused when**

- Without submission require submitting promotion first.
- For missing structure or false base require both salary inputs.
- For an existing link report that assignment as already created.

**Evidence** [employee_promotion.py L163–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L163-L176) `EmployeePromotion.validate_can_create_salary_structure_assignment`

**Tests cited** `TestEmployeePromotion.test_assignment_is_created_once`, `TestEmployeePromotion.test_no_assignment_without_revised_base`

---

<a id="h-claims-lifecycle-120"></a>

### H-CLAIMS-LIFECYCLE-120 · Block conflicting salary history

`validation` · trigger `called-by:validate_can_create_salary_structure_assignment` · applies to Employee Promotion · confidence high

Search this employee’s submitted assignments beginning on or after promotion ordered by start ascending. Only the first conflict is reported and earlier assignments pass.

**Conditions**

- Search this employee’s submitted assignments beginning on or after promotion ordered by start ascending.
- Only the first conflict is reported and earlier assignments pass.

**Refused when**

- If found identify the assignment and start date and require cancellation or a changed promotion date.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Evidence** [employee_promotion.py L126–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L126-L143) `EmployeePromotion.validate_no_assignment_from_promotion_date`; [employee_promotion.py L176–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L176-L176) `EmployeePromotion.validate_can_create_salary_structure_assignment`

**Tests cited** `TestEmployeePromotion.test_assignment_on_promotion_date_blocks_creation`, `TestEmployeePromotion.test_later_assignment_blocks_creation`

---
