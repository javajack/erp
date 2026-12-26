---
title: "E-PROJECTS: rules 241 to 332"
description: "Rule catalogue for Projects and timesheets, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Projects and timesheets](/kb/assets-projects/e-projects/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-projects-241"></a>

### E-PROJECTS-241 · Template and overdue status normalisation

`state` · trigger `validate` · applies to Task · confidence high

A template task is forced to status Template and a non-template with status Template becomes Open. A task saved as Overdue that is not actually overdue becomes Working if it has `actual_time`, otherwise Open.

**Evidence** [task.py L220–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L220-L226) `Task.validate_status`

---

<a id="e-projects-242"></a>

### E-PROJECTS-242 · Completing a task

`state` · trigger `validate` · applies to Task · confidence high

When the status changes to Completed, every task it depends on must be Completed or Cancelled, otherwise the save is refused. A missing `completed_on` becomes today and all assignments of the task are closed, ignoring permissions.

**Refused when**

- Refused when a predecessor is neither completed nor cancelled.

**Evidence** [task.py L227–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L227-L240) `Task.validate_status`

**Tests cited** `TestTask.test_completing_sets_completed_on`

---

<a id="e-projects-243"></a>

### E-PROJECTS-243 · Task progress range

`validation` · trigger `validate` · applies to Task · confidence high

`progress` outside 0 to 100 (inclusive bounds allowed) is refused. A Completed task has progress set to 100.

**Refused when**

- Refused when progress is below 0 or above 100.

**Evidence** [task.py L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L242-L247) `Task.validate_progress`

**Tests cited** `TestTask.test_negative_progress`

---

<a id="e-projects-244"></a>

### E-PROJECTS-244 · Reopening a completed task

`state` · trigger `validate` · applies to Task · confidence high

When a task that was Completed moves to any status other than Completed or Cancelled, `completed_on` and `completed_by` are cleared, and `progress` is reset to 0 unless it was changed in the same save.

**Evidence** [task.py L249–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L249-L256) `Task.clear_completion_on_reopen`

**Tests cited** `TestTask.test_reopen_completed_task`

---

<a id="e-projects-245"></a>

### E-PROJECTS-245 · Template task relations must be templates

`validation` · trigger `validate` · applies to Task · confidence high

For a template task, its parent task and every task it depends on must also be templates.

**Refused when**

- Refused when the parent task of a template task is not a template.
- Refused when a predecessor of a template task is not a template.

**Evidence** [task.py L258–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L258-L261) `Task.validate_dependencies_for_template_task`; [task.py L263–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L263-L270) `Task.validate_parent_template_task`; [task.py L272–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L272-L280) `Task.validate_depends_on_tasks`

---

<a id="e-projects-246"></a>

### E-PROJECTS-246 · Completion date may not be in the future

`validation` · trigger `validate` · applies to Task · confidence high

A task whose completion date (`completed_on`) is later than today is refused on save. A completion date of today or earlier, or an empty one, passes this check.

**Refused when**

- Refused when Completed On is after today.

**Evidence** [task.py L282–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L282-L284) `Task.validate_completed_on`

---

<a id="e-projects-247"></a>

### E-PROJECTS-247 · Parent task must be a group

`validation` · trigger `validate` · applies to Task · confidence high

A `parent_task` that is not flagged `is_group` refuses the save.

**Refused when**

- Refused when the parent task is not a group task.

**Evidence** [task.py L286–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L286-L294) `Task.validate_parent_is_group`

**Tests cited** `TestTask.test_parent_task_must_be_group`

---

<a id="e-projects-248"></a>

### E-PROJECTS-248 · A group with children cannot become a normal task

`validation` · trigger `validate` · applies to Task · confidence high

When an existing task's `is_group` is switched off while other tasks name it as parent, the save is refused listing them.

**Refused when**

- Refused when child tasks exist.

**Evidence** [task.py L296–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L296-L305) `Task.validate_group_has_no_children`

**Tests cited** `TestTask.test_group_with_children_cannot_become_non_group`

---

<a id="e-projects-249"></a>

### E-PROJECTS-249 · Detecting a changed project task row

`calculation` · trigger `called-by:no caller found in the package` · applies to Project · confidence low

A helper treats a row as updated when the project is new or there is no stored task data, or when any of the given fields differs from the stored value for the row's `task_id`; otherwise it returns nothing.

**Open questions**

- No caller of this helper was found.

**Evidence** [project.py L256–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L256-L264) `Project.is_row_updated`

---

<a id="e-projects-250"></a>

### E-PROJECTS-250 · A task follows its parent task project

`defaulting` · trigger `validate` · applies to Task · confidence high

When a task with a `parent_task` gets a new parent or project: if it has no project and the parent has one, it takes the parent's project and company. Otherwise a project different from the parent's (empty counting as equal to empty) is refused.

**Refused when**

- Refused when the parent task belongs to a different project.

**Evidence** [task.py L307–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L307-L323) `Task.validate_parent_project`

**Tests cited** `TestTask.test_parent_task_must_be_in_the_same_project`, `TestTask.test_child_takes_the_company_of_the_inherited_project`

---

<a id="e-projects-251"></a>

### E-PROJECTS-251 · Project access needed when a task changes a project

`permission` · trigger `validate` · applies to Task, Project · confidence high

Saving a task recalculates its projects, so the user needs select permission on them. When `project` changes, both the previous and new project are checked (the new one is left to the web form check during a web form save). Otherwise, when `status`, `progress` or `task_weight` changes, the current project is checked. In web forms a project user passes without that permission; outside web forms the check is skipped when permissions are ignored.

**Refused when**

- Refused when the user may not select an affected project.

**Evidence** [task.py L325–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L325-L341) `Task.validate_project_access`; [task.py L343–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L343-L346) `Task.check_project_access`

---

<a id="e-projects-252"></a>

### E-PROJECTS-252 · A group cannot move while its children stay in another project

`validation` · trigger `validate` · applies to Task · confidence high

For an existing task whose `project` changed, if any direct child has a different project (empty counting as equal to empty), the save is refused.

**Refused when**

- Refused when child tasks are in another project.

**Evidence** [task.py L348–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L348-L361) `Task.validate_children_project`

**Tests cited** `TestTask.test_group_with_children_cannot_move_to_another_project`

---

<a id="e-projects-253"></a>

### E-PROJECTS-253 · No open task under a completed parent

`validation` · trigger `validate` · applies to Task · confidence high

A task not Completed or Cancelled that is newly placed under a parent whose status is Completed is refused. Keeping an existing parent is not rechecked.

**Refused when**

- Refused when an open task is added under a completed parent.

**Evidence** [task.py L363–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L363-L375) `Task.validate_parent_not_completed`

**Tests cited** `TestTask.test_open_task_under_completed_parent`

---

<a id="e-projects-254"></a>

### E-PROJECTS-254 · Dependency list text on a task

`calculation` · trigger `validate` · applies to Task · confidence high

`depends_on_tasks` is rebuilt as the comma-terminated list of predecessor names from `depends_on`. A name already contained as a substring of the text so far is skipped.

**Evidence** [task.py L377–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L377-L382) `Task.update_depends_on`

---

<a id="e-projects-255"></a>

### E-PROJECTS-255 · Task after-save effects

`automation` · trigger `on_update` · applies to Task · confidence high

After a save the task tree positions are updated, circular dependencies checked, the task removed from a previous parent's dependencies, dependents rescheduled, the current and previous project recalculated, assignments cleared for finished tasks and the task added to its parent's dependencies, in that order.

**Evidence** [task.py L387–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L387-L395) `Task.on_update`; [task.py L384–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L384-L385) `Task.update_nsm_model`

---

<a id="e-projects-256"></a>

### E-PROJECTS-256 · Assignments of finished tasks

`state` · trigger `on_update` · applies to Task · confidence high

A Completed task has its assignments closed; a Cancelled task has them cleared. Both ignore permissions.

**Evidence** [task.py L397–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L397-L401) `Task.unassign_todo`

---

<a id="e-projects-257"></a>

### E-PROJECTS-257 · Refreshing projects after task changes

`automation` · trigger `on_update and after_delete` · applies to Task, Project · confidence high

The task's project is recalculated unless the save came from the project itself (flag `from_project`). A project the task has just left is recalculated too.

**Evidence** [task.py L424–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L424-L426) `Task.update_project`; [task.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L428-L431) `Task.update_previous_project`

---

<a id="e-projects-258"></a>

### E-PROJECTS-258 · Circular dependency refusal

`validation` · trigger `on_update` · applies to Task · confidence high

Unless the recursion check is switched off (`ignore_recursion_check`), the dependency rows are walked from this task in both directions, breadth first. Reaching the task again is refused as a circular reference. Each direction stops after expanding 15 entries, so longer cycles can go undetected.

**Refused when**

- Refused when the task depends on itself through other tasks.

**Evidence** [task.py L433–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L433-L452) `Task.check_recursion`

**Tests cited** `TestTask.test_circular_reference`

---

<a id="e-projects-259"></a>

### E-PROJECTS-259 · When dependent tasks are rescheduled

`automation` · trigger `on_update` · applies to Task · confidence high

The schedule end is the later of expected end `exp_end_date` and actual end `act_end_date`. Without it, or when rescheduling is suppressed (`ignore_reschedule`), nothing moves. Dependents are tasks listing this one in their dependencies, except its own parent, and only those in the same project.

**Evidence** [task.py L454–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L454-L475) `Task.reschedule_dependent_tasks`; [task.py L495–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L495-L497) `Task.get_schedule_end_date`; [task.py L735–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L735-L736) `get_latest_date`

---

<a id="e-projects-260"></a>

### E-PROJECTS-260 · How a dependent task is moved

`calculation` · trigger `on_update` · applies to Task · confidence high

Only dependents with an expected start and status Open, Working or Overdue move. One starting at or before the schedule end moves to start after it. When this task's end moved earlier and the dependent started on the day after the old end, it moves back after the later of the new end and its other predecessors' ends, unless that is not earlier than the old end. Moved tasks are saved as reschedules, without the recursion check, so date conflicts only warn.

**Evidence** [task.py L476–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L476-L493) `Task.reschedule_dependent_tasks`

**Tests cited** `TestTask.test_reschedule_dependent_task`, `TestTask.test_reschedule_moves_dependents_back_when_end_moves_earlier`

---

<a id="e-projects-261"></a>

### E-PROJECTS-261 · Detecting that a task end moved earlier

`calculation` · trigger `called-by:reschedule_dependent_tasks` · applies to Task · confidence high

The old end is the schedule end before this save and counts only when its date is later than the new end date. For each dependent, the latest expected or actual end among its other predecessors is then collected.

**Evidence** [task.py L499–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L499-L503) `Task.get_previous_end_date_if_moved_earlier`; [task.py L505–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L505-L522) `Task.get_other_predecessor_end_dates`

---

<a id="e-projects-262"></a>

### E-PROJECTS-262 · Moving a task after a date

`calculation` · trigger `called-by:reschedule_dependent_tasks` · applies to Task · confidence high

The task's `exp_start_date` becomes the day after the given date at its previous time of day, and `exp_end_date`, if set, is shifted by the same amount. Weekends and holidays are not considered.

**Evidence** [task.py L524–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L524-L531) `Task.move_to_start_after`

---

<a id="e-projects-263"></a>

### E-PROJECTS-263 · Totals of a task from time logs

`calculation` · trigger `called-by:Timesheet.update_task_and_project` · applies to Task, Timesheet · confidence high

From submitted Timesheet Detail rows naming the task: `total_costing_amount` is the sum of `base_costing_amount`, `total_billing_amount` of `base_billing_amount`, `actual_time` of `hours`, `act_start_date` the earliest `from_time` and `act_end_date` the latest `to_time`.

**Evidence** [task.py L403–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L403-L422) `Task.update_time_and_costing`

---

<a id="e-projects-264"></a>

### E-PROJECTS-264 · Web form access to a task project

`permission` · trigger `validate` · applies to Task, Project User · confidence high

In a web form save of a new task or one whose project changes, the user needs write permission on the project or must be listed as its project user; otherwise the save is refused.

**Refused when**

- Refused when a web user creates or moves a task into a project they neither can write nor belong to.

**Evidence** [task.py L540–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L540-L555) `Task.validate_web_form_project_permission`; [task.py L533–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L533-L538) `Task.has_webform_permission`

---

<a id="e-projects-265"></a>

### E-PROJECTS-265 · Parent task keeps its children as dependencies

`automation` · trigger `on_update` · applies to Task · confidence high

A task with a parent is appended to the parent's `depends_on` with its subject when not already there, and the parent is saved.

**Evidence** [task.py L557–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L557-L564) `Task.populate_depends_on`

---

<a id="e-projects-266"></a>

### E-PROJECTS-266 · Leaving a parent removes the dependency

`automation` · trigger `on_update and on_trash` · applies to Task · confidence high

When the parent changes (or the task is deleted) the row for this task is removed from that parent's `depends_on`, and the parent saved ignoring permissions if anything was removed.

**Evidence** [task.py L566–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L566-L569) `Task.remove_from_previous_parent_depends_on`; [task.py L571–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L571-L579) `Task.remove_from_parent_depends_on`

---

<a id="e-projects-267"></a>

### E-PROJECTS-267 · Deleting a task

`validation` · trigger `on_trash` · applies to Task · confidence high

A task with child tasks cannot be deleted. Otherwise the user needs access to its project (project users pass), the task is removed from its parent's dependencies and the tree updated, and after deletion the project is recalculated.

**Refused when**

- Refused when child tasks exist.
- Refused when the user may not access the project.

**Evidence** [task.py L581–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L581-L588) `Task.on_trash`; [task.py L590–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L590-L591) `Task.after_delete`

**Tests cited** `TestTask.test_delete_child_task`

---

<a id="e-projects-268"></a>

### E-PROJECTS-268 · Overdue test and marking

`state` · trigger `called-by:set_tasks_as_overdue` · applies to Task · confidence high

A task is overdue when it has an `exp_end_date` whose date is before today. Marking it sets status Overdue directly, without validation or changing the modification time, unless it is Cancelled or Completed, and recalculates its project.

**Evidence** [task.py L594–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L594-L595) `Task.is_overdue`; [task.py L597–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L597-L600) `Task.update_status`

---

<a id="e-projects-269"></a>

### E-PROJECTS-269 · Daily overdue job

`automation` · trigger `scheduler:daily_maintenance` · applies to Task · confidence high

Once a day every task not Cancelled, Completed or Template is re-evaluated for Overdue, except Pending Review tasks whose `review_date` is after today.

**Evidence** [task.py L636–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L636-L646) `set_tasks_as_overdue`; [hooks.py L568–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L568-L582) `<module>`

**Tests cited** `TestTask.test_overdue`

---

<a id="e-projects-270"></a>

### E-PROJECTS-270 · Listing child tasks before un-grouping

`permission` · trigger `api:erpnext.projects.doctype.task.task.check_if_child_exists` · applies to Task · confidence high

With read permission on the task, returns links to all tasks whose `parent_task` is it.

**Refused when**

- Refused without read permission on the task.

**Evidence** [task.py L603–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L603-L608) `check_if_child_exists`

---

<a id="e-projects-271"></a>

### E-PROJECTS-271 · Project search for the task form

`report` · trigger `api:erpnext.projects.doctype.task.task.get_project` · applies to Project · confidence high

A permission-filtered search of projects matching the text on the name or any Project search field, ordered by name with paging.

**Evidence** [task.py L611–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L611-L624) `get_project`

---

<a id="e-projects-272"></a>

### E-PROJECTS-272 · Bulk task status change

`state` · trigger `api:erpnext.projects.doctype.task.task.set_multiple_status` · applies to Task · confidence high

The POST method sets the given status on each named task and saves it normally, so all task validations and permissions apply.

**Evidence** [task.py L627–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L627-L633) `set_multiple_status`

---

<a id="e-projects-273"></a>

### E-PROJECTS-273 · Making a timesheet from a task

`automation` · trigger `api:erpnext.projects.doctype.task.task.make_timesheet` · applies to Task, Timesheet · confidence high

Builds an unsaved Timesheet with `parent_project` set to the task's project and one row with the task, project, `hours` equal to `actual_time`, and `completed` when the task is Completed.

**Evidence** [task.py L649–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L649-L672) `make_timesheet`; [task.py L651–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L651-L661) `make_timesheet.set_missing_values`

---

<a id="e-projects-274"></a>

### E-PROJECTS-274 · Task tree children

`report` · trigger `api:erpnext.projects.doctype.task.task.get_children` · applies to Task · confidence high

Returns permission-filtered tasks with `docstatus` below 2 under the given task or expanded parent, or root tasks (empty parent) at the root, optionally of one project, ordered by name, with subject as title and `is_group` as expandable.

**Evidence** [task.py L675–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L675-L700) `get_children`

---

<a id="e-projects-275"></a>

### E-PROJECTS-275 · Adding a task from the tree

`automation` · trigger `api:erpnext.projects.doctype.task.task.add_node` · applies to Task · confidence high

The POST method builds a task from the form values with the subject as name field; a parent equal to All Tasks or to the project is cleared, and the task is inserted with normal permissions.

**Evidence** [task.py L703–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L703-L714) `add_node`

---

<a id="e-projects-276"></a>

### E-PROJECTS-276 · Adding several tasks at once

`automation` · trigger `api:erpnext.projects.doctype.task.task.add_multiple_tasks` · applies to Task · confidence high

Each row with a `subject` becomes a new task. When the parent is All Tasks or the project itself the tasks are roots in that project; otherwise they go under the parent and take its project.

**Evidence** [task.py L717–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L717-L732) `add_multiple_tasks`

---

<a id="e-projects-277"></a>

### E-PROJECTS-277 · Task index and dashboard

`data-model` · trigger `called-by:framework` · applies to Task · confidence high

Tasks are indexed on `lft` and `rgt`. The Task dashboard links activity such as Timesheet, and other documents, through the `task` field.

**Evidence** [task.py L739–740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L739-L740) `on_doctype_update`; [task_dashboard.py L4–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task_dashboard.py#L4-L10) `get_data`

---

<a id="e-projects-278"></a>

### E-PROJECTS-278 · Timesheet validation order

`validation` · trigger `validate` · applies to Timesheet · confidence high

Saving a timesheet runs in order: status, user, missing from times, row date checks, hours and billing hours, project/task/activity and overlap checks, access check on tasks and projects, cancelled task check, header dates, exchange rate, rates and amounts, header totals and percent billed.

**Evidence** [timesheet.py L71–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L71-L84) `Timesheet.validate`

---

<a id="e-projects-279"></a>

### E-PROJECTS-279 · Exchange rate of a timesheet

`defaulting` · trigger `validate` · applies to Timesheet · confidence high

With no `currency` or the company currency the `exchange_rate` is 1. If the currency changed while the rate did not, the rate for `start_date` is fetched. Otherwise a rate of 0 or 1 is replaced by the looked-up rate when one is found, and a rate with value 0 is set to the lookup result even if empty; other rates are kept. The company currency falls back to the global default.

**Formula**

company currency -&gt; exchange_rate = 1

**Evidence** [timesheet.py L86–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L86-L98) `Timesheet.set_exchange_rate`; [timesheet.py L100–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L100-L105) `Timesheet.is_currency_changed`; [timesheet.py L116–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L116-L119) `Timesheet.get_company_currency`

**Tests cited** `TestTimesheet.test_exchange_rate_follows_a_changed_currency`, `TestTimesheet.test_foreign_currency_timesheet_gets_the_exchange_rate_on_its_start_date`

---

<a id="e-projects-280"></a>

### E-PROJECTS-280 · Submit requires an exchange rate

`validation` · trigger `before_submit` · applies to Timesheet · confidence high

Submitting is refused when `exchange_rate` is zero; the user must set a rate or create a Currency Exchange record.

**Refused when**

- Refused when no exchange rate exists for the currency pair on the start date.

**Evidence** [timesheet.py L221–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L221-L222) `Timesheet.before_submit`; [timesheet.py L107–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L107-L114) `Timesheet.validate_exchange_rate`

**Tests cited** `TestTimesheet.test_foreign_currency_timesheet_without_an_exchange_rate_cannot_be_submitted`

---

<a id="e-projects-281"></a>

### E-PROJECTS-281 · No time on cancelled tasks

`validation` · trigger `validate` · applies to Timesheet, Timesheet Detail · confidence high

If any time log names a task with status Cancelled, the save is refused listing those tasks.

**Refused when**

- Refused when time is logged against a cancelled task.

**Evidence** [timesheet.py L121–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L121-L130) `Timesheet.validate_tasks_not_cancelled`

**Tests cited** `TestTask.test_timesheet_on_cancelled_task`

---

<a id="e-projects-282"></a>

### E-PROJECTS-282 · Discarded draft timesheet

`state` · trigger `on_discard` · applies to Timesheet · confidence high

Discarding a draft timesheet sets its `status` field to Cancelled directly in the database, without running the save validations.

**Evidence** [timesheet.py L132–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L132-L133) `Timesheet.on_discard`

---

<a id="e-projects-283"></a>

### E-PROJECTS-283 · Changes after submit

`permission` · trigger `before_update_after_submit and on_update_after_submit` · applies to Timesheet, Timesheet Detail · confidence high

On a submitted timesheet, access is checked for the tasks and projects of rows whose totals-relevant values change or were removed. Then mandatory row fields are rechecked, tasks and projects updated, and the time logs revalidated.

**Evidence** [timesheet.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L135-L136) `Timesheet.before_update_after_submit`; [timesheet.py L138–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L138-L141) `Timesheet.on_update_after_submit`

---

<a id="e-projects-284"></a>

### E-PROJECTS-284 · Which row changes affect totals

`calculation` · trigger `called-by:get_time_logs_that_change_totals` · applies to Timesheet, Timesheet Detail · confidence high

A row changes totals when task, project, from time, to time, hours, costing or billing amount (entered or base) or the completed flag differs from the saved row, unrounded. Both versions of changed rows and all removed rows are returned.

**Evidence** [timesheet.py L293–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L293-L302) `Timesheet.get_time_logs_that_change_totals`; [timesheet.py L437–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L437-L458) `get_values_used_in_totals`

---

<a id="e-projects-285"></a>

### E-PROJECTS-285 · Task and project access for time logs

`permission` · trigger `validate` · applies to Timesheet, Timesheet Detail · confidence high

Unless permissions are ignored, the user needs select permission on every task in the rows, every project in the rows and the current project of each such task, because they are saved without permission checks.

**Refused when**

- Refused when the user may not select a task.
- Refused when the user may not select a project.

**Evidence** [timesheet.py L304–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L304-L323) `Timesheet.check_task_and_project_access`; [timesheet.py L71–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L71-L84) `Timesheet.validate`

---

<a id="e-projects-286"></a>

### E-PROJECTS-286 · Time log hours and billing hours

`calculation` · trigger `validate` · applies to Timesheet, Timesheet Detail · confidence high

For rows with both from and to time, `hours` is the time difference in hours, billing hours are updated, and a row billing more hours than worked gets an orange warning, not a refusal.

**Formula**

hours = to_time - from_time

**Evidence** [timesheet.py L143–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L143-L148) `Timesheet.calculate_hours`; [timesheet_detail.py L60–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L60-L63) `TimesheetDetail.calculate_hours`; [timesheet_detail.py L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L155-L162) `TimesheetDetail.validate_billing_hours`

---

<a id="e-projects-287"></a>

### E-PROJECTS-287 · Billing hours defaulting

`defaulting` · trigger `validate` · applies to Timesheet Detail · confidence high

A non-billable row has `billing_hours` 0. A billable row takes `hours` when billing hours are zero, or when the worked hours changed since the last save while billing hours did not. Worked hours come from the times when both are set, else from `hours`.

**Evidence** [timesheet_detail.py L65–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L65-L72) `TimesheetDetail.update_billing_hours`; [timesheet_detail.py L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L74-L80) `TimesheetDetail.is_hours_changed`; [timesheet_detail.py L82–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L82-L86) `TimesheetDetail.get_hours`; [timesheet.py L180–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L180-L182) `Timesheet.update_billing_hours`

---

<a id="e-projects-288"></a>

### E-PROJECTS-288 · Header totals of a timesheet

`calculation` · trigger `validate` · applies to Timesheet · confidence high

All rows add to total hours and costing amounts. Only billable rows add to billable hours and billing amounts, and among them rows with a `sales_invoice` add to billed hours and amounts, in document and base currency. A non-billable row has `billing_rate` set to 0.

**Evidence** [timesheet.py L150–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L150-L171) `Timesheet.calculate_total_amounts`; [timesheet.py L422–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L422-L424) `Timesheet.update_time_rates`

---

<a id="e-projects-289"></a>

### E-PROJECTS-289 · Percent billed of a timesheet

`calculation` · trigger `validate` · applies to Timesheet · confidence high

Percent billed is billed amount over billable amount times 100 when both are positive; otherwise billed hours over billable hours when both are positive; otherwise 0.

**Formula**

per_billed = total_billed_amount * 100 / total_billable_amount

**Evidence** [timesheet.py L173–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L173-L178) `Timesheet.calculate_percentage_billed`

**Tests cited** `TestTimesheet.test_per_billed_hours`, `TestTimesheet.test_per_billed_amount`

---

<a id="e-projects-290"></a>

### E-PROJECTS-290 · Timesheet status

`state` · trigger `validate` · applies to Timesheet · confidence high

Status follows `docstatus` (Draft, Submitted, Cancelled), becomes Billed when `per_billed` at field precision is at least 100, Partially Billed when between 0 and 100, and Completed when the header has a `sales_invoice`, which overrides the others.

**Evidence** [timesheet.py L184–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L184-L194) `Timesheet.set_status`

---

<a id="e-projects-291"></a>

### E-PROJECTS-291 · Timesheet user and header dates

`defaulting` · trigger `validate` · applies to Timesheet · confidence high

`user` is the employee's `user_id`, or the document owner without an employee. Unless cancelled, `start_date` is the earliest row `from_time` date and `end_date` the latest `to_time` date.

**Evidence** [timesheet.py L196–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L196-L197) `Timesheet.set_user`; [timesheet.py L199–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L199-L206) `Timesheet.set_dates`

---

<a id="e-projects-292"></a>

### E-PROJECTS-292 · Cancelling a timesheet

`state` · trigger `before_cancel and on_cancel` · applies to Timesheet, Timesheet Detail · confidence high

Cancel sets the status, refuses any change to time logs sent with the cancel, checks task and project access for all rows and then updates tasks and projects.

**Refused when**

- Refused when time logs differ from the saved rows.

**Evidence** [timesheet.py L208–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L208-L216) `Timesheet.before_cancel`; [timesheet.py L218–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L218-L219) `Timesheet.on_cancel`

---

<a id="e-projects-293"></a>

### E-PROJECTS-293 · Mandatory time log fields

`validation` · trigger `on_submit and on_update_after_submit` · applies to Timesheet Detail · confidence high

On submit every row needs `from_time`; on later saves a row may lack it if it has `to_time`. With an employee on the timesheet, `activity_type` is required. Hours must not be zero.

**Refused when**

- Refused when times are missing.
- Refused when the activity type is missing for an employee timesheet.
- Refused when hours are zero.

**Evidence** [timesheet.py L228–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L228-L239) `Timesheet.validate_mandatory_fields`; [timesheet.py L224–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L224-L226) `Timesheet.on_submit`

---

<a id="e-projects-294"></a>

### E-PROJECTS-294 · Updating tasks and projects from time logs

`automation` · trigger `on_submit, on_cancel and on_update_after_submit` · applies to Timesheet, Task, Project · confidence high

Each distinct task gets its time and costing totals recalculated and its status derived from time logs, saved ignoring permissions; a newly completed one without `completed_on` takes the last completed log's date, capped at today. Each distinct project is then recalculated and saved ignoring permissions.

**Evidence** [timesheet.py L241–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L241-L262) `Timesheet.update_task_and_project`; [timesheet.py L218–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L218-L219) `Timesheet.on_cancel`

**Tests cited** `TestTimesheet.test_task_completed_by_a_time_log_is_completed_on_the_log_date`

---

<a id="e-projects-295"></a>

### E-PROJECTS-295 · Task status from time logs

`state` · trigger `called-by:update_task_and_project` · applies to Task, Timesheet · confidence high

A Completed or Cancelled task keeps its status. Otherwise, from submitted rows for the task: none gives Open, any row marked completed gives Completed, else Working.

**Evidence** [timesheet.py L461–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L461-L473) `get_task_status`; [timesheet.py L476–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L476-L481) `get_last_completed_log_time`

**Tests cited** `TestTimesheet.test_task_status_follows_its_remaining_time_logs`

---

<a id="e-projects-296"></a>

### E-PROJECTS-296 · Missing from time is derived

`defaulting` · trigger `validate` · applies to Timesheet Detail · confidence high

A row with `to_time` and positive `hours` but no `from_time` starts that many hours before its `to_time`.

**Formula**

from_time = to_time - hours

**Evidence** [timesheet.py L264–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L264-L271) `Timesheet.set_missing_from_time`

---

<a id="e-projects-297"></a>

### E-PROJECTS-297 · Row date and hour checks

`validation` · trigger `validate` · applies to Timesheet Detail · confidence high

Negative `hours` or a `to_time` before `from_time` refuses the save.

**Refused when**

- Refused when hours are negative.
- Refused when to time is before from time.

**Evidence** [timesheet.py L273–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L273-L275) `Timesheet.validate_dates`; [timesheet_detail.py L122–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L122-L127) `TimesheetDetail.validate_dates`

---

<a id="e-projects-298"></a>

### E-PROJECTS-298 · Per-row checks on save

`validation` · trigger `validate` · applies to Timesheet Detail · confidence high

Each row gets its to time set, overlap check, project taken from its task, parent project check, task project check and, when the activity type differs from the one saved on a submitted version (always for drafts), the disabled activity check.

**Evidence** [timesheet.py L277–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L277-L291) `Timesheet.validate_time_logs`; [timesheet.py L330–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L330-L332) `Timesheet.set_project`; [timesheet.py L334–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L334-L336) `Timesheet.validate_project`

---

<a id="e-projects-299"></a>

### E-PROJECTS-299 · Row end time from hours

`defaulting` · trigger `validate` · applies to Timesheet Detail · confidence high

With `from_time` and `hours`, `to_time` is reset to from time plus hours when it differs by one second or more.

**Formula**

to_time = from_time + hours

**Evidence** [timesheet_detail.py L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L46-L53) `TimesheetDetail.set_to_time`

---

<a id="e-projects-300"></a>

### E-PROJECTS-300 · Row project follows the task

`defaulting` · trigger `validate` · applies to Timesheet Detail, Task · confidence high

On save, a time log row that names a task but has no project takes the project stored on that task. A row that already has a project keeps it.

**Evidence** [timesheet_detail.py L55–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L55-L58) `TimesheetDetail.set_project`

---

<a id="e-projects-301"></a>

### E-PROJECTS-301 · Row project must match the timesheet and task

`validation` · trigger `validate` · applies to Timesheet Detail · confidence high

When the timesheet has a `parent_project` every row must carry that project. A row's task, if it has a project, must be in the row's project.

**Refused when**

- Refused when a row project differs from the header project.
- Refused when the task belongs to another project.

**Evidence** [timesheet_detail.py L129–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L129-L136) `TimesheetDetail.validate_parent_project`; [timesheet_detail.py L138–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L138-L147) `TimesheetDetail.validate_task_project`

---

<a id="e-projects-302"></a>

### E-PROJECTS-302 · Disabled activity types are refused

`validation` · trigger `validate` · applies to Timesheet Detail, Activity Type · confidence high

A time log row whose Activity Type is flagged `disabled` refuses the save, naming the row and the activity type. A row without an activity type passes this check.

**Refused when**

- Refused when the activity type is disabled.

**Evidence** [timesheet_detail.py L149–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L149-L153) `TimesheetDetail.validate_activity_type`

---

<a id="e-projects-303"></a>

### E-PROJECTS-303 · Overlap checks and their switches

`validation` · trigger `validate` · applies to Timesheet, Projects Settings · confidence high

Each row is checked against other time of the same `user` and of the same `employee`, unless Projects Settings `ignore_user_time_overlap` or `ignore_employee_time_overlap` respectively is on, or the value is empty. An overlap refuses the save.

**Settings**

- Projects Settings.ignore_user_time_overlap
- Projects Settings.ignore_employee_time_overlap

**Refused when**

- Refused when times overlap.

**Evidence** [timesheet.py L325–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L325-L328) `Timesheet.validate_overlap`; [timesheet.py L338–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L338-L349) `Timesheet.validate_overlap_for`

**Tests cited** `TestTimesheet.test_user_time_overlap`, `TestTimesheet.test_timesheet_time_overlap`

---

<a id="e-projects-304"></a>

### E-PROJECTS-304 · How overlap is detected

`calculation` · trigger `called-by:validate_overlap_for` · applies to Timesheet Detail · confidence high

Overlap with other draft or submitted timesheets means the row starts or ends strictly inside an existing log, or covers it entirely; logs touching end to start do not overlap. Rows of the same timesheet sharing the same value are compared the same way, and such an internal overlap reports the timesheet itself.

**Evidence** [timesheet.py L351–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L351-L381) `Timesheet.get_overlap_for`; [timesheet.py L383–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L383-L403) `Timesheet.check_internal_overlap`

**Tests cited** `TestTimesheet.test_timesheet_not_overlapping_with_continuous_timelogs`

---

<a id="e-projects-305"></a>

### E-PROJECTS-305 · Refetching rates after an employee change

`defaulting` · trigger `validate` · applies to Timesheet · confidence high

When the employee of a saved timesheet changes, a row with an activity type whose `billing_rate` or `costing_rate` still equals the saved value has that rate cleared so it is fetched again; then every row's cost is updated.

**Evidence** [timesheet.py L405–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L405-L410) `Timesheet.update_cost`; [timesheet.py L412–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L412-L420) `Timesheet.clear_unchanged_rates`

---

<a id="e-projects-306"></a>

### E-PROJECTS-306 · Row rates and amounts

`calculation` · trigger `validate` · applies to Timesheet Detail, Activity Cost · confidence high

A missing costing rate, or billing rate on a billable row, is filled from the activity cost when the row has an activity type and a non-zero exchange rate; entered rates are kept. Amounts are billing rate times billing hours and costing rate times hours; base rates and amounts multiply by the exchange rate, rounded to field precision.

**Formula**

billing_amount = billing_rate * billing_hours; costing_amount = costing_rate * hours; base = value * exchange_rate

**Evidence** [timesheet_detail.py L88–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L88-L120) `TimesheetDetail.update_cost`

---

<a id="e-projects-307"></a>

### E-PROJECTS-307 · Removing an invoice link from time logs

`state` · trigger `on_cancel` · applies to Timesheet, Timesheet Detail · confidence high

Cancelling a Sales Invoice loads each timesheet of its `timesheets` rows, unlinks the time logs carrying that invoice in `sales_invoice`, recalculates totals, percent billed and status, and writes all rows of the timesheet directly without validation after submit.

**Evidence** [timesheet.py L426–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L426-L434) `Timesheet.unlink_sales_invoice`; [sales_invoice.py L905–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L905-L910) `SalesInvoice.unlink_sales_invoice_from_timesheets`

---

<a id="e-projects-308"></a>

### E-PROJECTS-308 · Unbilled time logs for invoicing

`report` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_projectwise_timesheet_data` · applies to Timesheet, Timesheet Detail · confidence high

Returns submitted, billable time logs without a `sales_invoice` from timesheets the user may list, restricted to permitted or blank projects, optionally filtered by project, timesheet, customer (or blank customer) and from date range, ordered by `from_time`.

**Evidence** [timesheet.py L484–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L484-L540) `get_projectwise_timesheet_data`

---

<a id="e-projects-309"></a>

### E-PROJECTS-309 · Converted rate of one time log

`report` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_timesheet_detail_rate` · applies to Timesheet, Timesheet Detail · confidence high

Returns a time log's `billing_amount`, converted from the timesheet currency into the asked currency when the timesheet has one; 0 when not found or not permitted.

**Evidence** [timesheet.py L543–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L543-L576) `get_timesheet_detail_rate`

---

<a id="e-projects-310"></a>

### E-PROJECTS-310 · Timesheet picker for invoices

`report` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_timesheet` · applies to Timesheet, Timesheet Detail · confidence high

Lists distinct permitted timesheets with status Submitted or Payslip, submitted rows and a positive `total_billable_amount`, matching the text, optionally with rows of a given project, ordered and paged.

**Evidence** [timesheet.py L579–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L579-L611) `get_timesheet`

---

<a id="e-projects-311"></a>

### E-PROJECTS-311 · Billable figures of a timesheet

`report` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_timesheet_data` · applies to Timesheet, Timesheet Detail · confidence medium

With a project, the first unbilled log of that project on the timesheet gives hours, amount and row id (the amount key is read from a field the log query does not return). Without one, hours are `total_billable_hours` and amount is billable minus billed amount.

**Open questions**

- The project branch reads `billing_amt`, which the log query does not select.

**Evidence** [timesheet.py L614–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L614-L632) `get_timesheet_data`

---

<a id="e-projects-312"></a>

### E-PROJECTS-312 · Sales Invoice from a timesheet

`automation` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.make_sales_invoice` · applies to Timesheet, Sales Invoice · confidence high

Requires read permission on the timesheet. Builds an unsaved invoice for the unbilled billable hours, with an average rate, company, project (header project, or the single project of unbilled rows), customer and its price list, currency, an optional item line, and one `timesheets` row per unbilled billable log, then recalculates.

**Refused when**

- Refused when there are no billable hours.
- Refused when all billable hours are already billed.

**Formula**

billing_rate = (total_billable_amount - total_billed_amount) / (total_billable_hours - total_billed_hours)

**Evidence** [timesheet.py L635–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L635-L687) `make_sales_invoice`

**Tests cited** `TestTimesheet.test_sales_invoice_from_timesheet`, `TestTimesheet.test_sales_invoice_from_timesheet_needs_timesheet_read`

---

<a id="e-projects-313"></a>

### E-PROJECTS-313 · Permission to read activity rates

`permission` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_activity_cost` · applies to Activity Cost, Activity Type, Employee · confidence high

The rate lookup is refused without read permission on Timesheet, without select permission on a named Activity Type, or on the given Employee.

**Refused when**

- Refused without Timesheet read permission.
- Refused without access to the activity type.
- Refused without access to the employee.

**Evidence** [timesheet.py L690–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L690-L710) `get_activity_cost`

---

<a id="e-projects-314"></a>

### E-PROJECTS-314 · Activity rate lookup and conversion

`calculation` · trigger `called-by:TimesheetDetail.update_cost` · applies to Activity Cost, Activity Type · confidence high

Rates come from the Activity Cost of the employee and activity type, else the Activity Cost with no employee, else the Activity Type. In a currency other than the global default they are converted at the transaction date rate; a missing rate is refused.

**Refused when**

- Refused when no exchange rate is found for the date.

**Evidence** [timesheet.py L713–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L713-L752) `_get_activity_cost`

**Tests cited** `TestTimesheet.test_employee_activity_cost_is_converted_to_the_timesheet_currency`, `TestTimesheet.test_default_activity_cost_applies_to_employees_without_their_own`

---

<a id="e-projects-315"></a>

### E-PROJECTS-315 · Timesheet calendar events

`report` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_events` · applies to Timesheet, Timesheet Detail · confidence high

Returns permission-filtered time logs of draft and submitted timesheets overlapping the window, titled with the timesheet and hours rounded to 2 decimals, not all-day.

**Evidence** [timesheet.py L755–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L755-L781) `get_events`

---

<a id="e-projects-316"></a>

### E-PROJECTS-316 · Portal timesheet list

`report` · trigger `api:portal` · applies to Timesheet, Timesheet Detail · confidence high

Website users linked to customers see submitted timesheet rows tied to their non-cancelled Sales Invoices or their projects, ordered by `end_date` and paged; others get nothing. The list context sets the title, sidebar, search and templates, and the Timesheet dashboard links Sales Invoice.

**Evidence** [timesheet.py L784–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L784-L831) `get_timesheets_list`; [timesheet.py L834–843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L834-L843) `get_list_context`; [timesheet_dashboard.py L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet_dashboard.py#L4-L8) `get_data`

---

<a id="e-projects-317"></a>

### E-PROJECTS-317 · Daily Timesheet Summary: filters

`report` · trigger `report:Daily Timesheet Summary` · applies to Timesheet, Timesheet Detail · confidence high

The date range is validated first. With a from or to date the day bounds 00:00:00 and 24:00:00 are used: rows must start at or after the from date and before the end of the to date. Only submitted timesheets (`docstatus` 1) the user's permission conditions allow are included.

**Refused when**

- The framework date range check refuses an invalid range.

**Evidence** [daily_timesheet_summary.py L12–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.py#L12-L24) `execute`; [daily_timesheet_summary.py L57–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.py#L57-L68) `get_conditions`

---

<a id="e-projects-318"></a>

### E-PROJECTS-318 · Daily Timesheet Summary: rows

`report` · trigger `report:Daily Timesheet Summary` · applies to Timesheet, Timesheet Detail · confidence high

One row per time log: timesheet, employee and name, from and to time, hours, activity type, task, project and timesheet status, ordered by timesheet name.

**Evidence** [daily_timesheet_summary.py L42–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.py#L42-L54) `get_data`; [daily_timesheet_summary.py L27–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.py#L27-L39) `get_column`

---

<a id="e-projects-319"></a>

### E-PROJECTS-319 · Delayed Tasks Summary: rows and delay

`report` · trigger `report:Delayed Tasks Summary` · applies to Task · confidence high

After a date range check, permitted tasks are listed with a delay in days: with an `exp_end_date`, completion date minus it when `completed_on` is set, 0 for Completed without it, otherwise today minus it; 0 without an end date. Negative delays mean early. Rows are sorted by delay, largest first.

**Formula**

delay = date_diff(completed_on or today, exp_end_date)

**Evidence** [delayed_tasks_summary.py L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py#L12-L19) `execute`; [delayed_tasks_summary.py L22–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py#L22-L59) `get_data`

**Tests cited** `TestDelayedTasksSummary.test_delayed_tasks_summary`

---

<a id="e-projects-320"></a>

### E-PROJECTS-320 · Delayed Tasks Summary: filters and columns

`report` · trigger `report:Delayed Tasks Summary` · applies to Task · confidence high

Template and Cancelled tasks are excluded. Priority, status and project filter directly (a chosen status replaces the Cancelled exclusion). From date requires `exp_end_date` on or after it; to date requires `exp_start_date` before the following day.

**Evidence** [delayed_tasks_summary.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py#L62-L73) `get_conditions`; [delayed_tasks_summary.py L108–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py#L108-L137) `get_columns`

---

<a id="e-projects-321"></a>

### E-PROJECTS-321 · Delayed Tasks Summary: chart

`report` · trigger `report:Delayed Tasks Summary` · applies to Task · confidence high

Tasks with delay above 0 count as Delayed and the rest as On Track, shown as a percentage chart with only the non-empty groups.

**Evidence** [delayed_tasks_summary.py L76–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py#L76-L105) `get_chart_data`

---

<a id="e-projects-322"></a>

### E-PROJECTS-322 · Project Summary: rows and task counts

`report` · trigger `report:Project Summary` · applies to Project, Task · confidence high

Permitted projects matching the filters, ordered by `expected_end_date`, show status, type, `percent_complete`, dates and counts of all tasks, Completed tasks and tasks with status Overdue. Task counts are read without a permission filter.

**Evidence** [project_summary.py L9–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L9-L31) `execute`; [project_summary.py L34–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L34-L49) `set_task_counts`; [project_summary.py L52–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L52-L90) `get_columns`

**Tests cited** `TestProjectSummary.test_restricted_user_sees_only_permitted_projects`

---

<a id="e-projects-323"></a>

### E-PROJECTS-323 · Project Summary: chart and totals

`report` · trigger `report:Project Summary` · applies to Project · confidence high

A stacked bar chart shows overdue, completed and total tasks for the first 30 projects. The header shows average completion (green above 50, else red), total, completed and overdue tasks (green only when none are overdue); nothing when there are no projects.

**Formula**

average completion = sum(percent_complete) / number of projects

**Evidence** [project_summary.py L93–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L93-L117) `get_chart_data`; [project_summary.py L120–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L120-L154) `get_report_summary`

---

<a id="e-projects-324"></a>

### E-PROJECTS-324 · Project Wise Stock Tracking: rows

`report` · trigger `report:Project wise Stock Tracking` · applies to Project · confidence high

Every project with `docstatus` below 2 is listed without filters or permission filtering, with purchased, issued and delivered item costs (0 when absent), name, status, company, customer, `estimated_costing` as project value and expected dates.

**Evidence** [project_wise_stock_tracking.py L9–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L9-L34) `execute`; [project_wise_stock_tracking.py L53–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L53-L67) `get_project_details`; [project_wise_stock_tracking.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L37-L50) `get_columns`

---

<a id="e-projects-325"></a>

### E-PROJECTS-325 · Project Wise Stock Tracking: purchased cost

`calculation` · trigger `report:Project wise Stock Tracking` · applies to Project, Purchase Receipt, Purchase Invoice · confidence high

Purchased cost per project is the sum of `base_net_amount` of submitted Purchase Receipt Item rows with a project plus submitted Purchase Invoice rows with a project on invoices that update stock.

**Evidence** [project_wise_stock_tracking.py L70–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L70-L90) `get_purchased_items_cost`; [project_wise_stock_tracking.py L140–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L140-L145) `sum_amount_by_project`

---

<a id="e-projects-326"></a>

### E-PROJECTS-326 · Project Wise Stock Tracking: issued cost

`calculation` · trigger `report:Project wise Stock Tracking` · applies to Project, Stock Entry · confidence high

Issued cost is the sum of `amount` of submitted Stock Entry rows without a target warehouse (`t_warehouse`), using the row project, else the header project.

**Evidence** [project_wise_stock_tracking.py L93–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L93-L115) `get_issued_items_cost`

---

<a id="e-projects-327"></a>

### E-PROJECTS-327 · Project Wise Stock Tracking: delivered cost

`calculation` · trigger `report:Project wise Stock Tracking` · applies to Project, Delivery Note, Sales Invoice · confidence high

Delivered cost is the negated sum of `stock_value_difference` of uncancelled Stock Ledger Entry rows from Delivery Notes and Sales Invoices, grouped by the item row project, else the ledger project.

**Formula**

delivered = -sum(stock_value_difference)

**Evidence** [project_wise_stock_tracking.py L118–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L118-L137) `get_delivered_items_cost`

**Tests cited** `TestProjectWiseStockTracking.test_delivered_cost_is_stock_value`, `TestProjectWiseStockTracking.test_delivered_cost_follows_row_project`

---

<a id="e-projects-328"></a>

### E-PROJECTS-328 · Timesheet Billing Summary: filters and data

`report` · trigger `report:Timesheet Billing Summary` · applies to Timesheet, Timesheet Detail · confidence high

After a date range check, permitted time log rows are read, filtered by employee, row project and row `from_time` within the from date and the end of the to date; submitted timesheets only, or also drafts with `include_draft_timesheets`. Billing amount is in company currency (`base_billing_amount`), ordered by `from_time`, and passed through the framework's permission filtering.

**Settings**

- report filter include_draft_timesheets

**Evidence** [timesheet_billing_summary.py L12–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L12-L27) `execute`; [timesheet_billing_summary.py L97–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L97-L128) `get_data`

**Tests cited** `TestTimesheetBillingSummary.test_billing_amount_in_company_currency`

---

<a id="e-projects-329"></a>

### E-PROJECTS-329 · Timesheet Billing Summary: columns

`report` · trigger `report:Timesheet Billing Summary` · applies to Timesheet, Timesheet Detail · confidence high

Columns are date, project, employee, timesheet, working hours, billing hours and billing amount. The grouping column comes first and stays visible; a filtered project or employee column is hidden otherwise.

**Evidence** [timesheet_billing_summary.py L30–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L30-L94) `get_columns`

---

<a id="e-projects-330"></a>

### E-PROJECTS-330 · Timesheet Billing Summary: grouping and totals

`report` · trigger `report:Timesheet Billing Summary` · applies to Timesheet, Timesheet Detail · confidence high

Totals of hours, billing hours and billing amount are computed before grouping. With a group field, rows are grouped (by day for dates), groups sorted with empty last, each with summed header row followed by indented detail rows.

**Evidence** [timesheet_billing_summary.py L131–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L131-L165) `group_by`; [timesheet_billing_summary.py L168–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L168-L171) `get_group_value`; [timesheet_billing_summary.py L174–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L174-L202) `get_report_summary`

---

<a id="e-projects-331"></a>

### E-PROJECTS-331 · Task link search

`report` · trigger `api:erpnext.projects.utils.query_task` · applies to Task · confidence high

A permission-filtered search of tasks whose search field or `subject` contains the text, ordering subject matches at the start first, then name matches, then by name and subject, with paging.

**Evidence** [utils.py L10–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/utils.py#L10-L32) `query_task`

---

<a id="e-projects-332"></a>

### E-PROJECTS-332 · Task web form breadcrumbs and return

`naming` · trigger `called-by:web form Tasks` · applies to Task · confidence high

With a `project` in the request, or on the edited document, the web form shows that project as a parent breadcrumb and returns to the projects page for it after saving, with the title escaped.

**Evidence** [tasks.py L6–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/web_form/tasks/tasks.py#L6-L17) `get_context`

---
