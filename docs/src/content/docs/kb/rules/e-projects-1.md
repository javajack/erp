---
title: "E-PROJECTS: rules 001 to 120"
description: "Rule catalogue for Projects and timesheets, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Projects and timesheets](/kb/assets-projects/e-projects/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-projects-001"></a>

### E-PROJECTS-001 · Activity Cost document nature and naming

`data-model` · trigger `validate` · applies to Activity Cost · confidence high

Activity Cost records what one employee costs and bills per hour for one activity. Its names come from the pattern `PROJ-ACC-.#####`, it may be renamed and imported, is titled by `title`, and is listed newest first by `creation`.

**Evidence** [activity_cost.json L1–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_cost/activity_cost.json#L1-L116) `<module>`; [activity_cost.py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_cost/activity_cost.py#L10-L11) `DuplicationError`

---

<a id="e-projects-002"></a>

### E-PROJECTS-002 · Activity Cost fields

`data-model` · trigger `validate` · applies to Activity Cost · confidence high

`activity_type` (link to Activity Type) is mandatory, while `employee` (link to Employee) is optional in the definition. `employee_name` is read-only and fetched from `employee.employee_name`, and `department` is read-only and fetched from `employee.department`. `billing_rate` and `costing_rate` are currency amounts per hour that default to 0. `title` is hidden, read-only and not copied.

**Evidence** [activity_cost.json L25–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_cost/activity_cost.json#L25-L89) `<module>`; [activity_cost.py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_cost/activity_cost.py#L10-L11) `DuplicationError`

---

<a id="e-projects-003"></a>

### E-PROJECTS-003 · Activity Cost permissions

`permission` · trigger `validate` · applies to Activity Cost · confidence high

Only the Projects User role is listed for Activity Cost, with create, read, write, delete, report, export, email, print and share rights.

**Evidence** [activity_cost.json L99–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_cost/activity_cost.json#L99-L110) `<module>`; [activity_cost.py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_cost/activity_cost.py#L10-L11) `DuplicationError`

---

<a id="e-projects-004"></a>

### E-PROJECTS-004 · Activity Type master

`data-model` · trigger `validate` · applies to Activity Type · confidence high

Activity Type is a kind of work that time is tracked against. It is named from its mandatory, unique `activity_type` value, may be renamed and imported, allows quick entry, and holds optional default `costing_rate` and `billing_rate` currency amounts and a `disabled` flag that defaults to 0.

**Evidence** [activity_type.json L1–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_type/activity_type.json#L1-L119) `<module>`; [activity_type.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_type/activity_type.py#L8-L23) `ActivityType`

---

<a id="e-projects-005"></a>

### E-PROJECTS-005 · Activity Type permissions

`permission` · trigger `validate` · applies to Activity Type · confidence high

System Manager and HR Manager may create, read, write and delete Activity Types (System Manager may also import and export). Projects User may create, read and write them but has no delete right. Employee may only read them. Accounts User, HR User and Manufacturing User have only the select right.

**Evidence** [activity_type.json L60–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_type/activity_type.json#L60-L110) `<module>`; [activity_type.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_type/activity_type.py#L8-L23) `ActivityType`

---

<a id="e-projects-006"></a>

### E-PROJECTS-006 · Dependent Task row

`data-model` · trigger `validate` · applies to Dependent Task · confidence high

Dependent Task is a child table with a single link field `task` to Task; the form remembers the last selected value. The definition does not mark the field as mandatory.

**Evidence** [dependent_task.json L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/dependent_task/dependent_task.json#L1-L31) `<module>`; [dependent_task.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/dependent_task/dependent_task.py#L8-L23) `DependentTask`

---

<a id="e-projects-007"></a>

### E-PROJECTS-007 · Project Template master

`data-model` · trigger `validate` · applies to Project Template · confidence high

A Project Template is a named set of tasks used to start new projects. The user types its name (autoname Prompt), it may be renamed, allows quick entry and tracks changes. It holds an optional `project_type`, a mandatory table `tasks` of Project Template Task rows and a `disabled` flag that defaults to 0.

**Evidence** [project_template.json L1–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.json#L1-L78) `<module>`; [project_template.py L11–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.py#L11-L77) `ProjectTemplate`

---

<a id="e-projects-008"></a>

### E-PROJECTS-008 · Project Template permissions

`permission` · trigger `validate` · applies to Project Template · confidence high

System Manager may create, read, write and delete Project Templates and use report, export, email, print and share. Projects Manager may create, read, write and select them but not delete them. Projects User may only read and select them.

**Evidence** [project_template.json L47–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.json#L47-L70) `<module>`; [project_template.py L11–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.py#L11-L77) `ProjectTemplate`

---

<a id="e-projects-009"></a>

### E-PROJECTS-009 · Project Template Task row

`data-model` · trigger `validate` · applies to Project Template Task · confidence high

Project Template Task is a child row of a Project Template with a mandatory link `task` to Task and a read-only `subject` fetched from `task.subject`. Changes are tracked.

**Evidence** [project_template_task.json L1–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template_task/project_template_task.json#L1-L43) `<module>`; [project_template_task.py L9–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template_task/project_template_task.py#L9-L25) `ProjectTemplateTask`

---

<a id="e-projects-010"></a>

### E-PROJECTS-010 · Project Type master

`data-model` · trigger `validate` · applies to Project Type · confidence high

Project Type groups projects. It is named from its mandatory, unique `project_type` value, has an optional `description`, may be renamed, allows quick entry, tracks changes and has translatable values (`translated_doctype`).

**Evidence** [project_type.json L1–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_type/project_type.json#L1-L78) `<module>`; [project_type.py L10–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_type/project_type.py#L10-L25) `ProjectType`

---

<a id="e-projects-011"></a>

### E-PROJECTS-011 · Project Type permissions

`permission` · trigger `validate` · applies to Project Type · confidence high

System Manager and Projects Manager may create, read, write and delete Project Types. Projects User may read, report, export, email, print and share them but cannot create, change or delete them.

**Evidence** [project_type.json L38–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_type/project_type.json#L38-L70) `<module>`; [project_type.py L10–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_type/project_type.py#L10-L25) `ProjectType`

---

<a id="e-projects-012"></a>

### E-PROJECTS-012 · Project Update document

`data-model` · trigger `validate` · applies to Project Update · confidence high

Project Update records a progress update collected from a project team. It is submittable (`is_submittable`), tracks changes and is named by a naming series whose only listed option is `PROJ-UPD-.YYYY.-`, held in the hidden field `naming_series`. It has a mandatory link `project`, a read-only check `sent` (default 0), read-only `date` and `time`, a `users` table of Project User rows and a read-only, non-copied `amended_from` link to the cancelled update it amends.

**Evidence** [project_update.json L1–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.json#L1-L109) `<module>`; [project_update.py L10–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L10-L30) `ProjectUpdate`

---

<a id="e-projects-013"></a>

### E-PROJECTS-013 · Project Update permissions

`permission` · trigger `validate` · applies to Project Update · confidence high

Only the Projects User role is listed for Project Update, with create, read, write, submit, delete, report, export, email, print and share rights. The listed entry has no cancel or amend right.

**Evidence** [project_update.json L91–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.json#L91-L103) `<module>`; [project_update.py L10–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.py#L10-L30) `ProjectUpdate`

---

<a id="e-projects-014"></a>

### E-PROJECTS-014 · Project User row

`data-model` · trigger `validate` · applies to Project User · confidence high

Project User is a child row naming a person with access to a project. `user` (link to User) is mandatory and indexed. `email`, `image` and `full_name` are read-only values fetched from the user; `image` is hidden. The check fields `welcome_email_sent`, `view_attachments` and `hide_timesheets` default to 0. `project_status` is a text field shown only when the parent document is a Project Update.

**Evidence** [project_user.json L1–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_user/project_user.json#L1-L97) `<module>`; [project_user.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_user/project_user.py#L8-L29) `ProjectUser`

---

<a id="e-projects-015"></a>

### E-PROJECTS-015 · Projects Settings record

`data-model` · trigger `validate` · applies to Projects Settings · confidence high

Projects Settings is a single settings record with change tracking. It has three check fields, all defaulting to 0: `ignore_user_time_overlap`, `ignore_employee_time_overlap` and `fetch_timesheet_in_sales_invoice`, the last of which makes a Sales Invoice fetch timesheets when a Project is chosen. Only System Manager is listed, with create, read, write, delete, email, print and share rights.

**Evidence** [projects_settings.json L1–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/projects_settings/projects_settings.json#L1-L67) `<module>`; [projects_settings.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/projects_settings/projects_settings.py#L8-L22) `ProjectsSettings`

---

<a id="e-projects-016"></a>

### E-PROJECTS-016 · Project document nature, naming and search

`data-model` · trigger `validate` · applies to Project · confidence high

A Project is not declared submittable. It is named by the naming series field (`naming_series`), may be renamed and imported, allows quick entry, shows and titles itself by `project_name`, is searched by project name, customer, status, priority and `is_active` (`search_fields`), appears in global search, uses `customer` as its timeline field, records who has seen it (`track_seen`) and allows at most 4 attachments (`max_attachments`). Lists are ordered newest first by `creation`.

**Evidence** [project.json L1–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L1-L85) `<module>`; [project.json L567–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L567-L716) `<module>`; [project.py L40–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L40-L179) `Project`

---

<a id="e-projects-017"></a>

### E-PROJECTS-017 · Project identity, classification and company fields

`data-model` · trigger `validate` · applies to Project · confidence high

`naming_series` is mandatory, offers `PROJ-.####`, can be set only once and is not copied. `project_name` is mandatory and unique. `company` is mandatory and remembers the last selected value. `status` is Open (default), On hold, Completed or Cancelled, is indexed and not copied. `is_active` is Yes or No and `priority` is Low, Medium (default) or High. `project_type`, `department` and `cost_center` are optional links.

**Evidence** [project.json L103–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L103-L143) `<module>`; [project.json L192–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L192-L207) `<module>`; [project.json L333–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L333-L341) `<module>`; [project.json L370–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L370-L375) `<module>`; [project.json L482–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L482-L491) `<module>`; [project.py L40–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L40-L179) `Project`

---

<a id="e-projects-018"></a>

### E-PROJECTS-018 · Project progress and schedule fields

`data-model` · trigger `validate` · applies to Project · confidence high

`percent_complete_method` is Manual, Task Completion (default), Task Progress or Task Weight. `percent_complete` is not copied and is read-only on the form whenever the method is not Manual. `expected_start_date` and `expected_end_date` are entered by the user, while `actual_start_date`, `actual_end_date` and `actual_time` are read-only. `project_template` can be set only once and is offered in quick entry. `holiday_list` is shown only when `collect_progress` or `project_template` is filled.

**Evidence** [project.json L144–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L144-L191) `<module>`; [project.json L280–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L280-L303) `<module>`; [project.json L413–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L413-L419) `<module>`; [project.py L40–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L40-L179) `Project`

---

<a id="e-projects-019"></a>

### E-PROJECTS-019 · Project customer, order and access fields

`data-model` · trigger `validate` · applies to Project · confidence high

`customer` is an optional, indexed link that is not copied and is hidden in print, and `sales_order` is an optional link that is not copied. The table `users` of Project User rows, described as the people who can access the project on the website, is at permission level 1. `copied_from` is a hidden, read-only value, also at permission level 1. `notes` is free rich text.

**Evidence** [project.json L214–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L214-L274) `<module>`; [project.py L40–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L40-L179) `Project`

---

<a id="e-projects-020"></a>

### E-PROJECTS-020 · Project money fields

`data-model` · trigger `validate` · applies to Project · confidence high

`estimated_costing` is entered by the user in the company default currency. The following are read-only: `total_costing_amount`, `total_purchase_cost`, `total_sales_amount`, `total_billable_amount`, `total_billed_amount`, `total_consumed_material_cost`, `gross_margin` (company default currency) and the percentage `per_gross_margin`.

**Evidence** [project.json L312–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L312-L404) `<module>`; [project.py L40–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L40-L179) `Project`

---

<a id="e-projects-021"></a>

### E-PROJECTS-021 · Project progress collection schedule fields

`data-model` · trigger `validate` · applies to Project · confidence high

`collect_progress` is an indexed check, default 0, that asks project users for status updates by email. `frequency` (Hourly, Twice Daily, Daily or Weekly) is shown only when it is on. Hourly shows `from_time` and `to_time`; Twice Daily shows `first_email` and `second_email`; Daily shows `daily_time_to_send`; Weekly shows `day_to_send` (Monday to Sunday) and `weekly_time_to_send`. `subject` and `message` are shown and mandatory only when `collect_progress` is on.

**Evidence** [project.json L405–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L405-L498) `<module>`; [project.py L40–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L40-L179) `Project`

---

<a id="e-projects-022"></a>

### E-PROJECTS-022 · Project dashboard panels

`data-model` · trigger `validate` · applies to Project · confidence high

The Project form has two computed panels, `overview_dashboard` and `costing_dashboard`, and a `budgets_html` area, all shown only once the project has been saved, plus a `tasks_html` area for its task list. They hold no stored data.

**Evidence** [project.json L91–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L91-L97) `<module>`; [project.json L504–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L504-L521) `<module>`; [project.json L548–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L548-L552) `<module>`; [project.py L40–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L40-L179) `Project`

---

<a id="e-projects-023"></a>

### E-PROJECTS-023 · Project permissions

`permission` · trigger `validate` · applies to Project · confidence high

Projects Manager may create, read, write, delete, report, export, email, print and share Projects, and at permission level 1 may also read, write, delete, export, email, print and share. Projects User may create, read, write, delete, report, email, print and share. Desk User has read and report at permission level 1. Employee, HR, Accounts, Delivery, Maintenance, Manufacturing, Purchase, Quality, Sales, Stock and Support Team roles listed have only the select right.

**Evidence** [project.json L578–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.json#L578-L702) `<module>`; [project.py L40–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L40-L179) `Project`

---

<a id="e-projects-024"></a>

### E-PROJECTS-024 · Task document nature, tree and naming

`data-model` · trigger `validate` · applies to Task · confidence high

A Task is a tree document (`is_tree`) whose parent link is `parent_task`. It is not declared submittable. It is named by the pattern `TASK-.YYYY.-.#####`, may be imported (`allow_import`), allows quick entry, is titled and searched by `subject`, appears in global search and preview popups, uses `project` as timeline field, records who has seen it and allows at most 5 attachments. Lists are ordered newest first by `creation`.

**Evidence** [task.json L1–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L1-L64) `<module>`; [task.json L433–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L433-L497) `<module>`; [task.py L30–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L30-L31) `CircularReferenceError`

---

<a id="e-projects-025"></a>

### E-PROJECTS-025 · Task identity and classification fields

`data-model` · trigger `validate` · applies to Task · confidence high

`subject` is mandatory and indexed. `project` is an optional indexed link, `issue` links an Issue and `type` a Task Type. `is_group` defaults to 0. `status` offers Open, Working, Pending Review, Overdue, Template, Completed and Cancelled and is not copied; `priority` offers Low, Medium, High and Urgent. `color` is free. `parent_task` is an indexed link to Task that ignores user permissions.

**Evidence** [task.json L65–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L65-L156) `<module>`; [task.py L30–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L30-L31) `CircularReferenceError`

---

<a id="e-projects-026"></a>

### E-PROJECTS-026 · Task planning, progress and dependency fields

`data-model` · trigger `validate` · applies to Task · confidence high

`exp_start_date` and `exp_end_date` are date-times. `expected_time` is a number of hours defaulting to 0, `task_weight` cannot be negative, `progress` is a percentage that is not copied and `is_milestone` defaults to 0. `depends_on` is a table of Task Depends On rows and `depends_on_tasks` a hidden, read-only text kept for them. `description` is rich text.

**Evidence** [task.json L164–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L164-L251) `<module>`; [task.py L30–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L30-L31) `CircularReferenceError`

---

<a id="e-projects-027"></a>

### E-PROJECTS-027 · Task actual and money fields

`data-model` · trigger `validate` · applies to Task · confidence high

`act_start_date`, `act_end_date`, `actual_time`, `total_costing_amount` (company default currency) and `total_billing_amount` are read-only and not copied. `department` is an optional link and `company` is fetched from `project.company`. `lft`, `rgt` and `old_parent` are hidden, read-only tree bookkeeping fields.

**Evidence** [task.json L259–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L259-L314) `<module>`; [task.json L340–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L340-L374) `<module>`; [task.py L30–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L30-L31) `CircularReferenceError`

---

<a id="e-projects-028"></a>

### E-PROJECTS-028 · Task completion and template fields

`data-model` · trigger `validate` · applies to Task · confidence high

`review_date` is shown only when `status` is Completed or Pending Review. `closing_date` and `completed_by` (a User, not copied) are shown only when the task is Completed. `completed_on` is shown and mandatory only when the task is Completed. `is_template` defaults to 0, and the whole numbers `start` and `duration` are shown only for template tasks. `template_task` is a hidden value.

**Evidence** [task.json L320–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L320-L335) `<module>`; [task.json L375–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L375-L413) `<module>`; [task.py L30–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L30-L31) `CircularReferenceError`

---

<a id="e-projects-029"></a>

### E-PROJECTS-029 · Task permissions

`permission` · trigger `validate` · applies to Task · confidence high

Projects User may create, read, write, delete, report, email, print and share Tasks. HR Manager may create, read, write, delete, export and share them. HR User, Accounts User, Employee and Manufacturing User have only the select right.

**Evidence** [task.json L447–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.json#L447-L483) `<module>`; [task.py L30–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.py#L30-L31) `CircularReferenceError`

---

<a id="e-projects-030"></a>

### E-PROJECTS-030 · Task Depends On row

`data-model` · trigger `validate` · applies to Task Depends On · confidence high

A Task Depends On row links a predecessor `task`. Its `subject` is read-only and fetched from `task.subject` only when empty, and `project` is a read-only text.

**Evidence** [task_depends_on.json L1–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task_depends_on/task_depends_on.json#L1-L52) `<module>`; [task_depends_on.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task_depends_on/task_depends_on.py#L8-L25) `TaskDependsOn`

---

<a id="e-projects-031"></a>

### E-PROJECTS-031 · Task Type master

`data-model` · trigger `validate` · applies to Task Type · confidence high

A Task Type groups tasks, for example bug or feature. The user types its name (autoname Prompt); it has a non-negative `weight` and a `description`, allows quick entry and tracks changes, and is listed oldest first by `creation`.

**Evidence** [task_type.json L1–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task_type/task_type.json#L1-L82) `<module>`; [task_type.py L9–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task_type/task_type.py#L9-L22) `TaskType`

---

<a id="e-projects-032"></a>

### E-PROJECTS-032 · Task Type permissions

`permission` · trigger `validate` · applies to Task Type · confidence high

System Manager and Projects Manager may create, read, write and delete Task Types. HR Manager may create, read, write and delete them. Projects User may only read, report, export, email, print and share them.

**Evidence** [task_type.json L34–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task_type/task_type.json#L34-L73) `<module>`; [task_type.py L9–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task_type/task_type.py#L9-L22) `TaskType`

---

<a id="e-projects-033"></a>

### E-PROJECTS-033 · Timesheet document nature and naming

`data-model` · trigger `validate` · applies to Timesheet · confidence high

A Timesheet is a submittable (`is_submittable`) record of time spent on tasks and activities for billing or costing. It is named by a naming series whose only listed option is `TS-.YYYY.-`, may be imported, is titled by `employee_name` and is listed oldest first by `creation`.

**Evidence** [timesheet.json L1–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L1-L51) `<module>`; [timesheet.json L313–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L313-L414) `<module>`; [timesheet.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L20-L21) `OverlapError`

---

<a id="e-projects-034"></a>

### E-PROJECTS-034 · Timesheet header fields

`data-model` · trigger `validate` · applies to Timesheet · confidence high

`naming_series` is mandatory and set only once. `company`, `employee`, `parent_project` and `customer` are optional links. `employee_name` (fetched from the employee and shown only when `employee` is filled), `department` (fetched from the employee) and `user` are read-only. `currency` is fetched from `customer.default_currency` only when empty, and `exchange_rate` is an entered number. `title` is not copied and may change after submission. `note` is rich text. `time_logs` is a mandatory table of Timesheet Detail rows. `amended_from` is a read-only, non-copied link to the cancelled Timesheet.

**Evidence** [timesheet.json L52–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L52-L74) `<module>`; [timesheet.json L104–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L104-L166) `<module>`; [timesheet.json L246–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L246-L306) `<module>`; [timesheet.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L20-L21) `OverlapError`

---

<a id="e-projects-035"></a>

### E-PROJECTS-035 · Timesheet status and date fields

`data-model` · trigger `validate` · applies to Timesheet · confidence high

`status` is read-only, not copied, defaults to Draft and offers Draft, Submitted, Partially Billed, Billed, Payslip, Completed and Cancelled. `sales_invoice` is a read-only, non-copied link. `start_date` and `end_date` are read-only.

**Evidence** [timesheet.json L75–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L75-L98) `<module>`; [timesheet.json L141–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L141-L155) `<module>`; [timesheet.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L20-L21) `OverlapError`

---

<a id="e-projects-036"></a>

### E-PROJECTS-036 · Timesheet total fields

`data-model` · trigger `validate` · applies to Timesheet · confidence high

All totals are read-only and may be rewritten after submission: `total_hours` (default 0), `total_billable_hours`, `total_billed_hours`, the amounts in the Timesheet currency `total_costing_amount`, `total_billable_amount` (default 0) and `total_billed_amount`, and the percentage `per_billed` (not copied). `base_total_costing_amount`, `base_total_billable_amount` and `base_total_billed_amount` are read-only company currency totals that carry no allow-on-submit flag.

**Evidence** [timesheet.json L171–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L171-L241) `<module>`; [timesheet.json L281–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L281-L301) `<module>`; [timesheet.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L20-L21) `OverlapError`

---

<a id="e-projects-037"></a>

### E-PROJECTS-037 · Timesheet permissions

`permission` · trigger `validate` · applies to Timesheet · confidence high

Projects User, Manufacturing User, Accounts User, HR User and HR Manager may create, read, write, submit, cancel and amend Timesheets; HR User has no delete right. Employee may only create, read and write them, so cannot submit. Accounts User additionally has read and write at permission level 1.

**Evidence** [timesheet.json L325–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.json#L325-L406) `<module>`; [timesheet.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L20-L21) `OverlapError`

---

<a id="e-projects-038"></a>

### E-PROJECTS-038 · Timesheet row work fields

`data-model` · trigger `validate` · applies to Timesheet Detail · confidence high

A Timesheet Detail row holds an `activity_type`, `from_time`, `to_time`, `hours`, `expected_hours`, a `completed` check (default 0), a `description`, a `project` (read-only on the form when the parent has `parent_project`), a `task` and a read-only `project_name` fetched from the project. None of these is mandatory in the definition.

**Evidence** [timesheet_detail.json L40–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.json#L40-L104) `<module>`; [timesheet_detail.json L180–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.json#L180-L191) `<module>`; [timesheet_detail.py L11–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L11-L150) `TimesheetDetail`

---

<a id="e-projects-039"></a>

### E-PROJECTS-039 · Timesheet row billing and costing fields

`data-model` · trigger `validate` · applies to Timesheet Detail · confidence high

`is_billable` defaults to 0. `billing_hours` is shown only when the row is billable. `billing_rate`, `billing_amount`, `costing_rate` and `costing_amount` are in the Timesheet `currency`, are at permission level 1, and the two amounts are read-only with default 0. `base_billing_rate`, `base_billing_amount`, `base_costing_rate` and `base_costing_amount` are read-only company currency values. `sales_invoice` is read-only, not copied and may be set after submission.

**Evidence** [timesheet_detail.json L113–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.json#L113-L219) `<module>`; [timesheet_detail.py L11–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L11-L150) `TimesheetDetail`

---

<a id="e-projects-040"></a>

### E-PROJECTS-040 · Timesheet row table settings

`data-model` · trigger `validate` · applies to Timesheet Detail · confidence high

Timesheet Detail is a child table (`istable`) that allows bulk editing (`allow_bulk_edit`) and quick entry, with rows listed by `creation` in ascending order.

**Evidence** [timesheet_detail.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.json#L1-L8) `<module>`; [timesheet_detail.json L221–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.json#L221-L234) `<module>`; [timesheet_detail.py L11–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet_detail/timesheet_detail.py#L11-L150) `TimesheetDetail`

---

<a id="e-projects-041"></a>

### E-PROJECTS-041 · Accounting report list and ledger fields used by project costing

`report` · trigger `called-by:ProjectAccounts` · applies to Project · confidence high

The project accounting view names three accounting reports (`ACCOUNTS_REPORTS`): Budget Variance Report, General Ledger, and Profit and Loss Statement. The ledger rows it reads carry only `name`, `posting_date`, `voucher_type`, `voucher_no`, `account`, `debit` and `credit` (`LEDGER_FIELDS`).

**Evidence** [accounts.py L25–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L25-L34) `<module>`

---

<a id="e-projects-042"></a>

### E-PROJECTS-042 · Billing card list and page limits

`report` · trigger `called-by:ProjectBilling.build` · applies to Project · confidence high

The Billing card of a project shows at most 5 invoices (`LIST_LIMIT`). It also cuts the sales orders to 5 when a list filter exists that can open the rest, and otherwise lists every order. Counts returned are of the full lists. A further page of invoices requested by the card holds 20 rows (`INVOICE_PAGE`), and a negative start position is treated as 0.

**Evidence** [billing.py L10–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L10-L12) `<module>`; [billing.py L29–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L29-L42) `ProjectBilling.build`; [project_costing.py L46–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L46-L52) `get_project_invoices`

---

<a id="e-projects-043"></a>

### E-PROJECTS-043 · Budget control stages and budget fields read

`data-model` · trigger `called-by:project budgets` · applies to Budget, Project · confidence high

Project budget screens consider four control stages in this order (`CONTROL_STAGES`): Purchase Order, Material Request, Expense and Cumulative. Each stage names an applicability flag, an annual-exceeded action and an accumulated-monthly-exceeded action on the Budget (for orders `applicable_on_purchase_order`, for requests `applicable_on_material_request`, for booked expense `applicable_on_booking_actual_expenses`, and `applicable_on_cumulative_expense`). The budget fields read (`BUDGET_FIELDS`) are `name`, `account`, `budget_amount`, `budget_start_date`, `budget_end_date` and every stage's three fields.

**Evidence** [budgets.py L12–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L12-L40) `<module>`

---

<a id="e-projects-044"></a>

### E-PROJECTS-044 · Stages checked by a budget added from a project

`defaulting` · trigger `called-by:create_project_budget` · applies to Budget, Project · confidence high

A Budget added from a project may use the action Stop, Warn or Ignore (`ACTIONS`). The chosen starting point decides which stages are checked (`CHECK_FROM`): Expense checks only booked expense; Purchase Order checks Purchase Order and Expense; Material Request checks Material Request, Purchase Order and Expense.

**Evidence** [project_budgets.py L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L16-L23) `<module>`

---

<a id="e-projects-045"></a>

### E-PROJECTS-045 · Cost driver list limit and understated labour threshold

`calculation` · trigger `called-by:CostDrivers` · applies to Project · confidence high

The cost driver lists of a project (activities, employees, suppliers, items) each show at most 5 groups (`DRIVER_LIMIT`), largest first. Labour cost is treated as understated when the share of logged hours with a costing rate of zero, as a percentage rounded to 1 decimal, is at least 5 (`UNDERSTATED_LABOUR_SHARE`).

**Evidence** [drivers.py L16–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L16-L18) `<module>`; [drivers.py L34–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L34-L44) `CostDrivers.build`; [drivers.py L84–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/drivers.py#L84-L113) `<module>`

---

<a id="e-projects-046"></a>

### E-PROJECTS-046 · Costing tab fixed lists and forecast tolerance

`report` · trigger `called-by:ProjectCosting` · applies to Project · confidence high

The Costing tab reads `name`, `status`, `customer`, `company`, `percent_complete` and `estimated_costing` from the project and builds the sections summary, monthly, billing, drivers, rate_gaps and reports. Its links need read permission on the matching source (Timesheet, Purchase Invoice, Sales Invoice, Sales Order), and its create buttons cover Timesheet, Sales Order and Sales Invoice. A project counts as running when its status is Open or On hold, and a forecast up to 5 percent over the estimate (`FORECAST_TOLERANCE`) still counts as on budget.

**Evidence** [project_costing.py L20–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L20-L32) `<module>`; [project_costing.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L62-L62) `ProjectCosting`

---

<a id="e-projects-047"></a>

### E-PROJECTS-047 · Vouchers that consume material and receipts that carry landed cost

`calculation` · trigger `called-by:ProjectCostQueries` · applies to Project, Stock Ledger Entry · confidence high

Material counts as consumed by a project through stock ledger entries of Stock Entry, Delivery Note and Sales Invoice vouchers only (`CONSUMPTION_VOUCHER_TYPES`). Capitalised landed cost is collected from four receipt kinds (`LANDED_COST_RECEIPTS`): Purchase Receipt, Purchase Invoice, Subcontracting Receipt and Stock Entry item rows, each joined to its parent document.

**Evidence** [queries.py L12–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L12-L20) `<module>`

---

<a id="e-projects-048"></a>

### E-PROJECTS-048 · Fields listed for projects on the website portal

`report` · trigger `called-by:portal project list` · applies to Project · confidence high

The website project list returns for each project `name`, `project_name`, `status`, `percent_complete`, `_assign` and `modified` (`PORTAL_LIST_FIELDS`).

**Evidence** [project.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L37-L37) `<module>`

---

<a id="e-projects-049"></a>

### E-PROJECTS-049 · Overview tab fixed statuses, windows and limits

`report` · trigger `called-by:ProjectOverview` · applies to Project, Task · confidence high

The Overview tab treats Completed and Cancelled as closed statuses, treats tasks as due soon within 7 days (`DUE_SOON_DAYS`), orders attention reasons as Overdue, Blocked, Unassigned, Due Soon, ranks priorities Urgent, High, Medium, Low, and shows at most 10 attention rows (`ATTENTION_LIMIT`). The margin fields `total_billed_amount`, `gross_margin` and `per_gross_margin` are grouped in `MARGIN_FIELDS` so they can be withheld together.

**Evidence** [project_overview.py L17–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L17-L35) `<module>`

---

<a id="e-projects-050"></a>

### E-PROJECTS-050 · Overview breakdown status and delivery outcome order

`report` · trigger `called-by:ProjectOverview` · applies to Task · confidence high

Breakdowns on the Overview tab list task statuses in the order Open, Working, Pending Review, Overdue, Completed, Cancelled (`TASK_STATUSES`) and delivery outcomes in the order On Time, Late, No Due Date, Still Open, Cancelled (`DELIVERY_OUTCOMES`).

**Evidence** [project_overview_breakdown.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_breakdown.py#L12-L13) `<module>`

---

<a id="e-projects-051"></a>

### E-PROJECTS-051 · Progress chart step size and closed project statuses

`calculation` · trigger `called-by:progress chart` · applies to Project · confidence high

The planned-against-completed chart spaces its points by a whole number of weeks: the step in days is 7 times the larger of 1 and the ceiling of the span divided by 7 times 60 (`STEP_DAYS`, `MAX_POINTS`). A project that is Completed or Cancelled counts as closed (`CLOSED_PROJECT_STATUSES`) and gets no today marker.

**Formula**

step = 7 * max(1, ceil(span / (7 * 60)))

**Evidence** [project_overview_progress.py L13–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L13-L15) `<module>`; [project_overview_progress.py L116–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview_progress.py#L116-L129) `<module>`

---

<a id="e-projects-052"></a>

### E-PROJECTS-052 · Timesheet Billing Summary value columns

`report` · trigger `report:Timesheet Billing Summary` · applies to Timesheet · confidence high

The Timesheet Billing Summary totals three values (`VALUE_FIELDNAMES`): `hours`, `billing_hours` and `billing_amount`.

**Evidence** [timesheet_billing_summary.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.py#L9-L9) `<module>`

---

<a id="e-projects-053"></a>

### E-PROJECTS-053 · Project form: create related documents with the project filled

`defaulting` · trigger `client` · applies to Project · confidence high

From a Project the user can quick-create a Timesheet, Purchase Order, Purchase Receipt or Purchase Invoice. The new document gets one child row (in `time_logs` for a Timesheet, `items` otherwise) with `project` set to this project; the header `project` is also set, and `company` is copied when the project has one.

**Evidence** [project.js L6–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L6-L20) `<module>`; [project.js L988–1006](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L988-L1006) `<module>`

---

<a id="e-projects-054"></a>

### E-PROJECTS-054 · Project form: field pickers

`validation` · trigger `client` · applies to Project · confidence high

On the Project form the user picker of `users` uses the server search `get_users_for_project`. `department` and `cost_center` are limited to the project's company. `sales_order` offers orders of the company whose `project` is empty or this project (only empty for an unsaved project), also limited to the chosen `customer`. `customer` and `project_template` offer only records that are not disabled. A Sales Order created from the field is prefilled with the customer and project name once the project is saved.

**Evidence** [project.js L39–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L39-L101) `<module>`

---

<a id="e-projects-055"></a>

### E-PROJECTS-055 · Project form: refresh, panels and permission-dependent tabs

`automation` · trigger `client` · applies to Project · confidence high

On every refresh of a saved project the form adds a website link to the project page and its action buttons. The task and overview areas are shown only to users who can read Task, and the budgets area only to users who can read Budget. The overview panel is asked to reload, budgets are re-rendered and the task list is rebuilt the next time its tab is opened.

**Evidence** [project.js L104–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L104-L129) `<module>`

---

<a id="e-projects-056"></a>

### E-PROJECTS-056 · Project form: events raised by the panels

`automation` · trigger `client` · applies to Project · confidence high

The costing panel can ask the form to open the add-budget or set-estimate dialog, and the overview panel can ask it to open a filtered list, switch to another tab or start a new task.

**Evidence** [project.js L21–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L21-L37) `<module>`

---

<a id="e-projects-057"></a>

### E-PROJECTS-057 · Project Tasks tab: listing and sorting

`report` · trigger `client` · applies to Task · confidence high

The Tasks tab, shown only to users who can read Task, lists the project's tasks through `get_project_tasks` with paging and text search, sorted by `creation` ascending until the user picks another field (created, modified or a listed column). Columns are subject, status, priority, expected start, expected end, progress and assignees. An unsaved project shows a message to save first. Add Task is offered to users who can create tasks, and the list reloads each time the tab is visited.

**Evidence** [project.js L131–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L131-L141) `<module>`; [project.js L143–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L143-L181) `<module>`; [project.js L184–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L184-L258) `<module>`

---

<a id="e-projects-058"></a>

### E-PROJECTS-058 · Project Tasks tab: inline status, priority and assignment edits

`state` · trigger `client` · applies to Task · confidence high

Users who can write Task can change status or priority straight from the list; the status choices exclude Overdue and Template, which the system sets. Choosing Cancelled asks for confirmation first. The value is saved directly on the Task, after which the rows reload and the project's `percent_complete` and `status` are re-read, but only if the same project is still open and has no unsaved edits. The add button on the assignees opens the assignment dialog with the task subject as description.

**Evidence** [project.js L260–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L260-L292) `<module>`; [project.js L301–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L301-L327) `<module>`; [project.js L348–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L348-L360) `<module>`; [project.js L595–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L595-L605) `<module>`

---

<a id="e-projects-059"></a>

### E-PROJECTS-059 · Project Tasks tab: new task and task dialog

`automation` · trigger `client` · applies to Task · confidence high

Add Task opens quick entry with the task's `project` preset and hidden. Clicking a task loads it; a user without write permission is sent to the full form. Otherwise a dialog edits `subject` (required), `status` (Overdue and Template are offered only when the task already has that value), `priority`, assignees (enabled system users), `exp_start_date`, `exp_end_date`, `expected_time` and `description`, and asks for confirmation when the status is changed to Cancelled.

**Evidence** [project.js L362–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L362-L371) `<module>`; [project.js L426–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L426-L502) `<module>`; [project.js L503–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L503-L551) `<module>`

---

<a id="e-projects-060"></a>

### E-PROJECTS-060 · Project Tasks tab: saving only what changed

`automation` · trigger `client` · applies to Task · confidence high

Saving the task dialog writes the Task only when some shown value differs, submitting the task as it was opened with just the changed values so that a concurrent change is refused; a cleared field is saved as empty. Assignments are then added for newly chosen users in one call and removed one user at a time, after which the task list and project progress are refreshed.

**Evidence** [project.js L557–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L557-L593) `<module>`

---

<a id="e-projects-061"></a>

### E-PROJECTS-061 · Project form: action and view buttons

`automation` · trigger `client` · applies to Project · confidence high

A saved project offers the actions Duplicate Project with Tasks, Update Costing and Billing (calls `update_costing_and_billing` and refreshes) and Set Project Status. Users who can read Task also get a Gantt view filtered to the project and a Kanban board, created first if missing through `create_kanban_board_if_not_exists`.

**Evidence** [project.js L373–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L373-L423) `<module>`; [project.js L607–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L607-L628) `<module>`

---

<a id="e-projects-062"></a>

### E-PROJECTS-062 · Project form: set status and duplicate

`state` · trigger `client` · applies to Project · confidence high

Set Project Status offers only Completed or Cancelled and, after confirmation, calls `set_project_status`, which the screen describes as setting the project and all its tasks, then reloads. Duplicate asks for a new project name, calls `create_duplicate_project` with the current document and opens the project found by that `project_name`.

**Evidence** [project.js L630–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L630-L649) `<module>`; [project.js L938–970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L938-L970) `<module>`

---

<a id="e-projects-063"></a>

### E-PROJECTS-063 · Project form: set estimate and default progress subject

`defaulting` · trigger `client` · applies to Project · confidence high

The set-estimate dialog refuses an amount of 0 or less; otherwise it sets `estimated_costing` and saves the project. When the progress collection trigger runs with `collect_progress` on and no `subject`, a default subject naming the project is filled in.

**Refused when**

- An estimate of zero or less is refused with a message asking for an amount above zero.

**Evidence** [project.js L710–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L710-L732) `<module>`; [project.js L972–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L972-L976) `<module>`

---

<a id="e-projects-064"></a>

### E-PROJECTS-064 · Project budgets list

`report` · trigger `client` · applies to Budget · confidence high

A saved project lists its budgets to users who can read Budget, from `get_project_budgets`, showing account, budget, status (Active, Draft or Cancelled), amount, fiscal year range, distribution frequency and the over-spend rule; a row opens the Budget form. Add budget is offered only to users who can both create and submit Budget, and passes the accounts that already have an Active budget so they are not offered again.

**Evidence** [project.js L651–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L651-L708) `<module>`

---

<a id="e-projects-065"></a>

### E-PROJECTS-065 · Add budget dialog: inputs and defaults

`defaulting` · trigger `client` · applies to Budget · confidence high

The add-budget dialog first reads fiscal year defaults with `get_budget_defaults`. It requires an `account` limited to enabled, non-group Expense accounts of the project's company that have no budget yet, and an `amount`. The distribution frequency `split` is Monthly (default), Quarterly, Half-Yearly or Yearly; `distribute_equally` defaults to on; the over-spend `action` is Stop (default), Warn or Ignore; and `check_from` is Purchase Order (default), Material Request or Expense, hidden when the action is Ignore. A full-form link opens a new Budget against the project.

**Evidence** [project.js L735–803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L735-L803) `<module>`; [project.js L827–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L827-L850) `<module>`; [project.js L877–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L877-L886) `<module>`

---

<a id="e-projects-066"></a>

### E-PROJECTS-066 · Add budget dialog: period amounts and submission

`calculation` · trigger `client` · applies to Budget · confidence high

When the budget is not distributed equally, the periods come from `get_budget_periods` for the chosen split and fiscal years. The amount is shared among the periods marked as inside the project (all periods if none is), each receiving the amount divided by their count rounded to 2 decimals, the last taking the remainder; other periods get 0. On submit, if the period amounts differ from the amount by more than 0.01 the dialog refuses; otherwise it sends `period_amounts` to `create_project_budget`.

**Refused when**

- Submission is refused when the entered period amounts do not add up to the budget amount within 0.01.

**Formula**

share = round(amount / max(number of shared periods, 1), 2); last = round(amount - share * (number of shared periods - 1), 2)

**Evidence** [project.js L852–876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L852-L876) `<module>`; [project.js L892–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.js#L892-L923) `<module>`

---

<a id="e-projects-067"></a>

### E-PROJECTS-067 · Project list indicator and default filter

`state` · trigger `client` · applies to Project · confidence high

The project list shows Open projects by default. An Open project with a non-zero `percent_complete` shows that percentage, truncated to a whole number, in orange; an On hold project shows blue; every other case shows the status with a colour guessed from its name.

**Evidence** [project_list.js L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_list.js#L1-L17) `<module>`

---

<a id="e-projects-068"></a>

### E-PROJECTS-068 · Project Template task picker and subject

`validation` · trigger `client` · applies to Project Template · confidence high

On a Project Template the task picker offers only tasks with `is_template` set. Choosing a task copies its `subject` to the row, and clearing it empties the subject.

**Evidence** [project_template.js L8–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_template/project_template.js#L8-L34) `<module>`

---

<a id="e-projects-069"></a>

### E-PROJECTS-069 · Project Update browser defaults

`naming` · trigger `client` · applies to Project Update · confidence high

When the Project Update form loads, the browser sets `naming_series` to the pattern `UPDATE-.project.-.YY.MM.DD.-.####`, which differs from the option in the definition. Just before saving from the form it overwrites `time` and `date` with the current time and date.

**Open questions**

- Whether the series set by the browser or the definition option wins for documents created by other means was not established.

**Evidence** [project_update.js L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project_update/project_update.js#L4-L15) `<module>`

---

<a id="e-projects-070"></a>

### E-PROJECTS-070 · Activity Type form

`defaulting` · trigger `client` · applies to Activity Type · confidence high

The Activity Type form labels `billing_rate` and `costing_rate` with the global default currency and offers a button that lists the Activity Cost records of this activity type.

**Evidence** [activity_type.js L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/activity_type/activity_type.js#L1-L15) `<module>`

---

<a id="e-projects-071"></a>

### E-PROJECTS-071 · Task form: pickers, weight fetch and timesheet button

`validation` · trigger `client` · applies to Task · confidence high

On the Task form, `project` is searched with `get_project_name`; `depends_on` rows offer any task except this one, limited to the same project when set; `parent_task` offers only group tasks other than this one, limited to the same project when set. Choosing a `type` copies its `weight` into `task_weight`. A Timesheet can be made from the task through `make_timesheet`.

**Evidence** [task.js L7–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.js#L7-L45) `<module>`

---

<a id="e-projects-072"></a>

### E-PROJECTS-072 · Task form: converting a group task and project cache

`validation` · trigger `client` · applies to Task · confidence high

When `is_group` is changed on a saved task, the form asks `check_if_child_exists`; if child tasks exist it shows a message naming them and reloads the document, discarding the change. Before saving a task that has a `project`, the cached copy of that project is dropped from the browser so it is read again.

**Refused when**

- Turning a group task into a non-group task is undone in the browser when child tasks exist.

**Evidence** [task.js L46–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task.js#L46-L70) `<module>`

---

<a id="e-projects-073"></a>

### E-PROJECTS-073 · Task list actions, indicators and Gantt popup

`automation` · trigger `client` · applies to Task · confidence high

The task list shows Open tasks by default and offers Set as Open and Set as Completed for selected tasks through `set_multiple_status`. Status colours are Open, Pending Review and Working orange, Overdue red, Completed green, Cancelled dark grey and Template blue. The Gantt popup shows the task link, project, progress and assignees.

**Evidence** [task_list.js L1–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task_list.js#L1-L69) `<module>`

---

<a id="e-projects-074"></a>

### E-PROJECTS-074 · Task calendar and Kanban behaviour

`state` · trigger `client` · applies to Task · confidence high

The Task calendar and Gantt place tasks from `exp_start_date` to `exp_end_date` with a project filter. On a Kanban board grouped by status, a card cannot be dragged into Overdue; the user is told that a task becomes overdue by itself once its expected end date passes.

**Refused when**

- Moving a card into the Overdue column of a status board is refused with a warning.

**Evidence** [task_calendar.js L4–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task_calendar.js#L4-L23) `<module>`; [task_kanban.js L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task_kanban.js#L1-L14) `<module>`

---

<a id="e-projects-075"></a>

### E-PROJECTS-075 · Task tree view

`automation` · trigger `client` · applies to Task · confidence high

The task tree reads children with `get_children` and adds nodes with `add_node`. It filters by `project` and by a group `task` (of that project when chosen), under a root labelled All Tasks. On an expandable node, Add Multiple asks for a list of subjects, each required, and calls `add_multiple_tasks` with the parent node and the filtered project.

**Evidence** [task_tree.js L3–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/task/task_tree.js#L3-L89) `<module>`

---

<a id="e-projects-076"></a>

### E-PROJECTS-076 · Timesheet form: pickers

`validation` · trigger `client` · applies to Timesheet · confidence high

On a Timesheet, `employee` offers only Active employees; a row `task` offers non-group, non-Cancelled tasks of the row project; a row `project` offers Open projects of the company. `parent_project` offers Open projects, limited to the customer when set. Once the customer is changed, the row project picker offers Open projects of that customer instead. Cancelling a Timesheet does not offer to cancel linked Sales Invoices (`ignore_doctypes_on_cancel_all`).

**Evidence** [timesheet.js L5–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L5-L37) `<module>`; [timesheet.js L105–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L105-L134) `<module>`

---

<a id="e-projects-077"></a>

### E-PROJECTS-077 · Timesheet form: defaults on a new document

`defaulting` · trigger `client` · applies to Timesheet · confidence high

A new unsaved Timesheet that already has rows gets its totals recalculated. With no `employee`, the Employee linked to the logged-in user is looked up and, only if it has a company, both `employee` and `company` are filled. With no `exchange_rate`, the exchange rate is fetched.

**Evidence** [timesheet.js L39–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L39-L51) `<module>`; [timesheet.js L516–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L516-L526) `<module>`

---

<a id="e-projects-078"></a>

### E-PROJECTS-078 · Timesheet form: invoice button and dialog

`automation` · trigger `client` · applies to Timesheet · confidence high

A submitted Timesheet offers Create Sales Invoice when `total_billable_hours` exceeds `total_billed_hours`. The dialog takes an optional item code, asks for a customer only when the Timesheet has none, and calls `make_sales_invoice` with the Timesheet name, item, customer and `currency`, then opens the returned invoice.

**Evidence** [timesheet.js L53–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L53-L60) `<module>`; [timesheet.js L200–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L200-L246) `<module>`

---

<a id="e-projects-079"></a>

### E-PROJECTS-079 · Timesheet form: start or resume timer button

`automation` · trigger `client` · applies to Timesheet · confidence high

On a draft Timesheet the button reads Resume Timer if any uncompleted row started in the past, else Start Timer. Pressing it takes the first suitable row: a row with an activity type and no `from_time` gets the current system time and the form is saved; otherwise an uncompleted row already started resumes with the elapsed seconds. If no row qualifies, the timer opens for a new row.

**Evidence** [timesheet.js L62–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L62-L103) `<module>`

---

<a id="e-projects-080"></a>

### E-PROJECTS-080 · Timer dialog: starting a new activity

`automation` · trigger `client` · applies to Timesheet · confidence high

The timer dialog requires an activity type and offers project (preset from `parent_project` for a new activity), task and expected hours. Pressing Start for a new activity removes a single blank first row, adds a row starting now with `completed` 0, sets `to_time` to start plus `expected_hours` when given, and saves the Timesheet.

**Evidence** [timer.js L3–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L3-L51) `<module>`; [timer.js L73–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L73-L112) `<module>`; [timesheet.js L70–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L70-L99) `<module>`

---

<a id="e-projects-081"></a>

### E-PROJECTS-081 · Timer dialog: completing, stopwatch and alert

`automation` · trigger `client` · applies to Timesheet · confidence high

Pressing Complete marks the row `completed`, writes back activity, project, task and expected hours, sets `to_time` to the current system time and saves. The stopwatch counts seconds upward, resets if the dialog is closed or beyond 99999 hours, and when `expected_hours` is above 0 plays an alert and warns once when the elapsed seconds reach expected hours times 3600.

**Evidence** [timer.js L115–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/projects/timer.js#L115-L175) `<module>`; [timesheet.js L70–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L70-L99) `<module>`

---

<a id="e-projects-082"></a>

### E-PROJECTS-082 · Timesheet row time entry

`calculation` · trigger `client` · applies to Timesheet Detail · confidence high

Changing `hours` or `from_time` sets a missing `from_time` to the current system time and, when hours are non-zero, sets `to_time` to start plus hours. Changing `to_time` by hand sets `hours` to the difference in seconds divided by 3600, unrounded; the change the form itself makes while applying hours is ignored.

**Formula**

hours = seconds between from_time and to_time / 3600

**Evidence** [timesheet.js L274–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L274-L286) `<module>`; [timesheet.js L337–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L337-L358) `<module>`

---

<a id="e-projects-083"></a>

### E-PROJECTS-083 · Timesheet row project defaults

`defaulting` · trigger `client` · applies to Timesheet Detail · confidence high

A new row takes the header `parent_project` as its project, and changing `parent_project` overwrites the project of every row (nothing happens when it is cleared). Choosing a task on a row sets the row project to the task's project. A new task created from the row is prefilled with that row's project.

**Evidence** [timesheet.js L265–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L265-L272) `<module>`; [timesheet.js L288–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L288-L294) `<module>`; [timesheet.js L528–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L528-L534) `<module>`; [timesheet.js L192–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L192-L198) `<module>`

---

<a id="e-projects-084"></a>

### E-PROJECTS-084 · Timesheet billing hours and billable flag

`defaulting` · trigger `client` · applies to Timesheet Detail · confidence high

Changing `hours` or `is_billable` resets `billing_hours`: to the full `hours` when the row is billable and to 0 otherwise, so a manually reduced value is lost on such a change. Turning billing off also sets `billing_rate` to 0.

**Evidence** [timesheet.js L296–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L296-L323) `<module>`; [timesheet.js L360–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L360-L375) `<module>`

---

<a id="e-projects-085"></a>

### E-PROJECTS-085 · Timesheet row amounts in both currencies

`calculation` · trigger `client` · applies to Timesheet Detail · confidence high

The browser sets `base_billing_rate` and `base_costing_rate` to the row rate times the header `exchange_rate`. Billing amounts are billing hours times the rate, only when the row is billable and has billing hours, else 0. Costing amounts are the costing rate times `hours` whether or not the row is billable. Missing numbers count as 0 and nothing is rounded here. Changing `exchange_rate`, `billing_hours`, `billing_rate` or `costing_rate` recomputes amounts and totals.

**Formula**

billing_amount = billing_hours * billing_rate (billable only); costing_amount = costing_rate * hours; base values use rates * exchange_rate

**Evidence** [timesheet.js L377–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L377-L393) `<module>`; [timesheet.js L145–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L145-L150) `<module>`; [timesheet.js L303–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L303-L316) `<module>`

---

<a id="e-projects-086"></a>

### E-PROJECTS-086 · Timesheet header totals in the browser

`calculation` · trigger `client` · applies to Timesheet · confidence high

The form sums only rows that have `hours`: `total_hours`, `total_billable_amount` and `total_costing_amount` over all such rows, and `total_billable_hours` over the billing hours of billable ones. Totals are recalculated when rows are added or removed or their values change.

**Evidence** [timesheet.js L395–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L395-L417) `<module>`; [timesheet.js L260–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L260-L263) `<module>`

---

<a id="e-projects-087"></a>

### E-PROJECTS-087 · Timesheet start date drives rate and cost lookups

`defaulting` · trigger `client` · applies to Timesheet · confidence high

The form's start date is the earliest date among the rows' `from_time`, or today when none has one. When editing a row time changes it, `start_date` is set, the exchange rate is fetched again and, if the Timesheet currency differs from the global default currency, activity costs are re-read.

**Evidence** [timesheet.js L419–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L419-L435) `<module>`

---

<a id="e-projects-088"></a>

### E-PROJECTS-088 · Timesheet activity cost lookup

`defaulting` · trigger `client` · applies to Timesheet Detail · confidence high

Choosing an `activity_type` calls `get_activity_cost` with employee, activity, currency and start date, and writes the returned `billing_rate` and `costing_rate` on the row. Changing the employee re-reads costs for every activity used and overwrites those rows' rates. A reply is dropped if the employee, currency or start date changed meanwhile, or if nothing is returned.

**Evidence** [timesheet.js L325–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L325-L334) `<module>`; [timesheet.js L252–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L252-L255) `<module>`; [timesheet.js L437–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L437-L478) `<module>`

---

<a id="e-projects-089"></a>

### E-PROJECTS-089 · Timesheet exchange rate and currency labels

`defaulting` · trigger `client` · applies to Timesheet · confidence high

Changing `company` or `currency` fetches the exchange rate from the Timesheet currency to the company currency at the start date with `get_exchange_rate`. With no currency or the same currency the rate is 1; otherwise it is first cleared to 0 and filled only by a current, non-empty reply. Base totals and base row columns are shown only when the Timesheet currency differs from the global default currency, and labels follow the respective currencies.

**Evidence** [timesheet.js L136–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L136-L143) `<module>`; [timesheet.js L152–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L152-L190) `<module>`; [timesheet.js L480–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.js#L480-L513) `<module>`

---

<a id="e-projects-090"></a>

### E-PROJECTS-090 · Timesheet calendar and list indicators

`report` · trigger `client` · applies to Timesheet · confidence high

The Timesheet calendar and Gantt span `start_date` to `end_date`, filter by project and employee and read `get_events`. In the list, Partially Billed is orange and Billed, Payslip and Completed are green; other statuses get no indicator from this script.

**Evidence** [timesheet_calendar.js L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet_calendar.js#L1-L32) `<module>`; [timesheet_list.js L1–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet_list.js#L1-L20) `<module>`

---

<a id="e-projects-091"></a>

### E-PROJECTS-091 · Daily Timesheet Summary and Delayed Tasks Summary filters

`report` · trigger `client` · applies to Timesheet, Task · confidence high

Daily Timesheet Summary takes `from_date` and `to_date`, both defaulting to today. Delayed Tasks Summary takes an optional `project`, `from_date`, `to_date`, `priority` (Low, Medium, High, Urgent) and `status` (Open, Working, Pending Review, Overdue, Completed), and colours the `delay` cell red when above 0 and green otherwise.

**Evidence** [daily_timesheet_summary.js L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/daily_timesheet_summary/daily_timesheet_summary.js#L4-L19) `<module>`; [delayed_tasks_summary.js L4–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/delayed_tasks_summary/delayed_tasks_summary.js#L4-L46) `<module>`

---

<a id="e-projects-092"></a>

### E-PROJECTS-092 · Project Summary and Project wise Stock Tracking filters

`report` · trigger `client` · applies to Project · confidence high

Project Summary requires a `company` (default the user's) and offers `is_active` (default Yes), `status` (default Open), `project_type` and `priority`; the selects can be cleared. Project wise Stock Tracking declares no filters.

**Evidence** [project_summary.js L4–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_summary/project_summary.js#L4-L41) `<module>`; [project_wise_stock_tracking.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/project_wise_stock_tracking/project_wise_stock_tracking.js#L4-L6) `<module>`

---

<a id="e-projects-093"></a>

### E-PROJECTS-093 · Timesheet Billing Summary filters

`report` · trigger `client` · applies to Timesheet · confidence high

The report is shown as a tree, initially collapsed to depth 0. It filters by `employee` and `project`; `from_date` defaults to the first day of the previous month and `to_date` to the day before the current month starts. `group_by` is blank, employee, project or date (start date), and is cleared when the user filters by the same field it groups on. A check includes draft timesheets (`include_draft_timesheets`).

**Evidence** [timesheet_billing_summary.js L4–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/report/timesheet_billing_summary/timesheet_billing_summary.js#L4-L62) `<module>`

---

<a id="e-projects-094"></a>

### E-PROJECTS-094 · Costing Accounts view: access

`permission` · trigger `api:erpnext.projects.doctype.project.costing.accounts.get_project_accounts` · applies to Project · confidence high

The GET method `get_project_accounts` first requires read permission on the project itself (`check_access`, refusing with a not-permitted error) and then read permission on GL Entry, which is also enforced by refusal. Only then are the project's account figures built.

**Refused when**

- Refused with a permission error when the user may not read the project.
- Refused when the user may not read GL Entry.

**Evidence** [accounts.py L37–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L37-L47) `get_project_accounts`; [project_overview.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project_overview.py#L45-L47) `check_access`

---

<a id="e-projects-095"></a>

### E-PROJECTS-095 · Ledger entry page for a project

`report` · trigger `api:erpnext.projects.doctype.project.costing.accounts.get_ledger_entries` · applies to Project · confidence high

`get_ledger_entries` requires read permission on the project and returns one page of its GL Entries through the permission-filtered list query. It keeps entries of the project and its company that are not cancelled, dated within the company's fiscal year containing today, on accounts of report type Profit and Loss (optionally only one `root_type`). Entries are ordered newest `posting_date` then newest creation first; a negative `start` is treated as 0 and `page_length` defaults to 20. The fields returned are those of `LEDGER_FIELDS`.

**Evidence** [accounts.py L50–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L50-L79) `get_ledger_entries`; [accounts.py L82–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L82-L86) `profit_and_loss_accounts`; [accounts.py L89–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L89-L90) `current_fiscal_year`; [accounts.py L26–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L26-L34) `<module>`

**Tests cited** `TestProjectAccounts.test_ledger_entries_filter_by_root_type`

---

<a id="e-projects-096"></a>

### E-PROJECTS-096 · Accounts view: context and access flags

`report` · trigger `called-by:get_project_accounts` · applies to Project · confidence high

The accounts view works on the company's fiscal year containing today and reports the project, company, company default currency, fiscal year name and its start and end dates. It says whether budgets are visible (read permission on Budget), whether budgets can be managed (both create and submit permission on Budget), which of `ACCOUNTS_REPORTS` the user may open, one row per account and a monthly series.

**Evidence** [accounts.py L102–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L102-L105) `ProjectAccounts.__init__`; [accounts.py L107–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L107-L124) `ProjectAccounts.build`; [accounts.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L25-L25) `<module>`

---

<a id="e-projects-097"></a>

### E-PROJECTS-097 · Accounts view: which accounts get a row

`report` · trigger `called-by:ProjectAccounts.build` · applies to Project · confidence high

The accounts listed are those that have ledger entries, an applicable budget, an open order amount or an open request amount for the project. Empty account names are discarded. Only accounts of report type Profit and Loss that the user is permitted to list are kept, ordered by `root_type` descending and then `account_name`; an account hidden by user permissions therefore also hides its budget and commitments.

**Evidence** [accounts.py L227–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L227-L239) `ProjectAccounts.accounts`

---

<a id="e-projects-098"></a>

### E-PROJECTS-098 · Accounts view: figures of one account row

`calculation` · trigger `called-by:ProjectAccounts.build` · applies to Project · confidence high

For each account the actual amount is the ledger balance (debit less credit), negated for accounts whose `root_type` is Income. Ordered and requested amounts apply only to Expense accounts and are 0 otherwise; committed is ordered plus requested. Budget spend defaults to `spent` 0 and `spent_to_date` 0. The row carries the number of ledger entries, a budget summary when the account has a budget, and a budget status only for Expense accounts.

**Formula**

actual = sign * balance (sign -1 for Income); committed = ordered + requested

**Evidence** [accounts.py L126–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L126-L146) `ProjectAccounts.account_row`

**Tests cited** `TestProjectAccounts.test_accounts_join_ledger_commitments_and_budget`

---

<a id="e-projects-099"></a>

### E-PROJECTS-099 · Ledger totals by account and month

`calculation` · trigger `called-by:ProjectAccounts` · applies to Project · confidence high

The ledger is read once, grouped by account and by the year and month of `posting_date`, summing debit minus credit and counting entries. From these rows the view derives per account the balance and entry count, and per account and month (year-month key) the balance.

**Evidence** [accounts.py L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L241-L249) `ProjectAccounts.ledger_totals`; [accounts.py L251–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L251-L257) `ProjectAccounts.ledger_by_month`; [accounts.py L259–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L259-L274) `ProjectAccounts.ledger_rows`

---

<a id="e-projects-100"></a>

### E-PROJECTS-100 · Which ledger entries count for a project

`permission` · trigger `called-by:ProjectAccounts` · applies to GL Entry, Project · confidence high

Ledger amounts include only GL Entries that the user is permitted to read, that name the project, belong to the project's company and are not cancelled (`is_cancelled` 0). The fiscal-year figures additionally require the `posting_date` to lie within the fiscal year, both ends included.

**Evidence** [accounts.py L304–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L304-L309) `ProjectAccounts.ledger_query`; [accounts.py L311–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L311-L325) `ProjectAccounts.readable_ledger`

---

<a id="e-projects-101"></a>

### E-PROJECTS-101 · Open purchase order commitment per expense account

`calculation` · trigger `called-by:ProjectAccounts.account_row` · applies to Purchase Order, Project · confidence high

The ordered amount of an expense account is the sum, over Purchase Order Item rows of submitted orders whose status is not Closed, dated (`transaction_date`) inside the fiscal year and not fully billed (`amount` greater than `billed_amt`), of the unbilled amount converted with the order `conversion_rate` (1 when missing).

**Formula**

ordered = sum((amount - billed_amt) * conversion_rate)

**Evidence** [accounts.py L148–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L148-L153) `ProjectAccounts.ordered`; [accounts.py L159–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L159-L172) `ProjectAccounts.ordered_by_account`

---

<a id="e-projects-102"></a>

### E-PROJECTS-102 · Open material request commitment per expense account

`calculation` · trigger `called-by:ProjectAccounts.account_row` · applies to Material Request, Project · confidence high

The requested amount of an expense account is summed over rows of submitted Material Requests of type Purchase whose status is not Stopped, dated within the fiscal year, where `stock_qty` exceeds `ordered_qty`.

**Formula**

requested = sum((stock_qty - ordered_qty) * rate / conversion_factor)

**Evidence** [accounts.py L155–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L155-L157) `ProjectAccounts.requested`; [accounts.py L174–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L174-L190) `ProjectAccounts.requested_by_account`

---

<a id="e-projects-103"></a>

### E-PROJECTS-103 · Commitments are limited to readable documents

`permission` · trigger `called-by:ProjectAccounts` · applies to Purchase Order, Material Request · confidence high

Commitment amounts are zero for everything when the user may not read the document type. Otherwise only rows naming the project on documents the user may read are summed, grouped by `expense_account`.

**Evidence** [accounts.py L192–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L192-L204) `ProjectAccounts.by_expense_account`

---

<a id="e-projects-104"></a>

### E-PROJECTS-104 · Monthly actual against budget series

`calculation` · trigger `called-by:ProjectAccounts.build` · applies to Project · confidence high

The monthly series runs from the month of the fiscal year start to the earlier of today and the fiscal year end. The expense set is all accounts of `root_type` Expense in the view; when any budget exists it is narrowed to the budgeted ones. For each month both the actual figure and the budget distribution are added cumulatively; the budget value is empty when there are no budgets.

**Evidence** [accounts.py L206–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L206-L225) `ProjectAccounts.monthly`

---

<a id="e-projects-105"></a>

### E-PROJECTS-105 · Budgets that apply to the project today

`report` · trigger `called-by:ProjectAccounts` · applies to Budget, Project · confidence high

Without read permission on Budget no budgets are used. Otherwise the submitted (`docstatus` 1) Budgets against this project and company that the user may list, whose `budget_start_date` is on or before today and `budget_end_date` on or after today, are read with the fields of `BUDGET_FIELDS`. They are keyed by account, so a later row for the same account replaces an earlier one, and each gets its monthly distribution.

**Evidence** [accounts.py L327–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L327-L347) `ProjectAccounts.budgets`; [budgets.py L38–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L38-L40) `<module>`

---

<a id="e-projects-106"></a>

### E-PROJECTS-106 · Budget distribution by month

`calculation` · trigger `called-by:ProjectAccounts.budgets` · applies to Budget · confidence high

The Budget Distribution rows of the chosen budgets are summed per budget and per calendar month taken from each row's `start_date`, treating a missing amount as 0.

**Evidence** [accounts.py L349–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L349-L360) `ProjectAccounts.distribution_by_month`

---

<a id="e-projects-107"></a>

### E-PROJECTS-107 · Spend over the whole budget period

`calculation` · trigger `called-by:ProjectAccounts.account_row` · applies to Budget, GL Entry · confidence high

For budgeted accounts the view also sums debit minus credit of the readable ledger over each budget's whole period (`budget_start_date` to `budget_end_date`), which may span several fiscal years. `spent` is the whole sum and `spent_to_date` only the entries dated up to the last day of the current month. With no budgets nothing is read.

**Evidence** [accounts.py L276–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L276-L302) `ProjectAccounts.budget_spend`

**Tests cited** `TestProjectAccounts.test_expense_counts_the_budgets_whole_period`

---

<a id="e-projects-108"></a>

### E-PROJECTS-108 · Billing card contents

`report` · trigger `called-by:ProjectCosting.billing` · applies to Project, Sales Order, Sales Invoice · confidence high

The Billing card returns sales orders and invoices for the project with their counts and list filters. Invoices are cut to `LIST_LIMIT` (5). Sales orders are cut to the same number only when an order list filter exists, otherwise all are listed. Orders or invoices the user may not read are reported as absent (empty value) rather than zero.

**Evidence** [billing.py L21–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L21-L27) `ProjectBilling.__init__`; [billing.py L29–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L29-L42) `ProjectBilling.build`; [billing.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L10-L10) `<module>`

---

<a id="e-projects-109"></a>

### E-PROJECTS-109 · Sales orders counted for a project

`report` · trigger `called-by:ProjectBilling.build` · applies to Sales Order, Project · confidence high

Without read access to Sales Order nothing is returned. Otherwise the orders that have an amount for the project are read through the permission-filtered list, newest `transaction_date` then name first, each with that amount, its `status`, `base_net_total`, `per_billed` and `project`.

**Evidence** [billing.py L44–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L44-L58) `ProjectBilling.sales_orders`

---

<a id="e-projects-110"></a>

### E-PROJECTS-110 · Sales invoices billed to a project

`report` · trigger `called-by:ProjectBilling.build` · applies to Sales Invoice, Project · confidence high

Without read access to Sales Invoice nothing is returned. Otherwise the invoices that bill an amount to the project are listed through the permission-filtered query, newest `posting_date` then name first, from offset `start` with at most `page_length` rows when given. The paging method `get_project_invoices` checks read permission on the project, treats a negative start as 0 and uses a page of `INVOICE_PAGE` (20).

**Evidence** [billing.py L60–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L60-L77) `ProjectBilling.invoices`; [project_costing.py L46–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_costing.py#L46-L52) `get_project_invoices`; [billing.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L12-L12) `<module>`

---

<a id="e-projects-111"></a>

### E-PROJECTS-111 · List filters linking to the orders and invoices

`report` · trigger `called-by:ProjectBilling.build` · applies to Sales Order, Sales Invoice · confidence high

If every listed invoice (or order) names the project on its header, the list filter is the header `project`. Otherwise, if every one of them has a row naming the project, the filter is on the item rows' project. A mix of the two gets no filter.

**Evidence** [billing.py L79–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L79-L87) `ProjectBilling.invoice_filter`; [billing.py L89–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L89-L96) `ProjectBilling.order_filter`

**Tests cited** `TestProjectCosting.test_invoice_filter_finds_the_counted_invoices`

---

<a id="e-projects-112"></a>

### E-PROJECTS-112 · Amount an order or invoice adds to a project

`calculation` · trigger `called-by:ProjectBilling` · applies to Sales Order, Sales Invoice · confidence high

Per order or invoice, the amount is the sum of `base_net_amount` of the rows counted through the header project plus that of the rows counted through their own project, the two sets being defined by the cost queries. The documents found through rows are remembered for choosing the list filter.

**Evidence** [billing.py L98–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L98-L104) `ProjectBilling.ordered_by_order`; [billing.py L106–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/billing.py#L106-L112) `ProjectBilling.billed_by_invoice`; [queries.py L230–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L230-L233) `sum_by`; [queries.py L259–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L259-L269) `combine`

---

<a id="e-projects-113"></a>

### E-PROJECTS-113 · Budget summary of an account

`calculation` · trigger `called-by:ProjectAccounts.account_row` · applies to Budget · confidence high

A budget row shows its `budget_amount`, the strongest control and its label, the amount spent over the budget period, and the amount still available, which may be negative.

**Formula**

available = budget_amount - spent - ordered - requested

**Evidence** [budgets.py L43–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L43-L54) `budget_summary`

---

<a id="e-projects-114"></a>

### E-PROJECTS-114 · Strongest budget rule and its label

`calculation` · trigger `called-by:budget_summary` · applies to Budget · confidence high

The stages a Budget checks are those whose applicability flag is set, each with an annual and a monthly action. The strongest rule is the first Stop action in stage order, else the first Warn action, taking annual and monthly alike. It is labelled by action and stage (for example stopping on orders, warning on total spend); a budget with neither is labelled as tracking only.

**Evidence** [budgets.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L74-L82) `budget_control`; [budgets.py L57–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L57-L71) `rule_label`; [budgets.py L85–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L85-L93) `stage_actions`

---

<a id="e-projects-115"></a>

### E-PROJECTS-115 · Which budget checks are exceeded

`calculation` · trigger `called-by:account_status` · applies to Budget · confidence high

Each checked stage compares an amount with a limit: Purchase Order uses the ordered amount, Material Request the requested amount, Cumulative the sum of ordered, requested and actual, and Expense the spend over the whole budget period (`spent` for annual, `spent_to_date` for monthly). The annual limit is `budget_amount`; the monthly limit is the distribution summed for all months up to and including the current one. A check is exceeded when the difference, rounded to the precision of `budget_amount`, is greater than 0.

**Formula**

exceeded if round(amount - limit) &gt; 0

**Evidence** [budgets.py L119–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L119-L136) `exceeded_checks`; [budgets.py L139–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L139-L142) `monthly_budget_to_date`

---

<a id="e-projects-116"></a>

### E-PROJECTS-116 · Budget status of an expense account

`state` · trigger `called-by:ProjectAccounts.account_row` · applies to Budget · confidence high

The status is none without a budget; blocked when any exceeded check has the action Stop; otherwise over when an annual check is exceeded; otherwise over_to_date when only monthly checks are exceeded; otherwise ok.

**Evidence** [budgets.py L96–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L96-L116) `account_status`

**Tests cited** `TestProjectAccounts.test_status_matches_what_erpnext_enforces`, `TestProjectAccounts.test_budget_rules_follow_erpnext_checks`

---

<a id="e-projects-117"></a>

### E-PROJECTS-117 · Creating and submitting a budget from a project

`automation` · trigger `api:erpnext.projects.doctype.project.costing.project_budgets.create_project_budget` · applies to Budget, Project · confidence high

The POST method `create_project_budget` requires read permission on the project and refuses an `action` outside `ACTIONS` or a `check_from` outside `CHECK_FROM`. It builds a Budget for the project on the given account and amount with equal distribution, sets the chosen checks, inserts it, applies custom `period_amounts` (given as list or JSON text) with a second save when present, and submits it, returning its name. The split defaults to Monthly. Permission to create and submit Budget is left to the framework.

**Conditions**

- The user may read the project.

**Refused when**

- Refused when the action or the starting stage is not one of the allowed values.

**Evidence** [project_budgets.py L26–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L26-L55) `create_project_budget`

**Tests cited** `TestProjectAccounts.test_budget_added_from_the_tab`

---

<a id="e-projects-118"></a>

### E-PROJECTS-118 · Budget checks set by a project budget

`defaulting` · trigger `called-by:create_project_budget` · applies to Budget · confidence high

For every control stage in `CONTROL_STAGES`, the stage's applicability flag is set to 1 when the stage is among the chosen stages and 0 otherwise. For checked stages the annual action is the chosen action and the monthly action is Ignore.

**Evidence** [project_budgets.py L209–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L209-L216) `set_checks`; [project_budgets.py L18–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L18-L23) `<module>`; [budgets.py L12–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/budgets.py#L12-L37) `<module>`

---

<a id="e-projects-119"></a>

### E-PROJECTS-119 · Custom period amounts of a budget

`validation` · trigger `called-by:create_project_budget` · applies to Budget · confidence high

The list of amounts must have exactly one entry per distribution row, otherwise the operation is refused. Equal distribution is switched off and each row in order gets the amount (missing as 0) and a percentage of the budget amount.

**Refused when**

- Refused when the number of amounts differs from the number of periods.

**Formula**

percent = amount * 100 / budget_amount

**Evidence** [project_budgets.py L198–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L198-L206) `set_distribution`

**Tests cited** `TestProjectAccounts.test_budget_added_with_its_own_split`

---

<a id="e-projects-120"></a>

### E-PROJECTS-120 · Unsaved project budget and its fiscal years

`defaulting` · trigger `called-by:create_project_budget` · applies to Budget, Project · confidence high

A project budget is built with `budget_against` Project, the project, the project's company and the given `distribution_frequency`. Whichever of the from and to fiscal years is not supplied is taken from the project's default years.

**Evidence** [project_budgets.py L118–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/project_budgets.py#L118-L135) `new_project_budget`

---
