---
title: "E-PROJECTS: rules 244 to 362"
description: "Rule catalogue for Projects and timesheets, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Projects and timesheets](/kb/assets-projects/e-projects/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-247"></a>

### E-PROJECTS-247 · Parent task must be a group

`validation` · trigger `validate` · applies to Task · confidence high

A `parent_task` that is not flagged `is_group` refuses the save. The framework's tree check also refuses a parent that is the task itself or one of its descendants, when the parent changes.

**Refused when**

- Refused when the parent task is not a group task.
- Refused when the parent is the task itself or a descendant.

**Evidence** [task.py L286–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L286-L294) `Task.validate_parent_is_group`; [nestedset.py L245–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L245-L248) `validate_loop`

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

- A search of the erpnext and hrms sources found no caller of this helper.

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

**Audit** round 3 (after the re-read): faithful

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

**Edge cases**

- A loop in the parent hierarchy is refused separately by the framework's tree check ([E-PROJECTS-247](/kb/rules/e-projects-3/#e-projects-247)).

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

Only dependents with an expected start and status Open, Working or Overdue move. One starting at or before the schedule end moves to start after it. When this task's end moved earlier and the dependent started on the day after the old end, it moves back after the later of the new end and its other predecessors' ends, unless that is not earlier than the old end. Moved tasks are saved as reschedules, without the recursion check, so date conflicts only warn. Each moved task is saved with the original save's permission setting, so a user who may not write a dependent is refused and the whole change fails; a moved task reschedules its own dependents in turn.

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

**Edge cases**

- With no submitted row the five values are written as empty.
- Rows are matched by `task` and document status only.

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

A task with a parent is appended to the parent's `depends_on` with its subject when not already there, and the parent is saved with the current user's permissions and all task validations.

**Edge cases**

- A user who may save the child but not the parent is refused when the row has to be added.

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

A task with child tasks cannot be deleted. Otherwise the user needs access to its project (project users pass, and this is checked even when permissions are ignored), the task is removed from its parent's dependencies, and after deletion the project is recalculated. The tree routine is called with the parent unchanged, so it does not renumber the remaining tree positions.

**Refused when**

- Refused when child tasks exist.
- Refused when the user may not access the project.

**Edge cases**

- The framework's link check still refuses deletion while other records, such as another task's dependency rows, link to the task.

**Evidence** [task.py L581–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L581-L588) `Task.on_trash`; [task.py L590–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L590-L591) `Task.after_delete`; [task.py L586–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L586-L588) `Task.on_trash`; [nestedset.py L51–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L51-L61) `update_nsm`; [delete_doc.py L185–198](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L185-L198) `delete_doc`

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

**Edge cases**

- A Pending Review task with no `review_date` is re-evaluated, since an empty date counts as today.

**Evidence** [task.py L636–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L636-L646) `set_tasks_as_overdue`; [hooks.py L568–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L568-L582) `<module>`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestTask.test_overdue`

---

<a id="e-projects-270"></a>

### E-PROJECTS-270 · Listing child tasks before un-grouping

`permission` · trigger `api:erpnext.projects.doctype.task.task.check_if_child_exists` · applies to Task · confidence high

Before a task is un-grouped, `check_if_child_exists` returns form links to all tasks whose `parent_task` is the named task. Only read permission on the named task is checked: the child tasks are read without the user's permission filter and whatever their status.

**Refused when**

- Refused without read permission on the task.

**Evidence** [task.py L603–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L603-L608) `check_if_child_exists`; [task.py L605–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L605-L608) `check_if_child_exists`

---

<a id="e-projects-271"></a>

### E-PROJECTS-271 · Project search callable of the task module

`report` · trigger `api:erpnext.projects.doctype.task.task.get_project` · applies to Project · confidence high

The callable `get_project` is a permission-filtered search of projects that match the typed text on the record name or on any Project search field, ordered by name with paging. It ignores any filters passed to it. The Task form does not use it: its `project` picker is set to the query `get_project_name`.

**Open questions**

- No caller of `get_project` was found in the pinned sources.

**Evidence** [task.py L611–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L611-L624) `get_project`; [task.py L613–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L613-L624) `get_project`; [task.js L19–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.js#L19-L23) `<module>`

---

<a id="e-projects-272"></a>

### E-PROJECTS-272 · Bulk task status change

`state` · trigger `api:erpnext.projects.doctype.task.task.set_multiple_status` · applies to Task · confidence high

The POST method `set_multiple_status` sets the given status on each named task and saves it normally, so all task validations and permissions apply. Tasks are saved one by one in the order received, with no sorting by dependency, so a request that completes a task before the tasks it depends on is refused and fails as a whole. The Task list offers this action only for the statuses Open and Completed.

**Refused when**

- Refused when any one of the named tasks fails its validation or permission check, for example completing a task whose predecessors are neither Completed nor Cancelled.

**Evidence** [task.py L627–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L627-L633) `set_multiple_status`; [task.py L628–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L628-L633) `set_multiple_status`; [task.py L227–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L227-L234) `Task.validate_status`; [task_list.js L14–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task_list.js#L14-L22) `<module>`

---

<a id="e-projects-273"></a>

### E-PROJECTS-273 · Making a timesheet from a task

`automation` · trigger `api:erpnext.projects.doctype.task.task.make_timesheet` · applies to Task, Timesheet · confidence high

Builds an unsaved Timesheet with `parent_project` set to the task's project and one row with the task, project, `hours` equal to `actual_time`, and `completed` when the task is Completed. The user needs read permission on the task, and create permission on Timesheet unless strict user permissions are on.

**Refused when**

- Refused without read permission on the task.
- Refused without create permission on Timesheet when strict user permissions are off.

**Edge cases**

- The row's hours are the task's time already logged, so saving unchanged logs it again.

**Evidence** [task.py L649–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L649-L672) `make_timesheet`; [task.py L651–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L651-L661) `make_timesheet.set_missing_values`; [mapper.py L68–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L68-L101) `get_mapped_doc`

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

The POST method `add_node` builds a task from the form values of the tree view, using the subject as the name field, and inserts it with normal permissions. A parent equal to All Tasks or to the project is cleared. The method sets no project of its own: a node placed under a parent task takes the parent's project (and company) on validation only when it has none ([E-PROJECTS-250](/kb/rules/e-projects-3/#e-projects-250)).

**Evidence** [task.py L703–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L703-L714) `add_node`; [task.py L707–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L707-L714) `add_node`; [task.py L314–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L314-L316) `Task.validate_parent_project`; [task.py L704–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L704-L705) `add_node`

---

<a id="e-projects-276"></a>

### E-PROJECTS-276 · Adding several tasks at once

`automation` · trigger `api:erpnext.projects.doctype.task.task.add_multiple_tasks` · applies to Task · confidence high

`add_multiple_tasks` creates one new task for each row that has a `subject`; rows without one are skipped. When the given parent is All Tasks or the project itself the new tasks are roots in that project; otherwise they go under the parent and take the parent's project. The tasks are inserted one by one with the user's permissions in the order given, so a refusal on any one fails the whole request. Only `subject`, parent and project are set; other fields, including the company, take their ordinary defaults.

**Refused when**

- Refused when any one new task fails its validation or permission check.

**Evidence** [task.py L717–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L717-L732) `add_multiple_tasks`; [task.py L719–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L719-L732) `add_multiple_tasks`

---

<a id="e-projects-277"></a>

### E-PROJECTS-277 · Task index and dashboard

`data-model` · trigger `called-by:framework` · applies to Task · confidence high

Tasks are indexed on `lft` and `rgt`. The Task dashboard links Timesheet through the `task` field; with the HR application installed it also shows Expense Claim.

**Evidence** [task.py L739–740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L739-L740) `on_doctype_update`; [task_dashboard.py L4–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task_dashboard.py#L4-L10) `get_data`; [dashboard_overrides.py L103–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/dashboard_overrides.py#L103-L108) `get_dashboard_for_project`; [hooks.py L350–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L350-L350) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-278"></a>

### E-PROJECTS-278 · Timesheet validation order

`validation` · trigger `validate` · applies to Timesheet · confidence high

Saving a timesheet runs in order: status, user, missing from times, row date checks, hours and billing hours, project/task/activity and overlap checks, access check on tasks and projects, cancelled task check, header dates, exchange rate, rates and amounts, header totals and percent billed. Status is set first, so it reflects the percent billed held before this save recalculates it. With the HR application, an Inactive employee is also refused on validation ([H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275)).

**Evidence** [timesheet.py L71–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L71-L84) `Timesheet.validate`

---

<a id="e-projects-279"></a>

### E-PROJECTS-279 · Exchange rate of a timesheet

`defaulting` · trigger `validate` · applies to Timesheet · confidence high

With no `currency` or the company currency the `exchange_rate` is 1. If on a saved timesheet the currency changed while the rate did not, the rate on `start_date` is fetched and assigned even if none is found. Otherwise only a rate of 0 or 1 is looked up: an empty rate takes the result, a rate of 1 is kept when a rate exists and is replaced by the empty result when none exists. Other rates are kept. The company currency is that of `company`, else the global default.

**Settings**

- Accounts Settings.allow_stale
- Accounts Settings.stale_days
- Currency Exchange Settings.disabled

**Refused when**

- Refused when a non-system user's save needs a rate from the external provider.

**Edge cases**

- The lookup uses stored Currency Exchange records, their inverse, pegged rates and then an external provider; a failed fetch gives 0 with a message, and submission is then refused ([E-PROJECTS-280](/kb/rules/e-projects-3/#e-projects-280)).
- A lookup that needs the external provider is refused for a user who is not a system user.
- The stored record used is the latest dated on or before `start_date`, and unless stale rates are allowed it must fall inside the stale window. With the external service `disabled` and no stored or inverse record, the lookup gives 0.

**Formula**

company currency or no currency -&gt; exchange_rate = 1

**Evidence** [timesheet.py L86–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L86-L98) `Timesheet.set_exchange_rate`; [timesheet.py L100–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L100-L105) `Timesheet.is_currency_changed`; [timesheet.py L116–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L116-L119) `Timesheet.get_company_currency`; [utils.py L124–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L124-L160) `get_exchange_rate`; [utils.py L201–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L201-L212) `get_exchange_rate`; [utils.py L117–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L117-L137) `get_exchange_rate`; [utils.py L72–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L72-L97) `get_stored_exchange_rate`

**Tests cited** `TestTimesheet.test_foreign_currency_timesheet_keeps_an_exchange_rate_of_one`, `TestTimesheet.test_draft_with_the_old_fallback_rate_of_one_cannot_be_submitted`, `TestTimesheet.test_company_currency_timesheet_resets_a_foreign_exchange_rate`, `TestTimesheet.test_exchange_rate_follows_a_changed_currency`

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

**Edge cases**

- The full validation does not run after submit: header totals, percent billed and status are not recalculated, and values that the revalidation changes are made after the rows are written.

**Evidence** [timesheet.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L135-L136) `Timesheet.before_update_after_submit`; [timesheet.py L138–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L138-L141) `Timesheet.on_update_after_submit`; [document.py L1760–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1760-L1761) `Document.run_before_save_methods`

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-286"></a>

### E-PROJECTS-286 · Time log hours and billing hours

`calculation` · trigger `validate` · applies to Timesheet, Timesheet Detail · confidence high

For rows with both from and to time, `hours` is the time difference in hours rounded to 6 decimals, billing hours are updated ([E-PROJECTS-287](/kb/rules/e-projects-3/#e-projects-287)), and a row billing more hours than worked gets an orange warning, not a refusal.

**Formula**

hours = to_time - from_time

**Evidence** [timesheet.py L143–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L143-L148) `Timesheet.calculate_hours`; [timesheet_detail.py L60–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L60-L63) `TimesheetDetail.calculate_hours`; [timesheet_detail.py L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L155-L162) `TimesheetDetail.validate_billing_hours`; [data.py L367–369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L367-L369) `time_diff_in_hours`

---

<a id="e-projects-287"></a>

### E-PROJECTS-287 · Billing hours defaulting

`defaulting` · trigger `validate (also wherever totals are recalculated)` · applies to Timesheet Detail · confidence high

A time log row that is not billable (`is_billable` off) gets `billing_hours` 0. A billable row takes `billing_hours` equal to `hours` when the billing hours are zero or empty, or when the worked hours differ from those of the saved row while the billing hours are the same as saved. Worked hours are compared as the difference of `to_time` and `from_time` when both are set, else as `hours`. Otherwise the entered billing hours are kept.

**Conditions**

- The hours-changed test is true only when a saved version of the row exists.

**Edge cases**

- A billable row cannot keep zero billing hours: zero is replaced by the worked hours.
- A new row with non-zero billing hours keeps them.

**Porting notes**

- The comparison of worked hours is exact; the saved and current values are both derived from the times where possible because typed hours can carry more decimals.

**Evidence** [timesheet_detail.py L65–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L65-L72) `TimesheetDetail.update_billing_hours`; [timesheet_detail.py L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L74-L80) `TimesheetDetail.is_hours_changed`; [timesheet_detail.py L82–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L82-L86) `TimesheetDetail.get_hours`; [timesheet.py L158–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L158-L160) `Timesheet.calculate_total_amounts`; [timesheet_detail.py L98–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L98-L98) `TimesheetDetail.update_cost`; [document.py L1778–1786](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1778-L1786) `Document.load_doc_before_save`

---

<a id="e-projects-288"></a>

### E-PROJECTS-288 · Header totals of a timesheet

`calculation` · trigger `validate` · applies to Timesheet · confidence high

All rows add to total hours and costing amounts. Only billable rows add to billable hours and billing amounts, and among them rows with a `sales_invoice` add to billed hours and amounts, in document and base currency. A non-billable row has `billing_rate` set to 0.

**Edge cases**

- The header totals are not rounded here.
- The billing rate of a non-billable row is zeroed after its amounts were computed, so a `base_billing_rate` computed from an earlier rate can remain.

**Evidence** [timesheet.py L150–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L150-L171) `Timesheet.calculate_total_amounts`; [timesheet.py L422–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L422-L424) `Timesheet.update_time_rates`; [timesheet_detail.py L106–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L106-L117) `TimesheetDetail.update_cost`; [timesheet.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L82-L83) `Timesheet.validate`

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

Status follows `docstatus` (Draft, Submitted, Cancelled), becomes Billed when `per_billed` rounded to field precision is at least 100, Partially Billed when between 0 and 100, and Completed when the header has a `sales_invoice`, which overrides the others, including Cancelled. During a save it is computed before `per_billed` is recalculated. The HR application replaces these rules ([H-CLAIMS-LIFECYCLE-318](/kb/rules/h-claims-lifecycle-3/#h-claims-lifecycle-318)).

**Evidence** [timesheet.py L184–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L184-L194) `Timesheet.set_status`; [timesheet.py L72–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L72-L84) `Timesheet.validate`; [employee_timesheet.py L9–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_timesheet.py#L9-L24) `EmployeeTimesheet.set_status`

---

<a id="e-projects-291"></a>

### E-PROJECTS-291 · Timesheet user and header dates

`defaulting` · trigger `validate` · applies to Timesheet · confidence high

`user` is the employee's `user_id` (empty if the employee has none), or the document owner without an employee. Unless cancelled and when there are rows, `start_date` is the earliest row `from_time` date and `end_date` the latest `to_time` date.

**Edge cases**

- A row without `from_time` or `to_time` counts as today in these dates.

**Evidence** [timesheet.py L196–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L196-L197) `Timesheet.set_user`; [timesheet.py L199–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L199-L206) `Timesheet.set_dates`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Audit** round 3 (after the re-read): faithful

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-294"></a>

### E-PROJECTS-294 · Updating tasks and projects from time logs

`automation` · trigger `on_submit, on_cancel and on_update_after_submit` · applies to Timesheet, Task, Project · confidence high

Each distinct task gets its time and costing totals recalculated and its status derived from time logs, saved ignoring permissions; a newly completed one without `completed_on` takes the last completed log's date, capped at today. Each distinct project is then recalculated and saved ignoring permissions. Saving a task runs all task validations, so completing it through a time log is refused while a predecessor is neither Completed nor Cancelled, which also undoes the submit or cancel.

**Refused when**

- Refused when a predecessor of a task being completed is neither completed nor cancelled.

**Evidence** [timesheet.py L241–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L241-L262) `Timesheet.update_task_and_project`; [timesheet.py L218–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L218-L219) `Timesheet.on_cancel`; [task.py L227–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L227-L234) `Task.validate_status`

**Tests cited** `TestTimesheet.test_task_completed_by_a_time_log_is_completed_on_the_log_date`, `TestTimesheet.test_task_completed_on_ignores_later_unchecked_time_logs`

---

<a id="e-projects-295"></a>

### E-PROJECTS-295 · Task status from time logs

`state` · trigger `called-by:update_task_and_project` · applies to Task, Timesheet · confidence high

A Completed or Cancelled task keeps its status. Otherwise, from submitted rows for the task: none gives Open, any row marked completed gives Completed, else Working. The derived value replaces any other status, including Pending Review and Overdue.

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

For each row in turn: `to_time` is reset from `from_time` plus `hours`; the overlap checks run; a row with a task and no project takes the task's project; when the timesheet has `parent_project` the row project must equal it, so an empty row project also fails; a row with task and project must not name a task of a different project; and the activity type must not be disabled. The last check is skipped only for a row of a submitted timesheet whose activity type is unchanged.

**Refused when**

- Refused when the row project differs from the timesheet project.
- Refused when the task belongs to another project.
- Refused when the activity type is disabled.

**Evidence** [timesheet.py L277–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L277-L291) `Timesheet.validate_time_logs`; [timesheet_detail.py L48–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L48-L53) `TimesheetDetail.set_to_time`; [timesheet_detail.py L57–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L57-L58) `TimesheetDetail.set_project`; [timesheet_detail.py L129–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L129-L136) `TimesheetDetail.validate_parent_project`; [timesheet_detail.py L140–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L140-L147) `TimesheetDetail.validate_task_project`; [timesheet_detail.py L149–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L149-L153) `TimesheetDetail.validate_activity_type`

---

<a id="e-projects-299"></a>

### E-PROJECTS-299 · Row end time from start time and hours

`defaulting` · trigger `validate, on_update_after_submit` · applies to Timesheet Detail · confidence medium

When a time log row has both `from_time` and `hours` (non-zero), the system computes `from_time` plus `hours` and writes it to `to_time` if it differs from the current `to_time` by 1 second or more in either direction. Rows lacking either value are left alone. During a draft save the hours of a row with both times have already been recomputed from the times, so this step mainly fills a missing `to_time`. A value set on a draft save or a submit is stored. On an update after submit the step runs after the database write, so a changed value stays in memory only, and the task and project totals have already been recalculated without it.

**Edge cases**

- An empty `to_time` is compared with the current date and time, so it is filled unless the computed end falls within 1 second of now.

**Formula**

to_time = from_time + hours

**Evidence** [timesheet_detail.py L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L46-L53) `TimesheetDetail.set_to_time`; [timesheet.py L284–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L284-L285) `Timesheet.validate_time_logs`; [timesheet.py L138–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L138-L141) `Timesheet.on_update_after_submit`; [timesheet.py L71–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L71-L85) `Timesheet.validate`; [data.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L166) `get_datetime`; [timesheet.py L143–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L143-L146) `Timesheet.calculate_hours`; [document.py L1795–1804](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1804) `Document.run_post_save_methods`

---

<a id="e-projects-300"></a>

### E-PROJECTS-300 · Row project follows the task

`defaulting` · trigger `validate, on_update_after_submit` · applies to Timesheet Detail, Task · confidence high

A time log row that names a `task` but has no `project` takes the `project` stored on that Task. A row that already has a project keeps it, and a Task without a project leaves the row without one. This happens after the overlap check and before the two project checks of [E-PROJECTS-301](/kb/rules/e-projects-3/#e-projects-301), so those checks see the filled value. On a draft save or a submit the filled project is stored. On an update after submit the fill runs after the database write, so it exists only in memory for the revalidation: the stored row keeps an empty project, and the task and project totals ([E-PROJECTS-294](/kb/rules/e-projects-3/#e-projects-294)) have already been recalculated without the filled value.

**Evidence** [timesheet_detail.py L55–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L55-L58) `TimesheetDetail.set_project`; [timesheet.py L284–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L284-L289) `Timesheet.validate_time_logs`; [timesheet.py L138–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L138-L141) `Timesheet.on_update_after_submit`; [document.py L1795–1804](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1804) `Document.run_post_save_methods`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-projects-301"></a>

### E-PROJECTS-301 · Row project must match the timesheet and task

`validation` · trigger `validate, on_update_after_submit` · applies to Timesheet Detail · confidence high

When the timesheet has a `parent_project`, every time log row must carry exactly that project; a row with no project also fails. When a row has both a `task` and a `project`, and the Task has a project of its own, the two projects must be the same. A Task without a project is accepted under any row project.

**Refused when**

- A row project differs from (or is missing against) the header project: refused naming the row and the header project.
- The Task of a row belongs to another project: refused naming the row, the task and the row project.

**Evidence** [timesheet_detail.py L129–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L129-L136) `TimesheetDetail.validate_parent_project`; [timesheet_detail.py L138–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L138-L147) `TimesheetDetail.validate_task_project`; [timesheet.py L288–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L288-L289) `Timesheet.validate_time_logs`; [timesheet.py L138–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L138-L141) `Timesheet.on_update_after_submit`

---

<a id="e-projects-302"></a>

### E-PROJECTS-302 · Disabled activity types are refused

`validation` · trigger `validate, on_update_after_submit` · applies to Timesheet Detail, Activity Type · confidence high

A time log row whose Activity Type is flagged `disabled` refuses the save, naming the row and the activity type. A row without an activity type passes. When the saved document was already submitted (`docstatus` 1), only rows whose `activity_type` differs from the saved value for the same row are checked, so a submitted timesheet keeps an activity type disabled later. On a draft every row with an activity type is checked.

**Conditions**

- The flag is read through the document cache.

**Refused when**

- Refused when the activity type is disabled.

**Evidence** [timesheet_detail.py L149–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L149-L153) `TimesheetDetail.validate_activity_type`; [timesheet.py L277–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L277-L291) `Timesheet.validate_time_logs`; [timesheet.py L138–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L138-L141) `Timesheet.on_update_after_submit`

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

Overlap with other draft or submitted timesheets means the row starts or ends strictly inside an existing log, or covers it entirely; logs touching end to start do not overlap. Rows of the same timesheet are compared the same way: rows carry no user or employee field, so the value test matches every other row, and such an internal overlap reports the timesheet itself.

**Edge cases**

- A row still without from and to time is compared with other timesheets as if both were the current time.

**Evidence** [timesheet.py L351–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L351-L381) `Timesheet.get_overlap_for`; [timesheet.py L383–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L383-L403) `Timesheet.check_internal_overlap`; [data.py L165–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L165-L166) `get_datetime`

**Tests cited** `TestTimesheet.test_timesheet_not_overlapping_with_continuous_timelogs`

---

<a id="e-projects-305"></a>

### E-PROJECTS-305 · Refetching rates after an employee change

`defaulting` · trigger `validate` · applies to Timesheet · confidence high

When the employee of a saved timesheet changes, a row with an activity type whose `billing_rate` or `costing_rate` still equals the saved value has that rate cleared so it is fetched again; then every row's cost is updated.

**Evidence** [timesheet.py L405–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L405-L410) `Timesheet.update_cost`; [timesheet.py L412–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L412-L420) `Timesheet.clear_unchanged_rates`

**Tests cited** `TestTimesheet.test_rates_follow_a_changed_employee`, `TestTimesheet.test_rate_changed_with_the_employee_is_kept`

---

<a id="e-projects-306"></a>

### E-PROJECTS-306 · Row rates and amounts

`calculation` · trigger `validate (called-by:Timesheet.update_cost)` · applies to Timesheet Detail, Activity Cost · confidence high

For each time log row the billing hours are first brought up to date. A rate lookup from the activity cost is made only when the row has an `activity_type`, the timesheet `exchange_rate` is non-zero, and either `costing_rate` is zero or the row is billable and `billing_rate` is zero. Each rate keeps its non-zero entered value and otherwise takes the looked-up value, else 0. `billing_amount` is `billing_rate` times `billing_hours` and `costing_amount` is `costing_rate` times `hours`, neither rounded. The four base values are the rate or amount times the exchange rate, each rounded to the precision of its field.

**Conditions**

- The lookup uses the timesheet `employee`, `currency` and `start_date`.

**Edge cases**

- An empty or zero exchange rate gives base values of 0 and no lookup.
- A non-billable row can receive a looked-up `billing_rate` here; the totals step then sets `billing_rate` to 0 ([E-PROJECTS-288](/kb/rules/e-projects-3/#e-projects-288)) without recomputing `base_billing_rate`, which keeps the converted rate.
- When the employee of a saved timesheet changes, unchanged rates are cleared first ([E-PROJECTS-305](/kb/rules/e-projects-3/#e-projects-305)).

**Formula**

billing_amount = billing_rate * billing_hours; costing_amount = costing_rate * hours; each base value = round(document currency value * exchange_rate, precision of the base field)

**Evidence** [timesheet_detail.py L88–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L88-L120) `TimesheetDetail.update_cost`; [timesheet.py L405–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L405-L410) `Timesheet.update_cost`; [timesheet.py L422–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L422-L424) `Timesheet.update_time_rates`; [timesheet.py L158–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L158-L160) `Timesheet.calculate_total_amounts`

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

Returns submitted, billable time logs that have no `sales_invoice`, from timesheets the user may list. Rows are limited to projects the user may list or to rows without a project; when the user may list no project, only rows without a project remain. Optional filters are project, timesheet, customer (rows of that customer or without a customer) and a date range on `from_time`, which applies only when both `from_time` and `to_time` are given. There is no company filter. Results are ordered by `from_time`, and the result is empty when the user may list no timesheet. Sales Invoice uses the query both to add timesheet rows (by project and customer) and to fill billing hours and amount on existing rows.

**Evidence** [timesheet.py L484–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L484-L540) `get_projectwise_timesheet_data`; [timesheet.py L495–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L495-L540) `get_projectwise_timesheet_data`; [sales_invoice.py L1733–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1733-L1741) `SalesInvoice.add_timesheet_data`; [sales_invoice.py L1671–1674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1671-L1674) `SalesInvoice.set_billing_hours_and_amount`

**Tests cited** `TestTimesheet.test_get_projectwise_timesheet_data_without_allowed_projects`

---

<a id="e-projects-309"></a>

### E-PROJECTS-309 · Converted rate of one time log

`report` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_timesheet_detail_rate` · applies to Timesheet, Timesheet Detail · confidence high

Returns a time log's `billing_amount`, converted from the timesheet currency into the asked currency when the timesheet has one, at today's exchange rate rather than the log date's; 0 when not found or not permitted.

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

The callable `get_timesheet_data` returns billable hours, billing amount and a time log row id for one timesheet. With a project it takes the first unbilled log of that project on the timesheet ([E-PROJECTS-308](/kb/rules/e-projects-3/#e-projects-308)); the amount is read from a key named `billing_amt`, which that log query does not return. Without a project the timesheet is read through a permission-filtered query by name: hours are `total_billable_hours`, amount is `total_billable_amount` minus `total_billed_amount`, and no row id is returned. A timesheet the query does not list gives empty values. No caller of this callable was found; the Sales Invoice form method of the same name calls a different endpoint.

**Open questions**

- The project branch reads `billing_amt`, which the log query does not select.

**Evidence** [timesheet.py L614–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L614-L632) `get_timesheet_data`; [timesheet.py L615–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L615-L632) `get_timesheet_data`

---

<a id="e-projects-312"></a>

### E-PROJECTS-312 · Sales Invoice from a timesheet

`automation` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.make_sales_invoice` · applies to Timesheet, Sales Invoice · confidence high

`make_sales_invoice` requires read permission on the timesheet and builds an unsaved Sales Invoice; it saves nothing and does not test the timesheet status or `docstatus`. The unbilled hours are `total_billable_hours` minus `total_billed_hours`, and the average rate is the unbilled amount (`total_billable_amount` minus `total_billed_amount`) divided by those hours, unrounded. The invoice takes the company, the header project or else the single project of the unbilled billable logs, the customer and its `default_price_list` when a customer is passed, the currency only when `currency` is passed, and an item line with that quantity and rate only when `item_code` is given. One `timesheets` row is added for each billable log that has no `sales_invoice`, copying project name, from and to time, billing hours, billing amount, the log name as `timesheet_detail`, activity type and description. The amounts are copied in the timesheet currency without conversion. Billing amount calculation and missing values are then run on the invoice.

**Conditions**

- The customer and its `default_price_list` are applied only when `customer` is given.

**Refused when**

- Refused when the user may not read the timesheet.
- Refused when the billable hours total is zero or empty.
- Refused when billable hours and billed hours are exactly equal, that is, all billable hours are already billed.

**Edge cases**

- The invoice project is left empty when the header has none and the unbilled billable logs name more than one project, counting an empty project as one of them.

**Formula**

billing_rate = (total_billable_amount - total_billed_amount) / (total_billable_hours - total_billed_hours)

**Evidence** [timesheet.py L635–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L635-L687) `make_sales_invoice`; [timesheet.py L636–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L636-L665) `make_sales_invoice`; [timesheet.py L667–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L667-L687) `make_sales_invoice`

**Tests cited** `TestTimesheet.test_sales_invoice_from_timesheet`, `TestTimesheet.test_sales_invoice_from_timesheet_needs_timesheet_read`

---

<a id="e-projects-313"></a>

### E-PROJECTS-313 · Activity cost lookup: permissions and inputs of the callable method

`permission` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_activity_cost` · applies to Activity Cost, Activity Type, Employee · confidence high

The callable method `get_activity_cost` is refused without read permission on Timesheet, when no activity type is given or the user lacks select permission on it, or when an employee is given and the user lacks select permission on that Employee. The activity type, and the employee when given, are first converted to text, so that a structured value cannot act as a query filter. After the checks it passes `employee`, `activity_type`, `currency` and `transaction_date` to the rate lookup of [E-PROJECTS-314](/kb/rules/e-projects-3/#e-projects-314) and returns its result.

**Refused when**

- Refused as not permitted when the user may not read Timesheet.
- Refused when no activity type is given or the user may not select it.
- Refused when an employee is given and the user may not select it.

**Evidence** [timesheet.py L690–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L690-L710) `get_activity_cost`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-projects-314"></a>

### E-PROJECTS-314 · Activity rate lookup and conversion

`calculation` · trigger `called-by:TimesheetDetail.update_cost, get_activity_cost` · applies to Activity Cost, Activity Type · confidence high

The costing and billing rates for an employee and activity type are taken from the first of these that returns a record: the Activity Cost with that `employee` and `activity_type`; then, only if an employee was given, the Activity Cost of the activity type whose employee is not set; then the Activity Type itself. When no employee is given, the first lookup matches only Activity Cost records with a null employee. If nothing is found the result is empty. When a record is found and a `currency` is given that differs from the global default currency, both rates are multiplied by the exchange rate from the global default currency to that currency on the transaction date, without rounding.

**Conditions**

- No permission check is made here; the callable method does it ([E-PROJECTS-313](/kb/rules/e-projects-3/#e-projects-313)).

**Refused when**

- A conversion is needed and no exchange rate (or a zero one) is found: refused, asking for a Currency Exchange record for the date.
- A currency code that does not exist as a Currency is refused by the rate lookup.

**Edge cases**

- The stored rates are treated as global default currency amounts, not company currency amounts.
- Without a transaction date the lookup uses the current date.
- The first record found is used even when its rates are zero; later sources are not consulted.

**Porting notes**

- The exchange rate lookup tries a stored Currency Exchange record, then the inverse of a reverse record, and may call an external provider (see the shared currency rules).

**Evidence** [timesheet.py L719–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L719-L752) `_get_activity_cost`; [utils.py L105–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L105-L135) `get_exchange_rate`; [query.py L767–784](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L767-L784) `Engine._build_criterion_for_simple_filter`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestTimesheet.test_employee_activity_cost_is_converted_to_the_timesheet_currency`, `TestTimesheet.test_default_activity_cost_applies_to_employees_without_their_own`

---

<a id="e-projects-315"></a>

### E-PROJECTS-315 · Timesheet calendar events

`permission` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_events` · applies to Timesheet, Timesheet Detail · confidence high

The calendar method `get_events` is refused when the user has no permission to read Timesheet. It applies the caller's filters, which arrive as JSON text, and the user's permission conditions. A time log is returned when its `from_time` is at or before the window end, its `to_time` is at or after the window start and its timesheet has `docstatus` below 2 (draft or submitted). Each event gives the log name, parent timesheet, the log `docstatus` as status, start, end, hours, activity type, project and a title made of the timesheet name and the hours rounded to 2 decimals, with `allDay` 0.

**Refused when**

- The user has no read permission on Timesheet: refused as not permitted.

**Edge cases**

- A log missing either time never matches the window.

**Open questions**

- The calendar view offers a project filter although the query conditions are built for Timesheet; how a project filter is resolved was not traced.

**Evidence** [timesheet.py L755–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L755-L781) `get_events`; [timesheet.py L756–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L756-L781) `get_events`; [calendar.py L24–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/calendar.py#L24-L31) `get_event_conditions`; [timesheet_calendar.js L16–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet_calendar.js#L16-L31) `<module>`

---

<a id="e-projects-316"></a>

### E-PROJECTS-316 · Portal timesheet list: rows

`report` · trigger `api:portal` · applies to Timesheet, Timesheet Detail · confidence medium

The portal list returns time log rows only for a website user who is a portal user of at least one Customer. It first collects the customers' Sales Invoices that are not cancelled (`docstatus` other than 2) and their Projects; with neither it returns an empty list. It then returns rows of submitted timesheets (`docstatus` 1) where the timesheet `sales_invoice` or the row `sales_invoice` is one of those invoices, or the row `project` is one of those projects. Each row gives the timesheet name, activity type, status, billing hours, project and a `sales_invoice` value, ordered by timesheet `end_date` ascending, 20 per page by default from `limit_start`.

**Conditions**

- Website user (user type Website User) linked through Portal User to a Customer.

**Edge cases**

- Users who are not website users, or have no customer link, get an empty mapping rather than a list.
- The search text, filters and ordering passed by the portal are ignored.
- The `sales_invoice` column is built by combining the header and row fields with the query builder operator for logical OR, not by falling back from one to the other, so it does not reliably carry an invoice name.

**Open questions**

- What value the database returns for the combined `sales_invoice` column was not established; a re-implementation probably wants the header invoice, else the row invoice.

**Evidence** [timesheet.py L784–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L784-L798) `get_timesheets_list`; [timesheet.py L801–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L801-L831) `get_timesheets_list`; [website_list_for_contact.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L308-L316) `get_parents_for_user`; [user.py L430–431](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L430-L431) `is_website_user`

**Tests cited** `TestTimesheet.test_portal_lists_only_submitted_timesheets`

---

<a id="e-projects-317"></a>

### E-PROJECTS-317 · Daily Timesheet Summary: filters

`report` · trigger `report:Daily Timesheet Summary` · applies to Timesheet, Timesheet Detail · confidence high

The report first refuses a From Date later than the To Date. When either date is given, the lower bound is the From Date at 00:00:00 and the upper bound is the To Date at 24:00:00: a row is included when its `from_time` is at or after the lower bound and before the upper bound. Each bound applies only if its date is given. Only rows of submitted timesheets (`docstatus` 1) are read, further limited by the user's Timesheet permission conditions.

**Refused when**

- The From Date is later than the To Date: refused.

**Evidence** [daily_timesheet_summary.py L12–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.py#L12-L24) `execute`; [daily_timesheet_summary.py L57–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.py#L57-L68) `get_conditions`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-projects-318"></a>

### E-PROJECTS-318 · Daily Timesheet Summary: rows

`report` · trigger `report:Daily Timesheet Summary` · applies to Timesheet, Timesheet Detail · confidence high

The report returns one row per time log with the columns Timesheet, Employee, Employee Name, From Datetime, To Datetime, Hours, Activity Type, Task, Project and the timesheet Status. Rows are ordered by timesheet name only; the order of logs within one timesheet is not specified. No totals are computed.

**Evidence** [daily_timesheet_summary.py L42–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.py#L42-L54) `get_data`; [daily_timesheet_summary.py L27–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.py#L27-L39) `get_column`

---

<a id="e-projects-319"></a>

### E-PROJECTS-319 · Delayed Tasks Summary: rows and delay

`report` · trigger `report:Delayed Tasks Summary` · applies to Task · confidence high

After refusing a From Date later than the To Date, the report lists the Tasks the user may see and gives each a delay in whole days. With an `exp_end_date`, the delay is `completed_on` minus `exp_end_date` when `completed_on` is set; 0 when the status is Completed but `completed_on` is empty; otherwise today minus `exp_end_date`. Without an end date it is 0. Negative values mean early or not yet due. Rows are fetched in order of `creation` and then sorted by delay, largest first, so equal delays keep the creation order. Status and priority are returned translated.

**Refused when**

- The From Date is later than the To Date: refused.

**Formula**

delay = date_diff(completed_on or today, exp_end_date)

**Evidence** [delayed_tasks_summary.py L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py#L12-L19) `execute`; [delayed_tasks_summary.py L22–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py#L22-L59) `get_data`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestDelayedTasksSummary.test_delayed_tasks_summary`

---

<a id="e-projects-320"></a>

### E-PROJECTS-320 · Delayed Tasks Summary: filters and columns

`report` · trigger `report:Delayed Tasks Summary` · applies to Task · confidence high

The report excludes template tasks (`is_template`) and Cancelled tasks. The `priority`, `status` and `project` filters match exactly, and a chosen status replaces the Cancelled exclusion. A From Date keeps tasks whose `exp_end_date` is on or after it. A To Date keeps tasks whose `exp_start_date` is before the start of the following day. Columns are task, subject, project, status, priority, progress, expected start date, expected end date, actual end date (`completed_on`) and delay in days.

**Edge cases**

- A task with no expected end date is dropped by the From Date filter.
- A task with no expected start date passes the To Date filter, because the framework replaces the empty date with a very early one for a less-than comparison.

**Evidence** [delayed_tasks_summary.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py#L62-L73) `get_conditions`; [delayed_tasks_summary.py L108–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.py#L108-L137) `get_columns`; [query.py L2055–2119](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L2055-L2119) `Engine._should_apply_ifnull`; [query.py L2036–2040](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L2036-L2040) `Engine._get_ifnull_fallback`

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

The report lists the Projects the user may see, applying the chosen report filters directly as field filters, ordered by `expected_end_date`. Each row shows name, project name, type, status, total tasks, completed tasks, overdue tasks, `percent_complete`, expected start date and expected end date. Task counts are read once for all listed projects, without a permission check: total tasks counts every status, completed tasks those with status Completed, and overdue tasks those with status Overdue. A project without tasks shows 0.

**Edge cases**

- Cancelled and template tasks are included in the total.
- Overdue depends on the stored task status, not on the dates at report time.

**Evidence** [project_summary.py L9–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L9-L31) `execute`; [project_summary.py L34–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L34-L49) `set_task_counts`; [project_summary.py L52–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L52-L90) `get_columns`

**Tests cited** `TestProjectSummary.test_restricted_user_sees_only_permitted_projects`

---

<a id="e-projects-323"></a>

### E-PROJECTS-323 · Project Summary: chart and totals

`report` · trigger `report:Project Summary` · applies to Project · confidence high

The chart is a stacked bar chart labelled by project name, with the series Overdue, Completed and Total Tasks, limited to the first 30 projects in report order. The header figures cover all listed projects: average completion is the sum of `percent_complete` divided by the number of projects (green when above 50, else red), then total tasks (blue), completed tasks (green) and overdue tasks (green when zero, else red). With no projects there is no header.

**Edge cases**

- The series are stacked although the total already includes the completed and overdue tasks.
- The average is not weighted by task count and is not rounded here.

**Formula**

average completion = sum(percent_complete) / number of projects

**Evidence** [project_summary.py L93–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L93-L117) `get_chart_data`; [project_summary.py L120–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.py#L120-L154) `get_report_summary`

---

<a id="e-projects-324"></a>

### E-PROJECTS-324 · Project Wise Stock Tracking: rows

`report` · trigger `report:Project wise Stock Tracking` · applies to Project · confidence high

The report has no filters applied and lists every project with `docstatus` below 2, read without permission filtering. Each row shows the project id, cost of purchased, issued and delivered items (0 when the project has none), project name, status, company, customer, `estimated_costing` as Project Value, expected start date and expected end date (labelled Completion Date).

**Edge cases**

- Costs of projects of all companies appear side by side with no company filter or currency conversion.

**Evidence** [project_wise_stock_tracking.py L9–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L9-L34) `execute`; [project_wise_stock_tracking.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L37-L50) `get_columns`; [project_wise_stock_tracking.py L53–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L53-L67) `get_project_details`

---

<a id="e-projects-325"></a>

### E-PROJECTS-325 · Project Wise Stock Tracking: purchased cost

`calculation` · trigger `report:Project wise Stock Tracking` · applies to Project, Purchase Receipt, Purchase Invoice · confidence high

The purchased items cost of a project is the sum of `base_net_amount` (company currency) of two sets of rows that carry that `project` on the item row: submitted Purchase Receipt Item rows, and rows of submitted Purchase Invoices that update stock (`update_stock` 1). The two sums are added per project. Only the item row project is used; a header project is not consulted.

**Edge cases**

- Negative return rows reduce the cost.
- Invoices that do not update stock are left out.

**Evidence** [project_wise_stock_tracking.py L70–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L70-L90) `get_purchased_items_cost`; [project_wise_stock_tracking.py L140–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L140-L145) `sum_amount_by_project`

---

<a id="e-projects-326"></a>

### E-PROJECTS-326 · Project Wise Stock Tracking: issued cost

`calculation` · trigger `report:Project wise Stock Tracking` · applies to Project, Stock Entry · confidence high

The issued items cost of a project is the sum of `amount` over rows of submitted Stock Entries that have no target warehouse (`t_warehouse` null or empty). The project of a row is its own `project`, or the Stock Entry header `project` when the row has none; rows with no project are ignored. The Stock Entry purpose is not filtered, so every consuming row counts.

**Evidence** [project_wise_stock_tracking.py L93–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L93-L115) `get_issued_items_cost`

---

<a id="e-projects-327"></a>

### E-PROJECTS-327 · Project Wise Stock Tracking: delivered cost

`calculation` · trigger `report:Project wise Stock Tracking` · applies to Project, Delivery Note, Sales Invoice · confidence high

The delivered items cost of a project is minus the sum of `stock_value_difference` of Stock Ledger Entries that are not cancelled (`is_cancelled` 0) and belong to a Delivery Note or a Sales Invoice. The project is that of the delivery or invoice item row the entry points to, else the ledger entry `project`; entries with no project are ignored. Returns bring stock back with a positive difference and so reduce the cost.

**Formula**

delivered = -sum(stock_value_difference)

**Evidence** [project_wise_stock_tracking.py L118–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.py#L118-L137) `get_delivered_items_cost`

**Tests cited** `TestProjectWiseStockTracking.test_delivered_cost_is_stock_value`, `TestProjectWiseStockTracking.test_delivered_cost_follows_row_project`

---

<a id="e-projects-328"></a>

### E-PROJECTS-328 · Timesheet Billing Summary: filters and data

`report` · trigger `report:Timesheet Billing Summary` · applies to Timesheet, Timesheet Detail · confidence high

After refusing a From Date later than the To Date, the report reads one record per time log from the Timesheets the user may see. It filters by the timesheet `employee`, by the row `project`, and by the row `from_time` at or after the From Date and before the day after the To Date. Only submitted timesheets are read, or submitted and draft ones when `include_draft_timesheets` is set. Each record gives date (`from_time`), employee, project, hours, billing hours and billing amount in company currency (`base_billing_amount`), ordered by `from_time`.

**Settings**

- Report filter `include_draft_timesheets`.

**Refused when**

- The From Date is later than the To Date: refused.

**Edge cases**

- Billing hours and amounts are not filtered by billability here; the report relies on the stored row values.
- There is no company filter, so company currency amounts of different companies are added together.

**Evidence** [timesheet_billing_summary.py L12–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L12-L27) `execute`; [timesheet_billing_summary.py L97–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L97-L128) `get_data`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestTimesheetBillingSummary.test_billing_amount_in_company_currency`

---

<a id="e-projects-329"></a>

### E-PROJECTS-329 · Timesheet Billing Summary: columns

`report` · trigger `report:Timesheet Billing Summary` · applies to Timesheet, Timesheet Detail · confidence high

The columns are Date, Project, Employee ID, a hidden Employee Name, Timesheet, Working Hours, Billing Hours and Billing Amount. When grouping by date, project or employee, that column is moved to the front and stays visible. Otherwise the Project column is hidden when the report is filtered by project, and the Employee column when it is filtered by employee. The report also tells the framework to add no total row of its own.

**Evidence** [timesheet_billing_summary.py L30–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L30-L94) `get_columns`; [timesheet_billing_summary.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L27-L27) `execute`

---

<a id="e-projects-330"></a>

### E-PROJECTS-330 · Timesheet Billing Summary: grouping and totals

`report` · trigger `report:Timesheet Billing Summary` · applies to Timesheet, Timesheet Detail · confidence high

The three header totals (working hours, billing hours and billing amount) are summed over the ungrouped rows, with missing values counted as 0 and no rounding; there is no header when there are no rows. With a group field, rows are grouped by its value, the date being reduced to the calendar day so that one day is one group. Groups are sorted ascending with the empty value last. Each group is a header row (level 0) carrying the group value and the sums, followed by its detail rows indented one level with the group column blanked. When grouping by employee the header also carries the employee name of the first row.

**Evidence** [timesheet_billing_summary.py L131–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L131-L165) `group_by`; [timesheet_billing_summary.py L168–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L168-L171) `get_group_value`; [timesheet_billing_summary.py L174–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L174-L202) `get_report_summary`

---

<a id="e-projects-331"></a>

### E-PROJECTS-331 · Task link search

`report` · trigger `api:erpnext.projects.utils.query_task` · applies to Task · confidence high

A permission-filtered search of tasks whose search field or `subject` contains the typed text, returning task name and subject, with paging. The search field name is checked for special characters, `start` and `page_len` are converted to integers, and a document type that does not exist gives an empty result. Rows whose `subject` begins with the text come first, then rows whose search field begins with it, then the order is by search field and subject. No filter on status, template or group tasks is applied, so cancelled and completed tasks are offered to any caller of this search.

**Refused when**

- The search field name contains a special character: refused as an invalid search field.

**Edge cases**

- The `filters` argument of the search is accepted but not applied.

**Evidence** [utils.py L10–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/utils.py#L10-L32) `query_task`; [__init__.py L1585–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1585-L1598) `validate_and_sanitize_search_inputs`; [search.py L24–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/search.py#L24-L29) `sanitize_searchfield`

---

<a id="e-projects-332"></a>

### E-PROJECTS-332 · Task web form breadcrumbs and return

`naming` · trigger `called-by:web form Tasks` · applies to Task · confidence high

When the Tasks web form is opened with a `project` request parameter, the page shows a breadcrumb for that project leading to the projects page for it, and returns there after saving. Without the parameter, the `project` of the document being edited is used in the same way. With neither, nothing changes. The breadcrumb title is HTML-escaped and the project is URL-encoded in the link. The method makes no permission check on the project.

**Evidence** [tasks.py L6–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/web_form/tasks/tasks.py#L6-L17) `get_context`

---

<a id="e-projects-333"></a>

### E-PROJECTS-333 · Task web form definition

`data-model` · trigger `portal` · applies to Task · confidence high

The published `tasks` web form on Task requires login. It allows multiple entries, editing, deletion and comments, but not printing. It asks for `project` (mandatory, read-only), `subject` (mandatory), `status`, `priority`, `description`, `exp_start_date` and `exp_end_date`, the two dates being date only.

**Edge cases**

- The form offers the status Closed, which is not a Task status option, and leaves out Completed and Template.
- The Task definition holds both expected dates as date and time, while the form collects only a date.

**Open questions**

- How a save with the status Closed is treated was not traced.

**Evidence** [tasks.json L1–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/web_form/tasks/tasks.json#L1-L108) `<module>`; [task.json L119–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L119-L129) `<module>`; [task.json L166–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L166-L201) `<module>`; [tasks.py L6–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/web_form/tasks/tasks.py#L6-L17) `get_context`

---

<a id="e-projects-334"></a>

### E-PROJECTS-334 · Roles that may run the Projects reports

`permission` · trigger `report` · applies to Daily Timesheet Summary, Delayed Tasks Summary, Project Summary, Project wise Stock Tracking, Timesheet Billing Summary · confidence high

Delayed Tasks Summary (on Task), Project Summary and Project wise Stock Tracking (both on Project) are open to Projects User and Projects Manager. Daily Timesheet Summary (on Timesheet) is open to Projects User, HR User, Manufacturing User and Accounts User. Timesheet Billing Summary (on Timesheet) is open to Projects User, Employee, Accounts User, Manufacturing User, HR User and Employee Self Service.

**Evidence** [daily_timesheet_summary.json L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.json#L1-L33) `<module>`; [delayed_tasks_summary.json L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.json#L1-L31) `<module>`; [project_summary.json L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.json#L1-L28) `<module>`; [project_wise_stock_tracking.json L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.json#L1-L27) `<module>`; [timesheet_billing_summary.json L1–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.json#L1-L43) `<module>`; [delayed_tasks_summary.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.js#L4-L6) `<module>`

---

<a id="e-projects-335"></a>

### E-PROJECTS-335 · Budget checks that apply to a budget added from a project

`validation` · trigger `called-by:create_project_budget` · applies to Project, Budget · confidence high

For a budget added from the project ([E-PROJECTS-117](/kb/rules/e-projects-1/#e-projects-117)), an unknown action or starting stage is refused before any Budget is built. The Budget then passes the ordinary Budget validations when it is inserted and saved, so the request can be refused by any of them. The amount must be above 0; a fiscal year tied to specific companies must include the project's company; the from fiscal year must not be after the to fiscal year; no other draft or submitted budget for the same company, project and account may cover overlapping fiscal years; the account must be a non-group Profit and Loss account of the company; and the expense already booked in the budget period must not exceed the new `budget_amount`.

**Refused when**

- Refused when the action or the stage to check from is not one of the allowed values.
- Refused when the amount is 0 or negative.
- Refused when a fiscal year is not available to the company.
- Refused when the from fiscal year is after the to fiscal year.
- Refused as a duplicate when another non-cancelled budget for the same project and account overlaps.
- Refused when no account is given.
- Refused when the account is a group account.
- Refused when the account belongs to another company.
- Refused when the account is not a Profit and Loss account.
- Refused when the spend already booked in the period exceeds the budget amount.

**Evidence** [budget.py L98–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L98-L108) `Budget.validate`; [budget.py L110–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L110-L112) `Budget.validate_budget_amount`; [budget.py L120–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L120-L125) `Budget.validate_fiscal_year_company`; [budget.py L137–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L137-L138) `Budget.set_fiscal_year_dates`; [budget.py L140–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L140-L174) `Budget.validate_duplicate`; [budget.py L176–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L176-L193) `Budget.validate_account`; [budget.py L219–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L219-L258) `Budget.validate_existing_expenses`; [project_budgets.py L44–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L44-L54) `create_project_budget`

**Tests cited** `TestProjectAccounts.test_budget_added_from_the_tab`

---

<a id="e-projects-337"></a>

### E-PROJECTS-337 · Whole-period budget spend: sign, cut-off and scope

`calculation` · trigger `called-by:ProjectAccounts.account_row` · applies to Project, Budget · confidence high

The whole-period spend of [E-PROJECTS-107](/kb/rules/e-projects-1/#e-projects-107) is always debit less credit, without the sign reversal that the actual column applies to Income accounts, so a budgeted income account normally shows a negative `spent`. `spent` counts entries dated anywhere in the budget period, including dates after today, and `spent_to_date` includes entries later in the current month than today. A budgeted account with no matching entry has no figure from this query, and its account row then uses 0 for both.

**Formula**

spent = sum(debit - credit) over the budget period

**Evidence** [accounts.py L284–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L284-L302) `ProjectAccounts.budget_spend`; [accounts.py L127–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L127-L135) `ProjectAccounts.account_row`

---

<a id="e-projects-338"></a>

### E-PROJECTS-338 · Accounts view without Budget read permission

`permission` · trigger `called-by:ProjectAccounts.build` · applies to Project, Budget · confidence high

When the user may not read Budget ([E-PROJECTS-105](/kb/rules/e-projects-1/#e-projects-105)), the view behaves as if the project had no budget: every row has an empty budget summary, every Expense account has the status `none`, no whole-period spend is read, the monthly actual line covers every listed Expense account and the monthly budget value is empty. The `budgets` access flag is false.

**Evidence** [accounts.py L331–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L331-L332) `ProjectAccounts.budgets`; [accounts.py L281–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L281-L282) `ProjectAccounts.budget_spend`; [accounts.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L144-L145) `ProjectAccounts.account_row`; [accounts.py L216–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L216-L224) `ProjectAccounts.monthly`; [accounts.py L116–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L116-L117) `ProjectAccounts.build`; [budgets.py L109–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L109-L110) `account_status`

**Tests cited** `TestProjectAccounts.test_budgets_and_ledger_follow_the_viewer_roles`

---

<a id="e-projects-340"></a>

### E-PROJECTS-340 · Project status change: effect of task and project validations

`state` · trigger `api:erpnext.projects.doctype.project.project.set_project_status` · applies to Project · confidence high

Beyond [E-PROJECTS-193](/kb/rules/e-projects-2/#e-projects-193), each task is saved through the normal Task validations with only permissions and rescheduling waived, so a task can still refuse the change and end the operation. The project is then saved with the user's permissions and runs its full validation. For a non-manual project set to Completed or Cancelled, the automatic status step applies: a Completed request is refused when the recalculated percent complete is below 100 on a project not already Completed, while Cancelled is kept as set.

**Refused when**

- Refused when the requested status is neither Completed nor Cancelled.
- Refused without write permission on the project.

**Evidence** [project.py L1009–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1009-L1022) `set_project_status`; [project.py L320–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L320-L324) `Project.update_percent_complete`; [project.py L328–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L328-L338) `Project.validate_completed_status`

**Tests cited** `TestProject.test_set_project_status_completes_tasks_in_dependency_order`, `TestProject.test_set_project_status_keeps_dependent_task_dates`, `TestProject.test_set_project_status_by_projects_manager`

---

<a id="e-projects-342"></a>

### E-PROJECTS-342 · Where the project cost center lookup is used

`integration` · trigger `client` · applies to Delivery Note, Sales Invoice, Sales Order · confidence high

The lookup of [E-PROJECTS-177](/kb/rules/e-projects-2/#e-projects-177) is called by the sales transaction forms when a Delivery Note, Sales Invoice or Sales Order has a header `project`. A returned cost center is written to the `cost_center` of every item row and the user is told; an empty result changes nothing. The row update is also covered by [E-CTL-TRADE-296](/kb/rules/e-ctl-trade-3/#e-ctl-trade-296).

**Evidence** [sales_common.js L574–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L574-L596) `<module>`; [project.py L598–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L598-L601) `get_cost_center_name`

**Tests cited** `TestProject.test_cost_center_name_needs_project_access`

---

<a id="e-projects-346"></a>

### E-PROJECTS-346 · Task tree: a task filter overrides the expanded node

`report` · trigger `api:erpnext.projects.doctype.task.task.get_children` · applies to Task · confidence high

Beyond [E-PROJECTS-274](/kb/rules/e-projects-3/#e-projects-274): when the tree's `task` filter is set, every request returns the children of that task and ignores the expanded parent.

**Evidence** [task.py L679–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L679-L683) `get_children`; [task_tree.js L14–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task_tree.js#L14-L19) `<module>`

---

<a id="e-projects-350"></a>

### E-PROJECTS-350 · Time log rate conversion: rate date and failures

`calculation` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_timesheet_detail_rate` · applies to Sales Invoice, Timesheet · confidence high

Beyond [E-PROJECTS-309](/kb/rules/e-projects-3/#e-projects-309): the exchange rate is looked up without a date, so it is today's, and the product is not rounded. When no rate is found the result is 0; the form writes `billing_amount` only for a non-zero result.

**Refused when**

- Refused when a currency passed is not an existing Currency.

**Edge cases**

- An empty target currency gives no rate and the multiplication fails.

**Evidence** [timesheet.py L562–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L562-L576) `get_timesheet_detail_rate`; [utils.py L102–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L102-L115) `get_exchange_rate`; [sales_invoice.js L1208–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1208-L1224) `<module>`

---

<a id="e-projects-351"></a>

### E-PROJECTS-351 · Invoice timesheet picker leaves out partly billed timesheets

`validation` · trigger `api:erpnext.projects.doctype.timesheet.timesheet.get_timesheet` · applies to Sales Invoice, Timesheet · confidence high

Beyond [E-PROJECTS-310](/kb/rules/e-projects-3/#e-projects-310): a Timesheet with status Partially Billed is not offered, although it can still hold unbilled rows, and the picker does not test `sales_invoice` on the rows.

**Evidence** [timesheet.py L599–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L599-L606) `get_timesheet`; [timesheet.py L190–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L190-L191) `Timesheet.set_status`; [timesheet.py L517–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L517-L522) `get_projectwise_timesheet_data`

---

<a id="e-projects-354"></a>

### E-PROJECTS-354 · Portal timesheet page wiring and access

`permission` · trigger `portal` · applies to Timesheet, Sales Invoice · confidence high

Timesheets are published on the portal at `/timesheets`, with a menu entry for the Customer role. The list context turns on the sidebar and search, turns off breadcrumbs, titles the page Timesheets and uses `get_timesheets_list` with its own row and list templates. Opening one Timesheet through the portal is allowed only to a user holding the Customer or Supplier role who passes the shared customer or supplier ownership test. The Timesheet dashboard links Sales Invoice records through their `time_sheet` field.

**Edge cases**

- The ownership test looks for a `customer` equal to one of the user's customers, or a `supplier` field for supplier users.

**Evidence** [hooks.py L248–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L248-L248) `<module>`; [hooks.py L326–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L326-L331) `<module>`; [hooks.py L402–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L402-L402) `<module>`; [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`; [website_list_for_contact.py L347–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L347-L351) `get_customer_field_name`; [timesheet.py L834–843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L834-L843) `get_list_context`; [timesheet_dashboard.py L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet_dashboard.py#L4-L8) `get_data`

---

<a id="e-projects-355"></a>

### E-PROJECTS-355 · Timesheet Billing Summary: second permission filter

`permission` · trigger `report:Timesheet Billing Summary` · applies to Timesheet, Project, Employee · confidence high

After the data is read, the rows are passed through the framework report filter for Timesheet. It looks at the linked values in the report columns (for example project, employee and timesheet) and drops a row when a value that is filled in falls outside the user's permission restrictions for that document type; timesheets shared with the user are kept. Totals and grouping are computed from the rows that remain.

**Conditions**

- Applies only when the user has permission restrictions on a linked document type; otherwise all rows are kept.

**Evidence** [timesheet_billing_summary.py L20–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L20-L25) `execute`; [query_report.py L1004–1048](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1004-L1048) `get_filtered_data`; [query_report.py L1083–1127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L1083-L1127) `has_match`

---

<a id="e-projects-356"></a>

### E-PROJECTS-356 · Time log duration rounding

`calculation` · trigger `validate` · applies to Timesheet Detail · confidence high

Wherever a row duration is derived from its times (`hours` when both `from_time` and `to_time` are set, see [E-PROJECTS-286](/kb/rules/e-projects-3/#e-projects-286)), it is the number of seconds between them divided by 3600 and rounded to 6 decimals. The result can be negative when the end precedes the start.

**Formula**

hours = round(seconds(to_time - from_time) / 3600, 6)

**Evidence** [timesheet_detail.py L60–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L60-L63) `TimesheetDetail.calculate_hours`; [timesheet_detail.py L82–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L82-L86) `TimesheetDetail.get_hours`; [data.py L367–369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L367-L369) `time_diff_in_hours`

---

<a id="e-projects-357"></a>

### E-PROJECTS-357 · Row hour checks run on the values as sent

`validation` · trigger `validate` · applies to Timesheet Detail · confidence high

The refusals of [E-PROJECTS-297](/kb/rules/e-projects-3/#e-projects-297) are applied after a missing `from_time` has been derived from `to_time` and `hours`, but before `hours` is recomputed from the times. A negative entered `hours` is therefore refused even when the two times would give a positive duration. A row with zero hours passes this check on a draft save.

**Refused when**

- A row has negative `hours`: refused naming the row.
- A row has `to_time` earlier than `from_time`: refused.

**Evidence** [timesheet.py L71–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L71-L85) `Timesheet.validate`; [timesheet_detail.py L122–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L122-L127) `TimesheetDetail.validate_dates`

---

<a id="e-projects-362"></a>

### E-PROJECTS-362 · Billing hours warning applies only to rows with both times

`validation` · trigger `validate` · applies to Timesheet Detail · confidence high

This adds to [E-PROJECTS-286](/kb/rules/e-projects-3/#e-projects-286). The warning that billing hours exceed worked hours is raised only when `billing_hours` is strictly greater than `hours`, both read as numbers, and only for rows that have both `from_time` and `to_time`, after the hours have been recomputed from them. It is an on-screen alert and does not stop the save. A row lacking either time is never warned.

**Refused when**

- Not a refusal: a row billing more hours than worked produces an orange alert naming the row.

**Evidence** [timesheet_detail.py L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L155-L162) `TimesheetDetail.validate_billing_hours`; [timesheet.py L143–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L143-L148) `Timesheet.calculate_hours`

---
