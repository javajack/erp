---
title: "H-RECRUIT-PERF: rules 241 to 363"
description: "Rule catalogue for Recruitment, appraisal, training and remaining HR documents, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Recruitment, appraisal, training and remaining HR documents](/kb/hr/h-recruit-perf/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-recruit-perf-241"></a>

### H-RECRUIT-PERF-241 · Job Offer: list status colours

`state` · trigger `client` · applies to Job Offer · confidence high

The offer list colours `status`: Draft and Rejected red, Ready to Send blue, Awaiting Response orange and Accepted green. Other values get no indicator.

**Evidence** [job_offer_list.js L4–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer_list.js#L4-L19) `<module>`

---

<a id="h-recruit-perf-242"></a>

### H-RECRUIT-PERF-242 · Job Opening: close and reopen

`state` · trigger `client` · applies to Job Opening · confidence high

Department choices are limited to the company. A saved opening offers one button that closes it when `status` is Open and otherwise reopens it, setting the status and saving.

**Evidence** [job_opening.js L5–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.js#L5-L27) `<module>`

---

<a id="h-recruit-perf-243"></a>

### H-RECRUIT-PERF-243 · Job Opening: title and staffing plan from designation

`defaulting` · trigger `client` · applies to Job Opening · confidence high

Choosing a designation copies it into `job_title`. With a company also set, the form asks `get_active_staffing_plan_details` for today; if a plan is returned it fills `staffing_plan` and `planned_vacancies`, else it clears them, sets the count to 0 and warns. Without both values they are cleared. Changing the company clears the designation.

**Evidence** [job_opening.js L28–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.js#L28-L61) `<module>`

---

<a id="h-recruit-perf-244"></a>

### H-RECRUIT-PERF-244 · Job Opening: confirmation before closing

`validation` · trigger `client` · applies to Job Opening · confidence high

Saving an existing opening with `status` Closed is first stopped and the server method `get_close_warning` is called. With no warning the save proceeds; with a warning the user must confirm it. The confirmation is forgotten after saving or when the status changes.

**Evidence** [job_opening.js L62–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.js#L62-L90) `<module>`

---

<a id="h-recruit-perf-245"></a>

### H-RECRUIT-PERF-245 · Job Opening: values from an opening template

`defaulting` · trigger `client` · applies to Job Opening · confidence high

Choosing a `job_opening_template` copies from it `designation`, `department`, `employment_type`, `location`, `description`, `currency`, `upper_range`, `lower_range`, `salary_per` and `publish_salary_range`, overwriting the current values.

**Evidence** [job_opening.js L92–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.js#L92-L110) `<module>`

---

<a id="h-recruit-perf-246"></a>

### H-RECRUIT-PERF-246 · Job Opening: web route when published

`naming` · trigger `client` · applies to Job Opening · confidence high

Ticking `publish` while `route` is empty sets the route to jobs, then the company, then the job title, each made into a lower case underscore form by the framework helper.

**Open questions**

- The server builds the route with hyphens in the title part, so the two routes can differ.

**Evidence** [job_opening.js L111–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.js#L111-L121) `<module>`

---

<a id="h-recruit-perf-247"></a>

### H-RECRUIT-PERF-247 · Job Opening Template: create an opening from the template

`automation` · trigger `client` · applies to Job Opening Template · confidence high

A saved template offers a button that creates a Job Opening draft through `create_job_opening_from_template`.

**Evidence** [job_opening_template.js L4–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.js#L4-L15) `<module>`

---

<a id="h-recruit-perf-248"></a>

### H-RECRUIT-PERF-248 · Job Requisition: pending referrals headline

`report` · trigger `client` · applies to Job Requisition · confidence medium

A saved requisition whose `status` is not Filled, On Hold or Cancelled counts pending Employee Referrals for its `designation` and, if any exist, shows a headline linking to that filtered list.

**Edge cases**

- The count is limited by the default page size of the list query.

**Evidence** [job_requisition.js L5–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.js#L5-L35) `<module>`

---

<a id="h-recruit-perf-249"></a>

### H-RECRUIT-PERF-249 · Job Requisition: creating or linking a job opening

`state` · trigger `client` · applies to Job Requisition · confidence high

When `status` is Open &amp; Approved, the requisition offers to create a job opening through `make_job_opening`, or to associate an existing one with `associate_job_opening`. The openings offered are Open ones of the same company and designation, and of the same department when the requisition has one.

**Evidence** [job_requisition.js L37–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.js#L37-L83) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-250"></a>

### H-RECRUIT-PERF-250 · Job Requisition: duplicate requisition confirmation

`validation` · trigger `client` · applies to Job Requisition · confidence high

Saving a new requisition is first stopped while `check_duplicate_job_requisition` is called. When a duplicate is reported, the user is warned that a requisition for the same designation, requester and department exists and may continue; otherwise the save proceeds.

**Evidence** [job_requisition.js L84–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.js#L84-L109) `<module>`

---

<a id="h-recruit-perf-251"></a>

### H-RECRUIT-PERF-251 · Job Requisition: list colours and expected date

`report` · trigger `client` · applies to Job Requisition · confidence high

The list colours `status`: Pending yellow, Open &amp; Approved blue, Rejected red, Filled green, Cancelled and On Hold gray. `expected_by` is shown relative to now, red when now is later than it and green otherwise, and is empty for missing dates and for Filled, Cancelled or On Hold requisitions.

**Evidence** [job_requisition_list.js L1–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition_list.js#L1-L30) `<module>`

---

<a id="h-recruit-perf-252"></a>

### H-RECRUIT-PERF-252 · Staffing Plan: designation and department choices

`validation` · trigger `client` · applies to Staffing Plan · confidence high

In the plan rows, designations already used in the plan are not offered again. Department choices are limited to the plan company.

**Evidence** [staffing_plan.js L5–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.js#L5-L26) `<module>`

---

<a id="h-recruit-perf-253"></a>

### H-RECRUIT-PERF-253 · Staffing Plan: pulling job requisitions into the plan

`automation` · trigger `client` · applies to Staffing Plan · confidence high

The button for requisitions opens a multiple selection of Job Requisitions of the company with `status` Pending or Open &amp; Approved, limited to the plan department when set and filterable by `designation` and `requested_by`. The selection is passed to `set_job_requisitions`, and a typed plan name is restored afterwards.

**Evidence** [staffing_plan.js L28–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.js#L28-L67) `<module>`

---

<a id="h-recruit-perf-254"></a>

### H-RECRUIT-PERF-254 · Staffing Plan: positions per designation row

`calculation` · trigger `client` · applies to Staffing Plan · confidence high

Entering a designation (with a company), vacancies or current count loads `get_designation_counts` and writes `current_count` and `current_openings`, or 0 for both when nothing is returned. If `number_of_positions` is below the employee count plus `vacancies`, it is raised to that sum; it is never lowered. A missing designation is refused.

**Refused when**

- A row value is changed without a designation.

**Porting notes**

- The count arrives asynchronously, after the cost calculation has already run.

**Formula**

number_of_positions = max(number_of_positions, employee_count + vacancies)

**Evidence** [staffing_plan.js L70–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.js#L70-L121) `<module>`

---

<a id="h-recruit-perf-255"></a>

### H-RECRUIT-PERF-255 · Staffing Plan: vacancies not below current openings

`validation` · trigger `client` · applies to Staffing Plan · confidence high

When the vacancies of a row are set lower than its `current_openings`, the change is refused with a message.

**Refused when**

- Vacancies are lower than the current openings of the designation.

**Evidence** [staffing_plan.js L78–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.js#L78-L84) `<module>`

---

<a id="h-recruit-perf-256"></a>

### H-RECRUIT-PERF-256 · Staffing Plan: estimated cost and budget

`calculation` · trigger `client` · applies to Staffing Plan · confidence high

A row `total_estimated_cost` is `vacancies` times `estimated_cost_per_position` when vacancies are above zero and a cost is entered, else 0. The plan `total_estimated_budget` is the sum of the row totals. No rounding is applied in the browser.

**Formula**

total_estimated_cost = vacancies * estimated_cost_per_position; total_estimated_budget = sum(total_estimated_cost)

**Evidence** [staffing_plan.js L90–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.js#L90-L92) `<module>`; [staffing_plan.js L124–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.js#L124-L149) `<module>`

---

<a id="h-recruit-perf-257"></a>

### H-RECRUIT-PERF-257 · Training Event: form actions

`report` · trigger `client` · applies to Training Event · confidence high

The employee table allows adding several employees at once. A saved event offers buttons opening the Training Result and Training Feedback lists filtered to the event.

**Evidence** [training_event.js L5–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.js#L5-L24) `<module>`

---

<a id="h-recruit-perf-258"></a>

### H-RECRUIT-PERF-258 · Training Event: employee choices

`validation` · trigger `client` · applies to Training Event · confidence high

Employee choices in the event table are limited to Active employees not already listed. The list of excluded employees is rebuilt on refresh and when a row employee changes.

**Evidence** [training_event.js L26–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.js#L26-L48) `<module>`

---

<a id="h-recruit-perf-259"></a>

### H-RECRUIT-PERF-259 · Training Event: training calendar

`report` · trigger `client` · applies to Training Event · confidence high

Training events are shown on a calendar and Gantt view from `start_time` to `end_time` titled by `event_name`, fetched by the generic calendar method `get_events`.

**Evidence** [training_event_calendar.js L4–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event_calendar.js#L4-L14) `<module>`

---

<a id="h-recruit-perf-260"></a>

### H-RECRUIT-PERF-260 · Training Feedback: event details

`defaulting` · trigger `client` · applies to Training Feedback · confidence high

Choosing a `training_event` copies the event `course`, `event_name` and `trainer_name` into the feedback.

**Evidence** [training_feedback.js L4–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.js#L4-L10) `<module>`

---

<a id="h-recruit-perf-261"></a>

### H-RECRUIT-PERF-261 · Training Result: employees loaded from the event

`defaulting` · trigger `client` · applies to Training Result · confidence high

Choosing a `training_event` on a draft result calls `get_employees`, empties the `employees` table and adds one row per returned employee with `employee` and `employee_name`. It does nothing on a submitted or cancelled result.

**Evidence** [training_result.js L5–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.js#L5-L29) `<module>`

---

<a id="h-recruit-perf-262"></a>

### H-RECRUIT-PERF-262 · Employee Promotion and Employee Transfer: employee choice and property table reset

`defaulting` · trigger `client` · applies to Employee Promotion, Employee Transfer · confidence high

On Employee Promotion and Employee Transfer only Active employees are offered. The property table (`promotion_details` or `transfer_details`) is cleared when a new document that is not an amendment is opened and whenever the employee changes, and manual row adding is hidden.

**Evidence** [employee_property_update.js L2–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/employee_property_update.js#L2-L18) `<module>`; [employee_property_update.js L20–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/employee_property_update.js#L20-L26) `<module>`

---

<a id="h-recruit-perf-263"></a>

### H-RECRUIT-PERF-263 · Employee Promotion and Employee Transfer: which employee properties can be changed

`validation` · trigger `client` · applies to Employee Promotion, Employee Transfer · confidence high

A button on the property table adds changes, and requires an employee first. Offered fields come from the Employee definition, leaving out layout, button, read-only and table types, hidden and read-only fields, and the fields `naming_series`, `employee`, `first_name`, `middle_name`, `last_name`, `marital_status`, `ctc`, `employee_name`, `status`, `image`, `gender`, `date_of_birth`, `date_of_joining`, `lft`, `rgt` and `old_parent`. For a promotion only `grade`, `designation`, `department`, `branch`, `reports_to`, `employment_type`, `payroll_cost_center`, `leave_approver`, `expense_approver`, `shift_request_approver` and `notice_number_of_days` are offered.

**Refused when**

- The add button is used before an employee is selected.

**Evidence** [employee_property_update.js L28–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/employee_property_update.js#L28-L40) `<module>`; [employee_property_update.js L42–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/employee_property_update.js#L42-L116) `<module>`

---

<a id="h-recruit-perf-264"></a>

### H-RECRUIT-PERF-264 · Employee Promotion and Employee Transfer: property dialog

`defaulting` · trigger `client` · applies to Employee Promotion, Employee Transfer · confidence high

Picking a property calls `get_employee_field_property` for the employee, shows the current value and builds the new value input with the data type and options of that field. The add action is enabled only after this answer.

**Evidence** [employee_property_update.js L119–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/employee_property_update.js#L119-L182) `<module>`

---

<a id="h-recruit-perf-265"></a>

### H-RECRUIT-PERF-265 · Employee Promotion and Employee Transfer: adding a property change

`validation` · trigger `client` · applies to Employee Promotion, Employee Transfer · confidence high

A change is added as a row with `fieldname`, `property`, `current` and `new`. It is rejected with a notice when the same field is already in the table, when the new value equals the current one (loose equality), or when no field was chosen.

**Refused when**

- The property is already in the table.
- The new value equals the current value.
- No property was chosen.

**Edge cases**

- After a rejection for a property already in the table the add button stays disabled until a property is picked again.

**Evidence** [employee_property_update.js L184–226](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/employee_property_update.js#L184-L226) `<module>`

---

<a id="h-recruit-perf-267"></a>

### H-RECRUIT-PERF-267 · Job Applicant: hiring pipeline columns

`data-model` · trigger `called-by:create_kanban_board` · applies to Job Applicant · confidence high

The hiring pipeline board is defined by the constant `KANBAN_COLUMNS`, with the columns Open, Replied, Shortlisted and Accepted in that order. Replied is marked orange, Shortlisted blue and Accepted green. The statuses Rejected and Hold have no column.

**Evidence** [job_applicant.py L123–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L123-L128) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-269"></a>

### H-RECRUIT-PERF-269 · HR Settings: one-time bypass of the frequency change warning

`state` · trigger `validate, api:hrms.hr.doctype.hr_settings.hr_settings.set_proceed_with_frequency_change` · applies to HR Settings · confidence high

A module level flag `PROCEED_WITH_FREQUENCY_CHANGE`, initially false, controls the holiday reminder frequency check. On validation the check runs only when the flag is false, and the flag is then always reset to false. A separate call sets it to true so that the next save skips the warning once. The separate call is the server method `set_proceed_with_frequency_change`, reached from the confirm button of the warning; it has no permission check of its own. The flag is reset only when validation gets past the reminder check, so a save refused earlier, for example by the retirement age limit, leaves a set flag in place.

**Refused when**

- A retirement age above 100 refuses the save before the flag is reset.

**Porting notes**

- The flag lives in the memory of one server process, so it may not apply to the save if another process handles it, and it is shared by all users of the process.

**Evidence** [hr_settings.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L11-L12) `<module>`; [hr_settings.py L16–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L16-L24) `HRSettings.validate`; [hr_settings.py L106–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L106-L108) `<module>`; [hr_settings.py L104–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L104-L108) `set_proceed_with_frequency_change`; [index.js L4–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L4-L13) `<module>`; [hr_settings.py L26–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L26-L33) `HRSettings.validate_retirement_age`

---

<a id="h-recruit-perf-270"></a>

### H-RECRUIT-PERF-270 · Job Opening: public web page

`integration` · trigger `validate` · applies to Job Opening · confidence high

Each Job Opening has a public web page rendered from the job opening template page. The page is available when `publish` is set and its title is taken from `job_title`.

**Evidence** [job_opening.py L19–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L19-L24) `JobOpening`

---

<a id="h-recruit-perf-271"></a>

### H-RECRUIT-PERF-271 · Appointment Letter: defaults on first insert

`defaulting` · trigger `before_insert` · applies to Appointment Letter · confidence high

Before a new Appointment Letter is inserted, a letter without `shift_type` has its shift taken from the employee. A letter without `letter_body` gets a template: the one already chosen in `appointment_letter_template`, otherwise the default template. The body is then set to the text of that template; with no template it stays empty.

**Evidence** [appointment_letter.py L30–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L30-L35) `AppointmentLetter.before_insert`

---

<a id="h-recruit-perf-272"></a>

### H-RECRUIT-PERF-272 · Appointment Letter: body read from the template

`defaulting` · trigger `called-by:AppointmentLetter.before_insert` · applies to Appointment Letter · confidence high

The template body is the `letter_body` of the Appointment Letter Template named in `appointment_letter_template`. When no template is chosen nothing is returned.

**Evidence** [appointment_letter.py L41–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L41-L45) `AppointmentLetter.get_template_body`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-273"></a>

### H-RECRUIT-PERF-273 · Appointment Letter: working hours

`calculation` · trigger `validate` · applies to Appointment Letter · confidence high

On save, a letter whose `working_hours` is empty or zero gets the hours between `start_time` and `end_time`. An existing non-zero value is kept. If either time is missing the result is 0. Otherwise the difference in seconds is taken modulo 86400, so a shift past midnight counts correctly and equal times give 0, then divided by 3600 and rounded to 2 decimals.

**Edge cases**

- Because a non-zero `working_hours` is kept, changing `start_time` or `end_time` on the server side does not by itself recalculate the hours on a later save.

**Formula**

working_hours = round(((end - start) mod 86400) / 3600, 2)

**Evidence** [appointment_letter.py L37–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L37-L39) `AppointmentLetter.validate`; [appointment_letter.py L127–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L127-L131) `get_working_hours`

---

<a id="h-recruit-perf-274"></a>

### H-RECRUIT-PERF-274 · Appointment Letter: shift copied from the employee

`defaulting` · trigger `api:set_shift_from_employee, before_insert, client` · applies to Appointment Letter · confidence high

This method is callable from the form and also runs before insert. Without an `employee` it does nothing. Otherwise it determines the shift type on the `appointment_date`; if one is found it sets `shift_type`, takes `start_time` and `end_time` from the Shift Type and recalculates `working_hours`, overwriting previous values. If none is found all four stay as they were. The form calls it whenever `employee` or `appointment_date` changes and an employee is filled, and the insert hook calls it only when `shift_type` is empty. An empty `appointment_date` is read as the current date.

**Evidence** [appointment_letter.py L48–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L48-L57) `AppointmentLetter.set_shift_from_employee`; [appointment_letter.js L47–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L47-L53) `<module>`; [appointment_letter.py L30–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L30-L32) `AppointmentLetter.before_insert`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="h-recruit-perf-275"></a>

### H-RECRUIT-PERF-275 · Appointment Letter: which shift applies on a date

`calculation` · trigger `called-by:AppointmentLetter.set_shift_from_employee` · applies to Appointment Letter · confidence high

The shift on a date is the `shift_type` of the employee Shift Assignment that is submitted (`docstatus` 1), has status Active, starts on or before the date and either has no `end_date` or ends on or after the date. Among several, the one with the latest `start_date` wins. With no such assignment the employee `default_shift` is used, which may be empty.

**Evidence** [appointment_letter.py L115–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L115-L124) `get_shift_type_on`

---

<a id="h-recruit-perf-276"></a>

### H-RECRUIT-PERF-276 · Appointment Letter: placeholders replaced when printing

`report` · trigger `before_print` · applies to Appointment Letter · confidence high

Before printing, the letter body is replaced, for the printed copy, by a version with placeholders filled in. For every known key, the value is turned into text, HTML escaped, and put in place of the key written between double braces, either with exactly one space inside each brace pair or with none. An empty body stays empty and unknown placeholders are left as written.

**Edge cases**

- Placeholders are substituted one after another, so a substituted value that itself contains a later placeholder in double braces is replaced as well.

**Evidence** [appointment_letter.py L59–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L59-L60) `AppointmentLetter.before_print`; [appointment_letter.py L62–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L62-L67) `AppointmentLetter.get_letter_body_html`

---

<a id="h-recruit-perf-277"></a>

### H-RECRUIT-PERF-277 · Appointment Letter: values taken from the letter and the offer

`report` · trigger `called-by:AppointmentLetter.get_letter_body_html` · applies to Appointment Letter · confidence high

The placeholders `applicant_name`, `company`, `employee`, `appointment_date`, `letter_date`, `start_time` and `end_time` come from the letter; dates use the long format and times a twelve hour form, empty when missing. From the linked Job Offer come `designation`, `department` (shown as its `department_name`), `reports_to` (shown as the `employee_name`), `employment_type`, `grade`, `offer_date`, `place_of_posting` (the offer `branch`) and `public_holidays` (`total_public_holidays`). Without a `job_offer` these offer values are empty. Any missing value becomes empty text.

**Edge cases**

- The linked offer is read whatever its status.

**Evidence** [appointment_letter.py L69–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L69-L105) `AppointmentLetter.get_placeholders`

---

<a id="h-recruit-perf-278"></a>

### H-RECRUIT-PERF-278 · Appointment Letter: derived offer terms in placeholders

`calculation` · trigger `called-by:AppointmentLetter.get_letter_body_html` · applies to Appointment Letter · confidence high

`ctc` and `variable` are formatted as money in the offer currency and are empty when zero. `probation`, `notice_period` and `notice_period_during_probation` are worded from the day counts `probation_period_days`, `notice_number_of_days` and `notice_period_during_probation`. `working_days` and `weekly_off` derive from `weekly_off_days`. `working_hours` uses the letter value, else the offer value. `leave_entitlement` lists, for each row of `leave_allocations`, the `annual_allocation` days of the `leave_type`, joined into one phrase. `retirement_age` is the HR Settings value and is empty when zero.

**Settings**

- HR Settings `retirement_age` fills the retirement age placeholder.

**Edge cases**

- A leave allocation whose `annual_allocation` is zero or missing is still listed, with an empty day count before the leave type.

**Evidence** [appointment_letter.py L69–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L69-L105) `AppointmentLetter.get_placeholders`; [appointment_letter.py L142–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L142-L143) `format_number`

---

<a id="h-recruit-perf-279"></a>

### H-RECRUIT-PERF-279 · Appointment Letter: field placeholders

`report` · trigger `called-by:AppointmentLetter.get_placeholders` · applies to Appointment Letter · confidence high

Every field of the letter can also be used as a placeholder prefixed with doc and a dot, holding the formatted field value. Layout and other valueless field types, password fields and `letter_body` itself are excluded.

**Evidence** [appointment_letter.py L107–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L107-L112) `AppointmentLetter.get_field_placeholders`

---

<a id="h-recruit-perf-280"></a>

### H-RECRUIT-PERF-280 · Appointment Letter: title, date and number formatting

`report` · trigger `called-by:AppointmentLetter.get_placeholders` · applies to Appointment Letter · confidence high

A linked title is read from the named record only when a link is filled, otherwise nothing is returned. A date is written in the long global format, or as empty text when missing. A number is written in the shortest general form without trailing zeros, and as empty text when missing or zero.

**Evidence** [appointment_letter.py L134–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L134-L135) `get_title`; [appointment_letter.py L138–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L138-L139) `format_date`; [appointment_letter.py L142–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L142-L143) `format_number`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-281"></a>

### H-RECRUIT-PERF-281 · Appointment Letter: wording of day counts and probation

`calculation` · trigger `called-by:AppointmentLetter.get_placeholders` · applies to Appointment Letter · confidence high

A missing or zero number of days gives empty text. More than 1 day is written as the number in words, then the figure in brackets, then days; any other non-zero value is written as one day. For probation, a count that is a whole multiple of 30 is instead written in months, computed as days divided by 30, with more than 1 month in words and figure and exactly one month as one month. The number in words is produced from the whole number, in the language of the user with English as the fallback, and with hyphens replaced by spaces.

**Formula**

months = days / 30 when days mod 30 = 0

**Evidence** [appointment_letter.py L146–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L146-L149) `format_days`; [appointment_letter.py L152–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L152-L156) `format_probation`; [data.py L1607–1621](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1607-L1621) `in_words`

---

<a id="h-recruit-perf-282"></a>

### H-RECRUIT-PERF-282 · Appointment Letter: working days from weekly offs

`calculation` · trigger `called-by:AppointmentLetter.get_placeholders` · applies to Appointment Letter · confidence high

The weekly off text is split at commas, trimmed, and empty pieces dropped. With no off days the working days text is empty. Otherwise the working days are the days of the calendar week, in calendar order, whose name is not among the off days. More than 2 working days that are consecutive are written as first to last; otherwise they are listed. Names must match the calendar day names exactly. The order of the week is that of `calendar.day_name`, which in the standard library starts on Monday.

**Edge cases**

- A week that wraps around, such as working days split by a midweek off, is listed rather than written as a range.
- If every day is off the list is empty.

**Evidence** [appointment_letter.py L159–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L159-L160) `split_days`; [appointment_letter.py L163–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L163-L172) `get_working_days`

---

<a id="h-recruit-perf-283"></a>

### H-RECRUIT-PERF-283 · Appointment Letter Template: only one default

`state` · trigger `on_update` · applies to Appointment Letter Template · confidence high

When a template is saved with `is_default` ticked, every other template that was marked default is unticked, without changing its modification time. Saving an unticked template changes no other record.

**Evidence** [appointment_letter_template.py L10–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L10-L18) `AppointmentLetterTemplate.on_update`

---

<a id="h-recruit-perf-284"></a>

### H-RECRUIT-PERF-284 · Appointment Letter Template: default lookup and shipped text

`defaulting` · trigger `called-by:create_default_template` · applies to Appointment Letter Template · confidence high

The default template is the Appointment Letter Template with `is_default` 1. The shipped letter text is read from a file of the application, its lines trimmed and joined without separators, and wrapped in a rich text container.

**Evidence** [appointment_letter_template.py L29–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L29-L30) `get_default_template`; [appointment_letter_template.py L21–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L21-L26) `get_default_letter_body`

---

<a id="h-recruit-perf-285"></a>

### H-RECRUIT-PERF-285 · Appointment Letter Template: creating the standard template

`automation` · trigger `called-by:after_install and migration patch` · applies to Appointment Letter Template · confidence high

At installation and by an upgrade patch: if any default template exists nothing happens. Otherwise, if a template with the standard name already exists it is marked default; if not, it is created with the shipped text and marked default, ignoring permissions.

**Evidence** [appointment_letter_template.py L33–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L33-L49) `create_default_template`; [setup.py L22–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/setup.py#L22-L22) `after_install`; [create_default_appointment_letter_template.py L1–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/patches/v16_0/create_default_appointment_letter_template.py#L1-L5) `execute`

---

<a id="h-recruit-perf-286"></a>

### H-RECRUIT-PERF-286 · Appraisal: order of validation

`validation` · trigger `validate` · applies to Appraisal · confidence high

Saving an appraisal runs, in this order: the manual rating flag, the active employee check, the check that the cycle is not completed, the duplicate check, the weightage checks of the key result areas (`appraisal_kra`) and the self ratings (`self_ratings`), then goal score, self appraisal score, average feedback score and final score.

**Evidence** [appraisal.py L17–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L17-L29) `Appraisal.validate`

---

<a id="h-recruit-perf-287"></a>

### H-RECRUIT-PERF-287 · Appraisal: employee must be active

`validation` · trigger `validate` · applies to Appraisal · confidence high

An appraisal cannot be saved for an employee whose status is Inactive.

**Refused when**

- The employee of the appraisal is Inactive.

**Edge cases**

- Only the status Inactive is refused; every other employee status passes.

**Evidence** [appraisal.py L17–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L17-L29) `Appraisal.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-recruit-perf-288"></a>

### H-RECRUIT-PERF-288 · Appraisal: weightages of key result areas and self ratings total 100

`validation` · trigger `validate` · applies to Appraisal · confidence high

For each of `appraisal_kra` and `self_ratings` that has rows, the sum of `per_weightage` rounded to 2 decimals must equal 100. An empty table is not checked.

**Refused when**

- A non-empty table has weightages that do not add up to 100.

**Formula**

round(sum(per_weightage), 2) = 100

**Evidence** [appraisal.py L17–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L17-L29) `Appraisal.validate`; [appraisal.py L9–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/appraisal.py#L9-L21) `AppraisalMixin.validate_total_weightage`

---

<a id="h-recruit-perf-289"></a>

### H-RECRUIT-PERF-289 · Appraisal: no second appraisal for a cycle or overlapping period

`validation` · trigger `validate` · applies to Appraisal · confidence high

Another appraisal of the same employee that is not cancelled blocks saving when it is for the same `appraisal_cycle`, or when its period overlaps: its `start_date` or `end_date` lies within this `start_date` to `end_date`, or this start or this end lies within its period, boundaries included. The error is a duplicate entry error that names the existing appraisal.

**Refused when**

- Another draft or submitted appraisal of the employee is in the same cycle or an overlapping period.

**Open questions**

- Neither date is filled by the code of this package, so the period test may rarely apply.

**Evidence** [appraisal.py L31–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L31-L63) `Appraisal.validate_duplicate`

---

<a id="h-recruit-perf-290"></a>

### H-RECRUIT-PERF-290 · Appraisal: manual rating taken from the cycle

`defaulting` · trigger `validate` · applies to Appraisal · confidence high

Only for a new appraisal with an `appraisal_cycle`: when the cycle `kra_evaluation_method` is Manual Rating, `rate_goals_manually` is set to 1. It is never cleared here.

**Evidence** [appraisal.py L65–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L65-L74) `Appraisal.set_kra_evaluation_method`

---

<a id="h-recruit-perf-291"></a>

### H-RECRUIT-PERF-291 · Appraisal: template from the cycle appraisee list

`defaulting` · trigger `api:set_appraisal_template` · applies to Appraisal · confidence high

Without an `appraisal_cycle` nothing happens. Otherwise the `appraisal_template` of the employee row in the cycle appraisee list is looked up; if found it is set on the appraisal and the rows are rebuilt from it. If not found the appraisal is left unchanged.

**Evidence** [appraisal.py L77–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L77-L93) `Appraisal.set_appraisal_template`

---

<a id="h-recruit-perf-292"></a>

### H-RECRUIT-PERF-292 · Appraisal: rows copied from the appraisal template

`defaulting` · trigger `api:set_kras_and_rating_criteria` · applies to Appraisal · confidence high

Without an `appraisal_template` nothing happens. Otherwise `appraisal_kra`, `self_ratings` and `goals` are emptied. Each template goal becomes a row with `kra` from `key_result_area` and the same `per_weightage`, in `goals` when `rate_goals_manually` is set and in `appraisal_kra` otherwise. Each rating criterion becomes a `self_ratings` row with `criteria` and `per_weightage`. Previously entered scores and ratings are lost.

**Evidence** [appraisal.py L96–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L96-L126) `Appraisal.set_kras_and_rating_criteria`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-293"></a>

### H-RECRUIT-PERF-293 · Appraisal: score of manually rated goals

`calculation` · trigger `called-by:Appraisal.set_goal_score` · applies to Appraisal · confidence high

When `rate_goals_manually` is set, each row of `goals` with a `score` above the number of stars (the options of the goal score field, else 5) is refused. Otherwise the row `score_earned` is score times `per_weightage` divided by 100, and `total_score` is the sum of these, rounded to the field precision. If the weightages add up to a non-zero value that, rounded to 2 decimals, is not 100, saving is refused. `goal_score_percentage` is not changed in this mode. The shipped goal score field declares no options, so the limit is 5 unless a site customizes it. `score_earned` itself is not rounded.

**Refused when**

- A goal score exceeds the number of stars.
- Goal weightages are non-zero and do not total 100.

**Formula**

score_earned = score * per_weightage / 100; total_score = round(sum(score_earned), precision)

**Evidence** [appraisal.py L128–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L128-L162) `Appraisal.calculate_total_score`; [appraisal_goal.json L50–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_goal/appraisal_goal.json#L50-L61) `<module>`

---

<a id="h-recruit-perf-294"></a>

### H-RECRUIT-PERF-294 · Appraisal: score from key result areas

`calculation` · trigger `called-by:Appraisal.set_goal_score` · applies to Appraisal · confidence high

When goals are not rated manually, `goal_score_percentage` is the sum of `goal_score` over `appraisal_kra`, rounded to its precision, and `total_score` is the unrounded sum divided by 20, which converts a percentage to a score out of five, then rounded to its precision. A non-zero weightage total that is not 100 after rounding to 2 decimals is refused.

**Refused when**

- Key result area weightages are non-zero and do not total 100.

**Formula**

total_score = round(sum(goal_score) / 20, precision)

**Evidence** [appraisal.py L144–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L144-L162) `Appraisal.calculate_total_score`

---

<a id="h-recruit-perf-295"></a>

### H-RECRUIT-PERF-295 · Appraisal: self appraisal score

`calculation` · trigger `validate` · applies to Appraisal · confidence high

Each self rating row contributes its `rating` times the number of stars (the options of the rating field, else 5) times `per_weightage` divided by 100. `self_score` is the sum, rounded to the field precision. The rating value is used as stored, a fraction of the full star scale. The shipped rating field declares no options, so the number of stars is 5 unless a site customizes it.

**Formula**

self_score = round(sum(rating * stars * per_weightage / 100), precision)

**Evidence** [appraisal.py L164–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L164-L172) `Appraisal.calculate_self_appraisal_score`; [employee_feedback_rating.json L14–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_rating/employee_feedback_rating.json#L14-L20) `<module>`

---

<a id="h-recruit-perf-296"></a>

### H-RECRUIT-PERF-296 · Appraisal: average feedback score

`calculation` · trigger `validate` · applies to Appraisal · confidence high

`avg_feedback_score` is the average `total_score` of the submitted Employee Performance Feedback records of this employee and appraisal, rounded to the field precision, with no feedback giving 0. When called with the update flag, which feedback submission and cancellation do, the final score is recalculated and the appraisal is written directly to the database.

**Evidence** [appraisal.py L174–185](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L174-L185) `Appraisal.calculate_avg_feedback_score`

---

<a id="h-recruit-perf-297"></a>

### H-RECRUIT-PERF-297 · Appraisal: final score

`calculation` · trigger `validate` · applies to Appraisal · confidence high

If the cycle does not tick `calculate_final_score_based_on_formula`, `final_score` is the sum of `total_score`, `avg_feedback_score` and `self_score` divided by 3, each missing value counting as 0. If it does, `final_score_formula` is trimmed, joined into one line and evaluated in a restricted evaluator with the names `goal_score`, `average_feedback_score`, `self_appraisal_score` plus all fields of the cycle, the employee and the appraisal, later sources overriding earlier ones. The result is rounded to the field precision.

**Refused when**

- With the formula flag ticked and an empty `final_score_formula`, the evaluator receives no text and saving fails with a type error; the form requires the formula, but these server lines do not check it.
- A formula that cannot be evaluated raises its error to the caller, so the appraisal is not saved.

**Formula**

final_score = round((total_score + avg_feedback_score + self_score) / 3, precision)

**Evidence** [appraisal.py L187–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L187-L210) `Appraisal.calculate_final_score`; [utils.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L39-L45) `sanitize_expression`; [safe_exec.py L139–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L139-L143) `safe_eval`

---

<a id="h-recruit-perf-298"></a>

### H-RECRUIT-PERF-298 · Appraisal: adding performance feedback

`automation` · trigger `api:add_feedback` · applies to Appraisal · confidence high

The feedback dialog of an appraisal calls this method. It creates an Employee Performance Feedback for the appraisal and its employee, timestamped now, with the typed text, the reviewer set to the employee record of the signed in user and one rating row per entry (`criteria`, `rating`, `per_weightage`), then submits it at once. All validations of the feedback document apply. Calling the method needs read permission on the appraisal; submitting the new feedback then needs the normal permissions on Employee Performance Feedback, where the HR User role can only read.

**Refused when**

- The caller lacks read permission on the appraisal, or lacks permission to create and submit the feedback.

**Evidence** [appraisal.py L213–237](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L213-L237) `Appraisal.add_feedback`; [performance_feedback.js L103–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/performance/performance_feedback.js#L103-L109) `<module>`; [handler.py L326–331](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L326-L331) `run_doc_method`; [employee_performance_feedback.json L215–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.json#L215-L249) `<module>`

---

<a id="h-recruit-perf-299"></a>

### H-RECRUIT-PERF-299 · Appraisal: goal completion per key result area

`calculation` · trigger `validate` · applies to Appraisal · confidence high

For each `appraisal_kra` row, goal completion is the average `progress` of the Goals with that `kra`, employee and `appraisal_cycle` that are not Archived and have no `parent_goal`. It is rounded to the field precision, with no goals giving 0. `goal_score` is completion times `per_weightage` divided by 100, rounded. The total score is then recalculated.

**Edge cases**

- Closed goals still count, because only Archived ones are excluded, and group goals without a parent count with their own averaged progress.

**Formula**

goal_completion = round(avg(progress), p); goal_score = round(goal_completion * per_weightage / 100, p)

**Evidence** [appraisal.py L239–268](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L239-L268) `Appraisal.set_goal_score`

---

<a id="h-recruit-perf-300"></a>

### H-RECRUIT-PERF-300 · Appraisal: writing refreshed goal scores

`state` · trigger `called-by:Goal.update_goal_progress_in_appraisal` · applies to Appraisal · confidence high

When called with the update flag, each key result area row is written to the database as it is computed, then the total score, the final score and the appraisal itself are updated directly, without running the document validation or checking whether the appraisal is submitted.

**Edge cases**

- Rows of the `goals` table are not written in this mode, so for manual rating the recomputed `score_earned` of each row is not stored even though the parent total is.
- `self_score` and `avg_feedback_score` are not recomputed here; their stored values feed the final score.

**Porting notes**

- The row writes precede the total score check, which can still raise; rely on the surrounding transaction.

**Evidence** [appraisal.py L239–268](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L239-L268) `Appraisal.set_goal_score`; [appraisal.py L196–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L196-L200) `Appraisal.calculate_final_score`; [appraisal.py L140–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L140-L141) `Appraisal.calculate_total_score`

---

<a id="h-recruit-perf-301"></a>

### H-RECRUIT-PERF-301 · Appraisal: feedback history

`report` · trigger `api:get_feedback_history` · applies to Appraisal · confidence high

The caller needs read permission on the appraisal. The history lists the submitted feedback of the employee and appraisal that the user may list, newest `added_on` first, with text, reviewer details, dates and `total_score`. It also returns the stored `avg_feedback_score` of the appraisal.

**Edge cases**

- The `employee` argument is not checked against the appraisal; only read permission on the appraisal is verified.

**Evidence** [appraisal.py L272–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L272-L322) `get_feedback_history`

---

<a id="h-recruit-perf-302"></a>

### H-RECRUIT-PERF-302 · Appraisal: share of feedback per score band

`calculation` · trigger `api:get_feedback_history` · applies to Appraisal · confidence high

For each whole number from 1 to 5 the submitted feedbacks with `total_score` between that number and that number plus 0.99 are counted, and the share of all submitted feedbacks is given as a percentage rounded to 0 decimals; with no feedback every share is 0.

**Edge cases**

- Scores below 1 and scores between one band end and the next whole number fall in no band.
- The counts ignore which feedback records the caller may list, so the shares can cover records that the history list does not show.

**Evidence** [appraisal.py L272–322](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L272-L322) `get_feedback_history`

---

<a id="h-recruit-perf-303"></a>

### H-RECRUIT-PERF-303 · Appraisal: key result area choices for a goal

`permission` · trigger `api:get_kras_for_employee` · applies to Appraisal · confidence high

This link search finds an Appraisal of the given employee and `appraisal_cycle`; without one there are no choices. The user needs read permission on it. The choices are the `kra` values of its key result area rows that start with the typed text. Paging arguments are ignored and the appraisal status is not checked.

**Evidence** [appraisal.py L327–348](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L327-L348) `get_kras_for_employee`

---

<a id="h-recruit-perf-304"></a>

### H-RECRUIT-PERF-304 · Appraisal Cycle: flag for existing appraisals

`state` · trigger `onload` · applies to Appraisal Cycle · confidence high

When the form loads, `appraisals_created` tells whether any appraisal of the cycle that is not cancelled exists.

**Evidence** [appraisal_cycle.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L12-L13) `AppraisalCycle.onload`; [appraisal_cycle.py L31–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L31-L35) `AppraisalCycle.check_if_appraisals_exist`

---

<a id="h-recruit-perf-305"></a>

### H-RECRUIT-PERF-305 · Appraisal Cycle: dates and evaluation method

`validation` · trigger `validate` · applies to Appraisal Cycle · confidence high

On saving a cycle, the `end_date` may not be earlier than the `start_date`; equal dates are allowed and the test is made only when both are filled. For a saved cycle, `kra_evaluation_method` may not be changed once a non-cancelled appraisal exists.

**Refused when**

- The evaluation method is changed although appraisals exist for the cycle.
- The end date is earlier than the start date.

**Evidence** [appraisal_cycle.py L15–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L15-L17) `AppraisalCycle.validate`; [appraisal_cycle.py L19–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L19-L29) `AppraisalCycle.validate_evaluation_method_change`; [document.py L2274–2295](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2274-L2295) `Document.validate_from_to_dates`

---

<a id="h-recruit-perf-306"></a>

### H-RECRUIT-PERF-306 · Appraisal Cycle: filling the appraisee list

`automation` · trigger `api:set_employees` · applies to Appraisal Cycle · confidence high

The user needs write permission. Employees with status Active of the cycle company are read, narrowed by `department`, `branch` and `designation` when set. If any are found the appraisee table is replaced with one row per employee (employee, name, branch, designation, department and the template of the designation). If none are found the table is emptied and the user is told. The method does not save the cycle.

**Edge cases**

- The employee query does not apply the permissions of the user on Employee records.
- The method works on the cycle as the form holds it, including unsaved filter values.

**Evidence** [appraisal_cycle.py L38–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L38-L70) `AppraisalCycle.set_employees`; [appraisal_cycle.py L72–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L72-L96) `AppraisalCycle.get_employees_for_appraisal`; [handler.py L323–331](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L323-L331) `run_doc_method`

---

<a id="h-recruit-perf-307"></a>

### H-RECRUIT-PERF-307 · Appraisal Cycle: template per designation

`defaulting` · trigger `api:set_employees` · applies to Appraisal Cycle · confidence high

The template of an appraisee is the `appraisal_template` set on the employee Designation. If any selected employee has none, a warning asks to set templates on designations or choose them in the table; the rows are still added.

**Evidence** [appraisal_cycle.py L98–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L98-L105) `AppraisalCycle.get_appraisal_template_map`; [appraisal_cycle.py L38–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L38-L70) `AppraisalCycle.set_employees`; [appraisal_cycle.py L135–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L135-L144) `AppraisalCycle.show_missing_template_message`

---

<a id="h-recruit-perf-308"></a>

### H-RECRUIT-PERF-308 · Appraisal Cycle: creating appraisals

`automation` · trigger `api:create_appraisals` · applies to Appraisal Cycle · confidence high

The user needs write permission. The operation is refused without appraisees, or if any appraisee has no `appraisal_template`. With more than 30 appraisees creation is queued on the long queue with a timeout of 600 and the user is told it may take a few minutes. Otherwise appraisals are created immediately with progress shown and the cycle is reloaded.

**Refused when**

- There are no appraisees.
- Some appraisee has no appraisal template; the template missing message is raised as an error.

**Edge cases**

- The method runs on the cycle as sent by the form, so the appraisee rows used are those on screen, which need not have been saved.

**Evidence** [appraisal_cycle.py L108–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L108-L133) `AppraisalCycle.create_appraisals`; [appraisal_cycle.py L135–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L135-L144) `AppraisalCycle.show_missing_template_message`; [handler.py L323–331](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L323-L331) `run_doc_method`

---

<a id="h-recruit-perf-309"></a>

### H-RECRUIT-PERF-309 · Appraisal Cycle: one appraisal per appraisee

`automation` · trigger `called-by:AppraisalCycle.create_appraisals` · applies to Appraisal Cycle · confidence high

For each appraisee an Appraisal is built with the cycle company, the row template and employee and the cycle; `rate_goals_manually` is 1 when `kra_evaluation_method` is Manual Rating and 0 otherwise; the template rows are copied and the appraisal inserted as a draft. An employee whose insert raises a duplicate entry error is skipped silently. Any other error stops the run. Progress is published only for immediate runs.

**Edge cases**

- The message of a skipped duplicate has already been queued for the user before the error is caught, so it can still be shown.
- An Inactive employee or a Completed cycle raises a different error from insert and stops the run at that appraisee.
- Skipped employees are not counted, so the progress figure can stay below 100.

**Porting notes**

- There is no per employee transaction boundary in this code.

**Evidence** [appraisal_cycle.py L165–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L165-L197) `create_appraisals_for_cycle`; [messages.py L115–119](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/messages.py#L115-L119) `msgprint`; [appraisal.py L20–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L20-L22) `Appraisal.validate`

---

<a id="h-recruit-perf-310"></a>

### H-RECRUIT-PERF-310 · Appraisal Cycle: completion

`state` · trigger `api:complete_cycle` · applies to Appraisal Cycle · confidence high

The user needs write permission. The cycle cannot be completed while any of its appraisals is a draft (`docstatus` 0); the message gives the count. Otherwise `status` becomes Completed and the cycle is saved. Missing appraisals or feedback do not block.

**Refused when**

- Draft appraisals exist for the cycle.

**Edge cases**

- The current `status` of the cycle is not tested, so a cycle that was never started can also be completed through this method.

**Evidence** [appraisal_cycle.py L147–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L147-L162) `AppraisalCycle.complete_cycle`

---

<a id="h-recruit-perf-311"></a>

### H-RECRUIT-PERF-311 · Appraisal Cycle: completed cycles are frozen

`validation` · trigger `validate` · applies to Appraisal, Employee Performance Feedback, Goal · confidence high

Appraisals, performance feedback and goals cannot be created or changed against a cycle whose `status` is Completed. The user is told to set it back to In Progress if needed.

**Refused when**

- The linked appraisal cycle is Completed.

**Edge cases**

- The check runs only in document validation. Cancelling a feedback, deleting a goal and refreshing goal scores still write to appraisals of a Completed cycle.

**Evidence** [appraisal_cycle.py L200–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L200-L208) `validate_active_appraisal_cycle`; [employee_performance_feedback.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L26-L27) `EmployeePerformanceFeedback.on_cancel`; [goal.py L51–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L51-L53) `Goal.after_delete`; [appraisal.py L264–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L264-L266) `Appraisal.set_goal_score`

---

<a id="h-recruit-perf-312"></a>

### H-RECRUIT-PERF-312 · Appraisal Cycle: summary counts

`report` · trigger `api:get_appraisal_cycle_summary` · applies to Appraisal Cycle · confidence high

With read permission on the cycle it returns: appraisals of the cycle that are not cancelled; draft appraisals whose `self_score` is 0 (pending self appraisal); employees without goals; and employees without feedback.

**Evidence** [appraisal_cycle.py L212–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L212-L225) `get_appraisal_cycle_summary`

---

<a id="h-recruit-perf-313"></a>

### H-RECRUIT-PERF-313 · Appraisal Cycle: employees without goals

`report` · trigger `called-by:get_appraisal_cycle_summary` · applies to Appraisal Cycle · confidence high

The count is of non-cancelled appraisals of the cycle whose employee has no Goal in the cycle other than Archived ones.

**Evidence** [appraisal_cycle.py L228–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L228-L250) `get_employees_without_goals`

---

<a id="h-recruit-perf-314"></a>

### H-RECRUIT-PERF-314 · Appraisal Cycle: employees without feedback

`report` · trigger `api:get_employees_without_feedback` · applies to Appraisal Cycle · confidence high

Without a cycle name, the In Progress cycle with the latest `start_date` is used. With read permission on it, the count is of its non-cancelled appraisals whose employee has no submitted performance feedback in the cycle.

**Edge cases**

- When no name is given and no cycle is In Progress, the name stays empty: permission is then checked only on the document type and the count looks for appraisals without a cycle.

**Evidence** [appraisal_cycle.py L254–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L254-L282) `get_employees_without_feedback`

---

<a id="h-recruit-perf-315"></a>

### H-RECRUIT-PERF-315 · Appraisal Template: weightages total 100

`validation` · trigger `validate` · applies to Appraisal Template · confidence high

Both the goals (`goals`) and the rating criteria (`rating_criteria`) of a template, when they have rows, must have `per_weightage` adding up to 100 after rounding to 2 decimals.

**Refused when**

- A table weightage total differs from 100.

**Evidence** [appraisal_template.py L14–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.py#L14-L16) `AppraisalTemplate.validate`; [appraisal.py L9–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/appraisal.py#L9-L21) `AppraisalMixin.validate_total_weightage`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-316"></a>

### H-RECRUIT-PERF-316 · Department Approver: who the approver search is for

`permission` · trigger `api:get_approvers` · applies to Department Approver · confidence high

The approver choices of leave applications, expense claims and shift requests come from this link search, given the employee and the document type. It is refused without an employee or when the employee does not exist. The department is the one passed in, else the employee department; if a different department is passed, the user needs read permission on that Department and on the Employee.

**Refused when**

- No employee is given.
- The employee is not found.

**Edge cases**

- The paging arguments of the link search are not used.

**Evidence** [department_approver.py L18–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L18-L44) `get_approvers`; [expense_claim.js L21–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.js#L21-L29) `<module>`; [leave_application.js L6–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L6-L14) `<module>`; [shift_request.js L6–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/shift_request/shift_request.js#L6-L14) `<module>`

---

<a id="h-recruit-perf-317"></a>

### H-RECRUIT-PERF-317 · Department Approver: departments searched

`calculation` · trigger `api:get_approvers` · applies to Department Approver · confidence high

The approver departments are the chosen department and all its ancestors in the department tree that are not disabled, ordered from the nearest upwards. With no department the list is empty.

**Evidence** [department_approver.py L45–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L45-L60) `get_approvers`

---

<a id="h-recruit-perf-318"></a>

### H-RECRUIT-PERF-318 · Department Approver: approver named on the employee

`defaulting` · trigger `api:get_approvers` · applies to Department Approver · confidence high

The approver named on the employee is added to the result when that user is enabled: `leave_approver` for a Leave Application, `expense_approver` for an Expense Claim, `shift_request_approver` for a Shift Request. The typed search text does not filter this entry. It gets no priority in the returned list, which is built as a set with no guaranteed order ([H-RECRUIT-PERF-319](/kb/rules/h-recruit-perf-3/#h-recruit-perf-319)).

**Evidence** [department_approver.py L62–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L62-L83) `get_approvers`; [department_approver.py L125–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L125-L125) `get_approvers`

---

<a id="h-recruit-perf-319"></a>

### H-RECRUIT-PERF-319 · Department Approver: approvers of the departments

`calculation` · trigger `api:get_approvers` · applies to Department Approver · confidence high

For each searched department the Department Approver rows of the matching list (`leave_approvers`, `expense_approvers` or `shift_request_approver`) are joined to enabled users whose identifier contains the typed text. The result, with the employee approver, is returned as a set of user, first name and last name, so duplicates disappear and no order is guaranteed.

**Edge cases**

- For any other document type the list name is never assigned and the search fails if departments exist.
- For another document type with no departments to search and no approver, building the refusal message also fails, because the field name was never assigned.

**Evidence** [department_approver.py L85–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L85-L110) `get_approvers`; [department_approver.py L125–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L125-L125) `get_approvers`; [department_approver.py L114–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L114-L117) `get_approvers`

---

<a id="h-recruit-perf-320"></a>

### H-RECRUIT-PERF-320 · Department Approver: who may see the approver list

`permission` · trigger `called-by:get_approvers` · applies to Department Approver · confidence high

The list is allowed when the user is the employee (`user_id`), may read the Employee record, is the leave, expense or shift request approver named on the employee, or appears among the approvers found. Otherwise it is refused as not permitted.

**Refused when**

- The user is none of these.

**Edge cases**

- Because the found approvers are filtered by the typed text, a department approver whose identifier does not match can be refused.

**Evidence** [department_approver.py L128–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L128-L137) `validate_approver_access`

---

<a id="h-recruit-perf-321"></a>

### H-RECRUIT-PERF-321 · Department Approver: missing approver

`validation` · trigger `api:get_approvers` · applies to Department Approver · confidence high

When no approver at all is found the search is refused, asking to set the approver on the employee or, if departments were searched, on the department.

**Refused when**

- No approver is found for the employee or department.

**Edge cases**

- The access check of the caller runs first, so a user who may not see the list gets the permission refusal rather than this message.

**Evidence** [department_approver.py L114–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L114-L123) `get_approvers`; [department_approver.py L112–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L112-L112) `get_approvers`

---

<a id="h-recruit-perf-322"></a>

### H-RECRUIT-PERF-322 · Employee Grievance: raised by oneself

`permission` · trigger `validate` · applies to Employee Grievance · confidence high

A user may raise a grievance for another employee only when holding a role, other than Employee and Employee Self Service, that has write permission at permission level zero on the document type. Otherwise `raised_by` must be the employee record linked to the signed in user.

**Refused when**

- A self service user enters an employee record that is not their own, or none.

**Evidence** [employee_grievance.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.py#L12-L13) `EmployeeGrievance.validate`; [utils.py L839–855](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L839-L855) `validate_own_employee`; [employee_master.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_master.py#L13-L13) `<module>`

---

<a id="h-recruit-perf-323"></a>

### H-RECRUIT-PERF-323 · Employee Grievance: submission only when settled

`state` · trigger `on_submit` · applies to Employee Grievance · confidence high

A grievance can be submitted only when `status` is Invalid or Resolved.

**Refused when**

- The status is neither Invalid nor Resolved at submission.

**Evidence** [employee_grievance.py L15–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.py#L15-L21) `EmployeeGrievance.on_submit`

---

<a id="h-recruit-perf-324"></a>

### H-RECRUIT-PERF-324 · Employee Grievance: discarding a draft

`state` · trigger `on_discard` · applies to Employee Grievance · confidence high

Discarding a draft grievance writes `status` Cancelled directly to the record.

**Evidence** [employee_grievance.py L23–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.py#L23-L24) `EmployeeGrievance.on_discard`

---

<a id="h-recruit-perf-325"></a>

### H-RECRUIT-PERF-325 · Employee Performance Feedback: validation order and weightage

`validation` · trigger `validate` · applies to Employee Performance Feedback · confidence high

Saving feedback checks that the appraisal cycle is not completed, then the reviewer and employee, then that the appraisal belongs to the employee, then that the rating row weightages total 100 (when rows exist), and finally computes the total score.

**Refused when**

- The weightage of the feedback rating rows does not total 100.

**Evidence** [employee_performance_feedback.py L15–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L15-L21) `EmployeePerformanceFeedback.validate`; [appraisal.py L9–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/appraisal.py#L9-L21) `AppraisalMixin.validate_total_weightage`

---

<a id="h-recruit-perf-326"></a>

### H-RECRUIT-PERF-326 · Employee Performance Feedback: reviewer and employee checks

`validation` · trigger `validate` · applies to Employee Performance Feedback · confidence high

The `reviewer` must be the signed in user's own employee unless the user holds a role beyond self service with write permission on the document type. An employee cannot review themselves; the user is pointed to the self appraisal on the appraisal. Both the employee and the reviewer must not be Inactive.

**Refused when**

- A self service user names another employee as reviewer.
- The employee and the reviewer are the same.
- The employee or the reviewer is Inactive.

**Evidence** [employee_performance_feedback.py L29–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L29-L40) `EmployeePerformanceFeedback.validate_employee`; [utils.py L839–855](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L839-L855) `validate_own_employee`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-recruit-perf-327"></a>

### H-RECRUIT-PERF-327 · Employee Performance Feedback: appraisal must belong to the employee

`validation` · trigger `validate` · applies to Employee Performance Feedback · confidence high

The employee on the chosen appraisal must equal the feedback employee.

**Refused when**

- The appraisal belongs to a different employee.

**Edge cases**

- The status of the appraisal is not checked, so feedback can point to a draft, submitted or cancelled appraisal of that employee.

**Evidence** [employee_performance_feedback.py L42–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L42-L48) `EmployeePerformanceFeedback.validate_appraisal`

---

<a id="h-recruit-perf-328"></a>

### H-RECRUIT-PERF-328 · Employee Performance Feedback: total score

`calculation` · trigger `validate` · applies to Employee Performance Feedback · confidence high

Each rating row contributes `rating` times 5 times `per_weightage` divided by 100, and `total_score` is the sum rounded to the field precision. The star count is fixed at 5 here.

**Formula**

total_score = round(sum(rating * 5 * per_weightage / 100), precision)

**Evidence** [employee_performance_feedback.py L50–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L50-L56) `EmployeePerformanceFeedback.set_total_score`

---

<a id="h-recruit-perf-329"></a>

### H-RECRUIT-PERF-329 · Employee Performance Feedback: appraisal average refreshed

`state` · trigger `on_submit, on_cancel` · applies to Employee Performance Feedback · confidence high

On submit and on cancel, if an appraisal is linked, its average feedback score and final score are recalculated and saved directly.

**Evidence** [employee_performance_feedback.py L23–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L23-L24) `EmployeePerformanceFeedback.on_submit`; [employee_performance_feedback.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L26-L27) `EmployeePerformanceFeedback.on_cancel`; [employee_performance_feedback.py L58–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L58-L63) `EmployeePerformanceFeedback.update_avg_feedback_score_in_appraisal`

---

<a id="h-recruit-perf-330"></a>

### H-RECRUIT-PERF-330 · Employee Performance Feedback: criteria from the template

`defaulting` · trigger `api:set_feedback_criteria` · applies to Employee Performance Feedback · confidence high

Without an appraisal nothing happens. Otherwise the rating criteria of the appraisal template of that appraisal replace the rows of `feedback_ratings`, copying `criteria` and `per_weightage`.

**Edge cases**

- An appraisal without an `appraisal_template` makes the template load fail.

**Evidence** [employee_performance_feedback.py L66–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L66-L83) `EmployeePerformanceFeedback.set_feedback_criteria`

---

<a id="h-recruit-perf-331"></a>

### H-RECRUIT-PERF-331 · Employee Referral: checks and values set on save

`defaulting` · trigger `validate` · applies to Employee Referral · confidence high

On every validated save the referrer must not be Inactive, the email must be unique, `full_name` is the non-empty parts of first and last name joined by a space, `status` is set to Pending whatever it was, and the bonus payment status is derived. Validation runs on an ordinary save and on submission, so a referral is submitted as Pending; later saves of a submitted referral do not run it, which lets a status such as Rejected persist.

**Refused when**

- The referrer is Inactive.

**Evidence** [employee_referral.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L14-L19) `EmployeeReferral.validate`; [employee_referral.py L32–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L32-L33) `EmployeeReferral.set_full_name`; [employee_referral.py L35–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L35-L36) `EmployeeReferral.set_status`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`; [document.py L1752–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1752-L1761) `Document.run_before_save_methods`

---

<a id="h-recruit-perf-332"></a>

### H-RECRUIT-PERF-332 · Employee Referral: one referral per email

`validation` · trigger `validate` · applies to Employee Referral · confidence high

Another referral with the same `email` that is not cancelled blocks saving with a duplicate entry error naming it.

**Refused when**

- A draft or submitted referral already exists for the email.

**Evidence** [employee_referral.py L21–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L21-L30) `EmployeeReferral.validate_unique_referral`

---

<a id="h-recruit-perf-333"></a>

### H-RECRUIT-PERF-333 · Employee Referral: bonus payment status

`defaulting` · trigger `validate` · applies to Employee Referral · confidence high

If `is_applicable_for_referral_bonus` is not ticked, `referral_payment_status` is cleared. If it is ticked and the status is empty it becomes Unpaid; an existing value is kept.

**Edge cases**

- Submitting an Additional Salary that references the referral writes Paid to `referral_payment_status`, and cancelling it writes Unpaid, directly to the record.

**Evidence** [employee_referral.py L38–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L38-L43) `EmployeeReferral.set_referral_bonus_payment_status`; [additional_salary.py L280–283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L280-L283) `AdditionalSalary.update_employee_referral`

---

<a id="h-recruit-perf-334"></a>

### H-RECRUIT-PERF-334 · Employee Referral: discarding a draft

`state` · trigger `on_discard` · applies to Employee Referral · confidence high

Discarding a draft referral writes `status` Cancelled directly to the record.

**Evidence** [employee_referral.py L45–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L45-L46) `EmployeeReferral.on_discard`

---

<a id="h-recruit-perf-335"></a>

### H-RECRUIT-PERF-335 · Employee Referral: creating a job applicant

`automation` · trigger `api:create_job_applicant` · applies to Employee Referral · confidence high

The user needs write permission on the referral. A Job Applicant is saved with source Employee Referral, the referral link, designation from `for_designation`, name from `full_name`, email from `email`, phone from `contact_no`, resume attachment and resume link. Its status is Open when the referral status is Pending, otherwise the referral status itself. After the save, the referral status is written as In Process. Neither the document status of the referral nor earlier applicants are checked here.

**Refused when**

- The user lacks write permission on the referral.
- The derived applicant status is not one of the Job Applicant status options.

**Edge cases**

- The referral status options are Pending, In Process, Accepted, Rejected and Cancelled, while the mapping tests the spelling In process. A referral already In Process or Cancelled therefore passes on a value that is not a Job Applicant status option, and saving the applicant is refused.
- Accepted and Rejected are valid applicant statuses and pass through, but the referral is then still overwritten with In Process.

**Evidence** [employee_referral.py L50–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L50-L80) `create_job_applicant`; [employee_referral.json L81–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.json#L81-L92) `<module>`; [job_applicant.json L60–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.json#L60-L68) `<module>`; [document.py L3262–3290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3262-L3290) `Document._validate_selects`

---

<a id="h-recruit-perf-336"></a>

### H-RECRUIT-PERF-336 · Employee Referral: drafting the referral bonus

`automation` · trigger `api:create_additional_salary` · applies to Employee Referral · confidence high

The user needs read permission on the referral. If no Additional Salary references the referral in `ref_docname`, an unsaved one is prepared for the referrer with the referrer company, `overwrite_salary_structure_amount` 0 and the reference set; component, amount and date are left to the user.

**Edge cases**

- If any Additional Salary already references the referral, even a draft, the method has no value to return and fails.

**Evidence** [employee_referral.py L84–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L84-L96) `create_additional_salary`

---

<a id="h-recruit-perf-337"></a>

### H-RECRUIT-PERF-337 · Goal: groups start at zero

`defaulting` · trigger `before_insert` · applies to Goal · confidence high

A new group goal (`is_group`) has its `progress` set to 0 before insert.

**Evidence** [goal.py L19–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L19-L21) `Goal.before_insert`

---

<a id="h-recruit-perf-338"></a>

### H-RECRUIT-PERF-338 · Goal: order of validation

`validation` · trigger `validate` · applies to Goal · confidence high

Saving a goal checks that its appraisal cycle, if any, is not completed; that the employee is not Inactive; the parent consistency; that `end_date` is not before `start_date`; and the progress limit. It then derives the status.

**Refused when**

- The employee is Inactive.

**Evidence** [goal.py L23–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L23-L31) `Goal.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-recruit-perf-339"></a>

### H-RECRUIT-PERF-339 · Goal: child must match its parent

`validation` · trigger `validate` · applies to Goal · confidence high

With a `parent_goal` that exists, the goal must have the same `employee`, the same `kra` and the same `appraisal_cycle` as the parent. Without a parent nothing is checked.

**Refused when**

- The employee differs from the parent goal.
- The key result area differs from the parent goal.
- The appraisal cycle differs from the parent goal.

**Evidence** [goal.py L55–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L55-L77) `Goal.validate_parent_fields`

---

<a id="h-recruit-perf-340"></a>

### H-RECRUIT-PERF-340 · Goal: progress limit

`validation` · trigger `validate` · applies to Goal · confidence high

`progress` may not exceed 100. Negative values are not tested here.

**Refused when**

- Progress is above 100.

**Edge cases**

- A negative `progress` is refused by the framework because the field is declared non-negative.

**Evidence** [goal.py L79–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L79-L81) `Goal.validate_progress`; [document.py L1133–1139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1133-L1139) `Document._validate_non_negative`; [document.py L1119–1139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1119-L1139) `Document._validate_non_negative`

---

<a id="h-recruit-perf-341"></a>

### H-RECRUIT-PERF-341 · Goal: status follows progress

`state` · trigger `validate` · applies to Goal · confidence high

An Archived or Closed goal keeps its status. Otherwise progress 0 gives Pending, exactly 100 gives Completed, and any other value below 100 gives In Progress.

**Evidence** [goal.py L83–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L83-L91) `Goal.set_status`

---

<a id="h-recruit-perf-342"></a>

### H-RECRUIT-PERF-342 · Goal: actions after saving

`state` · trigger `on_update` · applies to Goal · confidence high

After a save the tree positions are maintained. For a goal that existed before: if the `kra` of a group goal changed, the `kra` of its direct children is overwritten by a database update without their validation, and the user is told; if the `parent_goal` changed, the old parent progress is refreshed. Then the current parent progress and the linked appraisal are refreshed.

**Edge cases**

- Only direct children are realigned; goals further down keep their old key result area. A change of appraisal cycle or employee on a parent is not copied to its children.

**Evidence** [goal.py L33–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L33-L46) `Goal.on_update`; [goal.py L93–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L93-L99) `Goal.update_kra_in_child_goals`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-343"></a>

### H-RECRUIT-PERF-343 · Goal: parent progress is the average of its children

`calculation` · trigger `on_update` · applies to Goal · confidence high

With a parent (the given old parent, else the current one), the parent `progress` becomes the average `progress` of its direct children that belong to the same employee as the current goal and are not Archived, rounded to the field precision, and 0 when there are none. The parent is saved, so its status is recomputed and the change travels further up.

**Porting notes**

- The flags meant to skip permission and mandatory checks are set as plain attributes of the parent, not in its flags.

**Formula**

parent progress = round(avg(progress of non-archived children), p)

**Evidence** [goal.py L101–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L101-L123) `Goal.update_parent_progress`

---

<a id="h-recruit-perf-344"></a>

### H-RECRUIT-PERF-344 · Goal: appraisal scores refreshed

`automation` · trigger `on_update, after_delete` · applies to Goal · confidence high

When the goal has an `appraisal_cycle` and an Appraisal exists for the employee and cycle, that appraisal's goal scores are recomputed and written. The appraisal is not filtered by document status.

**Edge cases**

- Only the appraisal of the current employee and cycle is refreshed, so after a goal is moved to another employee or cycle the earlier appraisal keeps its old figures until it is next saved.

**Evidence** [goal.py L125–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L125-L134) `Goal.update_goal_progress_in_appraisal`

---

<a id="h-recruit-perf-345"></a>

### H-RECRUIT-PERF-345 · Goal: deletion

`state` · trigger `on_trash, after_delete` · applies to Goal · confidence high

Deletion updates the tree and allows a root node to be deleted. After deletion the parent progress and the appraisal scores are recomputed. Deletion is refused while the goal still has child goals. The tree update ends by reloading the record, which restores `parent_goal` before the parent progress is recomputed.

**Refused when**

- The goal has child goals.

**Evidence** [goal.py L48–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L48-L49) `Goal.on_trash`; [goal.py L51–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L51-L53) `Goal.after_delete`; [nestedset.py L340–344](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L340-L344) `NestedSet.on_trash`; [nestedset.py L352–357](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L352-L357) `NestedSet.validate_if_child_exists`; [nestedset.py L61–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L61-L65) `update_nsm`; [goal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L16-L17) `<module>`

**Tests cited** `TestGoal.test_update_parent_progress_on_goal_deletion`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-346"></a>

### H-RECRUIT-PERF-346 · Goal: tree nodes

`report` · trigger `api:get_children` · applies to Goal · confidence high

The tree query always leaves out Archived goals and applies the filters for company, employee and appraisal cycle. It returns the children of the goal filter if given, else of the expanded parent, else the goals without a parent. A date range requires `start_date` inside the range and `end_date` either unset or inside it. Only goals the user may list are returned, ordered by employee and `kra`.

**Evidence** [goal.py L138–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L138-L188) `get_children`

---

<a id="h-recruit-perf-347"></a>

### H-RECRUIT-PERF-347 · Goal: completion count of group nodes

`calculation` · trigger `called-by:get_children` · applies to Goal · confidence high

For each group node with direct children, the node shows how many of them have status Completed out of all of them. Archived children are included in the total. A group without children gets no count.

**Evidence** [goal.py L191–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L191-L201) `_update_goal_completion_status`

---

<a id="h-recruit-perf-348"></a>

### H-RECRUIT-PERF-348 · Goal: who may change progress or status

`permission` · trigger `called-by:update_progress, update_status` · applies to Goal · confidence high

The roles that may change the progress or status of any goal are fixed in the constant `HR_ROLES`: System Manager, HR Manager and HR User. A user holding none of them may change only goals whose employee record has that user in `user_id`, and is otherwise refused with a permission error.

**Refused when**

- A user without those roles changes another employee's goal; a permission error is raised.

**Evidence** [goal.py L207–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L207-L217) `validate_goal_access`; [goal.py L204–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L204-L204) `<module>`; [goal.py L204–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L204-L204) `<module>`; [goal.py L207–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L207-L217) `validate_goal_access`

---

<a id="h-recruit-perf-349"></a>

### H-RECRUIT-PERF-349 · Goal: updating progress

`state` · trigger `api:update_progress` · applies to Goal · confidence high

After the access check, `progress` is set to the given value and the goal saved with mandatory checks skipped; all other validations and the normal save permission apply.

**Evidence** [goal.py L221–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L221-L228) `update_progress`

---

<a id="h-recruit-perf-350"></a>

### H-RECRUIT-PERF-350 · Goal: bulk status change

`state` · trigger `api:update_status` · applies to Goal · confidence high

Goals may be passed as a list or a JSON text. For each goal the access check runs, `status` is set to the given value, Completed also sets `progress` to 100, and the goal is saved with mandatory checks skipped. A blank status makes the save derive it from progress again. The first failure stops the loop.

**Refused when**

- The given status is not one of the options of the goal status field when the goal is saved.

**Evidence** [goal.py L232–247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L232-L247) `update_status`; [document.py L3262–3290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3262-L3290) `Document._validate_selects`

---

<a id="h-recruit-perf-351"></a>

### H-RECRUIT-PERF-351 · Goal: adding from the tree

`automation` · trigger `api:add_tree_node` · applies to Goal · confidence high

A new goal is built from the submitted form values. A parent given as the root label All Goals, or one that does not exist, is cleared. The goal is inserted with normal validation and permissions.

**Evidence** [goal.py L251–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L251-L259) `add_tree_node`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-352"></a>

### H-RECRUIT-PERF-352 · HR Settings: what saving does

`automation` · trigger `validate` · applies to HR Settings · confidence high

Saving applies the employee naming choice, checks the retirement age, and, unless the one time proceed flag is set, checks a change of reminder frequency. The flag is then reset.

**Evidence** [hr_settings.py L16–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L16-L24) `HRSettings.validate`

---

<a id="h-recruit-perf-353"></a>

### H-RECRUIT-PERF-353 · HR Settings: employee naming by series

`automation` · trigger `validate` · applies to HR Settings · confidence high

Every save of HR Settings applies the employee naming choice to Employee. When `emp_created_by` is Naming Series, the Employee `naming_series` field is shown and made mandatory, employees with an empty series get the default one, and `employee_number` is made optional and hidden. For any other value `naming_series` is made optional and hidden, `employee_number` is shown and made mandatory, and every employee with an empty `employee_number` gets the record name written into it directly in the database.

**Settings**

- HR Settings `emp_created_by`: the value Naming Series selects series numbering; any other value selects the employee number.

**Edge cases**

- A missing default series is ignored.

**Evidence** [hr_settings.py L35–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L35-L43) `HRSettings.set_naming_series`; [naming.py L9–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L9-L38) `set_by_naming_series`; [naming.py L34–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L34-L48) `set_by_naming_series`

---

<a id="h-recruit-perf-354"></a>

### H-RECRUIT-PERF-354 · HR Settings: retirement age limit

`validation` · trigger `validate` · applies to HR Settings · confidence high

`retirement_age`, read as a whole number, may not exceed 100.

**Refused when**

- The retirement age is above 100.

**Evidence** [hr_settings.py L26–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L26-L33) `HRSettings.validate_retirement_age`

---

<a id="h-recruit-perf-355"></a>

### H-RECRUIT-PERF-355 · HR Settings: gap in holiday reminders when frequency changes

`validation` · trigger `validate` · applies to HR Settings · confidence high

The next run times of the weekly and monthly advance reminder jobs are read; if either job does not exist nothing is checked. When `frequency` changes to Weekly and the next monthly run is earlier than the next weekly run, or changes to Monthly and the next monthly run is later than the next weekly run, the user is warned of the period without reminders.

**Settings**

- `frequency` is Weekly or Monthly.

**Evidence** [hr_settings.py L45–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L45-L70) `HRSettings.validate_frequency_change`; [hr_settings.py L72–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L72-L73) `HRSettings.freq_changed_from_weekly_to_monthly`; [hr_settings.py L75–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L75-L76) `HRSettings.freq_changed_from_monthly_to_weekly`

---

<a id="h-recruit-perf-356"></a>

### H-RECRUIT-PERF-356 · HR Settings: confirming a frequency change

`validation` · trigger `validate` · applies to HR Settings · confidence high

The warning gives the two dates and stops the save with a validation error, except during tests, patches, installation or migration, when it is only a message. Its confirm button asks the server to set the proceed flag and saves again.

**Refused when**

- The frequency change would leave a gap in reminders and was not confirmed.

**Evidence** [hr_settings.py L78–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L78-L101) `HRSettings.show_freq_change_warning`; [index.js L4–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L4-L13) `<module>`

---

<a id="h-recruit-perf-358"></a>

### H-RECRUIT-PERF-358 · Interview: one submitted interview per applicant and type

`validation` · trigger `validate` · applies to Interview · confidence high

Saving is refused when a submitted Interview (`docstatus` 1) already exists for the same `job_applicant` and `interview_type`. Draft and cancelled interviews do not count, so several drafts and any number of cancelled ones can exist for the same pair; once one of them is submitted, the next validation of another is refused. The message names the submitted interview and the applicant.

**Refused when**

- A submitted interview already exists for the same applicant and interview type; the user is told an applicant cannot sit the same interview type twice and is shown the existing interview.

**Evidence** [interview.py L46–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L46-L48) `Interview.validate`; [interview.py L58–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L58-L72) `Interview.validate_duplicate_interview`

---

<a id="h-recruit-perf-359"></a>

### H-RECRUIT-PERF-359 · Interview: designation must match the applicant

`validation` · trigger `validate` · applies to Interview · confidence high

If the interview has a `designation` it must equal the applicant designation; if it has none, the applicant designation is copied in.

**Refused when**

- The interview designation differs from the applicant designation, including when the applicant has none.

**Evidence** [interview.py L46–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L46-L48) `Interview.validate`; [interview.py L74–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L74-L85) `Interview.validate_designation`

---

<a id="h-recruit-perf-360"></a>

### H-RECRUIT-PERF-360 · Interview: submission needs a result

`state` · trigger `on_submit` · applies to Interview · confidence high

Only an interview with `status` Cleared or Rejected can be submitted. After submission the user is offered an update of the applicant.

**Refused when**

- The status is neither Cleared nor Rejected.

**Evidence** [interview.py L50–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L50-L56) `Interview.on_submit`

---

<a id="h-recruit-perf-361"></a>

### H-RECRUIT-PERF-361 · Interview: offer to update the applicant

`automation` · trigger `on_submit` · applies to Interview · confidence high

Cleared maps to the applicant status Accepted and Rejected to Rejected. A message with a button offers to set that status on the applicant; nothing changes unless the user clicks it. Other statuses show nothing.

**Evidence** [interview.py L87–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L87-L104) `Interview.show_job_applicant_update_dialog`; [interview.py L106–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L106-L108) `Interview.get_job_applicant_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-362"></a>

### H-RECRUIT-PERF-362 · Interview: rescheduling

`state` · trigger `api:reschedule_interview` · applies to Interview · confidence high

The user needs write permission and the interview must be a draft. If date and both times equal the current ones, only a message is shown. Otherwise the three values are written directly to the database, without the document validation, and open forms are notified.

**Refused when**

- The interview is not a draft.

**Edge cases**

- `reminded` is not reset, so an already reminded interview gets no new reminder.
- Because validation is skipped, nothing on the server checks the new date and times, for example that `to_time` is after `from_time`.

**Evidence** [interview.py L111–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L111-L159) `Interview.reschedule_interview`

---

<a id="h-recruit-perf-363"></a>

### H-RECRUIT-PERF-363 · Interview: reschedule notice

`integration` · trigger `api:reschedule_interview` · applies to Interview · confidence high

After rescheduling, an email with the old and new date and times is sent to all interviewers and the applicant email address. A sending failure is only reported and does not undo the change.

**Refused when**

- Rescheduling a non-draft interview is refused before any mail.

**Edge cases**

- No sender is given for this mail. Only the sending is protected: an error while building the recipient list is raised.

**Evidence** [interview.py L111–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L111-L159) `Interview.reschedule_interview`; [interview.py L171–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L171-L184) `get_recipients`

---
