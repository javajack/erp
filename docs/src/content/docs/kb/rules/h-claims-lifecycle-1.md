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

When a boarding document is validated and it carries an `amended_from` value, the system blanks the `task` link on every row of `activities`. The new tasks are then created when the amendment is submitted. A document that is not an amendment keeps its links.

**Conditions**

- The document is an amendment (`amended_from` is set).

**Evidence** [employee_boarding_controller.py L20–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L20-L24) `EmployeeBoardingController.validate`

---

<a id="h-claims-lifecycle-002"></a>

### H-CLAIMS-LIFECYCLE-002 · Start boarding project

`automation` · trigger `on_submit` · applies to Employee Onboarding, Employee Separation · confidence high

On submission the system inserts a Project, ignoring both the create permission and mandatory fields. The project name is the translated document type, then a spaced colon, then for Employee Onboarding the `job_applicant` (or `employee_name` when no applicant is set) and for any other boarding document the `employee`. The expected start date is `date_of_joining` for onboarding and `resignation_letter_date` for separation, and `department` and `company` are copied. The system then stores the link in `project`, sets `boarding_status` to Pending, reloads the document and generates the tasks.

**Conditions**

- The boarding document is being submitted.

**Steps**

1. Build the project name and insert the Project.
2. Write `project` and then `boarding_status` = Pending directly to the database.
3. Reload the document and generate tasks and assignments.

**Refused when**

- A project name is unique across projects, so submission fails when a Project with the same composed name already exists, for example a second separation of the same employee while the first one's project remains.

**Porting notes**

- Project creation, task creation and assignment run inside the submit transaction, so any later refusal rolls the Project back together with the submission.

**Evidence** [employee_boarding_controller.py L26–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L26-L49) `EmployeeBoardingController.on_submit`; [project.json L104–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L104-L110) `<module>`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-003"></a>

### H-CLAIMS-LIFECYCLE-003 · Build missing project tasks

`automation` · trigger `on_submit` · applies to Employee Onboarding, Employee Separation · confidence high

Task generation first resolves the holiday list, even when every activity already has a task. It then walks `activities` and skips each row whose `task` is already set. For every other row it inserts a Task, ignoring permissions, with the project, a subject made of the `activity_name`, a spaced colon and the document's `employee_name`, the row's `description` and `task_weight`, the document's `department` and `company`, and the calculated expected start and end dates. The new task name is written straight to the row's `task`.

**Conditions**

- The caller is submission or a save after submission of a boarding document.

**Edge cases**

- A refusal from the holiday list lookup stops the save even when there is no task left to create.

**Evidence** [employee_boarding_controller.py L51–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L51-L74) `EmployeeBoardingController.create_task_and_notify_user`; [employee_boarding_controller.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L46-L49) `EmployeeBoardingController.on_submit`; [employee_onboarding.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L53-L54) `EmployeeOnboarding.on_submit`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [employee_separation.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L12-L13) `EmployeeSeparation.on_submit`; [employee_separation.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L15-L16) `EmployeeSeparation.on_update_after_submit`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`, `TestEmployeeSeparation.test_employee_separation`

---

<a id="h-claims-lifecycle-004"></a>

### H-CLAIMS-LIFECYCLE-004 · Assign task participants

`automation` · trigger `called-by:create_task_and_notify_user` · applies to Employee Onboarding, Employee Separation · confidence high

For each newly created task the recipient list starts with the row's `user`, if any, with no check that the user is enabled. When the row has a `role`, the system appends every enabled User holding that role, removes duplicates, and then removes Administrator from the combined list. Administrator is removed only on this role path, so a row that names Administrator in `user` and has no `role` still assigns Administrator. The system then creates one assignment per recipient on the Task, using the task description or, if blank, its subject. An empty list creates no assignment.

**Conditions**

- A Task has just been generated for the activity row.

**Steps**

1. Start with the explicit `user`.
2. If `role` is set, add the enabled holders of the role (Has Role records of parent type User), deduplicate and drop Administrator.
3. Assign the task to each recipient in turn.

**Edge cases**

- The boarding document passes `notify_users_by_email` to the assignment call as a notify argument, but the assignment service does not read it (see [H-CLAIMS-LIFECYCLE-617](/kb/rules/h-claims-lifecycle-6/#h-claims-lifecycle-617)).

**Evidence** [employee_boarding_controller.py L76–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L76-L100) `EmployeeBoardingController.create_task_and_notify_user`; [employee_boarding_controller.py L132–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L132-L141) `EmployeeBoardingController.assign_task_to_users`; [employee_boarding_controller.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L46-L49) `EmployeeBoardingController.on_submit`; [employee_onboarding.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L53-L54) `EmployeeOnboarding.on_submit`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [employee_separation.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L12-L13) `EmployeeSeparation.on_submit`; [employee_separation.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L15-L16) `EmployeeSeparation.on_update_after_submit`

---

<a id="h-claims-lifecycle-005"></a>

### H-CLAIMS-LIFECYCLE-005 · Resolve boarding calendar

`defaulting` · trigger `called-by:create_task_and_notify_user` · applies to Employee Onboarding, Employee Separation · confidence high

The holiday list used to shift task dates depends on the document. Employee Separation, and Employee Onboarding with an `employee`, ask for the employee's holiday list as of `boarding_begins_on`; this HR application overrides that lookup. The override reads submitted Holiday List Assignment records of the employee and of the employee's company, ordered by `from_date`. It takes the last employee assignment starting on or before that date, else the last such company assignment, else the earliest employee assignment, else the earliest company assignment. Onboarding without an `employee` uses the document's own `holiday_list`.

**Conditions**

- Task generation is running.

**Steps**

1. Latest employee assignment starting on or before `boarding_begins_on`.
2. Otherwise latest company assignment starting on or before that date.
3. Otherwise the earliest employee assignment, then the earliest company assignment.

**Refused when**

- The save is refused when an employee lookup finds no assignment for either the employee or the company.
- The save is refused when an onboarding has neither an `employee` nor a `holiday_list`.

**Evidence** [employee_boarding_controller.py L102–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L102-L112) `EmployeeBoardingController.get_holiday_list`; [employee.py L427–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L427-L431) `get_holiday_list_for_employee`; [hooks.py L416–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L416-L416) `<module>`; [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L260–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L260-L278) `get_holiday_list_for_employee`; [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`; [employee_boarding_controller.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L46-L49) `EmployeeBoardingController.on_submit`; [employee_onboarding.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L53-L54) `EmployeeOnboarding.on_submit`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [employee_separation.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L12-L13) `EmployeeSeparation.on_submit`; [employee_separation.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L15-L16) `EmployeeSeparation.on_update_after_submit`

---

<a id="h-claims-lifecycle-006"></a>

### H-CLAIMS-LIFECYCLE-006 · Schedule activity dates independently

`calculation` · trigger `called-by:create_task_and_notify_user` · applies to Employee Onboarding, Employee Separation · confidence high

When a row's `begin_on` is empty in memory, the task gets no start and no end date. Otherwise the start date is `boarding_begins_on` plus `begin_on` calendar days. When `duration` is also present, the end date is `boarding_begins_on` plus `begin_on` plus `duration` days, counted from the unshifted origin. Each date is then moved forward one day at a time while the holiday list has a full-day holiday on it; half-day holidays do not move a date. Both Int columns are stored as 0 when left blank and submission reloads the document first, so at submission a blank `begin_on` or `duration` counts as zero days.

**Conditions**

- Task generation is running for a row without a task.

**Edge cases**

- The end date is not measured from the shifted start date, so a start moved past holidays can land on the same day as the end date.
- On a save after submission, a newly added row whose `begin_on` was never filled can still be empty in memory and then gets a task without dates.

**Porting notes**

- The distinction between an empty and a zero offset depends on whether the row was reloaded from the database.

**Formula**

start = first non-holiday on or after (boarding_begins_on + begin_on); end = first non-holiday on or after (boarding_begins_on + begin_on + duration)

**Evidence** [employee_boarding_controller.py L114–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L114-L125) `EmployeeBoardingController.get_task_dates`; [employee_boarding_controller.py L127–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L127-L130) `EmployeeBoardingController.update_if_holiday`; [holiday_list.py L207–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L207-L218) `is_holiday`; [employee_boarding_controller.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L46-L49) `EmployeeBoardingController.on_submit`; [employee_onboarding.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L53-L54) `EmployeeOnboarding.on_submit`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [employee_separation.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L12-L13) `EmployeeSeparation.on_submit`; [employee_separation.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L15-L16) `EmployeeSeparation.on_update_after_submit`; [schema.py L183–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/schema.py#L183-L183) `<module>`; [document.py L2675–2676](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2675-L2676) `Document.get_valid_dict`; [employee_boarding_controller.py L48–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L48-L49) `EmployeeBoardingController.on_submit`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-007"></a>

### H-CLAIMS-LIFECYCLE-007 · Remove project on cancellation

`state` · trigger `on_cancel` · applies to Employee Onboarding, Employee Separation · confidence high

Cancelling a boarding document deletes every Task whose `project` is the document's project, including tasks that no activity row points to, and then deletes the Project. Both deletions skip the link check but not the permission check, so the cancelling user needs delete rights on Task and Project. The system then blanks `project` on the document and `task` on every activity row and shows an alert naming the deleted project. `boarding_status` keeps its last value.

**Conditions**

- The boarding document is being cancelled.

**Steps**

1. Delete each Task of the project.
2. Delete the Project.
3. Blank `project` and each row's `task`, then alert.

**Refused when**

- Cancellation fails when the user may not delete a task or the project.
- Cancellation fails when a task still has child tasks at the moment it is deleted.

**Porting notes**

- The task query filters only by the stored project value. A re-implementation should skip it when that value is blank, so that unrelated unlinked tasks cannot match.

**Open questions**

- The code does not guard a blank `project` before querying tasks, and it fixes no order between parent and child tasks.

**Evidence** [employee_boarding_controller.py L143–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L143-L155) `EmployeeBoardingController.on_cancel`; [delete_doc.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L178-L193) `delete_doc`; [task.py L581–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L581-L583) `Task.on_trash`; [employee_boarding_controller.py L46–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L46-L47) `EmployeeBoardingController.on_submit`

**Tests cited** `TestEmployeeSeparation.test_employee_separation`

---

<a id="h-claims-lifecycle-008"></a>

### H-CLAIMS-LIFECYCLE-008 · Read template activities

`permission` · trigger `api:hrms.controllers.employee_boarding_controller.get_onboarding_details` · applies to Employee Onboarding, Employee Separation · confidence high

The activity lookup requires read permission on the supplied parent type and name. It does not restrict `parenttype` to the two boarding templates: any document type and name the caller may read is accepted. It returns the Employee Boarding Activity rows stored under that parent, ordered by `idx`, with `activity_name`, `role`, `user`, `required_for_employee_creation`, `description`, `task_weight`, `begin_on` and `duration`. Task links are not returned, and the list is empty when there are no rows.

**Conditions**

- The caller has read permission for the specified parent.

**Refused when**

- The lookup is refused without read permission on the given parent.

**Evidence** [employee_boarding_controller.py L158–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L158-L175) `get_onboarding_details`

---

<a id="h-claims-lifecycle-009"></a>

### H-CLAIMS-LIFECYCLE-009 · Propagate project progress

`state` · trigger `validate` · applies to Project, Task, Employee Onboarding, Employee Separation · confidence high

Whenever a Project is validated, and whenever a Task linked to a project is updated, the system looks for an Employee Onboarding and an Employee Separation whose `project` is that project, with no filter on document status. The new status is In Process when `percent_complete` is above 0 and below 100, Completed when it equals 100, and Pending otherwise. It is written directly to `boarding_status` of the onboarding if one is found, otherwise of the separation. A project linked to neither is ignored. The Task path is skipped when the task has no project or carries the `from_project` flag.

**Conditions**

- A Project is validated, or a Task is updated with a project link and without `from_project`.

**Edge cases**

- A project at 0 percent reads Pending even if tasks are being worked on.
- Deleting a task recalculates the project without running project validation, so it does not change `boarding_status`.

**Porting notes**

- On a task update the project's percentage is recalculated by the Task itself before this hook reads it.

**Evidence** [employee_boarding_controller.py L178–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L178-L194) `update_employee_boarding_status`; [employee_boarding_controller.py L197–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L197-L199) `update_task`; [hooks.py L234–235](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L234-L235) `<module>`; [task.py L424–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L424-L426) `Task.update_project`; [project.py L266–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L266-L270) `Project.update_project`

**Tests cited** `TestEmployeeSeparation.test_employee_separation`, `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-010"></a>

### H-CLAIMS-LIFECYCLE-010 · Weekly holiday horizon

`automation` · trigger `scheduler:weekly` · applies to Employee · confidence high

The weekly job sends holiday reminders only when HR Settings `send_holiday_reminders` is on and `frequency` is Weekly. The window runs from today to today plus 7 days, both dates included. Otherwise the job does nothing.

**Conditions**

- `send_holiday_reminders` is on and `frequency` = Weekly.

**Settings**

- HR Settings `send_holiday_reminders` (default on) switches holiday reminders.
- HR Settings `frequency` (default Weekly, options Weekly or Monthly) chooses which scheduled job acts.

**Edge cases**

- The window holds eight calendar dates, so the last day of one weekly run is the first day of the next.

**Evidence** [employee_reminders.py L18–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L18-L24) `send_reminders_in_advance_weekly`; [employee_reminders.py L36–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L36-L48) `send_advance_holiday_reminders`; [hooks.py L284–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L284-L284) `<module>`; [hr_settings.json L157–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L157-L177) `<module>`

---

<a id="h-claims-lifecycle-011"></a>

### H-CLAIMS-LIFECYCLE-011 · Monthly holiday horizon

`automation` · trigger `scheduler:monthly` · applies to Employee · confidence high

The monthly job sends holiday reminders only when HR Settings `send_holiday_reminders` is on and `frequency` is Monthly. The window runs from today to today plus one calendar month, both dates included. Otherwise the job does nothing. The shared sender returns without action for any frequency other than Weekly or Monthly.

**Conditions**

- `send_holiday_reminders` is on and `frequency` = Monthly.

**Settings**

- HR Settings `send_holiday_reminders` (default on) and `frequency` (default Weekly) must be set to on and Monthly.

**Edge cases**

- The window is measured from the day the job runs, not from calendar month boundaries.

**Evidence** [employee_reminders.py L27–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L27-L33) `send_reminders_in_advance_monthly`; [employee_reminders.py L36–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L36-L48) `send_advance_holiday_reminders`; [hooks.py L285–285](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L285-L285) `<module>`; [hr_settings.json L157–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L157-L177) `<module>`

---

<a id="h-claims-lifecycle-012"></a>

### H-CLAIMS-LIFECYCLE-012 · Select upcoming holidays

`automation` · trigger `called-by:send_advance_holiday_reminders` · applies to Employee · confidence high

For every Employee with status Active, the system works out which holiday list applies on each date of the window from submitted Holiday List Assignment records. Each assignment lasts until the day before the next one starts. Employee assignments take priority and company assignments fill the gaps. A date before every applicable start falls back to the earliest employee assignment, then the earliest company one. The holidays of the applicable list in each date range are returned in date order, excluding weekly offs (`weekly_off` must be 0) and including half-day holidays. An employee with no assignment gets an empty result and no error.

**Conditions**

- The weekly or monthly sender is running.

**Steps**

1. Read Active employees.
2. Split the window into date ranges, one per applicable holiday list, merging adjacent ranges of the same list.
3. Collect the non-weekly-off holidays inside each range and pass them to delivery.

**Evidence** [employee_reminders.py L50–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L50-L56) `send_advance_holiday_reminders`; [utils.py L748–764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L748-L764) `get_holidays_for_employee`; [holiday_list.py L60–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L60-L64) `get_holidays_in_ranges`; [holiday_list.py L67–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L117) `get_holidays_in_ranges_map`; [holiday_list.py L120–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L120-L134) `get_holiday_list_ranges_for_employee`; [holiday_list.py L137–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L137-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L179–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L257) `<module>`; [holiday_list.py L309–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L339) `build_effective_date_ranges_for_holiday_assignments`; [holiday_list.py L342–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L342-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`

---

<a id="h-claims-lifecycle-013"></a>

### H-CLAIMS-LIFECYCLE-013 · Deliver holiday lists

`automation` · trigger `called-by:send_advance_holiday_reminders` · applies to Employee · confidence high

Delivery is skipped when the employee has no holidays in the window. Otherwise one mail using the `holiday_reminder` template goes to the employee's `user_id`, or else `personal_email`, or else `company_email`. It carries the employee's first name, the holiday rows and the frequency with its last two letters removed. The header says Holidays this Month for Monthly and Holidays this Week otherwise. The sender is HR Settings `sender_email`.

**Conditions**

- The employee has at least one holiday in the window.

**Settings**

- HR Settings `sender_email` is filled from the chosen `sender` email account and is used as the sender; `frequency` is read again for the wording.

**Edge cases**

- An employee with none of the three addresses is not filtered out before the mail call.
- The employees are processed in one loop with no per-employee error handling, so an error raised for one employee stops the reminders for those that follow.

**Evidence** [employee_reminders.py L59–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L59-L83) `send_holidays_reminder_in_advance`; [employee_reminders.py L283–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L283-L284) `get_sender_email`; [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`; [hr_settings.json L250–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L250-L258) `<module>`

---

<a id="h-claims-lifecycle-014"></a>

### H-CLAIMS-LIFECYCLE-014 · Select anniversary cohorts

`automation` · trigger `scheduler:daily` · applies to Employee · confidence high

Celebrants for today are Active employees whose event date has today's day and month and a year earlier than the current year. The event date is `date_of_birth` for birthdays and `date_of_joining` for work anniversaries; any other event type returns nothing. They are grouped by company, keeping personal and company email, user, name, image and joining date. There is no ordering or limit.

**Conditions**

- Called by the daily birthday or work anniversary job after its switch check.

**Edge cases**

- People whose event date is a leap day are selected only in leap years.
- An event dated in the current year, such as a joining today, is excluded.

**Evidence** [employee_reminders.py L147–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L147-L149) `get_employees_who_are_born_today`; [employee_reminders.py L152–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L152-L195) `get_employees_having_an_event_today`; [employee_reminders.py L201–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L201-L208) `send_work_anniversary_reminders`; [hooks.py L271–273](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L271-L273) `<module>`

---

<a id="h-claims-lifecycle-015"></a>

### H-CLAIMS-LIFECYCLE-015 · Send birthday greetings

`automation` · trigger `scheduler:daily` · applies to Employee · confidence high

The daily birthday job runs only when HR Settings `send_birthday_reminders` is on. For each company with birthdays today it mails a `birthday_reminder` to the distinct non-empty addresses of that company's Active employees (`user_id`, else `company_email`, else `personal_email`), minus the celebrants' addresses (`user_id`, else `personal_email`, else `company_email`). The text names the single celebrant, or all names separated by commas with an ampersand before the last. When two or more share the day, each celebrant also gets the same kind of mail naming only the others, sent to `user_id`, else `personal_email`, else `company_email`.

**Conditions**

- `send_birthday_reminders` is on and the company has at least one birthday today.

**Settings**

- HR Settings `send_birthday_reminders` (default on) and `sender_email`.

**Edge cases**

- The two address orders differ: a celebrant without `user_id` who has both a company and a personal email is listed for the team by `company_email` but excluded by `personal_email`, so that person also receives the team mail.
- No guard skips a mail whose recipient list or address is empty.

**Evidence** [employee_reminders.py L89–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L89-L113) `send_birthday_reminders`; [employee_reminders.py L116–129](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L116-L129) `get_birthday_reminder_text_and_message`; [employee_reminders.py L132–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L132-L144) `send_birthday_reminder`; [employee_reminders.py L283–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L283-L284) `get_sender_email`; [hooks.py L272–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L272-L272) `<module>`; [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`; [employee.py L536–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L536-L551) `get_all_employee_emails`; [hr_settings.json L178–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L178-L183) `<module>`

---

<a id="h-claims-lifecycle-016"></a>

### H-CLAIMS-LIFECYCLE-016 · Send service anniversary mail

`automation` · trigger `scheduler:daily` · applies to Employee · confidence high

The daily anniversary job runs only when HR Settings `send_work_anniversary_reminders` is on. For each company with anniversaries today it mails an `anniversary_reminder` to the distinct non-empty addresses of that company's Active employees (`user_id`, else `company_email`, else `personal_email`), minus the celebrants' addresses (`user_id`, else `personal_email`, else `company_email`). When two or more share the day, each celebrant also gets a mail about the others only, sent to `user_id`, else `personal_email`, else `company_email`. The wording of the service text follows [H-CLAIMS-LIFECYCLE-017](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-017).

**Conditions**

- `send_work_anniversary_reminders` is on and the company has at least one anniversary today.

**Settings**

- HR Settings `send_work_anniversary_reminders` (default on) and `sender_email`.

**Edge cases**

- The two address orders differ: a celebrant without `user_id` who has both a company and a personal email is listed for the team by `company_email` but excluded by `personal_email`, so that person also receives the team mail.
- No guard skips a mail whose recipient list or address is empty.

**Evidence** [employee_reminders.py L201–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L201-L228) `send_work_anniversary_reminders`; [employee_reminders.py L262–280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L262-L280) `send_work_anniversary_reminder`; [employee_reminders.py L283–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L283-L284) `get_sender_email`; [hooks.py L273–273](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L273-L273) `<module>`; [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`; [employee.py L536–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L536-L551) `get_all_employee_emails`; [hr_settings.json L163–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L163-L168) `<module>`

---

<a id="h-claims-lifecycle-017"></a>

### H-CLAIMS-LIFECYCLE-017 · Describe completed service

`calculation` · trigger `called-by:send_work_anniversary_reminders` · applies to Employee · confidence high

Completed years are the current calendar year minus the joining year. For one celebrant the text gives the name and years. For several, names are grouped by number of years in the order first encountered, each group is phrased as names completed N years, and names and groups are joined with commas and a final ampersand. The word year is singular only when the count is 1.

**Conditions**

- An anniversary mail is being composed.

**Formula**

completed years = current year - year of date_of_joining

**Evidence** [employee_reminders.py L231–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L231-L255) `get_work_anniversary_reminder_text`; [employee_reminders.py L258–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_reminders.py#L258-L259) `get_year_label`

---

<a id="h-claims-lifecycle-018"></a>

### H-CLAIMS-LIFECYCLE-018 · Check employee first

`validation` · trigger `validate` · applies to Asset Request, Bank Details Change Request · confidence high

Validation of an Asset Request or a Bank Details Change Request first refuses an `employee` whose status is Inactive. Any other status passes, and nothing is checked when no employee is given. The decision checks run next, followed by the custody checks for a Return asset request or the duplicate-request check for a bank request.

**Conditions**

- `employee` is set and that Employee has status Inactive.

**Refused when**

- The save is refused because transactions cannot be created for an inactive employee; the message links the employee.

**Evidence** [asset_request.py L40–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L40-L44) `AssetRequest.validate`; [bank_details_change_request.py L36–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L36-L39) `BankDetailsChangeRequest.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-claims-lifecycle-019"></a>

### H-CLAIMS-LIFECYCLE-019 · Reserve cancellation for discard

`state` · trigger `validate` · applies to Asset Request, Bank Details Change Request · confidence high

A user cannot save either request with `status` set to Cancelled; the message asks for Open or for discarding the request. Discarding a draft request writes `status` = Cancelled directly, and the record is kept.

**Conditions**

- The request is validated with `status` Cancelled, or a draft is discarded.

**Refused when**

- An asset request saved with status Cancelled is refused.
- A bank details request saved with status Cancelled is refused.

**Evidence** [asset_request.py L46–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L46-L49) `AssetRequest.validate_status_change`; [asset_request.py L98–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L98-L99) `AssetRequest.on_discard`; [bank_details_change_request.py L41–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L41-L44) `BankDetailsChangeRequest.validate_status_change`; [bank_details_change_request.py L85–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L85-L86) `BankDetailsChangeRequest.on_discard`

**Tests cited** `TestBankDetailsChangeRequest.test_discarded_request_is_closed`

---

<a id="h-claims-lifecycle-020"></a>

### H-CLAIMS-LIFECYCLE-020 · Explain a rejection

`validation` · trigger `validate` · applies to Asset Request, Bank Details Change Request · confidence high

A request with `status` Rejected needs a `rejection_reason` that contains something other than white space.

**Conditions**

- `status` is Rejected.

**Refused when**

- A rejected asset request without a reason is refused, naming the employee.
- A rejected bank details request without a reason is refused, naming the employee.

**Evidence** [asset_request.py L50–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L50-L56) `AssetRequest.validate_status_change`; [bank_details_change_request.py L45–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L45-L51) `BankDetailsChangeRequest.validate_status_change`

**Tests cited** `TestAssetRequest.test_employee_is_told_why_their_request_was_rejected`, `TestBankDetailsChangeRequest.test_rejection_leaves_the_employee`

---

<a id="h-claims-lifecycle-021"></a>

### H-CLAIMS-LIFECYCLE-021 · Restrict decisions

`permission` · trigger `validate` · applies to Asset Request, Bank Details Change Request · confidence high

Saving or submitting either request with `status` Approved or Rejected requires the current user to have submit permission on that request. An Open request needs no such permission, so an employee can raise and edit it but cannot decide it.

**Conditions**

- `status` is Approved or Rejected during validation.

**Refused when**

- An asset decision by a user without submit permission is refused as a permission error.
- A bank details decision by a user without submit permission is refused as a permission error.

**Evidence** [asset_request.py L57–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L57-L60) `AssetRequest.validate_status_change`; [bank_details_change_request.py L52–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L52-L57) `BankDetailsChangeRequest.validate_status_change`

**Tests cited** `TestAssetRequest.test_employee_cannot_approve_their_own_request`, `TestBankDetailsChangeRequest.test_employee_cannot_approve_their_own_request`

---

<a id="h-claims-lifecycle-022"></a>

### H-CLAIMS-LIFECYCLE-022 · Require a decision

`validation` · trigger `on_submit` · applies to Asset Request, Bank Details Change Request · confidence high

Either request can be submitted only when `status` is Approved or Rejected. An approved bank details request then updates the Employee ([H-CLAIMS-LIFECYCLE-029](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-029)); a rejected one changes nothing. Submitting an asset request changes no other record.

**Conditions**

- The request is being submitted.

**Refused when**

- Submitting an undecided asset request is refused.
- Submitting an undecided bank details request is refused.

**Evidence** [asset_request.py L101–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L101-L103) `AssetRequest.on_submit`; [bank_details_change_request.py L88–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L88-L92) `BankDetailsChangeRequest.on_submit`

**Tests cited** `TestBankDetailsChangeRequest.test_approval_updates_the_employee`, `TestBankDetailsChangeRequest.test_rejection_leaves_the_employee`, `TestBankDetailsChangeRequest.test_open_request_cannot_be_submitted`

---

<a id="h-claims-lifecycle-023"></a>

### H-CLAIMS-LIFECYCLE-023 · Notify permitted reviewers

`automation` · trigger `after_insert` · applies to Asset Request, Bank Details Change Request · confidence high

After a new request is inserted, the enabled users holding HR User or HR Manager, excluding Administrator, are collected once each and kept only if they may read that request. If any remain, an Alert notification from the record owner is queued for their email addresses, linked to the request. The subject names the employee. The body shows the reason (a dash when blank) and, for an asset Issue, the `asset_category`; for a Return, the `asset_name` or else `asset`; for a bank request, the new `bank_name` or a dash. Names and values are HTML-escaped.

**Conditions**

- A request has just been inserted.

**Edge cases**

- When no HR user may read the request, nothing is queued.

**Evidence** [asset_request.py L87–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L87-L96) `AssetRequest.after_insert`; [bank_details_change_request.py L77–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L77-L83) `BankDetailsChangeRequest.after_insert`; [utils.py L1133–1157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1133-L1157) `notify_hr`; [user.py L465–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L465-L481) `get_users_with_role`

**Tests cited** `TestBankDetailsChangeRequest.test_hr_hears_only_of_requests_they_may_see`

---

<a id="h-claims-lifecycle-024"></a>

### H-CLAIMS-LIFECYCLE-024 · Check current custody

`validation` · trigger `validate` · applies to Asset Request · confidence high

For an asset request of type Return, the `custodian` stored on the Asset must equal the requesting `employee`. Issue requests skip this check.

**Conditions**

- `request_type` is Return.

**Refused when**

- The save is refused when the employee is not the custodian of the asset.

**Evidence** [asset_request.py L43–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L43-L44) `AssetRequest.validate`; [asset_request.py L62–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L62-L69) `AssetRequest.validate_return`

**Tests cited** `TestAssetRequest.test_return_needs_the_asset_held`

---

<a id="h-claims-lifecycle-025"></a>

### H-CLAIMS-LIFECYCLE-025 · Exclude concurrent draft returns

`validation` · trigger `validate` · applies to Asset Request · confidence high

For an asset request of type Return, the save is refused when another draft Return request (document status 0) exists for the same `asset`. The current record is excluded. The requester and the other request's `status` do not matter.

**Conditions**

- `request_type` is Return.

**Refused when**

- The save is refused while another draft return request exists for the asset; the message links it.

**Edge cases**

- Submitted and discarded requests do not block a new return.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Evidence** [asset_request.py L43–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L43-L44) `AssetRequest.validate`; [asset_request.py L70–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L70-L85) `AssetRequest.validate_return`

**Tests cited** `TestAssetRequest.test_one_open_return_per_asset`

---

<a id="h-claims-lifecycle-026"></a>

### H-CLAIMS-LIFECYCLE-026 · Navigate asset fulfilment

`integration` · trigger `client` · applies to Asset Request · confidence high

Loading an asset request looks up one Asset Movement that references it and is not cancelled (`docstatus` not 2). On the form, only a submitted Approved request shows an Asset Movement button: it opens that movement when there is one, and otherwise starts the mapping of [H-CLAIMS-LIFECYCLE-027](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-027) under a Create group.

**Conditions**

- The form is open on a submitted request with `status` Approved.

**Evidence** [asset_request.py L37–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L37-L38) `AssetRequest.onload`; [asset_request.py L105–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L105-L110) `AssetRequest.get_asset_movement`; [asset_request.js L4–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.js#L4-L25) `<module>`

---

<a id="h-claims-lifecycle-027"></a>

### H-CLAIMS-LIFECYCLE-027 · Prepare an asset movement

`integration` · trigger `api:hrms.hr.doctype.asset_request.asset_request.make_asset_movement` · applies to Asset Request · confidence high

A movement can be prepared only from a submitted Approved asset request. The new, unsaved Asset Movement takes the request's `company`, the current date and time, a reference to the request, and `purpose` Issue for an Issue request or Receipt for a Return. For Issue one asset row is added with only the destination employee, leaving the asset to be chosen. For Return one row is added with the requested `asset` and the employee as source. Mapping and permission rules are those of [H-CLAIMS-LIFECYCLE-576](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-576) to [H-CLAIMS-LIFECYCLE-578](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-578).

**Conditions**

- The request has `docstatus` 1 and `status` Approved.

**Refused when**

- The mapping is refused when the request is not submitted or not approved.
- The mapping is refused when the user cannot read the request or cannot create an Asset Movement.

**Edge cases**

- The server does not check for an existing movement, so calling the method again prepares another one.
- Submitting the movement writes nothing back to the request.

**Evidence** [asset_request.py L113–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L113-L140) `make_asset_movement`; [asset_request.py L118–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/asset_request/asset_request.py#L118-L140) `make_asset_movement.set_missing_values`; [mapper.py L92–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L105) `get_mapped_doc`; [mapper.py L166–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L166-L175) `get_mapped_doc`

**Tests cited** `TestAssetRequest.test_issue_request_maps_to_an_issue_movement`, `TestAssetRequest.test_return_request_maps_to_a_receipt_movement`, `TestAssetRequest.test_only_an_approved_request_maps_to_a_movement`

---

<a id="h-claims-lifecycle-028"></a>

### H-CLAIMS-LIFECYCLE-028 · One bank draft per employee

`validation` · trigger `validate` · applies to Bank Details Change Request · confidence high

A bank details change request cannot be saved while another draft request (document status 0) exists for the same `employee`. The current record is excluded, and the other draft's `status` does not matter.

**Conditions**

- A bank details change request is being validated.

**Refused when**

- The save is refused while another draft request exists for the employee; the message links it.

**Edge cases**

- Submitted and discarded requests do not block a new one.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Evidence** [bank_details_change_request.py L36–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L36-L39) `BankDetailsChangeRequest.validate`; [bank_details_change_request.py L59–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/bank_details_change_request/bank_details_change_request.py#L59-L75) `BankDetailsChangeRequest.validate_open_request`

**Tests cited** `TestBankDetailsChangeRequest.test_one_open_request_per_employee`, `TestBankDetailsChangeRequest.test_discarded_request_is_closed`

---

<a id="h-claims-lifecycle-029"></a>

### H-CLAIMS-LIFECYCLE-029 · Apply salary account and optional IFSC

`state` · trigger `on_submit` · applies to Bank Details Change Request · confidence high

Submitting an Approved bank details change request loads the Employee, sets `salary_mode` to Bank and overwrites `bank_name`, `bank_ac_no` and `iban` with the request's values, so an empty `iban` clears the stored one. `ifsc_code` is copied only when the Employee definition has that field (added by the India regional setup). The Employee is saved as the approving user, with that user's ordinary permissions, and the change appears in the Employee's version history.

**Conditions**

- The request is being submitted with `status` Approved.

**Refused when**

- Submission fails when the approver is not permitted to save that Employee.

**Edge cases**

- There is no cancel handler, so cancelling a submitted approval does not restore the previous bank details.

**Porting notes**

- The Employee update runs inside the submit transaction; a failing Employee save rolls back the approval.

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

Validating an Employee Advance refuses an inactive employee, then checks in order that the advance amount is positive, that the advance account currency matches and that the advance account is a receivable. It then sets `paid_amount`, `base_paid_amount`, `claimed_amount` and `return_amount` to zero and recomputes `status` and then `pending_amount` in memory.

**Conditions**

- The advance is being validated, which includes saving a draft and submitting.

**Steps**

1. Check the employee, amount, currency and account type.
2. Zero the four settlement amounts.
3. Set status, then pending amount.

**Refused when**

- The save is refused when the employee is inactive.

**Evidence** [employee_advance.py L23–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L23-L30) `EmployeeAdvance.validate`; [employee_advance.py L83–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L83-L84) `EmployeeAdvance.reset_settlement_amounts`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

**Tests cited** `TestEmployeeAdvance.test_advance_amount_must_be_greater_than_zero`

---

<a id="h-claims-lifecycle-033"></a>

### H-CLAIMS-LIFECYCLE-033 · Positive request

`validation` · trigger `validate` · applies to Employee Advance · confidence high

`advance_amount` must be greater than zero after numeric conversion; a missing or unreadable value counts as zero and is refused.

**Conditions**

- The advance is being validated.

**Refused when**

- The save is refused when the advance amount is zero or negative.

**Evidence** [employee_advance.py L79–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L79-L81) `EmployeeAdvance.validate_advance_amount`

**Tests cited** `TestEmployeeAdvance.test_advance_amount_must_be_greater_than_zero`

---

<a id="h-claims-lifecycle-034"></a>

### H-CLAIMS-LIFECYCLE-034 · Match advance currency

`validation` · trigger `validate` · applies to Employee Advance · confidence high

When both `currency` and `advance_account` are set, the advance currency must equal the account's `account_currency`. No conversion is attempted.

**Conditions**

- Both the currency and the account are set.

**Refused when**

- The save is refused when the account currency differs from the advance currency.

**Evidence** [employee_advance.py L98–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L98-L106) `EmployeeAdvance.validate_advance_account_currency`

**Tests cited** `TestEmployeeAdvance.test_employee_advance_when_different_account_currency`

---

<a id="h-claims-lifecycle-035"></a>

### H-CLAIMS-LIFECYCLE-035 · Require a receivable

`validation` · trigger `validate` · applies to Employee Advance · confidence high

A set `advance_account` must have account type Receivable. A blank account is not checked at validation.

**Conditions**

- `advance_account` is set.

**Refused when**

- The save is refused when the account type is blank or not Receivable.

**Evidence** [employee_advance.py L86–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L86-L96) `EmployeeAdvance.validate_advance_account_type`

**Tests cited** `TestExpenseClaim.test_advance_with_non_receivable_account`

---

<a id="h-claims-lifecycle-036"></a>

### H-CLAIMS-LIFECYCLE-036 · Default missing account

`defaulting` · trigger `before_submit` · applies to Employee Advance · confidence high

At submission an explicit `advance_account` is kept. When it is blank and the advance is in the company currency, the Company's `default_employee_advance_account` is copied to it. That default is assigned after validation, so its account type and currency are not checked again here.

**Conditions**

- The advance is being submitted.

**Settings**

- Company `default_employee_advance_account` supplies the account for company-currency advances.

**Refused when**

- Submission is refused when the account is blank and the advance currency is not the company currency; the user is asked to set it on the advance or the employee.
- Submission is refused when the account is blank, the currency is the company currency and no company default exists.

**Evidence** [employee_advance.py L32–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L32-L62) `EmployeeAdvance.before_submit`

---

<a id="h-claims-lifecycle-037"></a>

### H-CLAIMS-LIFECYCLE-037 · Classify advance settlement

`state` · trigger `called-by:set_status` · applies to Employee Advance · confidence high

A draft advance has status Draft and a cancelled one Cancelled. For a submitted advance the first matching case applies, comparing amounts rounded to the `paid_amount` precision while the greater-than-zero tests use unrounded values. Claimed: claimed is positive and equals paid. Returned: returned is positive and equals paid. Partly Claimed and Returned: claimed and returned are both positive and their rounded sum equals paid. Paid: paid is positive and equals the advance amount. Partially Paid: paid is positive. Otherwise Unpaid. When asked to update, the status is written to the database and the balance and form refresh events are published.

**Conditions**

- Status is computed on validation, on cancellation and after payment or claim changes.

**Steps**

1. Draft or Cancelled by document status.
2. Claimed, then Returned, then Partly Claimed and Returned.
3. Paid, then Partially Paid, then Unpaid.

**Edge cases**

- An advance that is partly claimed with nothing returned stays Paid or Partially Paid.

**Evidence** [employee_advance.py L108–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L108-L146) `EmployeeAdvance.set_status`

**Tests cited** `TestEmployeeAdvance.test_claimed_status`, `TestEmployeeAdvance.test_partly_claimed_and_returned_status`

---

<a id="h-claims-lifecycle-038"></a>

### H-CLAIMS-LIFECYCLE-038 · Discard an advance

`state` · trigger `on_discard` · applies to Employee Advance · confidence high

Discarding a draft advance writes Cancelled directly to `status`, without recomputing any amount.

**Conditions**

- A draft advance is discarded.

**Evidence** [employee_advance.py L148–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L148-L149) `EmployeeAdvance.on_discard`

**Tests cited** `TestEmployeeAdvance.test_status_on_discard`

---

<a id="h-claims-lifecycle-039"></a>

### H-CLAIMS-LIFECYCLE-039 · Invalidate employee advance balance

`automation` · trigger `on_update` · applies to Employee Advance · confidence high

After an advance is saved and after it is deleted, the system publishes, after commit, an event telling the employee advance balance view to reload. The event goes to the `user_id` of the advance's employee, or to the current user when the employee has none.

**Conditions**

- An advance is saved, deleted, or has its status updated in the database.

**Evidence** [employee_advance.py L69–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L69-L70) `EmployeeAdvance.on_update`; [employee_advance.py L72–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L72-L73) `EmployeeAdvance.after_delete`; [employee_advance.py L75–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L75-L77) `EmployeeAdvance.publish_update`; [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`; [employee_advance.py L141–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L141-L144) `EmployeeAdvance.set_status`

---

<a id="h-claims-lifecycle-040"></a>

### H-CLAIMS-LIFECYCLE-040 · Interpret advance ledger signs

`integration` · trigger `called-by:set_total_advance_paid` · applies to Employee Advance · confidence high

When payment totals are rebuilt, the sign of the ledger `amount` decides its meaning. For a Receivable advance account positive entries are payments and negative entries are returns; for a Payable account the signs are reversed. Zero entries count as neither.

**Conditions**

- Payment totals of the advance are being rebuilt ([H-CLAIMS-LIFECYCLE-319](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-319)).

**Refused when**

- The rebuild is refused when the advance account type is neither Receivable nor Payable.

**Evidence** [employee_advance.py L151–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L151-L168) `EmployeeAdvance.set_total_advance_paid`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_and_status`, `TestEmployeeAdvance.test_payment_entry_against_advance`

---

<a id="h-claims-lifecycle-041"></a>

### H-CLAIMS-LIFECYCLE-041 · Accumulate advance movements

`calculation` · trigger `called-by:set_total_advance_paid` · applies to Employee Advance · confidence high

Both totals read Advance Payment Ledger Entry rows of the same company whose against voucher is this advance and whose `delinked` flag is 0. Paid amount and base paid amount are the absolute values of the summed `amount` and `base_amount` of payment-signed rows with event Submit. Returned amount is the absolute value of the summed return-signed rows of any event, excluding rows whose `voucher_type` is Expense Claim. An empty sum is zero.

**Conditions**

- Payment totals of the advance are being rebuilt.

**Formula**

paid = abs(sum(amount, payment sign, event Submit)); base paid = abs(sum(base_amount, same rows)); returned = abs(sum(amount, return sign, voucher type not Expense Claim))

**Evidence** [employee_advance.py L170–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L170-L196) `EmployeeAdvance.set_total_advance_paid`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_on_pe_cancellation`, `TestEmployeeAdvance.test_partly_claimed_and_returned_status`, `TestEmployeeAdvance.test_multicurrency_advance`

---

<a id="h-claims-lifecycle-042"></a>

### H-CLAIMS-LIFECYCLE-042 · Limit paid principal

`validation` · trigger `called-by:set_total_advance_paid` · applies to Employee Advance · confidence high

The rebuilt paid total and the requested `advance_amount` are each rounded to the `paid_amount` precision, and the paid total may not exceed the requested amount. Equality is allowed.

**Conditions**

- Payment totals of the advance are being rebuilt.

**Refused when**

- The transaction is refused as an over-payment, with a specific over-payment error type, when the paid total exceeds the advance amount.

**Evidence** [employee_advance.py L198–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L198-L204) `EmployeeAdvance.set_total_advance_paid`

**Tests cited** `TestEmployeeAdvance.test_paid_amount_and_status`

---

<a id="h-claims-lifecycle-043"></a>

### H-CLAIMS-LIFECYCLE-043 · Limit returns and save settlement

`validation` · trigger `called-by:set_total_advance_paid` · applies to Employee Advance · confidence high

The returned total is rounded to the `return_amount` precision. When it is positive it may not exceed the rounded paid total minus the stored `claimed_amount`, with that difference rounded to the same precision. The system then writes `paid_amount` and `return_amount`, updates `status` and `pending_amount` in the database, and finally writes `base_paid_amount` without further rounding.

**Conditions**

- Payment totals of the advance are being rebuilt and the paid total passed its limit.

**Steps**

1. Round and check the returned total.
2. Write paid and returned amounts.
3. Update status, then pending amount.
4. Write base paid amount.

**Refused when**

- The transaction is refused when the returned total exceeds the unclaimed amount.

**Evidence** [employee_advance.py L206–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L206-L218) `EmployeeAdvance.set_total_advance_paid`

**Tests cited** `TestEmployeeAdvance.test_partly_claimed_and_returned_status`, `TestEmployeeAdvance.test_precision`, `TestEmployeeAdvance.test_multicurrency_advance`

---

<a id="h-claims-lifecycle-044"></a>

### H-CLAIMS-LIFECYCLE-044 · Rebuild claimed balance

`calculation` · trigger `called-by:update_claimed_amount_in_employee_advance` · applies to Employee Advance · confidence high

The claimed amount of an advance is the sum of `allocated_amount` over Expense Claim Advance rows that reference it with a positive allocation on submitted Expense Claims whose `approval_status` is Approved. The sum, or zero, is written to `claimed_amount`, the advance is reloaded and its `status` updated.

**Conditions**

- Called for each advance listed on an expense claim after the claim is submitted or cancelled.

**Edge cases**

- This step neither compares the total with the paid amount nor refreshes the pending amount.

**Formula**

claimed_amount = sum(allocated_amount &gt; 0 on submitted, Approved claims)

**Evidence** [employee_advance.py L220–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L220-L238) `EmployeeAdvance.update_claimed_amount`; [expense_claim.py L227–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L227-L229) `ExpenseClaim.update_claimed_amount_in_employee_advance`

**Tests cited** `TestEmployeeAdvance.test_claimed_status`

---

<a id="h-claims-lifecycle-045"></a>

### H-CLAIMS-LIFECYCLE-045 · Pending requests as of posting

`calculation` · trigger `called-by:set_pending_amount` · applies to Employee Advance · confidence high

`pending_amount` is the total of `advance_amount` minus `paid_amount` over the employee's submitted advances with status Unpaid or Partially Paid and a posting date on or before this advance's `posting_date`. It is zero when none match. It is written to the database when requested and otherwise only set on the document.

**Conditions**

- The advance is validated, or its payment totals are rebuilt.

**Edge cases**

- The sum is not limited to one company or currency.
- A submitted advance that is still Unpaid or Partially Paid is included in its own pending amount.

**Formula**

pending_amount = sum(advance_amount - paid_amount)

**Evidence** [employee_advance.py L240–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L240-L256) `EmployeeAdvance.set_pending_amount`

**Tests cited** `TestEmployeeAdvance.test_pending_amount`

---

<a id="h-claims-lifecycle-046"></a>

### H-CLAIMS-LIFECYCLE-046 · Unlink ledger references

`state` · trigger `on_cancel` · applies to Employee Advance · confidence high

Cancelling an advance tells the framework not to block on linked general ledger, payment ledger and advance payment ledger entries. Only when HR Settings `unlink_payment_on_cancellation_of_employee_advance` is on does it remove the advance from Payment Entry references ([H-CLAIMS-LIFECYCLE-047](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-047)), clear the against voucher on general ledger entries, point live payment ledger entries back to their own voucher and mark live advance ledger entries as delinked. The status is then updated to Cancelled in either case.

**Conditions**

- The advance is being cancelled.

**Steps**

1. Ignore ledger links.
2. Unlink payments when the setting is on.
3. Update the status.

**Settings**

- HR Settings `unlink_payment_on_cancellation_of_employee_advance` (default off) controls unlinking.

**Edge cases**

- With the setting off, other linked submitted records are not ignored and are left to the framework's link check.

**Evidence** [employee_advance.py L64–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L64-L67) `EmployeeAdvance.on_cancel`; [employee_advance.py L258–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L258-L266) `EmployeeAdvance.check_linked_payment_entry`; [hr_settings.json L306–311](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L306-L311) `<module>`; [utils.py L989–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L989-L1040) `update_accounting_ledgers_after_reference_removal`

**Tests cited** `TestEmployeeAdvance.test_unlink_payment_entries`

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

**Refused when**

- If payment recalculation, reversal, cleanup or direction checking fails, ask for manual payment cancellation first.

**Evidence** [employee_advance.py L264–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L264-L266) `EmployeeAdvance.check_linked_payment_entry`; [utils.py L1109–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1205) `remove_ref_doc_link_from_pe`; [utils.py L1207–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1272) `remove_ref_doc_link_from_pe`

**Tests cited** `TestEmployeeAdvance.test_unlink_payment_entries`

---

<a id="h-claims-lifecycle-048"></a>

### H-CLAIMS-LIFECYCLE-048 · Draft a payroll deduction

`defaulting` · trigger `api:hrms.hr.doctype.employee_advance.employee_advance.create_return_through_additional_salary` · applies to Employee Advance · confidence high

The deduction draft takes the advance as sent by the caller (parsing it first when it is a string) and requires read permission on the advance name only. It does not reload the advance. It returns an unsaved Additional Salary with the sent `employee`, `currency` and `company`, the sent document type and name as `ref_doctype` and `ref_docname`, `overwrite_salary_structure_amount` 0, and `amount` equal to the sent `paid_amount` minus the sent `claimed_amount`. Amounts already returned are not subtracted and the sign is not checked, so the draft reflects whatever values were submitted.

**Conditions**

- The caller can read the named advance.

**Steps**

1. Parse the input if it is a string.
2. Check read permission on the named advance.
3. Fill the unsaved Additional Salary from the sent values and return it.

**Refused when**

- The request is refused without read permission on the advance.

**Porting notes**

- A re-implementation should decide whether to read these values from the stored advance, as the return journal action does.

**Formula**

amount = paid_amount - claimed_amount

**Evidence** [employee_advance.py L269–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L269-L287) `create_return_through_additional_salary`; [employee_advance.py L270–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L270-L287) `create_return_through_additional_salary`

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

A bank account chosen by the user for a return must be selectable by that user and must be an existing, non-group Account of type Bank or Cash that belongs to the advance's company and has the advance's currency. An automatically chosen account does not go through this check.

**Conditions**

- A `bank_account` was passed to the return action.

**Refused when**

- The request is refused when the user may not select the account.
- The request is refused when the account is missing, a group, of another type, company or currency.

**Evidence** [employee_advance.py L308–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L308-L309) `make_return_entry`; [employee_advance.py L365–381](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L365-L381) `validate_return_bank_account`

**Tests cited** `TestEmployeeAdvance.test_return_entry_is_built_from_the_advance`

---

<a id="h-claims-lifecycle-051"></a>

### H-CLAIMS-LIFECYCLE-051 · Domestic return funding

`defaulting` · trigger `called-by:make_return_entry` · applies to Employee Advance · confidence high

For an advance in the company currency the funding account comes from the standard bank or cash lookup, after requiring select permission on the Company. An explicit account wins; otherwise the company's default account of the advance's mode of payment is used, after a permission check on that mode; otherwise the Company's `default_cash_account`, or the only non-group Cash account of the company when there is exactly one. Read access to a found account is required. When nothing is found the user is warned and the journal is still prepared with a blank account.

**Conditions**

- The advance currency equals the company currency.

**Settings**

- Company `default_cash_account` is the cash fallback.

**Refused when**

- The lookup is refused without select permission on the company.
- A mode of payment the user may not use is refused.
- A mode of payment with no account for the company is refused.
- An unreadable account is refused.

**Evidence** [employee_advance.py L311–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L311-L322) `make_return_entry`; [employee_advance.py L384–392](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L384-L392) `get_same_currency_bank_cash_account`; [journal_entry.py L1387–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1387-L1444) `get_default_bank_cash_account`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`

---

<a id="h-claims-lifecycle-052"></a>

### H-CLAIMS-LIFECYCLE-052 · Foreign return funding

`defaulting` · trigger `called-by:make_return_entry` · applies to Employee Advance · confidence high

For an advance in a foreign currency the funding account is the explicit account, else the company's account of the advance's mode of payment. If neither gives one, the system takes one non-group Cash or Bank account of the company in that currency, without a defined order. It returns the account's name, currency and type. The mode of payment account is not checked against the currency here.

**Conditions**

- The advance currency differs from the company currency.

**Refused when**

- A mode of payment with no account for the company is refused.
- The request is refused when no cash or bank account exists in the currency.

**Evidence** [employee_advance.py L394–420](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L394-L420) `get_same_currency_bank_cash_account`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`

**Tests cited** `TestEmployeeAdvance.test_multicurrency_advance`

---

<a id="h-claims-lifecycle-053"></a>

### H-CLAIMS-LIFECYCLE-053 · Draft a return journal

`posting` · trigger `called-by:make_return_entry` · applies to Employee Advance · confidence high

The return action returns an unsaved Journal Entry dated today for the advance's company, with a remark naming the advance. Its type is Bank Entry when the mode of payment is of type Bank and Cash Entry otherwise, and it is multi-currency when the advance account currency is not the company currency. The first row credits the advance account with the requested return amount, party Employee, advance flag and a reference to the advance. The second row debits the bank or cash account with the same number. Both rows carry the company's default cost center.

**Conditions**

- The return action has passed its permission and account checks.

**Edge cases**

- The amount comes from the caller and is not compared with the unclaimed balance here; the limit of [H-CLAIMS-LIFECYCLE-043](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-043) applies when the journal is posted.
- No exchange rate is set on either row here.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | bank or cash account | employee advance account (party: employee) | requested return amount, in each account currency field | none here; the draft journal is not posted by this action |

**Evidence** [employee_advance.py L324–362](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L324-L362) `make_return_entry`; [employee_advance.py L423–431](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L423-L431) `get_voucher_type`

**Tests cited** `TestEmployeeAdvance.test_partly_claimed_and_returned_status`

---

<a id="h-claims-lifecycle-054"></a>

### H-CLAIMS-LIFECYCLE-054 · Outstanding scheduled deductions

`calculation` · trigger `api:hrms.hr.doctype.employee_advance.employee_advance.get_employee_advance_return` · applies to Employee Advance · confidence high

The scheduled-return lookup requires read permission on the Employee Advance. It sums `amount` over all submitted Additional Salary records that reference the advance, subtracts the whole stored `return_amount` of the advance (a missing value counts as 0) and floors the result at 0. It returns the remainder as `total_return_scheduled` and whether it is nonzero as `has_return_scheduled`. The subtraction ignores how a return was made, so a return booked outside the Additional Salary records also lowers the amount shown as still scheduled.

**Conditions**

- The requesting user can read the named advance.

**Steps**

1. Check read permission.
2. Sum the submitted Additional Salary amounts for the advance.
3. Subtract the stored returned amount and floor at 0.

**Refused when**

- Without advance read permission refuse the lookup.

**Formula**

pending scheduled = max(0, sum(submitted Additional Salary amount) - return_amount)

**Evidence** [employee_advance.py L434–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L434-L456) `get_employee_advance_return`; [employee_advance.py L435–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_advance/employee_advance.py#L435-L456) `get_employee_advance_return`

---

<a id="h-claims-lifecycle-055"></a>

### H-CLAIMS-LIFECYCLE-055 · Advance navigation

`integration` · trigger `called-by:get_data` · applies to Employee Advance · confidence high

The Employee Advance dashboard lists Expense Claims linked through `employee_advance`, and groups Payment Entry and Journal Entry records that link through `reference_name`.

**Conditions**

- The advance form dashboard is shown.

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

On validation of an Employee Onboarding, after the shared boarding validation, the system fills an empty `employee` with an Employee whose `job_offer` equals the onboarding's `job_offer`. It then looks up one onboarding for the same job offer whose document status is not cancelled and refuses the save if that record is not the current one.

**Conditions**

- The document is an Employee Onboarding being validated.

**Refused when**

- The save is refused when the lookup returns a different, non-cancelled onboarding for the same job offer; the message names that record and the offer.

**Edge cases**

- Only one matching record is fetched, without ordering. If the lookup happens to return the current record, another duplicate goes unnoticed.

**Porting notes**

- The lookup does not lock out a concurrent insert. Recheck competing writes at the transaction boundary.

**Evidence** [employee_onboarding.py L18–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L18-L21) `EmployeeOnboarding.validate`; [employee_onboarding.py L23–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L23-L25) `EmployeeOnboarding.set_employee`; [employee_onboarding.py L27–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L27-L36) `EmployeeOnboarding.validate_duplicate_employee_onboarding`

---

<a id="h-claims-lifecycle-061"></a>

### H-CLAIMS-LIFECYCLE-061 · Gate employee creation

`validation` · trigger `called-by:make_employee` · applies to Employee Onboarding · confidence high

Before an employee may be created from an onboarding, the onboarding must be submitted. The system then checks each activity row flagged `required_for_employee_creation`: the status of its linked Task must be Completed or Cancelled. Rows without the flag are not checked. Any other status, including one that cannot be read, blocks creation.

**Conditions**

- Called when preparing an Employee (see [H-CLAIMS-LIFECYCLE-063](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-063)) or when checking a linked onboarding (see [H-CLAIMS-LIFECYCLE-273](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-273)).

**Refused when**

- The user is asked to submit the onboarding when its document status is not submitted.
- Creation is refused, with a specific incomplete-task error type, at the first mandatory row whose task is neither Completed nor Cancelled.

**Evidence** [employee_onboarding.py L38–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L38-L51) `EmployeeOnboarding.validate_employee_creation`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-062"></a>

### H-CLAIMS-LIFECYCLE-062 · Complete onboarding directly

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.employee_onboarding.EmployeeOnboarding.mark_onboarding_as_completed` · applies to Employee Onboarding · confidence high

The direct completion action (`mark_onboarding_as_completed`) requires write permission on the onboarding and checks no document state itself. It writes `status` Completed on the Task of each activity and on the Project straight to the database, then sets `boarding_status` to Completed and saves the onboarding. Because the two status writes bypass the document events, no Task or Project validation or hook runs: task dependencies are not checked, open assignments are not closed, no completion date is filled and the project percentage is not recalculated. Saving a submitted onboarding afterwards runs task generation again for any activity row that has no `task`.

**Conditions**

- The request is a POST by a user with write permission on the onboarding.

**Steps**

1. Check write permission.
2. Write Completed to each activity's Task.
3. Write Completed to the Project.
4. Set `boarding_status` to Completed and save the onboarding.

**Refused when**

- The action is refused without write permission on the onboarding.

**Edge cases**

- An activity row without a `task` link changes no Task, because a status write without a record name does nothing for Task.
- No state check occurs in this method.

**Evidence** [employee_onboarding.py L62–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L62-L69) `EmployeeOnboarding.mark_onboarding_as_completed`; [employee_onboarding.py L56–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L56-L57) `EmployeeOnboarding.on_update_after_submit`; [database.py L969–985](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L969-L985) `Database.set_value`; [employee_boarding_controller.py L55–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/controllers/employee_boarding_controller.py#L55-L57) `EmployeeBoardingController.create_task_and_notify_user`

**Tests cited** `TestEmployeeOnboarding.test_mark_onboarding_as_completed`

---

<a id="h-claims-lifecycle-063"></a>

### H-CLAIMS-LIFECYCLE-063 · Prepare employee from onboarding

`defaulting` · trigger `api:hrms.hr.doctype.employee_onboarding.employee_onboarding.make_employee` · applies to Employee Onboarding · confidence high

The make-employee action first applies the eligibility check of [H-CLAIMS-LIFECYCLE-061](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-061) and then builds an unsaved Employee from the onboarding, optionally into a supplied target. Fields with the same name are copied. The mapping also sends the source `first_name` to the target `employee_name` and the source `employee_grade` to the target `grade`; Employee Onboarding has no `first_name` field, so the first pair has no effect. It then sets `personal_email` from the Job Offer's `applicant_email`, `job_offer` from the onboarding and `status` to Active. Nothing is inserted.

**Conditions**

- The onboarding is submitted and its mandatory activities are done.
- The caller can read the source and create an Employee (see [H-CLAIMS-LIFECYCLE-576](/kb/rules/h-claims-lifecycle-5/#h-claims-lifecycle-576)).

**Refused when**

- The action is refused when the eligibility check fails.
- The action is refused when the caller may not read the onboarding or create the Employee.

**Edge cases**

- The server does not check whether an `employee` is already linked to the onboarding; only the form hides the button in that case.

**Evidence** [employee_onboarding.py L72–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L72-L97) `make_employee`; [employee_onboarding.py L77–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L77-L97) `make_employee.set_missing_values`; [mapper.py L92–105](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L105) `get_mapped_doc`; [mapper.py L166–175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L166-L175) `get_mapped_doc`; [mapper.py L222–229](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L222-L229) `map_fields`; [employee_onboarding.json L9–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L9-L31) `<module>`

**Tests cited** `TestEmployeeOnboarding.test_employee_onboarding_incomplete_task`

---

<a id="h-claims-lifecycle-064"></a>

### H-CLAIMS-LIFECYCLE-064 · Extend project after submission

`automation` · trigger `on_update_after_submit` · applies to Employee Onboarding, Employee Separation · confidence high

Submitting an onboarding or separation runs the shared project creation, cancelling runs the shared project removal, and saving a submitted document runs task generation again. The later run creates tasks and assignments only for activity rows that still have no `task`. It does not update a task when its row changes, and does not delete the task of a removed row.

**Conditions**

- The boarding document is submitted and then saved again.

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

Clear employee skills whenever designation changes. When nonempty load that designation and append one row per listed skill with proficiency one, then refresh. `proficiency` is a required Rating field stored as a fraction of the star count, which is 5 unless configured, so the value 1 means a full rating.

**Conditions**

- Clear employee skills whenever designation changes.
- When nonempty load that designation and append one row per listed skill with proficiency one, then refresh.

**Evidence** [employee_skill_map.js L8–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.js#L8-L21) `<module>`; [employee_skill.json L22–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.json#L22-L26) `<module>`; [rating.js L45–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/controls/rating.js#L45-L92) `<module>`

---

<a id="h-claims-lifecycle-071"></a>

### H-CLAIMS-LIFECYCLE-071 · Separate activity mixin from active onboarding

`integration` · trigger `called-by:OnboardingActivities` · applies to Employee Onboarding · confidence medium

The `OnboardingActivities` checklist class is not wired into Employee Onboarding in this snapshot: the onboarding class inherits only the shared boarding controller. The module imports `get_template_activities` from that controller and `PREBOARDING_CANDIDATE_ROLE` from an employee request module, and neither is provided by this source tree. The child table Employee Boarding Activity also has none of the checklist fields the class reads, such as an action or a completed flag. The other rules about this class therefore describe intended behaviour that cannot run here.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Open questions**

- No revision of the source that wires this class is available, so its trigger points (validate, submit, cancel) are unknown.

**Evidence** [onboarding_activities.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L15-L16) `<module>`; [onboarding_activities.py L84–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L84-L91) `OnboardingActivities.set_template`; [onboarding_activities.py L93–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L93-L96) `OnboardingActivities.set_activities`; [employee_onboarding.py L8–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L8-L21) `EmployeeOnboarding.validate`; [employee_boarding_activity.json L7–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L7-L19) `<module>`

---

<a id="h-claims-lifecycle-072"></a>

### H-CLAIMS-LIFECYCLE-072 · Find a boarding template

`defaulting` · trigger `called-by:set_template` · applies to Employee Onboarding · confidence medium

Only when `employee_boarding_template` is empty, the system picks an Employee Boarding Template that has at least one activity row under `onboarding_activities` with `disabled` = 0. For each of `company`, `department`, `designation` and `employee_grade`, the template value must be blank or equal to the onboarding's value; when the onboarding has no value, the template value must be blank. Among the matches the most recently created template wins. Whenever a template is set, chosen here or earlier, `notify_users_by_email` is overwritten from that template. The matching applies no permission check and tests no active or enabled flag on the template itself.

**Conditions**

- Matching runs only when no template is set.

**Edge cases**

- There is no ranking by specificity, so a newer generic template beats an older exact one.
- When nothing matches, the template stays empty and the notification flag is unchanged.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L51–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L51-L51) `<module>`; [onboarding_activities.py L85–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L85-L91) `OnboardingActivities.set_template`; [onboarding_activities.py L513–535](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L513-L535) `get_matching_template`; [onboarding_activities.py L85–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L85-L87) `OnboardingActivities.set_template`

---

<a id="h-claims-lifecycle-073"></a>

### H-CLAIMS-LIFECYCLE-073 · Default checklist rows

`defaulting` · trigger `called-by:set_activities` · applies to Employee Onboarding · confidence medium

When `activities` is empty, the rows returned for the template are appended. Every row, new or old, is then normalised. A missing `action` becomes Manual. Create User and Set Roles take `reference_doctype` User, Appointment Letter takes Appointment Letter, Create Employee takes Employee, Manual has it cleared, and other actions keep it. `status` is cleared unless it is In Progress or Stuck on a row that is neither completed nor skipped. A missing `due_date` becomes `boarding_begins_on` plus `begin_on` (or 0) calendar days when the begin date is set.

**Conditions**

- Due dates are filled only when `boarding_begins_on` is set.

**Edge cases**

- Due dates are not moved off holidays.
- An existing due date is never recalculated.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Open questions**

- The implementation supplying template activities is absent.

**Formula**

due_date = boarding_begins_on + (begin_on or 0) days

**Evidence** [onboarding_activities.py L39–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L39-L46) `<module>`; [onboarding_activities.py L93–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L93-L98) `OnboardingActivities.set_activities`; [onboarding_activities.py L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L100-L105) `OnboardingActivities.set_activity_defaults`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`; [onboarding_activities.py L538–543](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L538-L543) `set_action_defaults`

---

<a id="h-claims-lifecycle-074"></a>

### H-CLAIMS-LIFECYCLE-074 · Gate creation on checklist

`validation` · trigger `called-by:validate_employee_creation` · applies to Employee Onboarding · confidence medium

Employee creation is blocked while any activity flagged `required_for_employee_creation` is neither completed nor skipped. The error lists the translated names of all such rows, joined by commas, with a link to the onboarding.

**Conditions**

- At least one mandatory row is unfinished.

**Refused when**

- Creation is refused, naming every mandatory activity still to be completed or skipped.

**Edge cases**

- This check does not look at document status or Task status, unlike the live check in [H-CLAIMS-LIFECYCLE-061](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-061).

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L110–122](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L110-L122) `OnboardingActivities.validate_employee_creation`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`; [onboarding_activities.py L501–502](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L501-L502) `is_pending_for_employee_creation`

---

<a id="h-claims-lifecycle-075"></a>

### H-CLAIMS-LIFECYCLE-075 · Explain activity locks

`state` · trigger `called-by:get_lock_reasons` · applies to Employee Onboarding · confidence medium

The lock reasons list, for each row, the names of the rows it is waiting for; rows waiting for nothing are omitted. A row waits for another when the other has the action named in the row's `depends_on_action` and is not completed. A Set Roles row also waits for every incomplete Create User row. A Create Employee row also waits for every mandatory row that is neither completed nor skipped. The reasons are information only: `complete_activity` checks permission, submission and the Manual action but not these dependencies, so a Manual activity can be completed while the rows it waits for are open.

**Conditions**

- The extra Set Roles and Create Employee conditions apply whether or not `depends_on_action` is set.

**Refused when**

- The list itself refuses nothing. `complete_activity`, cited to show that no dependency is checked, refuses a row whose action is not Manual.

**Edge cases**

- A skipped prerequisite still counts as incomplete for the first two conditions but no longer holds back Create Employee.
- The list is information for the screen; completing an activity does not check it.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.
- Decide whether dependencies must block completion.

**Evidence** [onboarding_activities.py L124–129](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L124-L129) `OnboardingActivities.get_lock_reasons`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`; [onboarding_activities.py L501–502](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L501-L502) `is_pending_for_employee_creation`; [onboarding_activities.py L505–510](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L505-L510) `is_needed_by`; [onboarding_activities.py L407–413](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L407-L413) `OnboardingActivities.complete_activity`; [onboarding_activities.py L406–413](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L406-L413) `OnboardingActivities.complete_activity`

---

<a id="h-claims-lifecycle-076"></a>

### H-CLAIMS-LIFECYCLE-076 · Reconcile automatic activities

`state` · trigger `called-by:save_activity_states` · applies to Employee Onboarding · confidence medium

Reconciliation derives `completed` and `reference_name` for every row that is not Manual and not skipped. Create User is done when `user` is set, Appointment Letter when `appointment_letter_sent_on` is set, NDA when `nda_sent_on` is set, Create Employee when `employee` is set (with the employee as reference), Set Roles when `roles_set_on` is set or the user already has access ([H-CLAIMS-LIFECYCLE-077](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-077)), and Assign when a matching assignment exists (with it as reference). Any other action is not done. A row changes only when the pair differs; a row that becomes completed also has `status` cleared. The changed rows are returned.

**Conditions**

- Manual and skipped rows keep their stored values.

**Edge cases**

- An automatic activity reverts to incomplete when its evidence disappears, for example when the assignment record is no longer found.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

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

`defaulting` · trigger `called-by:get_assignment` · applies to Employee Onboarding · confidence medium

An assignment is found only when the reference type is one of Holiday List Assignment, Leave Policy Assignment, Salary Structure Assignment, Shift Assignment or Shift Schedule Assignment and the onboarding has an `employee`. Holiday List Assignment is matched on `assigned_to` with `applicable_for` = Employee, the others on `employee`. A submittable type must have document status 1, any other type status 0. A separate draft lookup returns, per submittable type, one record with status 0 under the same filters, and nothing without an employee.

**Conditions**

- The reference type is configured and `employee` is set.

**Edge cases**

- Only one record is fetched; no effective-date filter is applied.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L18–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L18-L37) `<module>`; [onboarding_activities.py L166–173](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L166-L173) `OnboardingActivities.get_assignment`; [onboarding_activities.py L201–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L201-L210) `OnboardingActivities.get_draft_assignments`

---

<a id="h-claims-lifecycle-079"></a>

### H-CLAIMS-LIFECYCLE-079 · Offer assignment defaults

`defaulting` · trigger `called-by:get_offer_defaults` · applies to Employee Onboarding · confidence medium

With a `job_offer`, the offer's `holiday_list`, `leave_policy` and `salary_structure` are read. For each value that is set, the result maps the corresponding assignment type to the field name of its master (the scrubbed name of Holiday List, Leave Policy or Salary Structure) and the offered value. Shift types get no default. Without an offer the result is empty.

**Conditions**

- `job_offer` is set.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L18–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L18-L37) `<module>`; [onboarding_activities.py L175–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L175-L188) `OnboardingActivities.get_offer_defaults`

---

<a id="h-claims-lifecycle-080"></a>

### H-CLAIMS-LIFECYCLE-080 · Synchronize checklist

`state` · trigger `called-by:sync_activities` · applies to Employee Onboarding · confidence medium

Saving activity states, which every checklist action uses, reconciles the rows and writes each changed row to the database, recalculates and stores `boarding_status`, synchronises ToDo assignments on the onboarding and attaches the lock reasons to the form data. The sync action does only this, for a caller with write permission and at any document status. Unlike the planning actions, `sync_activities` does not call `publish_change`, so it does not update the document's modification time.

**Conditions**

- The request is a POST by a user with write permission.

**Steps**

1. Reconcile and write changed rows ([H-CLAIMS-LIFECYCLE-076](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-076)).
2. Update `boarding_status` ([H-CLAIMS-LIFECYCLE-081](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-081)).
3. Synchronise ToDo records ([H-CLAIMS-LIFECYCLE-082](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-082)).
4. Attach lock reasons ([H-CLAIMS-LIFECYCLE-075](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-075)).

**Refused when**

- The sync action is refused without write permission.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L450–453](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L450-L453) `OnboardingActivities.sync_activities`; [onboarding_activities.py L190–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L190-L195) `OnboardingActivities.save_activity_states`; [onboarding_activities.py L197–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L197-L199) `OnboardingActivities.publish_change`; [onboarding_activities.py L212–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L212-L215) `OnboardingActivities.get_assignee_info`

---

<a id="h-claims-lifecycle-081"></a>

### H-CLAIMS-LIFECYCLE-081 · Determine checklist status

`state` · trigger `called-by:update_boarding_status` · applies to Employee Onboarding · confidence medium

A cancelled onboarding keeps its `boarding_status`. A draft is Pending. A submitted one is Completed when every activity is completed or skipped, which includes an empty checklist. Otherwise, when `user` is set and `employee` is not, and an Employee Request exists for the onboarding, the status is Details Submitted if the request has `submitted_on` and Awaiting Employee Details if not. In every other case it is In Process. The update writes the value straight to the database and notifies listeners.

**Conditions**

- Leave cancelled status unchanged, set drafts Pending and other documents Completed when all activities are completed or skipped including an empty set.
- Otherwise default In Process.
- Only with user and no employee look up one Employee Request by onboarding, using Details Submitted if it has a submission timestamp and Awaiting Employee Details otherwise.

**Edge cases**

- Details Submitted and Awaiting Employee Details are not among the options of the `boarding_status` field in the onboarding definition, and the direct write does not check them.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L217–226](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L217-L226) `OnboardingActivities.set_boarding_status`; [onboarding_activities.py L228–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L228-L236) `OnboardingActivities.get_preboarding_status`; [onboarding_activities.py L238–240](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L238-L240) `OnboardingActivities.update_boarding_status`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`; [employee_onboarding.json L71–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L71-L77) `<module>`

---

<a id="h-claims-lifecycle-082"></a>

### H-CLAIMS-LIFECYCLE-082 · Synchronize assigned work

`automation` · trigger `called-by:save_activity_states` · applies to Employee Onboarding · confidence medium

ToDo records are synchronised only for a submitted onboarding. A row with a `todo` that is finished has the ToDo set to Closed, and one with no `user` has it set to Cancelled; in both cases the link is cleared. A row with a `user`, no `todo` and unfinished gets a new ToDo and its link is stored. The ToDo has the session user as assigner, the row's user, the onboarding as reference, a description of the translated activity name and `employee_name`, and the row's `due_date`; it is inserted ignoring permissions. If the assignee cannot read the onboarding, it is then shared with them.

**Conditions**

- The onboarding is submitted.

**Settings**

- `notify_users_by_email` on the onboarding controls whether a new ToDo raises an assignment notification.

**Edge cases**

- An existing ToDo is not updated when the row's due date or name changes.
- Closing only affects a ToDo that is still Open ([H-CLAIMS-LIFECYCLE-084](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-084)).

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L242–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L242-L252) `OnboardingActivities.sync_todos`; [onboarding_activities.py L266–268](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L266-L268) `OnboardingActivities.share_with_assignee`; [onboarding_activities.py L291–307](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L291-L307) `OnboardingActivities.make_todo`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`

---

<a id="h-claims-lifecycle-083"></a>

### H-CLAIMS-LIFECYCLE-083 · Hand over checklist responsibility

`state` · trigger `called-by:assign_activity` · applies to Employee Onboarding · confidence medium

Handing an activity to the same user does nothing. Otherwise an existing ToDo of the row is cancelled and unlinked, `user` is set to the new value (possibly empty), the former user's share is removed where allowed, and activity states are saved, which creates the new ToDo. The former share is removed only when there was a former user, no row of the onboarding still names them and the current user may share the document. Only one share that grants read but not write, submit or share is deleted, ignoring permissions.

**Conditions**

- The new user differs from the stored one.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L254–264](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L254-L264) `OnboardingActivities.hand_over_activity`; [onboarding_activities.py L270–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L270-L289) `OnboardingActivities.unshare_with_former_assignee`

---

<a id="h-claims-lifecycle-084"></a>

### H-CLAIMS-LIFECYCLE-084 · Close assigned work

`state` · trigger `called-by:close_todo` · applies to Employee Onboarding · confidence high

`close_todos` requests `Cancelled` for every activity with a linked `todo` and then persists an empty link. `close_todo` changes only a ToDo that is still `Open`, saves it without permission checks, and notifies assigner and assignee only when the new status is `Cancelled` and `notify_users_by_email` is on. `clear_todos` blanks the links in memory only. No caller of `close_todos` or `clear_todos` exists in this snapshot.

**Conditions**

- `close_todo` acts only on a ToDo whose status is `Open`.

**Settings**

- `notify_users_by_email` controls cancellation messages.

**Edge cases**

- A ToDo that is no longer `Open` is left as it is, but `close_todos` still blanks the row link.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.
- `close_todo` itself is also used by the checklist assignment rules [H-CLAIMS-LIFECYCLE-082](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-082) and [H-CLAIMS-LIFECYCLE-083](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-083).

**Evidence** [onboarding_activities.py L459–463](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L459-L463) `OnboardingActivities.close_todos`; [onboarding_activities.py L465–472](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L465-L472) `OnboardingActivities.close_todo`; [onboarding_activities.py L474–476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L474-L476) `OnboardingActivities.clear_todos`

---

<a id="h-claims-lifecycle-085"></a>

### H-CLAIMS-LIFECYCLE-085 · Resolve activity name

`validation` · trigger `called-by:get_activity` · applies to Employee Onboarding · confidence medium

Every row action looks the activity up by row name among this onboarding's `activities` and works on the first match, so a row of another onboarding cannot be addressed.

**Conditions**

- The row name must occur on the current onboarding.

**Refused when**

- The action is refused when the onboarding has no activity with that row name.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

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

Assigning or releasing a row is a POST that requires write permission and an onboarding that is not cancelled. On a draft the action only writes `user` (empty when released) and publishes the change: no ToDo, share or notification is created and a finished row is not refused. ToDo records are created when activity states are next saved after submission ([H-CLAIMS-LIFECYCLE-082](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-082)). Outside drafts a completed or skipped row is refused, assigning a user who cannot read the onboarding additionally requires share permission, and the work is then handed over to the new user or to nobody.

**Conditions**

- The caller may write the onboarding and it is not cancelled.

**Steps**

1. Check write permission and that the onboarding is not cancelled.
2. On a draft write the user, publish and stop.
3. Otherwise refuse finished work, check share permission for a user who cannot read, and hand the row over.

**Refused when**

- Refused without write permission or on a cancelled onboarding.
- After submission, changing the assignee of a completed or skipped activity is refused.
- Assigning a user who cannot read the onboarding is refused when the caller lacks share permission.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L315–329](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L315-L329) `OnboardingActivities.assign_activity`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`; [onboarding_activities.py L316–329](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L316-L329) `OnboardingActivities.assign_activity`; [onboarding_activities.py L242–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L242-L252) `OnboardingActivities.sync_todos`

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

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.add_activity` · applies to Employee Onboarding · confidence medium

Adding an activity is a POST on a draft onboarding by a user with write permission. It checks the new name ([H-CLAIMS-LIFECYCLE-092](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-092)), appends a row flagged `added_on_onboarding`, applies the row defaults, inserts the row directly and synchronizes the activity states. Because the row arrives with only a name, the defaults make it a Manual activity with no reference type and no progress status, due on `boarding_begins_on` plus 0 days when that date is set.

**Conditions**

- The onboarding is a draft, the caller may write it and the activity name is valid.

**Refused when**

- Reject missing write rights or non-drafts and require a valid distinct name.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L338–346](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L338-L346) `OnboardingActivities.add_activity`; [onboarding_activities.py L339–346](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L339-L346) `OnboardingActivities.add_activity`; [onboarding_activities.py L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L100-L105) `OnboardingActivities.set_activity_defaults`; [onboarding_activities.py L538–543](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L538-L543) `set_action_defaults`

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

Removing a row is a POST on a draft onboarding by a user with write permission, and only for a row added on this onboarding (`added_on_onboarding`). The row is removed and deleted from the database at once, without saving the onboarding, so no onboarding validation runs. The remaining rows keep a continuous order and their positions are written without changing row timestamps. Activity states, boarding status and lock reasons are then recalculated.

**Conditions**

- The onboarding is a draft, the caller may write it and the row was added on this onboarding.

**Refused when**

- Removal is refused without write permission, on a non-draft onboarding, or for an unknown row.
- Removal of a row that was not added on this onboarding is refused; such an activity has to be skipped instead.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L348–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L348-L360) `OnboardingActivities.remove_activity`; [onboarding_activities.py L349–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L349-L360) `OnboardingActivities.remove_activity`

---

<a id="h-claims-lifecycle-094"></a>

### H-CLAIMS-LIFECYCLE-094 · Reorder the checklist

`state` · trigger `api:hrms.hr.doctype.employee_onboarding.onboarding_activities.OnboardingActivities.reorder_activities` · applies to Employee Onboarding · confidence high

Reordering is a POST on a draft onboarding by a user with write permission. The supplied list (parsed from JSON if needed) must name every activity of the onboarding exactly once. Rows whose position changed get the new one-based `idx` without updating timestamps, the rows are sorted in memory and the change is published. Unlike adding or removing a row, reordering does not resynchronize: activity states, boarding status and assigned work are not recomputed.

**Conditions**

- The onboarding is a draft and the caller may write it.

**Refused when**

- Refused without write permission or on a non-draft onboarding.
- When the list does not name every activity of this onboarding exactly once, the user is asked to pass each activity once.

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

Reopening is a POST on a submitted onboarding, allowed to the row's assignee with read permission and to others with write permission, and only for Manual rows. It writes only `completed` to 0 and then synchronizes the checklist. It does not require the activity to have been completed and does not clear a skipped mark or a progress status, so a skipped Manual row stays finished.

**Conditions**

- The onboarding is submitted and the row's action is Manual.

**Refused when**

- An unknown row, or a user without the required permission, is refused.
- A draft or cancelled onboarding is refused.
- For a non-Manual action the user is told that the activity is completed by its own record.

**Edge cases**

- A skipped Manual row remains finished after reopening.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L415–423](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L415-L423) `OnboardingActivities.reopen_activity`; [onboarding_activities.py L497–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L497-L498) `is_finished`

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

Unskipping is a POST that requires write permission and an onboarding that is not cancelled, so it works on a draft and on a submitted onboarding. It writes only `skipped` to 0, without requiring that the row was skipped or that it is Manual, and then synchronizes the checklist. That synchronization may mark an automatic activity completed again at once.

**Conditions**

- The onboarding is not cancelled and the caller may write it.

**Refused when**

- Refused without write permission, on a cancelled onboarding, or for an unknown row.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.

**Evidence** [onboarding_activities.py L431–436](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L431-L436) `OnboardingActivities.unskip_activity`; [onboarding_activities.py L402–404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L402-L404) `OnboardingActivities.validate_not_cancelled`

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

`validation` · trigger `called-by:validate_unique_activities` · applies to Employee Onboarding · confidence medium

No two non-Manual rows of a checklist may share the same action and target type. The target type is the fixed type of Create User, Appointment Letter, Create Employee or Set Roles when the action has one, and the row's `reference_doctype` otherwise. Rows are checked in order and the first repeat is refused. Only rows whose `action` equals Manual are skipped; in this check a row with an empty `action` is not treated as Manual.

**Conditions**

- For others compare action paired with its fixed target type when defined, otherwise the supplied reference type, in encounter order.

**Refused when**

- The save is refused at the first repeated pair, naming the row number, the activity and the checklist.

**Edge cases**

- Manual rows may repeat freely.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

**Evidence** [onboarding_activities.py L107–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L107-L108) `OnboardingActivities.validate_unique_activities`; [onboarding_activities.py L546–554](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L546-L554) `validate_unique_actions`; [onboarding_activities.py L584–585](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L584-L585) `action_key`; [onboarding_activities.py L39–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L39-L44) `<module>`

---

<a id="h-claims-lifecycle-101"></a>

### H-CLAIMS-LIFECYCLE-101 · Check NDA format

`validation` · trigger `called-by:validate_nda_print_format` · applies to Employee Onboarding · confidence high

`validate_nda_print_format` looks up the chosen Print Format and accepts it only when it exists, its `doc_type` is Employee Onboarding and it is not `disabled`. No caller of this function exists in this snapshot, so nothing enforces the check.

**Conditions**

- The selected print format exists, targets Employee Onboarding and is enabled.

**Refused when**

- When absent, disabled or for another type request an enabled onboarding format.

**Porting notes**

- This declaration belongs to the separate activity mixin. See [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) before enabling it.
- Decide where the check should be wired before porting it.

**Evidence** [onboarding_activities.py L557–563](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/onboarding_activities.py#L557-L563) `validate_nda_print_format`

---

<a id="h-claims-lifecycle-102"></a>

### H-CLAIMS-LIFECYCLE-102 · Avoid circular prerequisites

`validation` · trigger `called-by:validate_required_for_employee_creation` · applies to Employee Onboarding · confidence high

`validate_required_for_employee_creation` inspects only rows with `required_for_employee_creation` set. Such a row is refused if its action is `Create Employee` or its `depends_on_action` is `Create Employee`. The dependency test is direct only, not through a chain. No caller of this function exists in this snapshot.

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

`defaulting` · trigger `called-by:add_standard_activities` · applies to Employee Boarding Template · confidence medium

Adding standard activities to a template walks nine standard entries in order: create user login, create employee, set roles, assign holiday list, leave policy, salary structure and shift type, send appointment letter, send NDA. An entry whose action and target type already exist is not added, and the next insertion goes right after it. A missing entry is inserted at the current position with the given `disabled` value (default 0). Set Roles, the four assignments and the letter depend on Create Employee. Only when something was added are the rows rebuilt and numbered from 1. The function changes the passed template in memory and does not save it. Existing rows keep their relative order and content (only their numbering can shift), and the given `disabled` value applies only to inserted rows. No caller of this function exists in the sources.

**Conditions**

- Only if rows were added rebuild and renumber from one.

**Steps**

1. Start at the top of the template.
2. For an existing entry move the position to just after it.
3. For a missing entry insert it there and advance.
4. Rebuild and renumber only if rows were added.

**Edge cases**

- A separate presence check reports true when the template holds any one standard entry.

**Porting notes**

- Not reachable in this snapshot, as [H-CLAIMS-LIFECYCLE-071](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-071) explains.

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

Without a revised assignment the preview is marked not calculated, with cost zero and no rows. Otherwise rows are built in this order, all in the assignment currency: each nonstatistical earning with a nonzero amount, a gross summary, each nonzero nonstatistical employer contribution except components left out by the regional hook (none by default), a total cost summary and a take-home summary. The cost label changes when a contribution is hidden. No rows are returned when there are neither payable earnings nor payable employer contributions. Gross and total cost per cycle are the annual figures divided by the periods per year, and yearly figures are per-cycle figures times periods, with no rounding.

**Conditions**

- Without an assignment return uncalculated zero cost and no rows.
- Otherwise return calculated cost with assignment currency rows for nonzero nonstatistical earnings, gross summary, nonzero nonstatistical employer contributions excluding regional omissions, total cost summary marked if contributions are hidden and take-home summary.
- Return no rows when both earnings and contributions are empty.
- Divide annual gross and cost by periods before showing per-cycle figures.

**Edge cases**

- Earnings excluded from totals are still listed as rows but are not part of the gross summary.

**Formula**

Take-home = cycle gross - nonstatistical deductions that are included in totals. Yearly = per cycle x periods.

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

The preview requires write permission on Employee Promotion and works on the unsaved document. Without a `salary_structure` or with a zero or missing `revised_ctc` it returns base 0, cost 0, no components and `adjusted` false. Otherwise it solves the base for the target even if `revised_base` was also edited (unlike saving, [H-CLAIMS-LIFECYCLE-107](/kb/rules/h-claims-lifecycle-1/#h-claims-lifecycle-107)), recomputes the cost and component rows from that solved base, and returns them without saving anything. `adjusted` is true only when the achieved cost differs from the target by more than 0.01. A negative target gives base 0, cost 0, no components and, when it is below -0.01, `adjusted` true.

**Conditions**

- The caller may write Employee Promotion and passes the other read checks of the preview.

**Steps**

1. Return the empty result without a structure or target.
2. Solve the base for the target cost.
3. Recompute the salary from the solved base and compare the achieved cost with the target.

**Refused when**

- A user without write permission on Employee Promotion is refused.

**Edge cases**

- A negative target yields base 0 and no components.

**Formula**

adjusted = abs(salary.ctc - target_ctc) &gt; CTC_SOLVER_TOLERANCE

**Evidence** [employee_promotion.py L252–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L252-L266) `calculate_revised_base`; [utils.py L182–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L182-L182) `<module>`; [employee_promotion.py L70–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L70-L73) `EmployeePromotion.get_revised_salary`; [employee_promotion.py L87–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L87-L89) `EmployeePromotion.get_revised_assignment`; [utils.py L194–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L194-L196) `solve_base_for_ctc`; [employee_promotion.py L269–270](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L269-L270) `get_promotion_to_calculate`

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

On submission the Employee is loaded and `update_employee_work_history` writes the promoted properties and history as of `promotion_date`. Employee `ctc` is replaced only when `revised_ctc` is nonzero. The Employee is then saved with its normal permission checks and validations, so a submitter who cannot write the Employee, or an invalid new value, blocks the submission. No salary structure assignment is created here.

**Conditions**

- Employee `ctc` changes only for a truthy `revised_ctc`.

**Evidence** [employee_promotion.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L145-L152) `EmployeePromotion.on_submit`; [utils.py L60–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L60-L97) `update_employee_work_history`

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
