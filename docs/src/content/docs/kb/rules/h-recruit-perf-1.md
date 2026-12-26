---
title: "H-RECRUIT-PERF: rules 001 to 120"
description: "Rule catalogue for Recruitment, appraisal, training and remaining HR documents, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Recruitment, appraisal, training and remaining HR documents](/kb/hr/h-recruit-perf/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-recruit-perf-001"></a>

### H-RECRUIT-PERF-001 · Appointment Letter: record type and naming

`naming` · trigger `validate` · applies to Appointment Letter · confidence high

Appointment Letter is a standalone record type that is not submittable. The record name is the fixed prefix HR-APP-LETTER- followed by a running number of 5 digits. The record is titled by `applicant_name`. Searching also matches `applicant_name`, `company`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be created by data import.

**Evidence** [appointment_letter.json L1–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.json#L1-L38) `<module>`; [appointment_letter.json L213–256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.json#L213-L256) `<module>`; [appointment_letter.py L29–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L29-L30) `AppointmentLetter`

---

<a id="h-recruit-perf-002"></a>

### H-RECRUIT-PERF-002 · Appointment Letter: fields job_offer to address

`data-model` · trigger `validate` · applies to Appointment Letter · confidence high

Field group 1 of Appointment Letter is defined as follows. `job_offer` is a link to Job Offer, mandatory. `applicant_name` is a short text, mandatory. It is filled from `applicant_name` of the record chosen in `job_offer`. `applicant_email` is a short text holding an email address. It is filled from `applicant_email` of the record chosen in `job_offer`, only while it is still empty. `employee` is a link to Employee. `company` is a link to Company, mandatory. It is filled from `company` of the record chosen in `job_offer`, only while it is still empty. `letter_date` is a date. Its default is Today, the current date. `appointment_date` is a date, mandatory. It is filled from `date_of_joining` of the record chosen in `job_offer`, only while it is still empty. `address` is free text. It is filled from `current_address` of the record chosen in `employee`, only while it is still empty.

**Evidence** [appointment_letter.json L45–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.json#L45-L109) `<module>`; [appointment_letter.py L29–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L29-L30) `AppointmentLetter`

---

<a id="h-recruit-perf-003"></a>

### H-RECRUIT-PERF-003 · Appointment Letter: fields shift_type to signature

`data-model` · trigger `validate` · applies to Appointment Letter · confidence high

Field group 2 of Appointment Letter is defined as follows. `shift_type` is a link to Shift Type. `start_time` is a time of day. It is filled from `start_time` of the record chosen in `shift_type`. It becomes read-only when `shift_type` is filled. `end_time` is a time of day. It is filled from `end_time` of the record chosen in `shift_type`. It becomes read-only when `shift_type` is filled. `appointment_letter_template` is a link to Appointment Letter Template. Choosing a template is meant to replace the letter body with the text of the template. `letter_head` is a link to Letter Head. It is filled from `default_letter_head` of the record chosen in `company`, only while it is still empty. `appointment_letter_print_format` is a link to Print Format. Its default is Appointment Letter Classic. The choices are limited to records where `doc_type` equals Appointment Letter and `disabled` equals 0. `signature` is an image attachment.

**Evidence** [appointment_letter.json L120–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.json#L120-L189) `<module>`; [appointment_letter.py L29–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L29-L30) `AppointmentLetter`

---

<a id="h-recruit-perf-004"></a>

### H-RECRUIT-PERF-004 · Appointment Letter: fields appointment_letter_preview_section to working_hours

`data-model` · trigger `validate` · applies to Appointment Letter · confidence high

Field group 3 of Appointment Letter is defined as follows. `appointment_letter_preview_section` is a layout section. It is shown only when `appointment_letter_print_format` is filled. `appointment_letter_preview` is a display area with no stored value. `letter_body` is formatted text. `working_hours` is a decimal number, not allowed to be negative. The definition tells authors that the body may hold placeholders such as `{{ ctc }}` or `{{ appointment_date }}`, whose real values appear in the print preview.

**Evidence** [appointment_letter.json L190–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.json#L190-L211) `<module>`; [appointment_letter.py L29–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L29-L30) `AppointmentLetter`; [appointment_letter.json L201–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.json#L201-L201) `<module>`

---

<a id="h-recruit-perf-005"></a>

### H-RECRUIT-PERF-005 · Appointment Letter: role permissions

`permission` · trigger `validate` · applies to Appointment Letter · confidence high

The Appointment Letter definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write.

**Evidence** [appointment_letter.json L222–247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.json#L222-L247) `<module>`; [appointment_letter.py L29–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.py#L29-L30) `AppointmentLetter`

---

<a id="h-recruit-perf-006"></a>

### H-RECRUIT-PERF-006 · Appointment Letter Template: record type and naming

`naming` · trigger `validate` · applies to Appointment Letter Template · confidence high

Appointment Letter Template is a standalone record type that is not submittable. The record name is the value of `template_name`. The record is titled by `template_name`. Searching also matches `template_name`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be created by data import. Its fields are these. `template_name` is a short text, mandatory, unique across records. `letter_body` is formatted text, mandatory. `is_default` is a yes or no flag. Its default is unticked.

**Evidence** [appointment_letter_template.json L1–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.json#L1-L14) `<module>`; [appointment_letter_template.json L38–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.json#L38-L78) `<module>`; [appointment_letter_template.json L16–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.json#L16-L36) `<module>`; [appointment_letter_template.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L9-L10) `AppointmentLetterTemplate`

---

<a id="h-recruit-perf-007"></a>

### H-RECRUIT-PERF-007 · Appointment Letter Template: role permissions

`permission` · trigger `validate` · applies to Appointment Letter Template · confidence high

The Appointment Letter Template definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write.

**Evidence** [appointment_letter_template.json L46–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.json#L46-L71) `<module>`; [appointment_letter_template.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter_template/appointment_letter_template.py#L9-L10) `AppointmentLetterTemplate`

---

<a id="h-recruit-perf-008"></a>

### H-RECRUIT-PERF-008 · Appraisal: record type and naming

`naming` · trigger `validate` · applies to Appraisal · confidence high

Appraisal is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is generated from the series chosen in `naming_series`. The record is titled by `employee_name`. Searching also matches `employee`, `employee_name`, `appraisal_cycle`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be created by data import. The record timeline is linked to the employee in `employee`, and the record picture is taken from `employee_image`.

**Evidence** [appraisal.json L1–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.json#L1-L47) `<module>`; [appraisal.json L298–371](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.json#L298-L371) `<module>`; [appraisal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L16-L17) `Appraisal`; [appraisal.json L367–367](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.json#L367-L367) `<module>`; [appraisal.json L299–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.json#L299-L299) `<module>`

---

<a id="h-recruit-perf-009"></a>

### H-RECRUIT-PERF-009 · Appraisal: fields naming_series to feedback_html

`data-model` · trigger `validate` · applies to Appraisal · confidence high

Field group 1 of Appraisal is defined as follows. `naming_series` is a choice among HR-APR-.YYYY.-, mandatory, not carried over when the record is copied or amended, fixed once it has been set. `employee` is a link to Employee, mandatory. `employee_name` is a short text, read-only. It is filled from `employee_name` of the record chosen in `employee`. `department` is a link to Department, read-only. It is filled from `department` of the record chosen in `employee`. `company` is a link to Company, mandatory, pre-filled with the value the user chose last. `designation` is a link to Designation, read-only. It is filled from `designation` of the record chosen in `employee`. `appraisal_cycle` is a link to Appraisal Cycle, mandatory. `appraisal_kra` is a table of Appraisal KRA rows. It is shown only when `rate_goals_manually` is not ticked. `total_score` is a decimal number, read-only, not carried over when the record is copied or amended. `feedback_html` is a display area with no stored value.

**Evidence** [appraisal.json L49–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.json#L49-L149) `<module>`; [appraisal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L16-L17) `Appraisal`

---

<a id="h-recruit-perf-010"></a>

### H-RECRUIT-PERF-010 · Appraisal: fields self_score to remarks

`data-model` · trigger `validate` · applies to Appraisal · confidence high

Field group 2 of Appraisal is defined as follows. `self_score` is a decimal number, read-only. `avg_feedback_score` is a decimal number, read-only, hidden. `employee_image` is an image attachment, hidden, editable after submission. It is filled from `image` of the record chosen in `employee`. `appraisal_template` is a link to Appraisal Template. It becomes mandatory when the record has already been saved. `amended_from` is a link to Appraisal, read-only, not carried over when the record is copied or amended. `reflections` is formatted text. `goals` is a table of Appraisal Goal rows. It is shown only when `rate_goals_manually` is ticked. `remarks` is free text. It is shown only when `rate_goals_manually` is ticked.

**Evidence** [appraisal.json L160–237](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.json#L160-L237) `<module>`; [appraisal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L16-L17) `Appraisal`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-011"></a>

### H-RECRUIT-PERF-011 · Appraisal: fields rate_goals_manually to final_score

`data-model` · trigger `validate` · applies to Appraisal · confidence high

Field group 3 of Appraisal is defined as follows. `rate_goals_manually` is a yes or no flag, read-only. Its default is unticked. `start_date` is a date, read-only. `end_date` is a date, read-only. `goal_score_percentage` is a decimal number, read-only. It is shown only when `rate_goals_manually` is not ticked. `self_ratings` is a table of Employee Feedback Rating rows. `final_score` is a decimal number, read-only. It is shown only when `appraisal_cycle` is filled. It is meant to be the average of the goal score, the feedback score and the self appraisal score.

**Evidence** [appraisal.json L246–296](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.json#L246-L296) `<module>`; [appraisal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L16-L17) `Appraisal`

---

<a id="h-recruit-perf-012"></a>

### H-RECRUIT-PERF-012 · Appraisal: role permissions

`permission` · trigger `validate` · applies to Appraisal · confidence high

The Appraisal definition grants rights by role as follows, and lists no right that is not named here. Employee may create, email, print, read, report, share, write. System Manager may amend, cancel, create, delete, email, print, read, report, share, submit, write. HR User may amend, cancel, create, delete, email, print, read, report, share, submit, write. HR Manager may create, delete, email, export, print, read, report, share, submit, write.

**Edge cases**

- HR Manager is given submit but neither cancel nor amend.

**Evidence** [appraisal.json L309–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.json#L309-L361) `<module>`; [appraisal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L16-L17) `Appraisal`

---

<a id="h-recruit-perf-013"></a>

### H-RECRUIT-PERF-013 · Appraisal Cycle: record type and naming

`naming` · trigger `validate` · applies to Appraisal Cycle · confidence high

Appraisal Cycle is a standalone record type that is not submittable. The record name is the value of `cycle_name`. Searching also matches `start_date`, `end_date`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be renamed. Records may be created by data import. The form lists related Appraisal records through `appraisal_cycle`, Employee Performance Feedback records through `appraisal_cycle`, Goal records through `appraisal_cycle`. Status colours are declared for Not Started, In Progress, Completed.

**Evidence** [appraisal_cycle.json L1–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.json#L1-L36) `<module>`; [appraisal_cycle.json L190–277](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.json#L190-L277) `<module>`; [appraisal_cycle.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L11-L12) `AppraisalCycle`

---

<a id="h-recruit-perf-014"></a>

### H-RECRUIT-PERF-014 · Appraisal Cycle: fields start_date to company

`data-model` · trigger `validate` · applies to Appraisal Cycle · confidence high

Field group 1 of Appraisal Cycle is defined as follows. `start_date` is a date, mandatory. `end_date` is a date, mandatory. `description` is formatted text. `filters_section` is a layout section. The section is collapsible according to whether the record has not been saved yet. `branch` is a link to Branch. `department` is a link to Department. `designation` is a link to Designation. `get_employees` is a button. `company` is a link to Company, mandatory.

**Evidence** [appraisal_cycle.json L38–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.json#L38-L118) `<module>`; [appraisal_cycle.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L11-L12) `AppraisalCycle`

---

<a id="h-recruit-perf-015"></a>

### H-RECRUIT-PERF-015 · Appraisal Cycle: fields appraisees to calculate_final_score_based_on_formula

`data-model` · trigger `validate` · applies to Appraisal Cycle · confidence high

Field group 2 of Appraisal Cycle is defined as follows. `appraisees` is a table of Appraisee rows. `cycle_name` is a short text, mandatory, unique across records. `kra_evaluation_method` is a choice among Automated Based on Goal Progress, Manual Rating. Its default is Automated Based on Goal Progress. `status` is a choice among Not Started, In Progress, Completed, read-only. Its default is Not Started. `final_score_formula` is a code text in the style of a Python expression. It is shown only when `calculate_final_score_based_on_formula` is ticked. It becomes mandatory when `calculate_final_score_based_on_formula` is ticked. `calculate_final_score_based_on_formula` is a yes or no flag. Its default is unticked. Without it the final score is the average of goal, feedback and self appraisal scores.

**Evidence** [appraisal_cycle.json L124–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.json#L124-L179) `<module>`; [appraisal_cycle.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L11-L12) `AppraisalCycle`

---

<a id="h-recruit-perf-016"></a>

### H-RECRUIT-PERF-016 · Appraisal Cycle: role permissions

`permission` · trigger `validate` · applies to Appraisal Cycle · confidence high

The Appraisal Cycle definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may create, email, export, print, read, report, share, write. Employee may email, export, print, read, report, select, share.

**Evidence** [appraisal_cycle.json L212–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.json#L212-L258) `<module>`; [appraisal_cycle.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.py#L11-L12) `AppraisalCycle`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-017"></a>

### H-RECRUIT-PERF-017 · Appraisal Goal: record type and naming

`naming` · trigger `validate` · applies to Appraisal Goal · confidence high

Appraisal Goal is a child table whose rows exist only inside a parent record. Rows receive random names.

**Evidence** [appraisal_goal.json L1–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_goal/appraisal_goal.json#L1-L16) `<module>`; [appraisal_goal.json L79–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_goal/appraisal_goal.json#L79-L93) `<module>`; [appraisal_goal.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_goal/appraisal_goal.py#L8-L9) `AppraisalGoal`

---

<a id="h-recruit-perf-018"></a>

### H-RECRUIT-PERF-018 · Appraisal Goal: fields kra to score_earned

`data-model` · trigger `validate` · applies to Appraisal Goal · confidence high

Field group 1 of Appraisal Goal is defined as follows. `kra` is free text, mandatory. `per_weightage` is a decimal number, mandatory, not allowed to be negative. `score` is a decimal number, not allowed to be negative, not carried over when the record is copied or amended. `score_earned` is a decimal number, read-only, not carried over when the record is copied or amended.

**Evidence** [appraisal_goal.json L18–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_goal/appraisal_goal.json#L18-L77) `<module>`; [appraisal_goal.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_goal/appraisal_goal.py#L8-L9) `AppraisalGoal`

---

<a id="h-recruit-perf-019"></a>

### H-RECRUIT-PERF-019 · Appraisal KRA: record type and naming

`naming` · trigger `validate` · applies to Appraisal KRA · confidence high

Appraisal KRA is a child table whose rows exist only inside a parent record. Rows receive random names.

**Evidence** [appraisal_kra.json L1–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_kra/appraisal_kra.json#L1-L14) `<module>`; [appraisal_kra.json L63–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_kra/appraisal_kra.json#L63-L75) `<module>`; [appraisal_kra.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_kra/appraisal_kra.py#L8-L9) `AppraisalKRA`

---

<a id="h-recruit-perf-020"></a>

### H-RECRUIT-PERF-020 · Appraisal KRA: fields kra to goal_score

`data-model` · trigger `validate` · applies to Appraisal KRA · confidence high

Field group 1 of Appraisal KRA is defined as follows. `kra` is a link to KRA, mandatory. `per_weightage` is a percentage, mandatory, not allowed to be negative. `goal_completion` is a percentage, read-only. It is kept with a precision of 2 decimals. `goal_score` is a decimal number, read-only. It is kept with a precision of 2 decimals.

**Evidence** [appraisal_kra.json L16–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_kra/appraisal_kra.json#L16-L61) `<module>`; [appraisal_kra.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_kra/appraisal_kra.py#L8-L9) `AppraisalKRA`

---

<a id="h-recruit-perf-021"></a>

### H-RECRUIT-PERF-021 · Appraisal Template: record type and naming

`naming` · trigger `validate` · applies to Appraisal Template · confidence high

Appraisal Template is a standalone record type that is not submittable. The record name is the value of `template_title`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import. The form lists related Appraisal records through `appraisal_template`, Designation records through `appraisal_template`.

**Evidence** [appraisal_template.json L1–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.json#L1-L18) `<module>`; [appraisal_template.json L66–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.json#L66-L115) `<module>`; [appraisal_template.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.py#L13-L14) `AppraisalTemplate`

---

<a id="h-recruit-perf-022"></a>

### H-RECRUIT-PERF-022 · Appraisal Template: fields description to template_title

`data-model` · trigger `validate` · applies to Appraisal Template · confidence high

Field group 1 of Appraisal Template is defined as follows. `description` is free text. `goals` is a table of Appraisal Template Goal rows, mandatory. `rating_criteria` is a table of Employee Feedback Rating rows. `template_title` is a short text, mandatory, unique across records.

**Evidence** [appraisal_template.json L20–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.json#L20-L64) `<module>`; [appraisal_template.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.py#L13-L14) `AppraisalTemplate`

---

<a id="h-recruit-perf-023"></a>

### H-RECRUIT-PERF-023 · Appraisal Template: role permissions

`permission` · trigger `validate` · applies to Appraisal Template · confidence high

The Appraisal Template definition grants rights by role as follows, and lists no right that is not named here. HR User may create, email, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. Employee may read.

**Evidence** [appraisal_template.json L84–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.json#L84-L111) `<module>`; [appraisal_template.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.py#L13-L14) `AppraisalTemplate`

---

<a id="h-recruit-perf-024"></a>

### H-RECRUIT-PERF-024 · Appraisal Template Goal: record type and naming

`naming` · trigger `validate` · applies to Appraisal Template Goal · confidence high

Appraisal Template Goal is a child table whose rows exist only inside a parent record. Rows receive random names. Its fields are these. `per_weightage` is a percentage, mandatory, not allowed to be negative. `key_result_area` is a link to KRA, mandatory.

**Evidence** [appraisal_template_goal.json L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template_goal/appraisal_template_goal.json#L1-L11) `<module>`; [appraisal_template_goal.json L35–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template_goal/appraisal_template_goal.json#L35-L48) `<module>`; [appraisal_template_goal.json L13–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template_goal/appraisal_template_goal.json#L13-L33) `<module>`; [appraisal_template_goal.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template_goal/appraisal_template_goal.py#L8-L9) `AppraisalTemplateGoal`

---

<a id="h-recruit-perf-025"></a>

### H-RECRUIT-PERF-025 · Appraisee: record type and naming

`data-model` · trigger `validate` · applies to Appraisee · confidence high

Appraisee is a child table whose rows exist only inside a parent record. Changes to values are recorded in a version history. The definition is marked read-only.

**Evidence** [appraisee.json L1–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisee/appraisee.json#L1-L15) `<module>`; [appraisee.json L72–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisee/appraisee.json#L72-L86) `<module>`; [appraisee.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisee/appraisee.py#L8-L9) `Appraisee`

---

<a id="h-recruit-perf-026"></a>

### H-RECRUIT-PERF-026 · Appraisee: fields employee to appraisal_template

`data-model` · trigger `validate` · applies to Appraisee · confidence high

Field group 1 of Appraisee is defined as follows. `employee` is a link to Employee, mandatory. `employee_name` is a short text, read-only. It is filled from `employee_name` of the record chosen in `employee`. `department` is a link to Department, read-only. It is filled from `department` of the record chosen in `employee`. `designation` is a short text, read-only. It is filled from `designation` of the record chosen in `employee`. `branch` is a link to Branch, read-only. It is filled from `branch` of the record chosen in `employee`. `appraisal_template` is a link to Appraisal Template.

**Evidence** [appraisee.json L17–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisee/appraisee.json#L17-L70) `<module>`; [appraisee.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisee/appraisee.py#L8-L9) `Appraisee`

---

<a id="h-recruit-perf-027"></a>

### H-RECRUIT-PERF-027 · Department Approver: record type and naming

`naming` · trigger `validate` · applies to Department Approver · confidence high

Department Approver is a child table whose rows exist only inside a parent record. Rows receive random names. Its fields are these. `approver` is a link to User, mandatory, not restricted by user permissions.

**Evidence** [department_approver.json L1–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.json#L1-L10) `<module>`; [department_approver.json L24–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.json#L24-L35) `<module>`; [department_approver.json L12–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.json#L12-L22) `<module>`; [department_approver.py L12–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L12-L13) `DepartmentApprover`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-028"></a>

### H-RECRUIT-PERF-028 · Designation Skill: record type and naming

`data-model` · trigger `validate` · applies to Designation Skill · confidence high

Designation Skill is a child table whose rows exist only inside a parent record. Changes to values are recorded in a version history. Its fields are these. `skill` is a link to Skill.

**Evidence** [designation_skill.json L1–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/designation_skill/designation_skill.json#L1-L9) `<module>`; [designation_skill.json L19–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/designation_skill/designation_skill.json#L19-L32) `<module>`; [designation_skill.json L11–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/designation_skill/designation_skill.json#L11-L17) `<module>`; [designation_skill.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/designation_skill/designation_skill.py#L9-L10) `DesignationSkill`

---

<a id="h-recruit-perf-029"></a>

### H-RECRUIT-PERF-029 · Employee Document: record type and naming

`data-model` · trigger `validate` · applies to Employee Document · confidence high

Employee Document is a child table whose rows exist only inside a parent record. Records may be renamed.

**Evidence** [employee_document.json L1–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document/employee_document.json#L1-L19) `<module>`; [employee_document.json L77–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document/employee_document.json#L77-L93) `<module>`; [employee_document.py L8–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document/employee_document.py#L8-L28) `EmployeeDocument`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-030"></a>

### H-RECRUIT-PERF-030 · Employee Document: fields document_type to verified_on

`data-model` · trigger `validate` · applies to Employee Document · confidence high

Field group 1 of Employee Document is defined as follows. `document_type` is a link to Employee Document Type, mandatory. `attachment` is a file attachment. `document_number` is a short text. `expiry_date` is a date. `status` is a choice among Pending, Submitted, Verified, Rejected, mandatory. Its default is Pending. `due_date` is a date. `remarks` is free text. `verified_on` is a date, read-only. It records when HR last accepted the document.

**Evidence** [employee_document.json L21–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document/employee_document.json#L21-L75) `<module>`; [employee_document.py L8–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document/employee_document.py#L8-L28) `EmployeeDocument`

---

<a id="h-recruit-perf-031"></a>

### H-RECRUIT-PERF-031 · Employee Document Type: record type and naming

`naming` · trigger `validate` · applies to Employee Document Type · confidence high

Employee Document Type is a standalone record type that is not submittable. The record name is the value of `document_type`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be renamed. Records may be created by data import. A short entry dialog is offered for new records.

**Evidence** [employee_document_type.json L1–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document_type/employee_document_type.json#L1-L18) `<module>`; [employee_document_type.json L61–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document_type/employee_document_type.json#L61-L117) `<module>`; [employee_document_type.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document_type/employee_document_type.py#L8-L9) `EmployeeDocumentType`

---

<a id="h-recruit-perf-032"></a>

### H-RECRUIT-PERF-032 · Employee Document Type: fields document_type to description

`data-model` · trigger `validate` · applies to Employee Document Type · confidence high

Field group 1 of Employee Document Type is defined as follows. `document_type` is a short text, mandatory, unique across records. `is_required` is a yes or no flag. Its default is unticked. `has_number` is a yes or no flag. Its default is unticked. `has_expiry` is a yes or no flag. Its default is unticked. `description` is free text.

**Evidence** [employee_document_type.json L20–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document_type/employee_document_type.json#L20-L59) `<module>`; [employee_document_type.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document_type/employee_document_type.py#L8-L9) `EmployeeDocumentType`

---

<a id="h-recruit-perf-033"></a>

### H-RECRUIT-PERF-033 · Employee Document Type: role permissions

`permission` · trigger `validate` · applies to Employee Document Type · confidence high

The Employee Document Type definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may create, email, export, print, read, report, share, write. Employee may read.

**Evidence** [employee_document_type.json L69–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document_type/employee_document_type.json#L69-L109) `<module>`; [employee_document_type.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_document_type/employee_document_type.py#L8-L9) `EmployeeDocumentType`

---

<a id="h-recruit-perf-034"></a>

### H-RECRUIT-PERF-034 · Employee Feedback Criteria: record type and naming

`naming` · trigger `validate` · applies to Employee Feedback Criteria · confidence high

Employee Feedback Criteria is a standalone record type that is not submittable. The record name is the value of `criteria`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import. A short entry dialog is offered for new records. Its fields are these. `criteria` is a short text, mandatory, unique across records.

**Evidence** [employee_feedback_criteria.json L1–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_criteria/employee_feedback_criteria.json#L1-L14) `<module>`; [employee_feedback_criteria.json L25–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_criteria/employee_feedback_criteria.json#L25-L76) `<module>`; [employee_feedback_criteria.json L16–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_criteria/employee_feedback_criteria.json#L16-L23) `<module>`; [employee_feedback_criteria.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_criteria/employee_feedback_criteria.py#L8-L9) `EmployeeFeedbackCriteria`

---

<a id="h-recruit-perf-035"></a>

### H-RECRUIT-PERF-035 · Employee Feedback Criteria: role permissions

`permission` · trigger `validate` · applies to Employee Feedback Criteria · confidence high

The Employee Feedback Criteria definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may create, delete, email, export, print, read, report, share, write.

**Evidence** [employee_feedback_criteria.json L34–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_criteria/employee_feedback_criteria.json#L34-L71) `<module>`; [employee_feedback_criteria.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_criteria/employee_feedback_criteria.py#L8-L9) `EmployeeFeedbackCriteria`

---

<a id="h-recruit-perf-036"></a>

### H-RECRUIT-PERF-036 · Employee Feedback Rating: record type and naming

`naming` · trigger `validate` · applies to Employee Feedback Rating · confidence high

Employee Feedback Rating is a child table whose rows exist only inside a parent record. Rows receive random names. Its fields are these. `rating` is a star rating. It is shown only when the parent record is not an Appraisal Template. `criteria` is a link to Employee Feedback Criteria, mandatory. `per_weightage` is a percentage, mandatory, not allowed to be negative.

**Evidence** [employee_feedback_rating.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_rating/employee_feedback_rating.json#L1-L12) `<module>`; [employee_feedback_rating.json L38–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_rating/employee_feedback_rating.json#L38-L51) `<module>`; [employee_feedback_rating.json L14–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_rating/employee_feedback_rating.json#L14-L36) `<module>`; [employee_feedback_rating.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_feedback_rating/employee_feedback_rating.py#L8-L9) `EmployeeFeedbackRating`

---

<a id="h-recruit-perf-037"></a>

### H-RECRUIT-PERF-037 · Employee Grade: record type and naming

`naming` · trigger `validate` · applies to Employee Grade · confidence high

Employee Grade is a standalone record type that is not submittable. The user types the record name. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be renamed. Records may be created by data import. Its fields are these. `default_salary_structure` is a link to Salary Structure. `default_base_pay` is a money amount in the currency held in `currency`, not allowed to be negative. It is shown only when `default_salary_structure` is filled. `currency` is a link to Currency, read-only, hidden. It is filled from `currency` of the record chosen in `default_salary_structure`.

**Evidence** [employee_grade.json L1–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grade/employee_grade.json#L1-L15) `<module>`; [employee_grade.json L41–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grade/employee_grade.json#L41-L92) `<module>`; [employee_grade.json L17–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grade/employee_grade.json#L17-L39) `<module>`; [employee_grade.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grade/employee_grade.py#L8-L9) `EmployeeGrade`

---

<a id="h-recruit-perf-038"></a>

### H-RECRUIT-PERF-038 · Employee Grade: role permissions

`permission` · trigger `validate` · applies to Employee Grade · confidence high

The Employee Grade definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may create, delete, email, export, print, read, report, share, write.

**Evidence** [employee_grade.json L50–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grade/employee_grade.json#L50-L87) `<module>`; [employee_grade.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grade/employee_grade.py#L8-L9) `EmployeeGrade`

---

<a id="h-recruit-perf-039"></a>

### H-RECRUIT-PERF-039 · Employee Grievance: record type and naming

`naming` · trigger `validate` · applies to Employee Grievance · confidence high

Employee Grievance is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is the fixed prefix HR-GRIEV- followed by the four digit year, a hyphen and a running number of 5 digits. The record is titled by `subject`. Searching also matches `subject`, `raised_by`, `grievance_against_party`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be created by data import.

**Evidence** [employee_grievance.json L1–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.json#L1-L36) `<module>`; [employee_grievance.json L204–279](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.json#L204-L279) `<module>`; [employee_grievance.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.py#L11-L12) `EmployeeGrievance`

---

<a id="h-recruit-perf-040"></a>

### H-RECRUIT-PERF-040 · Employee Grievance: fields grievance_type to cause_of_grievance

`data-model` · trigger `validate` · applies to Employee Grievance · confidence high

Field group 1 of Employee Grievance is defined as follows. `grievance_type` is a link to Grievance Type, mandatory. `date` is a date, mandatory. `status` is a choice among Open, Investigated, Resolved, Invalid, Cancelled, mandatory. Its default is Open. `description` is free text, mandatory. `cause_of_grievance` is free text. It becomes mandatory when `status` is Investigated or Resolved.

**Evidence** [employee_grievance.json L38–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.json#L38-L77) `<module>`; [employee_grievance.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.py#L11-L12) `EmployeeGrievance`

---

<a id="h-recruit-perf-041"></a>

### H-RECRUIT-PERF-041 · Employee Grievance: fields resolved_by to reports_to

`data-model` · trigger `validate` · applies to Employee Grievance · confidence high

Field group 2 of Employee Grievance is defined as follows. `resolved_by` is a link to User. It becomes mandatory when `status` is Resolved. `employee_responsible` is a link to Employee. `resolution_detail` is free text. It becomes mandatory when `status` is Resolved. `resolution_date` is a date. It becomes mandatory when `status` is Resolved. `grievance_against` is a link whose record type is taken from `grievance_against_party`, mandatory. `raised_by` is a link to Employee, mandatory. `amended_from` is a link to Employee Grievance, read-only, not carried over when the record is copied or amended. `designation` is a link to Designation, read-only. It is filled from `designation` of the record chosen in `raised_by`. `reports_to` is a link to Employee, read-only, not restricted by user permissions. It is filled from `reports_to` of the record chosen in `raised_by`.

**Evidence** [employee_grievance.json L83–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.json#L83-L151) `<module>`; [employee_grievance.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.py#L11-L12) `EmployeeGrievance`

---

<a id="h-recruit-perf-042"></a>

### H-RECRUIT-PERF-042 · Employee Grievance: fields grievance_against_party to subject

`data-model` · trigger `validate` · applies to Employee Grievance · confidence high

Field group 3 of Employee Grievance is defined as follows. `grievance_against_party` is a link to DocType, mandatory. `associated_document_type` is a link to DocType. `associated_document` is a link whose record type is taken from `associated_document_type`. `employee_name` is a short text, read-only. It is filled from `employee_name` of the record chosen in `raised_by`. `subject` is a short text, mandatory.

**Evidence** [employee_grievance.json L165–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.json#L165-L202) `<module>`; [employee_grievance.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.py#L11-L12) `EmployeeGrievance`

---

<a id="h-recruit-perf-043"></a>

### H-RECRUIT-PERF-043 · Employee Grievance: role permissions

`permission` · trigger `validate` · applies to Employee Grievance · confidence high

The Employee Grievance definition grants rights by role as follows, and lists no right that is not named here. System Manager may amend, cancel, create, delete, email, export, print, read, report, select, share, submit, write. HR Manager may amend, cancel, create, delete, email, export, print, read, report, select, share, submit, write. HR User may create, delete, email, export, print, read, report, share, write. Employee may create, delete, email, export, print, read, report, share, write.

**Evidence** [employee_grievance.json L213–270](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.json#L213-L270) `<module>`; [employee_grievance.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.py#L11-L12) `EmployeeGrievance`

---

<a id="h-recruit-perf-044"></a>

### H-RECRUIT-PERF-044 · Employee Health Insurance: record type and naming

`naming` · trigger `validate` · applies to Employee Health Insurance · confidence high

Employee Health Insurance is a standalone record type that is not submittable. The record name is the value of `health_insurance_name`. The record is titled by `health_insurance_name`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be renamed. Records may be created by data import. A short entry dialog is offered for new records. Its fields are these. `health_insurance_name` is a short text, mandatory, unique across records.

**Evidence** [employee_health_insurance.json L1–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_health_insurance/employee_health_insurance.json#L1-L14) `<module>`; [employee_health_insurance.json L25–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_health_insurance/employee_health_insurance.json#L25-L61) `<module>`; [employee_health_insurance.json L16–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_health_insurance/employee_health_insurance.json#L16-L23) `<module>`; [employee_health_insurance.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_health_insurance/employee_health_insurance.py#L8-L9) `EmployeeHealthInsurance`

---

<a id="h-recruit-perf-045"></a>

### H-RECRUIT-PERF-045 · Employee Health Insurance: role permissions

`permission` · trigger `validate` · applies to Employee Health Insurance · confidence high

The Employee Health Insurance definition grants rights by role as follows, and lists no right that is not named here. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may email, export, print, read, report, share.

**Evidence** [employee_health_insurance.json L32–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_health_insurance/employee_health_insurance.json#L32-L54) `<module>`; [employee_health_insurance.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_health_insurance/employee_health_insurance.py#L8-L9) `EmployeeHealthInsurance`

---

<a id="h-recruit-perf-046"></a>

### H-RECRUIT-PERF-046 · Employee Performance Feedback: record type and naming

`naming` · trigger `validate` · applies to Employee Performance Feedback · confidence high

Employee Performance Feedback is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is the fixed prefix HR-PF- followed by the four digit year, a hyphen and a running number of 5 digits. The record is titled by `employee_name`. Searching also matches `employee_name`, `reviewer_name`, `appraisal_cycle`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import.

**Evidence** [employee_performance_feedback.json L1–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.json#L1-L33) `<module>`; [employee_performance_feedback.json L185–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.json#L185-L252) `<module>`; [employee_performance_feedback.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L14-L15) `EmployeePerformanceFeedback`

---

<a id="h-recruit-perf-047"></a>

### H-RECRUIT-PERF-047 · Employee Performance Feedback: fields employee_name to reviewer_name

`data-model` · trigger `validate` · applies to Employee Performance Feedback · confidence high

Field group 1 of Employee Performance Feedback is defined as follows. `employee_name` is a short text, read-only. It is filled from `employee_name` of the record chosen in `employee`. `section_break_3` is a layout section. It is shown only when `employee` is filled. `total_score` is a decimal number, read-only. `feedback` is formatted text, mandatory. `added_on` is a date and time, mandatory. Its default is Now, the current date and time. `employee` is a link to Employee, mandatory. `appraisal` is a link to Appraisal, mandatory. `reviewer_designation` is a link to Designation, read-only. It is filled from `designation` of the record chosen in `reviewer`. `reviewer` is a link to Employee, mandatory, not restricted by user permissions. `reviewer_name` is a short text, read-only. It is filled from `employee_name` of the record chosen in `reviewer`.

**Evidence** [employee_performance_feedback.json L35–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.json#L35-L116) `<module>`; [employee_performance_feedback.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L14-L15) `EmployeePerformanceFeedback`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-048"></a>

### H-RECRUIT-PERF-048 · Employee Performance Feedback: fields department to company

`data-model` · trigger `validate` · applies to Employee Performance Feedback · confidence high

Field group 2 of Employee Performance Feedback is defined as follows. `department` is a link to Department, read-only. It is filled from `department` of the record chosen in `employee`. `designation` is a link to Designation, read-only. It is filled from `designation` of the record chosen in `employee`. `appraisal_cycle` is a link to Appraisal Cycle, read-only. It is filled from `appraisal_cycle` of the record chosen in `appraisal`. `feedback_ratings` is a table of Employee Feedback Rating rows. `user` is a link to User, read-only. It is filled from `user_id` of the record chosen in `reviewer`. `amended_from` is a link to Employee Performance Feedback, read-only, not carried over when the record is copied or amended. `company` is a link to Company, mandatory, read-only. It is filled from `company` of the record chosen in `employee`.

**Evidence** [employee_performance_feedback.json L122–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.json#L122-L183) `<module>`; [employee_performance_feedback.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L14-L15) `EmployeePerformanceFeedback`

---

<a id="h-recruit-perf-049"></a>

### H-RECRUIT-PERF-049 · Employee Performance Feedback: role permissions

`permission` · trigger `validate` · applies to Employee Performance Feedback · confidence high

The Employee Performance Feedback definition grants rights by role as follows, and lists no right that is not named here. System Manager may amend, cancel, create, delete, email, export, print, read, report, share, submit, write. Employee may cancel, create, email, export, print, read, report, share, submit, write. HR Manager may cancel, create, email, export, print, read, report, share, submit, write. HR User may email, export, print, read, report, share.

**Evidence** [employee_performance_feedback.json L195–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.json#L195-L246) `<module>`; [employee_performance_feedback.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.py#L14-L15) `EmployeePerformanceFeedback`

---

<a id="h-recruit-perf-050"></a>

### H-RECRUIT-PERF-050 · Employee Profile Section: record type and naming

`data-model` · trigger `validate` · applies to Employee Profile Section · confidence high

Employee Profile Section is a child table whose rows exist only inside a parent record. Records may be renamed. Its fields are these. `section_type` is a choice among Cover, Headline, Text, Tags, Photos, Links, mandatory. Its default is Text. `title` is a short text. `content` is free text.

**Evidence** [employee_profile_section.json L1–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_profile_section/employee_profile_section.json#L1-L13) `<module>`; [employee_profile_section.json L37–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_profile_section/employee_profile_section.json#L37-L53) `<module>`; [employee_profile_section.json L15–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_profile_section/employee_profile_section.json#L15-L35) `<module>`; [employee_profile_section.py L8–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_profile_section/employee_profile_section.py#L8-L23) `EmployeeProfileSection`

---

<a id="h-recruit-perf-051"></a>

### H-RECRUIT-PERF-051 · Employee Referral: record type and naming

`naming` · trigger `validate` · applies to Employee Referral · confidence high

Employee Referral is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is the fixed prefix HR-REF- followed by a running number of 4 digits. The record is titled by `full_name`. Lists are sorted by `creation` in descending order by default. Records may be created by data import.

**Evidence** [employee_referral.json L1–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.json#L1-L37) `<module>`; [employee_referral.json L206–310](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.json#L206-L310) `<module>`; [employee_referral.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L13-L14) `EmployeeReferral`

---

<a id="h-recruit-perf-052"></a>

### H-RECRUIT-PERF-052 · Employee Referral: fields first_name to department

`data-model` · trigger `validate` · applies to Employee Referral · confidence high

Field group 1 of Employee Referral is defined as follows. `first_name` is a short text, mandatory. `last_name` is a short text, mandatory. `full_name` is a short text, read-only. `contact_no` is a short text holding a phone number. `current_employer` is a short text. `date` is a date, mandatory. `status` is a choice among Pending, In Process, Accepted, Rejected, Cancelled, mandatory, read-only, not carried over when the record is copied or amended, editable after submission, protected at permission level 1. `current_job_title` is a short text. `resume` is a file attachment. `department` is a link to Department, read-only. The definition says to fill it from `department` of a record chosen in `employee`, but the document type has no `employee` field, so that setting never fills it.

**Open questions**

- How `department` of a referral gets a value: the field is read-only and its fetch source field does not exist.

**Evidence** [employee_referral.json L39–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.json#L39-L115) `<module>`; [employee_referral.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L13-L14) `EmployeeReferral`

---

<a id="h-recruit-perf-053"></a>

### H-RECRUIT-PERF-053 · Employee Referral: fields work_references to referral_payment_status

`data-model` · trigger `validate` · applies to Employee Referral · confidence high

Field group 2 of Employee Referral is defined as follows. `work_references` is formatted text. `amended_from` is a link to Employee Referral, read-only, not carried over when the record is copied or amended. `for_designation` is a link to Designation, mandatory. `email` is a short text holding an email address, mandatory. `is_applicable_for_referral_bonus` is a yes or no flag. Its default is ticked. `qualification_reason` is formatted text. `referrer` is a link to Employee, mandatory. `referrer_name` is a short text, read-only. It is filled from `employee_name` of the record chosen in `referrer`. `resume_link` is a short text. `referral_payment_status` is a choice among blank, Unpaid, Paid, read-only.

**Evidence** [employee_referral.json L121–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.json#L121-L195) `<module>`; [employee_referral.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L13-L14) `EmployeeReferral`

---

<a id="h-recruit-perf-054"></a>

### H-RECRUIT-PERF-054 · Employee Referral: role permissions

`permission` · trigger `validate` · applies to Employee Referral · confidence high

The Employee Referral definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. Employee may amend, create, email, export, print, read, report, share, submit, write. HR Manager may amend, create, delete, email, export, print, read, report, share, submit, write. HR User may amend, create, delete, email, export, print, read, report, share, submit, write. HR Manager (only for fields at permission level 1) may delete, email, export, print, read, report, share, write. HR User (only for fields at permission level 1) may delete, email, export, print, read, report, share, write. Employee (only for fields at permission level 1) may email, export, print, read, report, share.

**Evidence** [employee_referral.json L215–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.json#L215-L303) `<module>`; [employee_referral.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.py#L13-L14) `EmployeeReferral`

---

<a id="h-recruit-perf-055"></a>

### H-RECRUIT-PERF-055 · Employee Training: record type and naming

`data-model` · trigger `validate` · applies to Employee Training · confidence high

Employee Training is a child table whose rows exist only inside a parent record. Changes to values are recorded in a version history. Its fields are these. `training` is a link to Training Event. `training_date` is a date. It is filled from `end_time` of the record chosen in `training`.

**Evidence** [employee_training.json L1–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_training/employee_training.json#L1-L10) `<module>`; [employee_training.json L27–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_training/employee_training.json#L27-L40) `<module>`; [employee_training.json L12–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_training/employee_training.json#L12-L25) `<module>`; [employee_training.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_training/employee_training.py#L9-L10) `EmployeeTraining`

---

<a id="h-recruit-perf-056"></a>

### H-RECRUIT-PERF-056 · Employment Type: record type and naming

`naming` · trigger `validate` · applies to Employment Type · confidence high

Employment Type is a standalone record type that is not submittable. The record name is the value of `employee_type_name`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import. A short entry dialog is offered for new records. Record names are translatable. Its fields are these. `employee_type_name` is a short text, mandatory, unique across records. Records appear in the global search.

**Evidence** [employment_type.json L1–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employment_type/employment_type.json#L1-L13) `<module>`; [employment_type.json L26–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employment_type/employment_type.json#L26-L67) `<module>`; [employment_type.json L15–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employment_type/employment_type.json#L15-L24) `<module>`; [employment_type.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employment_type/employment_type.py#L8-L9) `EmploymentType`; [employment_type.json L62–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employment_type/employment_type.json#L62-L62) `<module>`

---

<a id="h-recruit-perf-057"></a>

### H-RECRUIT-PERF-057 · Employment Type: role permissions

`permission` · trigger `validate` · applies to Employment Type · confidence high

The Employment Type definition grants rights by role as follows, and lists no right that is not named here. HR User may create, delete, email, print, read, report, share, write. HR Manager may create, delete, email, export, import, print, read, report, share, write.

**Evidence** [employment_type.json L35–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employment_type/employment_type.json#L35-L60) `<module>`; [employment_type.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employment_type/employment_type.py#L8-L9) `EmploymentType`

---

<a id="h-recruit-perf-058"></a>

### H-RECRUIT-PERF-058 · Expected Skill Set: record type and naming

`data-model` · trigger `validate` · applies to Expected Skill Set · confidence high

Expected Skill Set is a child table whose rows exist only inside a parent record. Changes to values are recorded in a version history. Its fields are these. `skill` is a link to Skill, mandatory. `description` is free text. It is filled from `description` of the record chosen in `skill`.

**Evidence** [expected_skill_set.json L1–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expected_skill_set/expected_skill_set.json#L1-L10) `<module>`; [expected_skill_set.json L28–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expected_skill_set/expected_skill_set.json#L28-L41) `<module>`; [expected_skill_set.json L12–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expected_skill_set/expected_skill_set.json#L12-L26) `<module>`; [expected_skill_set.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expected_skill_set/expected_skill_set.py#L9-L10) `ExpectedSkillSet`

---

<a id="h-recruit-perf-059"></a>

### H-RECRUIT-PERF-059 · Goal: record type and naming

`naming` · trigger `validate` · applies to Goal · confidence high

Goal is a record type arranged as a tree that is not submittable. The parent of a node is held in `parent_goal`. The record name is the fixed prefix HR-GOAL- followed by the four digit year, a hyphen and a running number of 4 digits. The record is titled by `goal_name`. Searching also matches `employee`, `goal_name`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be renamed. A preview popup is offered for the record, and links to it show its title.

**Evidence** [goal.json L1–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.json#L1-L34) `<module>`; [goal.json L216–286](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.json#L216-L286) `<module>`; [goal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L16-L17) `Goal`; [goal.json L278–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.json#L278-L278) `<module>`; [goal.json L279–279](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.json#L279-L279) `<module>`

---

<a id="h-recruit-perf-060"></a>

### H-RECRUIT-PERF-060 · Goal: fields employee to status

`data-model` · trigger `validate` · applies to Goal · confidence high

Field group 1 of Goal is defined as follows. `employee` is a link to Employee, mandatory, fixed once it has been set. `start_date` is a date, mandatory. It is filled from `start_date` of the record chosen in `appraisal_cycle`, only while it is still empty. It is shown only when `employee` is filled. `progress` is a percentage, not allowed to be negative. It becomes read-only when `is_group` is ticked or `status` is Closed. `status` is a choice among blank, Pending, In Progress, Completed, Archived, Closed, read-only. Its default is Pending.

**Evidence** [goal.json L36–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.json#L36-L78) `<module>`; [goal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L16-L17) `Goal`

---

<a id="h-recruit-perf-061"></a>

### H-RECRUIT-PERF-061 · Goal: fields description to employee_name

`data-model` · trigger `validate` · applies to Goal · confidence high

Field group 2 of Goal is defined as follows. `description` is formatted text. `lft` is a whole number, read-only, hidden, not carried over when the record is copied or amended. `rgt` is a whole number, read-only, hidden, not carried over when the record is copied or amended. `is_group` is a yes or no flag, fixed once it has been set. Its default is unticked. `old_parent` is a link to Goal, hidden. `parent_goal` is a link to Goal. It is shown only when `employee` is filled. `kra` is a link to KRA. It is filled from `kra` of the record chosen in `parent_goal`. It is shown only when `employee` is filled. It becomes mandatory when there is no `parent_goal` and `appraisal_cycle` is filled. It becomes read-only when `parent_goal` is filled. `appraisal_cycle` is a link to Appraisal Cycle, fixed once it has been set. It is filled from `appraisal_cycle` of the record chosen in `parent_goal`. It is shown only when `employee` is filled. It becomes read-only when `parent_goal` is filled. `employee_name` is a short text, read-only. It is filled from `employee_name` of the record chosen in `employee`.

**Evidence** [goal.json L86–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.json#L86-L163) `<module>`; [goal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L16-L17) `Goal`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-062"></a>

### H-RECRUIT-PERF-062 · Goal: fields user to company

`data-model` · trigger `validate` · applies to Goal · confidence high

Field group 3 of Goal is defined as follows. `user` is a short text, read-only. It is filled from `user_id` of the record chosen in `employee`. `end_date` is a date. It is filled from `end_date` of the record chosen in `appraisal_cycle`, only while it is still empty. It is shown only when `employee` is filled. `goal_name` is a short text, mandatory. `company` is a link to Company, read-only. It is filled from `company` of the record chosen in `employee`.

**Evidence** [goal.json L164–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.json#L164-L214) `<module>`; [goal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L16-L17) `Goal`

---

<a id="h-recruit-perf-063"></a>

### H-RECRUIT-PERF-063 · Goal: role permissions

`permission` · trigger `validate` · applies to Goal · confidence high

The Goal definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR User may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. Employee may create, delete, email, export, print, read, report, share, write.

**Evidence** [goal.json L227–276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.json#L227-L276) `<module>`; [goal.py L16–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.py#L16-L17) `Goal`

---

<a id="h-recruit-perf-064"></a>

### H-RECRUIT-PERF-064 · Grievance Type: record type and naming

`naming` · trigger `validate` · applies to Grievance Type · confidence high

Grievance Type is a standalone record type that is not submittable. The user types the record name. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import. A short entry dialog is offered for new records. Its fields are these. `description` is free text.

**Evidence** [grievance_type.json L1–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/grievance_type/grievance_type.json#L1-L13) `<module>`; [grievance_type.json L25–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/grievance_type/grievance_type.json#L25-L85) `<module>`; [grievance_type.json L19–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/grievance_type/grievance_type.json#L19-L23) `<module>`; [grievance_type.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/grievance_type/grievance_type.py#L8-L9) `GrievanceType`

---

<a id="h-recruit-perf-065"></a>

### H-RECRUIT-PERF-065 · Grievance Type: role permissions

`permission` · trigger `validate` · applies to Grievance Type · confidence high

The Grievance Type definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may create, delete, email, export, print, read, report, share, write. Employee may email, export, print, read, report, share.

**Evidence** [grievance_type.json L34–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/grievance_type/grievance_type.json#L34-L80) `<module>`; [grievance_type.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/grievance_type/grievance_type.py#L8-L9) `GrievanceType`

---

<a id="h-recruit-perf-066"></a>

### H-RECRUIT-PERF-066 · HR Settings: record type and naming

`data-model` · trigger `validate` · applies to HR Settings · confidence high

HR Settings is a single settings record. Lists are sorted by `creation` in ascending order by default. Changes to values are recorded in a version history.

**Evidence** [hr_settings.json L1–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L1-L65) `<module>`; [hr_settings.json L398–444](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L398-L444) `<module>`; [hr_settings.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L15-L16) `HRSettings`

---

<a id="h-recruit-perf-067"></a>

### H-RECRUIT-PERF-067 · HR Settings: fields retirement_age to leave_approval_notification_template

`data-model` · trigger `validate` · applies to HR Settings · confidence high

Field group 1 of HR Settings is defined as follows. `retirement_age` is a whole number, not allowed to be negative. `emp_created_by` is a choice among Naming Series, Employee Number, Full Name. Its default is Naming Series. `expense_approver_mandatory_in_expense_claim` is a yes or no flag. Its default is unticked. `leave_approver_mandatory_in_leave_application` is a yes or no flag. Its default is unticked. `show_leaves_of_all_department_members_in_calendar` is a yes or no flag. Its default is unticked. `auto_leave_encashment` is a yes or no flag. Its default is unticked. `role_allowed_to_create_backdated_leave_application` is a link to Role. It is shown only when `restrict_backdated_leave_application` is ticked. It becomes mandatory when `restrict_backdated_leave_application` is ticked. `send_leave_notification` is a yes or no flag. Its default is ticked. `leave_approval_notification_template` is a link to Email Template. It is shown only when `send_leave_notification` is ticked. It becomes mandatory when `send_leave_notification` is ticked.

**Evidence** [hr_settings.json L67–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L67-L130) `<module>`; [hr_settings.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L15-L16) `HRSettings`

---

<a id="h-recruit-perf-068"></a>

### H-RECRUIT-PERF-068 · HR Settings: fields leave_status_notification_template to remind_before

`data-model` · trigger `validate` · applies to HR Settings · confidence high

Field group 2 of HR Settings is defined as follows. `leave_status_notification_template` is a link to Email Template. It is shown only when `send_leave_notification` is ticked. It becomes mandatory when `send_leave_notification` is ticked. `standard_working_hours` is a decimal number, not allowed to be negative. `remind_before` is a time of day. Its default is 00:15:00. It is shown only when `send_interview_reminder` is ticked.

**Evidence** [hr_settings.json L131–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L131-L151) `<module>`; [hr_settings.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L15-L16) `HRSettings`

---

<a id="h-recruit-perf-069"></a>

### H-RECRUIT-PERF-069 · HR Settings: fields send_holiday_reminders to restrict_backdated_leave_application

`data-model` · trigger `validate` · applies to HR Settings · confidence high

Field group 3 of HR Settings is defined as follows. `send_holiday_reminders` is a yes or no flag. Its default is ticked. `send_work_anniversary_reminders` is a yes or no flag. Its default is ticked. `frequency` is a choice among Weekly, Monthly. Its default is Weekly. It is shown only when `send_holiday_reminders` is ticked. It becomes mandatory when `send_holiday_reminders` is ticked. `send_birthday_reminders` is a yes or no flag. Its default is ticked. `send_interview_reminder` is a yes or no flag. Its default is unticked. `send_interview_feedback_reminder` is a yes or no flag. Its default is unticked. `feedback_reminder_notification_template` is a link to Email Template. It is shown only when `send_interview_feedback_reminder` is ticked. It becomes mandatory when `send_interview_feedback_reminder` is ticked. `interview_reminder_template` is a link to Email Template. It is shown only when `send_interview_reminder` is ticked. It becomes mandatory when `send_interview_reminder` is ticked. `restrict_backdated_leave_application` is a yes or no flag. Its default is unticked.

**Evidence** [hr_settings.json L157–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L157-L225) `<module>`; [hr_settings.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L15-L16) `HRSettings`

---

<a id="h-recruit-perf-070"></a>

### H-RECRUIT-PERF-070 · HR Settings: fields check_vacancies to allow_geolocation_tracking

`data-model` · trigger `validate` · applies to HR Settings · confidence high

Field group 4 of HR Settings is defined as follows. `check_vacancies` is a yes or no flag. Its default is unticked. `exit_questionnaire_web_form` is a link to Web Form. `exit_questionnaire_notification_template` is a link to Email Template. `sender` is a link to Email Account. `sender_email` is a short text, read-only. It is filled from `email_id` of the record chosen in `sender`, only while it is still empty. It is shown only when `sender` is filled. `hiring_sender` is a link to Email Account. `hiring_sender_email` is a short text, read-only. It is filled from `email_id` of the record chosen in `hiring_sender`, only while it is still empty. It is shown only when `hiring_sender` is filled. `allow_multiple_shift_assignments` is a yes or no flag. Its default is unticked. `allow_employee_checkin_from_mobile_app` is a yes or no flag. Its default is ticked. `allow_geolocation_tracking` is a yes or no flag. Its default is unticked.

**Evidence** [hr_settings.json L226–300](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L226-L300) `<module>`; [hr_settings.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L15-L16) `HRSettings`

---

<a id="h-recruit-perf-071"></a>

### H-RECRUIT-PERF-071 · HR Settings: fields unlink_payment_on_cancellation_of_employee_advance to show_org_chart_to_all_employees

`data-model` · trigger `validate` · applies to HR Settings · confidence high

Field group 5 of HR Settings is defined as follows. `unlink_payment_on_cancellation_of_employee_advance` is a yes or no flag. Its default is unticked. `enable_multi_currency_expense_claim` is a yes or no flag. Its default is unticked. It allows expense claims in a currency other than the company currency. `prevent_self_leave_approval` is a yes or no flag. Its default is unticked. `prevent_self_expense_approval` is a yes or no flag. Its default is unticked. `show_org_chart_to_all_employees` is a yes or no flag. Its default is ticked. When it is off, only users who can read all employees see the organisation chart.

**Evidence** [hr_settings.json L306–330](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L306-L330) `<module>`; [hr_settings.json L390–396](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L390-L396) `<module>`; [hr_settings.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L15-L16) `HRSettings`

---

<a id="h-recruit-perf-072"></a>

### H-RECRUIT-PERF-072 · HR Settings: role permissions

`permission` · trigger `validate` · applies to HR Settings · confidence high

The HR Settings definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, email, print, read, share, write. HR Manager may email, print, read, share, write. HR User may email, print, read, share. Employee may read.

**Evidence** [hr_settings.json L408–437](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L408-L437) `<module>`; [hr_settings.py L15–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.py#L15-L16) `HRSettings`

---

<a id="h-recruit-perf-073"></a>

### H-RECRUIT-PERF-073 · HR Telemetry Milestone: record type and naming

`naming` · trigger `validate` · applies to HR Telemetry Milestone · confidence high

HR Telemetry Milestone is a standalone record type that is not submittable. The record name is the value of `event`. Lists are sorted by `creation` in descending order by default. Users are not offered a way to create records by hand. Its fields are these. `event` is a short text, mandatory, unique across records. The record name is the event name, so the primary key lets only one of several concurrent transactions claim a milestone.

**Evidence** [hr_telemetry_milestone.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_telemetry_milestone/hr_telemetry_milestone.json#L1-L12) `<module>`; [hr_telemetry_milestone.json L23–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_telemetry_milestone/hr_telemetry_milestone.json#L23-L50) `<module>`; [hr_telemetry_milestone.json L14–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_telemetry_milestone/hr_telemetry_milestone.json#L14-L21) `<module>`; [hr_telemetry_milestone.py L7–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_telemetry_milestone/hr_telemetry_milestone.py#L7-L8) `HRTelemetryMilestone`

---

<a id="h-recruit-perf-074"></a>

### H-RECRUIT-PERF-074 · HR Telemetry Milestone: role permissions

`permission` · trigger `validate` · applies to HR Telemetry Milestone · confidence high

The HR Telemetry Milestone definition grants rights by role as follows, and lists no right that is not named here. System Manager may email, export, print, read, report, share.

**Evidence** [hr_telemetry_milestone.json L33–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_telemetry_milestone/hr_telemetry_milestone.json#L33-L43) `<module>`; [hr_telemetry_milestone.py L7–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_telemetry_milestone/hr_telemetry_milestone.py#L7-L8) `HRTelemetryMilestone`

---

<a id="h-recruit-perf-075"></a>

### H-RECRUIT-PERF-075 · Interest: record type and naming

`naming` · trigger `validate` · applies to Interest · confidence high

Interest is a standalone record type that is not submittable. The record name is the value of `interest`. Lists are sorted by `creation` in descending order by default. Records may be created by data import. A short entry dialog is offered for new records. Its fields are these. `interest` is a short text, mandatory, unique across records.

**Evidence** [interest.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interest/interest.json#L1-L12) `<module>`; [interest.json L23–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interest/interest.json#L23-L81) `<module>`; [interest.json L14–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interest/interest.json#L14-L21) `<module>`; [interest.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interest/interest.py#L8-L9) `Interest`

---

<a id="h-recruit-perf-076"></a>

### H-RECRUIT-PERF-076 · Interest: role permissions

`permission` · trigger `validate` · applies to Interest · confidence high

The Interest definition grants rights by role as follows, and lists no right that is not named here. Academics User may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may create, delete, email, export, print, read, report, share, write. Employee may email, export, print, read, report, share.

**Evidence** [interest.json L30–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interest/interest.json#L30-L76) `<module>`; [interest.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interest/interest.py#L8-L9) `Interest`

---

<a id="h-recruit-perf-077"></a>

### H-RECRUIT-PERF-077 · Interview: record type and naming

`naming` · trigger `validate` · applies to Interview · confidence high

Interview is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is the fixed prefix HR-INT- followed by the four digit year, a hyphen and a running number of 4 digits. The record is titled by `job_applicant`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be created by data import. The form lists related Interview Feedback records through `interview`.

**Evidence** [interview.json L1–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.json#L1-L34) `<module>`; [interview.json L196–276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.json#L196-L276) `<module>`; [interview.py L14–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L14-L44) `DuplicateInterviewRoundError`

---

<a id="h-recruit-perf-078"></a>

### H-RECRUIT-PERF-078 · Interview: fields job_applicant to expected_average_rating

`data-model` · trigger `validate` · applies to Interview · confidence high

Field group 1 of Interview is defined as follows. `job_applicant` is a link to Job Applicant, mandatory. `job_opening` is a link to Job Opening, read-only. It is filled from `job_title` of the record chosen in `job_applicant`. `status` is a choice among Pending, Under Review, Cleared, Rejected, Cancelled, mandatory. Its default is Pending. `average_rating` is a star rating, read-only, editable after submission. `interview_summary` is free text, editable after submission. `resume_link` is a short text. It is filled from `resume_link` of the record chosen in `job_applicant`, only while it is still empty. `expected_average_rating` is a star rating, read-only. It is filled from `expected_average_rating` of the record chosen in `interview_type`.

**Evidence** [interview.json L36–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.json#L36-L103) `<module>`; [interview.py L14–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L14-L44) `DuplicateInterviewRoundError`

---

<a id="h-recruit-perf-079"></a>

### H-RECRUIT-PERF-079 · Interview: fields designation to interview_type

`data-model` · trigger `validate` · applies to Interview · confidence high

Field group 2 of Interview is defined as follows. `designation` is a link to Designation, read-only. It is filled from `designation` of the record chosen in `interview_type`. `amended_from` is a link to Interview, read-only, not carried over when the record is copied or amended. `scheduled_on` is a date, mandatory, fixed once it has been set. `reminded` is a yes or no flag, hidden. Its default is unticked. `from_time` is a time of day, mandatory, fixed once it has been set. `to_time` is a time of day, mandatory, fixed once it has been set. `feedback_html` is a display area with no stored value. `interview_details` is a table of Interview Detail rows, editable after submission. `interview_type` is a link to Interview Type, mandatory.

**Evidence** [interview.json L114–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.json#L114-L194) `<module>`; [interview.py L14–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L14-L44) `DuplicateInterviewRoundError`

---

<a id="h-recruit-perf-080"></a>

### H-RECRUIT-PERF-080 · Interview: role permissions

`permission` · trigger `validate` · applies to Interview · confidence high

The Interview definition grants rights by role as follows, and lists no right that is not named here. System Manager may cancel, create, delete, email, export, print, read, report, share, submit, write. HR Manager may cancel, create, delete, email, export, print, read, report, share, submit, write. Interviewer may cancel, create, delete, email, export, print, read, report, share, submit, write. HR User may cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [interview.json L211–268](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.json#L211-L268) `<module>`; [interview.py L14–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.py#L14-L44) `DuplicateInterviewRoundError`

---

<a id="h-recruit-perf-081"></a>

### H-RECRUIT-PERF-081 · Interview Detail: record type and naming

`data-model` · trigger `validate` · applies to Interview Detail · confidence high

Interview Detail is a child table whose rows exist only inside a parent record. Changes to values are recorded in a version history. Its fields are these. `interviewer` is a link to User.

**Evidence** [interview_detail.json L1–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_detail/interview_detail.json#L1-L9) `<module>`; [interview_detail.json L19–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_detail/interview_detail.json#L19-L32) `<module>`; [interview_detail.json L11–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_detail/interview_detail.json#L11-L17) `<module>`; [interview_detail.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_detail/interview_detail.py#L8-L9) `InterviewDetail`

---

<a id="h-recruit-perf-082"></a>

### H-RECRUIT-PERF-082 · Interview Feedback: record type and naming

`naming` · trigger `validate` · applies to Interview Feedback · confidence high

Interview Feedback is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is the fixed prefix HR-INT-FEED- followed by a running number of 4 digits. The record is titled by `interviewer`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be created by data import. A short entry dialog is offered for new records.

**Evidence** [interview_feedback.json L1–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.json#L1-L24) `<module>`; [interview_feedback.json L125–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.json#L125-L177) `<module>`; [interview_feedback.py L12–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L12-L32) `InterviewFeedback`

---

<a id="h-recruit-perf-083"></a>

### H-RECRUIT-PERF-083 · Interview Feedback: fields interview to interview_type

`data-model` · trigger `validate` · applies to Interview Feedback · confidence high

Field group 1 of Interview Feedback is defined as follows. `interview` is a link to Interview, mandatory. `interviewer` is a link to User, mandatory. `skill_assessment` is a table of Skill Assessment rows, mandatory. `average_rating` is a star rating, read-only. `amended_from` is a link to Interview Feedback, read-only, not carried over when the record is copied or amended. `feedback` is free text. `result` is a choice among blank, Cleared, Rejected, mandatory. `job_applicant` is a link to Job Applicant, read-only. It is filled from `job_applicant` of the record chosen in `interview`. `interview_type` is a link to Interview Type, mandatory, read-only. It is filled from `interview_type` of the record chosen in `interview`.

**Evidence** [interview_feedback.json L26–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.json#L26-L123) `<module>`; [interview_feedback.py L12–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L12-L32) `InterviewFeedback`

---

<a id="h-recruit-perf-084"></a>

### H-RECRUIT-PERF-084 · Interview Feedback: role permissions

`permission` · trigger `validate` · applies to Interview Feedback · confidence high

The Interview Feedback definition grants rights by role as follows, and lists no right that is not named here. HR Manager may email, export, print, read, report, share. Interviewer may cancel, create, delete, email, export, print, read, report, share, submit, write. HR User may email, export, print, read, report, share.

**Evidence** [interview_feedback.json L135–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.json#L135-L168) `<module>`; [interview_feedback.py L12–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.py#L12-L32) `InterviewFeedback`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-085"></a>

### H-RECRUIT-PERF-085 · Interview Type: record type and naming

`naming` · trigger `validate` · applies to Interview Type · confidence high

Interview Type is a standalone record type that is not submittable. The record name is the value of `interview_type_name`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be renamed. Records may be created by data import.

**Evidence** [interview_type.json L1–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.json#L1-L21) `<module>`; [interview_type.json L71–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.json#L71-L125) `<module>`; [interview_type.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.py#L11-L12) `InterviewType`

---

<a id="h-recruit-perf-086"></a>

### H-RECRUIT-PERF-086 · Interview Type: fields designation to interview_type_name

`data-model` · trigger `validate` · applies to Interview Type · confidence high

Field group 1 of Interview Type is defined as follows. `designation` is a link to Designation. `expected_skill_set` is a table of Expected Skill Set rows, mandatory. `expected_average_rating` is a star rating. `interviewers` is a multiple selection stored as Interviewer rows. `description` is free text. `interview_type_name` is a short text, unique across records.

**Evidence** [interview_type.json L23–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.json#L23-L69) `<module>`; [interview_type.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.py#L11-L12) `InterviewType`

---

<a id="h-recruit-perf-087"></a>

### H-RECRUIT-PERF-087 · Interview Type: role permissions

`permission` · trigger `validate` · applies to Interview Type · confidence high

The Interview Type definition grants rights by role as follows, and lists no right that is not named here. HR User may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. Interviewer may create, delete, email, export, print, read, report, select, share, write.

**Evidence** [interview_type.json L80–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.json#L80-L118) `<module>`; [interview_type.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.py#L11-L12) `InterviewType`

---

<a id="h-recruit-perf-088"></a>

### H-RECRUIT-PERF-088 · Interviewer: record type and naming

`data-model` · trigger `validate` · applies to Interviewer · confidence high

Interviewer is a child table whose rows exist only inside a parent record. Changes to values are recorded in a version history. Its fields are these. `user` is a link to User.

**Evidence** [interviewer.json L1–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interviewer/interviewer.json#L1-L9) `<module>`; [interviewer.json L19–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interviewer/interviewer.json#L19-L32) `<module>`; [interviewer.json L11–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interviewer/interviewer.json#L11-L17) `<module>`; [interviewer.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interviewer/interviewer.py#L9-L10) `Interviewer`

---

<a id="h-recruit-perf-089"></a>

### H-RECRUIT-PERF-089 · Job Applicant: record type and naming

`naming` · trigger `validate` · applies to Job Applicant · confidence high

Job Applicant is a standalone record type that is not submittable. The record name is the fixed prefix HR-APP- followed by the four digit year, a hyphen and a running number of 5 digits. The record is titled by `applicant_name`. Searching also matches `applicant_name`, `email_id`, `job_title`, `phone_number`. Lists are sorted by `creation` in ascending order by default. Records may be renamed. Records may be created by data import. Incoming email can create or append to records, with the sender taken as `email_id` and the subject as `notes`.

**Evidence** [job_applicant.json L1–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.json#L1-L42) `<module>`; [job_applicant.json L216–271](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.json#L216-L271) `<module>`; [job_applicant.py L19–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L19-L50) `DuplicationError`

---

<a id="h-recruit-perf-090"></a>

### H-RECRUIT-PERF-090 · Job Applicant: fields applicant_name to source_name

`data-model` · trigger `validate` · applies to Job Applicant · confidence high

Field group 1 of Job Applicant is defined as follows. `applicant_name` is a short text, mandatory. `email_id` is a short text holding an email address, mandatory. `status` is a choice among Open, Replied, Shortlisted, Rejected, Hold, Accepted, mandatory. `job_title` is a link to Job Opening. `source` is a link to Job Applicant Source. `source_name` is a link to Employee. It is shown only when `source` is Employee Referral.

**Evidence** [job_applicant.json L44–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.json#L44-L94) `<module>`; [job_applicant.py L19–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L19-L50) `DuplicationError`

---

<a id="h-recruit-perf-091"></a>

### H-RECRUIT-PERF-091 · Job Applicant: fields cover_letter to upper_range

`data-model` · trigger `validate` · applies to Job Applicant · confidence high

Field group 2 of Job Applicant is defined as follows. `cover_letter` is free text. `resume_attachment` is a file attachment. `notes` is a short text, read-only. `phone_number` is a short text holding a phone number. `country` is a link to Country. `resume_link` is a short text. `applicant_rating` is a star rating. `lower_range` is a money amount in the currency held in `currency`, not allowed to be negative. It is kept with a precision of 0 decimals. `upper_range` is a money amount in the currency held in `currency`, not allowed to be negative. It is kept with a precision of 0 decimals.

**Evidence** [job_applicant.json L100–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.json#L100-L154) `<module>`; [job_applicant.py L19–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L19-L50) `DuplicationError`

---

<a id="h-recruit-perf-092"></a>

### H-RECRUIT-PERF-092 · Job Applicant: fields currency to open_resume_button

`data-model` · trigger `validate` · applies to Job Applicant · confidence high

Field group 3 of Job Applicant is defined as follows. `currency` is a link to Currency. `employee_referral` is a link to Employee Referral, read-only. `designation` is a link to Designation. It is filled from `designation` of the record chosen in `job_title`, only while it is still empty. `resume_preview_html` is a display area with no stored value, hidden. `open_resume_button` is a button, hidden.

**Evidence** [job_applicant.json L159–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.json#L159-L171) `<module>`; [job_applicant.json L186–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.json#L186-L214) `<module>`; [job_applicant.py L19–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L19-L50) `DuplicationError`

---

<a id="h-recruit-perf-093"></a>

### H-RECRUIT-PERF-093 · Job Applicant: role permissions

`permission` · trigger `validate` · applies to Job Applicant · confidence high

The Job Applicant definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR User may create, email, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write.

**Evidence** [job_applicant.json L226–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.json#L226-L261) `<module>`; [job_applicant.py L19–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.py#L19-L50) `DuplicationError`

---

<a id="h-recruit-perf-094"></a>

### H-RECRUIT-PERF-094 · Job Applicant Source: record type and naming

`naming` · trigger `validate` · applies to Job Applicant Source · confidence high

Job Applicant Source is a standalone record type that is not submittable. The record name is the value of `source_name`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import. A short entry dialog is offered for new records. Its fields are these. `source_name` is a short text, mandatory, unique across records. `details` is formatted text.

**Evidence** [job_applicant_source.json L1–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant_source/job_applicant_source.json#L1-L13) `<module>`; [job_applicant_source.json L29–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant_source/job_applicant_source.json#L29-L71) `<module>`; [job_applicant_source.json L15–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant_source/job_applicant_source.json#L15-L27) `<module>`; [job_applicant_source.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant_source/job_applicant_source.py#L8-L9) `JobApplicantSource`

---

<a id="h-recruit-perf-095"></a>

### H-RECRUIT-PERF-095 · Job Applicant Source: role permissions

`permission` · trigger `validate` · applies to Job Applicant Source · confidence high

The Job Applicant Source definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, read, report, share, write. HR User may create, read, write. HR Manager may create, delete, email, export, print, read, report, share, write.

**Evidence** [job_applicant_source.json L36–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant_source/job_applicant_source.json#L36-L64) `<module>`; [job_applicant_source.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant_source/job_applicant_source.py#L8-L9) `JobApplicantSource`

---

<a id="h-recruit-perf-096"></a>

### H-RECRUIT-PERF-096 · Job Offer: record type and naming

`naming` · trigger `validate` · applies to Job Offer · confidence high

Job Offer is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is the fixed prefix HR-OFF- followed by the four digit year, a hyphen and a running number of 5 digits. The record is titled by `applicant_name`. Lists are sorted by `creation` in descending order by default. Records may be created by data import. Records appear in the global search.

**Evidence** [job_offer.json L1–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L1-L73) `<module>`; [job_offer.json L480–538](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L480-L538) `<module>`; [job_offer.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L26-L27) `JobOffer`; [job_offer.json L532–532](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L532-L532) `<module>`

---

<a id="h-recruit-perf-097"></a>

### H-RECRUIT-PERF-097 · Job Offer: fields job_applicant to offer_valid_till

`data-model` · trigger `validate` · applies to Job Offer · confidence high

Field group 1 of Job Offer is defined as follows. `job_applicant` is a link to Job Applicant. It is shown only when `job_applicant` is filled. The choices are limited to records where `status` differs from Rejected. `applicant_name` is a short text, mandatory. It is filled from `applicant_name` of the record chosen in `job_applicant`. `applicant_email` is a short text holding an email address, mandatory. It is filled from `email_id` of the record chosen in `job_applicant`. `company` is a link to Company, mandatory, pre-filled with the value the user chose last. `status` is a choice among Draft, Ready to Send, Awaiting Response, Accepted, Rejected, Cancelled, not carried over when the record is copied or amended, editable after submission. Its default is Draft. It becomes read-only when the record is still a draft. `offer_date` is a date, mandatory. `offer_valid_till` is a date.

**Evidence** [job_offer.json L80–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L80-L143) `<module>`; [job_offer.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L26-L27) `JobOffer`

---

<a id="h-recruit-perf-098"></a>

### H-RECRUIT-PERF-098 · Job Offer: fields designation to date_of_joining

`data-model` · trigger `validate` · applies to Job Offer · confidence high

Field group 2 of Job Offer is defined as follows. `designation` is a link to Designation, mandatory. It is filled from `designation` of the record chosen in `job_applicant`, only while it is still empty. `department` is a link to Department. `grade` is a link to Employee Grade. `employment_type` is a link to Employment Type. `branch` is a link to Branch. `reports_to` is a link to Employee. `date_of_joining` is a date.

**Evidence** [job_offer.json L149–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L149-L201) `<module>`; [job_offer.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L26-L27) `JobOffer`

---

<a id="h-recruit-perf-099"></a>

### H-RECRUIT-PERF-099 · Job Offer: fields salary_structure to total_public_holidays

`data-model` · trigger `validate` · applies to Job Offer · confidence high

Field group 3 of Job Offer is defined as follows. `salary_structure` is a link to Salary Structure. It is filled from `default_salary_structure` of the record chosen in `grade`, only while it is still empty. `currency` is a link to Currency, read-only. It is filled from `currency` of the record chosen in `salary_structure`. It is shown only when `salary_structure` is filled. `calculate_component_amount_from` is a choice among blank, Base and Variable, CTC. It is shown only when `salary_structure` is filled. It becomes mandatory when `salary_structure` is filled. `base` is a money amount in the currency held in `currency`. Its default is 0. It is filled from `default_base_pay` of the record chosen in `grade`, only while it is still empty. It is shown only when `salary_structure` is filled. It becomes mandatory when `salary_structure` is filled and `calculate_component_amount_from` is Base and Variable. It becomes read-only when `calculate_component_amount_from` is anything other than Base and Variable. `variable` is a money amount in the currency held in `currency`. Its default is 0. It is shown only when `salary_structure` is filled. It becomes read-only when `calculate_component_amount_from` is blank. `ctc` is a money amount in the currency held in `currency`. Its default is 0. It becomes mandatory when `salary_structure` is filled and `calculate_component_amount_from` is CTC. It becomes read-only when `salary_structure` is filled and `calculate_component_amount_from` is not CTC. `gross` is a money amount in the currency held in `currency`, read-only, hidden. It holds the gross earnings of one payroll cycle before deductions and is kept as a field because statutory wage ceilings are computed from it. `ctc_breakup` is a table of Job Offer Component rows. It is shown only when `salary_structure` is filled. `weekly_off_days` is a short text. The expected content is a comma separated list of weekday names. `total_public_holidays` is a whole number, not allowed to be negative. It counts the holidays of a year other than weekly offs.

**Evidence** [job_offer.json L212–309](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L212-L309) `<module>`; [job_offer.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L26-L27) `JobOffer`

---

<a id="h-recruit-perf-100"></a>

### H-RECRUIT-PERF-100 · Job Offer: fields leave_allocations to offer_terms

`data-model` · trigger `validate` · applies to Job Offer · confidence high

Field group 4 of Job Offer is defined as follows. `leave_allocations` is a table of Leave Policy Detail rows, read-only. It is shown only when `leave_policy` is filled. `leave_policy` is a link to Leave Policy. `holiday_list` is a link to Holiday List. `probation_period_days` is a whole number, not allowed to be negative. Its default is 90. `notice_period_during_probation` is a whole number, not allowed to be negative. `notice_number_of_days` is a whole number, not allowed to be negative. Its default is 30. `working_hours` is a decimal number, not allowed to be negative. Its default is 8. `job_offer_term_template` is a link to Job Offer Term Template. `offer_terms` is a table of Job Offer Term rows.

**Evidence** [job_offer.json L324–401](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L324-L401) `<module>`; [job_offer.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L26-L27) `JobOffer`

---

<a id="h-recruit-perf-101"></a>

### H-RECRUIT-PERF-101 · Job Offer: fields select_terms to amended_from

`data-model` · trigger `validate` · applies to Job Offer · confidence high

Field group 5 of Job Offer is defined as follows. `select_terms` is a link to Terms and Conditions. `terms` is formatted text. `letter_head` is a link to Letter Head. It is filled from `default_letter_head` of the record chosen in `company`, only while it is still empty. `offer_letter_print_format` is a link to Print Format, editable after submission. Its default is Job Offer Classic. `signature` is an image attachment, editable after submission. `offer_letter_preview_section` is a layout section. It is shown only when `offer_letter_print_format` is filled. `offer_letter_preview` is a display area with no stored value. `amended_from` is a link to Job Offer, read-only, not carried over when the record is copied or amended.

**Evidence** [job_offer.json L406–478](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L406-L478) `<module>`; [job_offer.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L26-L27) `JobOffer`

---

<a id="h-recruit-perf-102"></a>

### H-RECRUIT-PERF-102 · Job Offer: role permissions

`permission` · trigger `validate` · applies to Job Offer · confidence high

The Job Offer definition grants rights by role as follows, and lists no right that is not named here. System Manager may amend, cancel, create, delete, email, print, read, report, share, submit, write. HR User may create, email, print, read, report, share, submit, write. HR Manager may amend, cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [job_offer.json L489–530](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.json#L489-L530) `<module>`; [job_offer.py L26–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L26-L27) `JobOffer`

---

<a id="h-recruit-perf-103"></a>

### H-RECRUIT-PERF-103 · Job Offer Component: record type and naming

`data-model` · trigger `validate` · applies to Job Offer Component · confidence high

Job Offer Component is a child table whose rows exist only inside a parent record.

**Evidence** [job_offer_component.json L1–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_component/job_offer_component.json#L1-L13) `<module>`; [job_offer_component.json L59–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_component/job_offer_component.json#L59-L71) `<module>`; [job_offer_component.py L8–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_component/job_offer_component.py#L8-L25) `JobOfferComponent`

---

<a id="h-recruit-perf-104"></a>

### H-RECRUIT-PERF-104 · Job Offer Component: fields fixed_components to is_summary

`data-model` · trigger `validate` · applies to Job Offer Component · confidence high

Field group 1 of Job Offer Component is defined as follows. `fixed_components` is a short text, mandatory. `per_cycle` is a money amount in the currency held in `currency`. `yearly` is a money amount in the currency held in `currency`. `currency` is a link to Currency, read-only, hidden. `is_summary` is a yes or no flag, read-only, hidden. Its default is unticked. The system sets it on total rows; a row added by hand is an ordinary component.

**Evidence** [job_offer_component.json L15–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_component/job_offer_component.json#L15-L57) `<module>`; [job_offer_component.py L8–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_component/job_offer_component.py#L8-L25) `JobOfferComponent`

---

<a id="h-recruit-perf-105"></a>

### H-RECRUIT-PERF-105 · Job Offer Term: record type and naming

`data-model` · trigger `validate` · applies to Job Offer Term · confidence high

Job Offer Term is a child table whose rows exist only inside a parent record. Its fields are these. `offer_term` is a link to Offer Term, mandatory. `value` is free text, mandatory.

**Evidence** [job_offer_term.json L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term/job_offer_term.json#L1-L11) `<module>`; [job_offer_term.json L33–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term/job_offer_term.json#L33-L46) `<module>`; [job_offer_term.json L13–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term/job_offer_term.json#L13-L31) `<module>`; [job_offer_term.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term/job_offer_term.py#L8-L9) `JobOfferTerm`

---

<a id="h-recruit-perf-106"></a>

### H-RECRUIT-PERF-106 · Job Offer Term Template: record type and naming

`naming` · trigger `validate` · applies to Job Offer Term Template · confidence high

Job Offer Term Template is a standalone record type that is not submittable. The record name is the value of `title`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import. Its fields are these. `title` is a short text, unique across records. `offer_terms` is a table of Job Offer Term rows.

**Evidence** [job_offer_term_template.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term_template/job_offer_term_template.json#L1-L12) `<module>`; [job_offer_term_template.json L27–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term_template/job_offer_term_template.json#L27-L73) `<module>`; [job_offer_term_template.json L14–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term_template/job_offer_term_template.json#L14-L25) `<module>`; [job_offer_term_template.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term_template/job_offer_term_template.py#L8-L9) `JobOfferTermTemplate`

---

<a id="h-recruit-perf-107"></a>

### H-RECRUIT-PERF-107 · Job Offer Term Template: role permissions

`permission` · trigger `validate` · applies to Job Offer Term Template · confidence high

The Job Offer Term Template definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may create, read, write.

**Evidence** [job_offer_term_template.json L36–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term_template/job_offer_term_template.json#L36-L67) `<module>`; [job_offer_term_template.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer_term_template/job_offer_term_template.py#L8-L9) `JobOfferTermTemplate`

---

<a id="h-recruit-perf-108"></a>

### H-RECRUIT-PERF-108 · Job Opening: record type and naming

`naming` · trigger `validate` · applies to Job Opening · confidence high

Job Opening is a standalone record type that is not submittable. The record name is the fixed prefix HR-OPN- followed by the four digit year, a hyphen and a running number of 4 digits. The record is titled by `job_title`. Lists are sorted by `creation` in ascending order by default. Records may be created by data import. Records have public web pages, controlled by `publish`, which visitors who are not logged in may view. Status colours are declared for Open, Closed. Links to the record show its title.

**Evidence** [job_opening.json L1–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L1-L49) `<module>`; [job_opening.json L286–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L286-L349) `<module>`; [job_opening.py L19–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L19-L20) `JobOpening`; [job_opening.json L334–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L334-L334) `<module>`

---

<a id="h-recruit-perf-109"></a>

### H-RECRUIT-PERF-109 · Job Opening: fields job_title to description

`data-model` · trigger `validate` · applies to Job Opening · confidence high

Field group 1 of Job Opening is defined as follows. `job_title` is a short text, mandatory. `company` is a link to Company, mandatory. `status` is a choice among Open, Closed, hidden. `designation` is a link to Designation, mandatory. `department` is a link to Department. `staffing_plan` is a link to Staffing Plan, read-only. `planned_vacancies` is a whole number, read-only. It is shown only when `staffing_plan` is filled. `publish` is a yes or no flag. Its default is unticked. `route` is a short text, unique across records. It is shown only when `publish` is ticked. `description` is formatted text.

**Evidence** [job_opening.json L51–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L51-L136) `<module>`; [job_opening.py L19–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L19-L20) `JobOpening`

---

<a id="h-recruit-perf-110"></a>

### H-RECRUIT-PERF-110 · Job Opening: fields currency to publish_salary_range

`data-model` · trigger `validate` · applies to Job Opening · confidence high

Field group 2 of Job Opening is defined as follows. `currency` is a link to Currency. `lower_range` is a money amount in the currency held in `currency`, not allowed to be negative. It is kept with a precision of 0 decimals. `upper_range` is a money amount in the currency held in `currency`, not allowed to be negative. It is kept with a precision of 0 decimals. `job_application_route` is a short text. It is shown only when `publish` is ticked. `publish_salary_range` is a yes or no flag. Its default is unticked.

**Evidence** [job_opening.json L145–179](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L145-L179) `<module>`; [job_opening.py L19–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L19-L20) `JobOpening`

---

<a id="h-recruit-perf-111"></a>

### H-RECRUIT-PERF-111 · Job Opening: fields job_requisition to location

`data-model` · trigger `validate` · applies to Job Opening · confidence high

Field group 3 of Job Opening is defined as follows. `job_requisition` is a link to Job Requisition, read-only. `vacancies` is a whole number, read-only. It is filled from `no_of_positions` of the record chosen in `job_requisition`. It is shown only when `job_requisition` is filled. `posted_on` is a date and time. Its default is Now, the current date and time. `closes_on` is a date. It is shown only when `status` is Open. The opening is meant to be closed automatically after this date. `employment_type` is a link to Employment Type. `location` is a link to Branch.

**Evidence** [job_opening.json L186–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L186-L227) `<module>`; [job_opening.py L19–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L19-L20) `JobOpening`

---

<a id="h-recruit-perf-112"></a>

### H-RECRUIT-PERF-112 · Job Opening: fields closed_on to job_opening_template

`data-model` · trigger `validate` · applies to Job Opening · confidence high

Field group 4 of Job Opening is defined as follows. `closed_on` is a date. It is shown only when `status` is Closed. `salary_per` is a choice among Month, Year. Its default is Month. `publish_applications_received` is a yes or no flag. Its default is ticked. It is shown only when `publish` is ticked. When ticked, the number of applications received is meant to be shown on the website. `prevent_duplicate_applicant` is a yes or no flag. Its default is unticked. It is shown only when `publish` is ticked. When ticked, a person who already applied with the same email address is meant to be refused. `job_opening_template` is a link to Job Opening Template.

**Evidence** [job_opening.json L241–275](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L241-L275) `<module>`; [job_opening.py L19–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L19-L20) `JobOpening`

---

<a id="h-recruit-perf-113"></a>

### H-RECRUIT-PERF-113 · Job Opening: role permissions

`permission` · trigger `validate` · applies to Job Opening · confidence high

The Job Opening definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR User may create, email, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write.

**Evidence** [job_opening.json L297–332](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.json#L297-L332) `<module>`; [job_opening.py L19–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening/job_opening.py#L19-L20) `JobOpening`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-114"></a>

### H-RECRUIT-PERF-114 · Job Opening Template: record type and naming

`naming` · trigger `validate` · applies to Job Opening Template · confidence high

Job Opening Template is a standalone record type that is not submittable. The record name is the value of `template_title`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import.

**Evidence** [job_opening_template.json L1–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.json#L1-L26) `<module>`; [job_opening_template.json L115–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.json#L115-L158) `<module>`; [job_opening_template.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.py#L9-L10) `JobOpeningTemplate`

---

<a id="h-recruit-perf-115"></a>

### H-RECRUIT-PERF-115 · Job Opening Template: fields department to designation

`data-model` · trigger `validate` · applies to Job Opening Template · confidence high

Field group 1 of Job Opening Template is defined as follows. `department` is a link to Department. `employment_type` is a link to Employment Type. `location` is a link to Branch. `template_title` is a short text, mandatory, unique across records. `description` is formatted text. `designation` is a link to Designation.

**Evidence** [job_opening_template.json L28–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.json#L28-L73) `<module>`; [job_opening_template.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.py#L9-L10) `JobOpeningTemplate`

---

<a id="h-recruit-perf-116"></a>

### H-RECRUIT-PERF-116 · Job Opening Template: fields currency to publish_salary_range

`data-model` · trigger `validate` · applies to Job Opening Template · confidence high

Field group 2 of Job Opening Template is defined as follows. `currency` is a link to Currency. `upper_range` is a money amount, not allowed to be negative. `lower_range` is a money amount, not allowed to be negative. `salary_per` is a choice among Month, Year. Its default is Month. `publish_salary_range` is a yes or no flag. Its default is unticked.

**Evidence** [job_opening_template.json L79–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.json#L79-L113) `<module>`; [job_opening_template.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.py#L9-L10) `JobOpeningTemplate`

---

<a id="h-recruit-perf-117"></a>

### H-RECRUIT-PERF-117 · Job Opening Template: role permissions

`permission` · trigger `validate` · applies to Job Opening Template · confidence high

The Job Opening Template definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, read, write. HR User may create, read, write.

**Evidence** [job_opening_template.json L125–151](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.json#L125-L151) `<module>`; [job_opening_template.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_opening_template/job_opening_template.py#L9-L10) `JobOpeningTemplate`

---

<a id="h-recruit-perf-118"></a>

### H-RECRUIT-PERF-118 · Job Requisition: record type and naming

`naming` · trigger `validate` · applies to Job Requisition · confidence high

Job Requisition is a standalone record type that is not submittable. The record name is generated from the series chosen in `naming_series`. The record is titled by `designation`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import. The form lists related Job Opening records through `job_requisition`.

**Evidence** [job_requisition.json L1–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.json#L1-L37) `<module>`; [job_requisition.json L202–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.json#L202-L252) `<module>`; [job_requisition.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L11-L12) `JobRequisition`

---

<a id="h-recruit-perf-119"></a>

### H-RECRUIT-PERF-119 · Job Requisition: fields designation to requested_by_designation

`data-model` · trigger `validate` · applies to Job Requisition · confidence high

Field group 1 of Job Requisition is defined as follows. `designation` is a link to Designation, mandatory. `no_of_positions` is a whole number, mandatory, not allowed to be negative. `expected_compensation` is a money amount in the default currency of the company, mandatory, not allowed to be negative. `status` is a choice among Pending, Open &amp; Approved, Rejected, Filled, On Hold, Cancelled, mandatory. `company` is a link to Company, mandatory. `requested_by` is a link to Employee, mandatory. `requested_by_name` is a short text, read-only. It is filled from `employee_name` of the record chosen in `requested_by`. `requested_by_dept` is a link to Department, read-only. It is filled from `department` of the record chosen in `requested_by`. `requested_by_designation` is a link to Designation, read-only. It is filled from `designation` of the record chosen in `requested_by`.

**Evidence** [job_requisition.json L39–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.json#L39-L119) `<module>`; [job_requisition.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L11-L12) `JobRequisition`

---

<a id="h-recruit-perf-120"></a>

### H-RECRUIT-PERF-120 · Job Requisition: fields posting_date to time_to_fill

`data-model` · trigger `validate` · applies to Job Requisition · confidence high

Field group 2 of Job Requisition is defined as follows. `posting_date` is a date, mandatory. Its default is Today, the current date. `expected_by` is a date. `completed_on` is a date. It is shown only when `status` is Filled. It becomes mandatory when `status` is Filled. `description` is formatted text, mandatory. It is filled from `description` of the record chosen in `designation`, only while it is still empty. `naming_series` is a choice among HR-HIREQ-. `reason_for_requesting` is free text. `department` is a link to Department. `time_to_fill` is a duration, read-only.

**Evidence** [job_requisition.json L129–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.json#L129-L190) `<module>`; [job_requisition.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L11-L12) `JobRequisition`

---
