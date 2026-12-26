---
title: "H-RECRUIT-PERF: rules 121 to 240"
description: "Rule catalogue for Recruitment, appraisal, training and remaining HR documents, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Recruitment, appraisal, training and remaining HR documents](/kb/hr/h-recruit-perf/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-recruit-perf-121"></a>

### H-RECRUIT-PERF-121 · Job Requisition: role permissions

`permission` · trigger `validate` · applies to Job Requisition · confidence high

The Job Requisition definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR User may read. HR Manager may create, delete, email, export, print, read, report, share, write.

**Evidence** [job_requisition.json L216–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.json#L216-L245) `<module>`; [job_requisition.py L11–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_requisition/job_requisition.py#L11-L12) `JobRequisition`

---

<a id="h-recruit-perf-122"></a>

### H-RECRUIT-PERF-122 · KRA: record type and naming

`naming` · trigger `validate` · applies to KRA · confidence high

KRA is a standalone record type that is not submittable. The record name is the value of `title`. Searching also matches `description`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be renamed. Records may be created by data import. A short entry dialog is offered for new records. Its fields are these. `title` is a short text, mandatory, unique across records. `description` is free text.

**Evidence** [kra.json L1–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/kra/kra.json#L1-L14) `<module>`; [kra.json L30–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/kra/kra.json#L30-L76) `<module>`; [kra.json L16–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/kra/kra.json#L16-L28) `<module>`; [kra.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/kra/kra.py#L8-L9) `KRA`

---

<a id="h-recruit-perf-123"></a>

### H-RECRUIT-PERF-123 · KRA: role permissions

`permission` · trigger `validate` · applies to KRA · confidence high

The KRA definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, share, write. HR User may select.

**Evidence** [kra.json L39–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/kra/kra.json#L39-L67) `<module>`; [kra.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/kra/kra.py#L8-L9) `KRA`

---

<a id="h-recruit-perf-124"></a>

### H-RECRUIT-PERF-124 · Offer Term: record type and naming

`naming` · trigger `validate` · applies to Offer Term · confidence high

Offer Term is a standalone record type that is not submittable. The record name is the value of `offer_term`. Lists are sorted by `creation` in descending order by default. Records may be created by data import. A short entry dialog is offered for new records. Its fields are these. `offer_term` is a short text, mandatory, unique across records.

**Evidence** [offer_term.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/offer_term/offer_term.json#L1-L12) `<module>`; [offer_term.json L23–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/offer_term/offer_term.json#L23-L61) `<module>`; [offer_term.json L14–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/offer_term/offer_term.json#L14-L21) `<module>`; [offer_term.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/offer_term/offer_term.py#L8-L9) `OfferTerm`

---

<a id="h-recruit-perf-125"></a>

### H-RECRUIT-PERF-125 · Offer Term: role permissions

`permission` · trigger `validate` · applies to Offer Term · confidence high

The Offer Term definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, import, print, read, report, share, write. HR Manager may create, read, write. HR User may select.

**Evidence** [offer_term.json L30–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/offer_term/offer_term.json#L30-L54) `<module>`; [offer_term.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/offer_term/offer_term.py#L8-L9) `OfferTerm`

---

<a id="h-recruit-perf-126"></a>

### H-RECRUIT-PERF-126 · PWA Notification: record type and naming

`naming` · trigger `validate` · applies to PWA Notification · confidence high

PWA Notification is a standalone record type that is not submittable. Records are numbered with an automatically increasing integer. The record is titled by `message`. Lists are sorted by `creation` in descending order by default.

**Evidence** [pwa_notification.json L1–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.json#L1-L20) `<module>`; [pwa_notification.json L84–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.json#L84-L118) `<module>`; [pwa_notification.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L9-L10) `PWANotification`

---

<a id="h-recruit-perf-127"></a>

### H-RECRUIT-PERF-127 · PWA Notification: fields from_user to reference_document_name

`data-model` · trigger `validate` · applies to PWA Notification · confidence high

Field group 1 of PWA Notification is defined as follows. `from_user` is a link to User. Its definition names `user_id` of `from_employee` as the fill source. `to_user` is a link to User. Its definition names `user_id` of `to_employee` as the fill source. Neither `from_employee` nor `to_employee` is a field of this document type, so these settings fill nothing and the users must be set by whatever creates the notification. `message` is formatted text. `read` is a yes or no flag. Its default is unticked. `reference_document_type` is a link to DocType. `reference_document_name` is a short text.

**Evidence** [pwa_notification.json L22–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.json#L22-L78) `<module>`; [pwa_notification.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L9-L10) `PWANotification`

---

<a id="h-recruit-perf-128"></a>

### H-RECRUIT-PERF-128 · PWA Notification: role permissions

`permission` · trigger `validate` · applies to PWA Notification · confidence high

The PWA Notification definition grants rights by role as follows, and lists no right that is not named here. System Manager may email, export, print, read, report, share. Employee may email, export, print, read, report, share.

**Evidence** [pwa_notification.json L93–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.json#L93-L112) `<module>`; [pwa_notification.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/pwa_notification/pwa_notification.py#L9-L10) `PWANotification`

---

<a id="h-recruit-perf-129"></a>

### H-RECRUIT-PERF-129 · Purpose of Travel: record type and naming

`naming` · trigger `validate` · applies to Purpose of Travel · confidence high

Purpose of Travel is a standalone record type that is not submittable. The record name is the value of `purpose_of_travel`. Lists are sorted by `creation` in descending order by default. Records may be created by data import. A short entry dialog is offered for new records. Its fields are these. `purpose_of_travel` is a short text, unique across records.

**Evidence** [purpose_of_travel.json L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/purpose_of_travel/purpose_of_travel.json#L1-L11) `<module>`; [purpose_of_travel.json L20–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/purpose_of_travel/purpose_of_travel.json#L20-L45) `<module>`; [purpose_of_travel.json L13–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/purpose_of_travel/purpose_of_travel.json#L13-L18) `<module>`; [purpose_of_travel.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/purpose_of_travel/purpose_of_travel.py#L8-L9) `PurposeofTravel`

---

<a id="h-recruit-perf-130"></a>

### H-RECRUIT-PERF-130 · Purpose of Travel: role permissions

`permission` · trigger `validate` · applies to Purpose of Travel · confidence high

The Purpose of Travel definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write.

**Evidence** [purpose_of_travel.json L27–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/purpose_of_travel/purpose_of_travel.json#L27-L40) `<module>`; [purpose_of_travel.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/purpose_of_travel/purpose_of_travel.py#L8-L9) `PurposeofTravel`

---

<a id="h-recruit-perf-131"></a>

### H-RECRUIT-PERF-131 · Skill: record type and naming

`naming` · trigger `validate` · applies to Skill · confidence high

Skill is a standalone record type that is not submittable. The record name is the value of `skill_name`. Lists are sorted by `creation` in ascending order by default. Changes to values are recorded in a version history. Records may be renamed. Records may be created by data import. A short entry dialog is offered for new records. Its fields are these. `skill_name` is a short text, unique across records. `description` is free text.

**Evidence** [skill.json L1–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill/skill.json#L1-L13) `<module>`; [skill.json L29–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill/skill.json#L29-L73) `<module>`; [skill.json L15–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill/skill.json#L15-L27) `<module>`; [skill.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill/skill.py#L9-L10) `Skill`

---

<a id="h-recruit-perf-132"></a>

### H-RECRUIT-PERF-132 · Skill: role permissions

`permission` · trigger `validate` · applies to Skill · confidence high

The Skill definition grants rights by role as follows, and lists no right that is not named here. System Manager may create, delete, email, export, print, read, report, share, write. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may read.

**Evidence** [skill.json L36–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill/skill.json#L36-L65) `<module>`; [skill.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill/skill.py#L9-L10) `Skill`

---

<a id="h-recruit-perf-133"></a>

### H-RECRUIT-PERF-133 · Skill Assessment: record type and naming

`data-model` · trigger `validate` · applies to Skill Assessment · confidence high

Skill Assessment is a child table whose rows exist only inside a parent record. Changes to values are recorded in a version history. Its fields are these. `skill` is a link to Skill, mandatory, read-only. `rating` is a star rating, mandatory.

**Evidence** [skill_assessment.json L1–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill_assessment/skill_assessment.json#L1-L10) `<module>`; [skill_assessment.json L29–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill_assessment/skill_assessment.json#L29-L42) `<module>`; [skill_assessment.json L12–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill_assessment/skill_assessment.json#L12-L27) `<module>`; [skill_assessment.py L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/skill_assessment/skill_assessment.py#L9-L10) `SkillAssessment`

---

<a id="h-recruit-perf-134"></a>

### H-RECRUIT-PERF-134 · Staffing Plan: record type and naming

`naming` · trigger `validate` · applies to Staffing Plan · confidence high

Staffing Plan is a standalone record type that is submittable, with draft, submitted and cancelled states. The user types the record name. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be created by data import. A short entry dialog is offered for new records.

**Evidence** [staffing_plan.json L1–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.json#L1-L22) `<module>`; [staffing_plan.json L93–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.json#L93-L136) `<module>`; [staffing_plan.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L14-L15) `SubsidiaryCompanyError`

---

<a id="h-recruit-perf-135"></a>

### H-RECRUIT-PERF-135 · Staffing Plan: fields company to get_job_requisitions

`data-model` · trigger `validate` · applies to Staffing Plan · confidence high

Field group 1 of Staffing Plan is defined as follows. `company` is a link to Company, mandatory. `department` is a link to Department. `from_date` is a date, mandatory. `to_date` is a date, mandatory. `staffing_details` is a table of Staffing Plan Detail rows, mandatory. `total_estimated_budget` is a money amount in the default currency of the company, read-only. Its default is 0.00. `amended_from` is a link to Staffing Plan, read-only, not carried over when the record is copied or amended. `get_job_requisitions` is a button.

**Evidence** [staffing_plan.json L24–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.json#L24-L91) `<module>`; [staffing_plan.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L14-L15) `SubsidiaryCompanyError`

---

<a id="h-recruit-perf-136"></a>

### H-RECRUIT-PERF-136 · Staffing Plan: role permissions

`permission` · trigger `validate` · applies to Staffing Plan · confidence high

The Staffing Plan definition grants rights by role as follows, and lists no right that is not named here. HR Manager may amend, cancel, create, delete, email, export, print, read, report, share, submit, write. HR User may create, email, export, print, read, report, share, submit, write.

**Evidence** [staffing_plan.json L102–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.json#L102-L130) `<module>`; [staffing_plan.py L14–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan/staffing_plan.py#L14-L15) `SubsidiaryCompanyError`

---

<a id="h-recruit-perf-137"></a>

### H-RECRUIT-PERF-137 · Staffing Plan Detail: record type and naming

`data-model` · trigger `validate` · applies to Staffing Plan Detail · confidence high

Staffing Plan Detail is a child table whose rows exist only inside a parent record. Changes to values are recorded in a version history.

**Evidence** [staffing_plan_detail.json L1–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan_detail/staffing_plan_detail.json#L1-L16) `<module>`; [staffing_plan_detail.json L73–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan_detail/staffing_plan_detail.json#L73-L86) `<module>`; [staffing_plan_detail.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan_detail/staffing_plan_detail.py#L8-L9) `StaffingPlanDetail`

---

<a id="h-recruit-perf-138"></a>

### H-RECRUIT-PERF-138 · Staffing Plan Detail: fields designation to total_estimated_cost

`data-model` · trigger `validate` · applies to Staffing Plan Detail · confidence high

Field group 1 of Staffing Plan Detail is defined as follows. `designation` is a link to Designation, mandatory. `number_of_positions` is a whole number, read-only. `estimated_cost_per_position` is a money amount in the default currency of the company, not allowed to be negative. `current_count` is a whole number, read-only. `current_openings` is a whole number, read-only. `vacancies` is a whole number, not allowed to be negative. `total_estimated_cost` is a money amount in the default currency of the company, read-only.

**Evidence** [staffing_plan_detail.json L18–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan_detail/staffing_plan_detail.json#L18-L71) `<module>`; [staffing_plan_detail.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/staffing_plan_detail/staffing_plan_detail.py#L8-L9) `StaffingPlanDetail`

---

<a id="h-recruit-perf-139"></a>

### H-RECRUIT-PERF-139 · Training Event: record type and naming

`naming` · trigger `validate` · applies to Training Event · confidence high

Training Event is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is the value of `event_name`. The record is titled by `event_name`. Searching also matches `event_name`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import. Records appear in the global search.

**Evidence** [training_event.json L1–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.json#L1-L38) `<module>`; [training_event.json L200–241](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.json#L200-L241) `<module>`; [training_event.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L13-L14) `TrainingEvent`; [training_event.json L235–235](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.json#L235-L235) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-140"></a>

### H-RECRUIT-PERF-140 · Training Event: fields event_name to company

`data-model` · trigger `validate` · applies to Training Event · confidence high

Field group 1 of Training Event is defined as follows. `event_name` is a short text, mandatory, unique across records, not carried over when the record is copied or amended. `training_program` is a link to Training Program. `event_status` is a choice among Scheduled, Completed, Cancelled, mandatory, editable after submission. `has_certificate` is a yes or no flag. Its default is unticked. It is shown only when `type` is Seminar, Workshop, Conference or Exam. `type` is a choice among Seminar, Theory, Workshop, Conference, Exam, Internet, Self-Study, mandatory. `level` is a choice among blank, Beginner, Intermediate, Advance. It is shown only when `type` is Seminar, Workshop or Exam. `company` is a link to Company.

**Evidence** [training_event.json L40–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.json#L40-L97) `<module>`; [training_event.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L13-L14) `TrainingEvent`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-141"></a>

### H-RECRUIT-PERF-141 · Training Event: fields trainer_name to introduction

`data-model` · trigger `validate` · applies to Training Event · confidence high

Field group 2 of Training Event is defined as follows. `trainer_name` is a short text. `trainer_email` is a short text. `supplier` is a link to Supplier. `contact_number` is a short text. `course` is a short text. `location` is a short text, mandatory. `start_time` is a date and time, mandatory. `end_time` is a date and time, mandatory. `introduction` is formatted text, mandatory.

**Evidence** [training_event.json L102–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.json#L102-L170) `<module>`; [training_event.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L13-L14) `TrainingEvent`

---

<a id="h-recruit-perf-142"></a>

### H-RECRUIT-PERF-142 · Training Event: fields employees to employee_emails

`data-model` · trigger `validate` · applies to Training Event · confidence high

Field group 3 of Training Event is defined as follows. `employees` is a table of Training Event Employee rows, editable after submission. `amended_from` is a link to Training Event, read-only, not carried over when the record is copied or amended. `employee_emails` is free text, hidden.

**Evidence** [training_event.json L176–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.json#L176-L198) `<module>`; [training_event.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L13-L14) `TrainingEvent`

---

<a id="h-recruit-perf-143"></a>

### H-RECRUIT-PERF-143 · Training Event: role permissions

`permission` · trigger `validate` · applies to Training Event · confidence high

The Training Event definition grants rights by role as follows, and lists no right that is not named here. HR Manager may amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write. HR User may read, report, write.

**Evidence** [training_event.json L209–232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.json#L209-L232) `<module>`; [training_event.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event/training_event.py#L13-L14) `TrainingEvent`

---

<a id="h-recruit-perf-144"></a>

### H-RECRUIT-PERF-144 · Training Event Employee: record type and naming

`data-model` · trigger `validate` · applies to Training Event Employee · confidence high

Training Event Employee is a child table whose rows exist only inside a parent record.

**Evidence** [training_event_employee.json L1–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event_employee/training_event_employee.json#L1-L15) `<module>`; [training_event_employee.json L69–82](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event_employee/training_event_employee.json#L69-L82) `<module>`; [training_event_employee.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event_employee/training_event_employee.py#L8-L9) `TrainingEventEmployee`

---

<a id="h-recruit-perf-145"></a>

### H-RECRUIT-PERF-145 · Training Event Employee: fields employee to is_mandatory

`data-model` · trigger `validate` · applies to Training Event Employee · confidence high

Field group 1 of Training Event Employee is defined as follows. `employee` is a link to Employee, not carried over when the record is copied or amended. `employee_name` is a display-only value. It is filled from `employee_name` of the record chosen in `employee`. `department` is a link to Department, read-only. It is filled from `department` of the record chosen in `employee`. `status` is a choice among Open, Invited, Completed, Feedback Submitted, not carried over when the record is copied or amended, editable after submission. Its default is Open. `attendance` is a choice among Present, Absent. `is_mandatory` is a yes or no flag. Its default is ticked.

**Evidence** [training_event_employee.json L17–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event_employee/training_event_employee.json#L17-L67) `<module>`; [training_event_employee.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_event_employee/training_event_employee.py#L8-L9) `TrainingEventEmployee`

---

<a id="h-recruit-perf-146"></a>

### H-RECRUIT-PERF-146 · Training Feedback: record type and naming

`naming` · trigger `validate` · applies to Training Feedback · confidence high

Training Feedback is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is the fixed prefix HR-TRF- followed by the four digit year, a hyphen and a running number of 5 digits. The record is titled by `employee_name`. Searching also matches `employee_name`, `training_event`, `event_name`. Lists are sorted by `creation` in descending order by default. Records may be created by data import.

**Evidence** [training_feedback.json L1–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.json#L1-L22) `<module>`; [training_feedback.json L103–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.json#L103-L154) `<module>`; [training_feedback.py L10–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.py#L10-L11) `TrainingFeedback`

---

<a id="h-recruit-perf-147"></a>

### H-RECRUIT-PERF-147 · Training Feedback: fields employee to amended_from

`data-model` · trigger `validate` · applies to Training Feedback · confidence high

Field group 1 of Training Feedback is defined as follows. `employee` is a link to Employee, mandatory. `employee_name` is a display-only value. It is filled from `employee_name` of the record chosen in `employee`. `department` is a link to Department, read-only. It is filled from `department` of the record chosen in `employee`. `course` is a short text, read-only. It is filled from `course` of the record chosen in `training_event`. `training_event` is a link to Training Event, mandatory. `event_name` is a short text, read-only. It is filled from `event_name` of the record chosen in `training_event`. `trainer_name` is a short text, read-only. It is filled from `trainer_name` of the record chosen in `training_event`. `feedback` is free text, mandatory. `amended_from` is a link to Training Feedback, read-only, not carried over when the record is copied or amended.

**Evidence** [training_feedback.json L24–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.json#L24-L101) `<module>`; [training_feedback.py L10–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.py#L10-L11) `TrainingFeedback`

---

<a id="h-recruit-perf-148"></a>

### H-RECRUIT-PERF-148 · Training Feedback: role permissions

`permission` · trigger `validate` · applies to Training Feedback · confidence high

The Training Feedback definition grants rights by role as follows, and lists no right that is not named here. HR Manager may amend, cancel, create, delete, email, export, print, read, report, share, submit, write. Employee may create, email, export, print, read, report, share, submit, write. HR User may read, report, write.

**Evidence** [training_feedback.json L112–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.json#L112-L146) `<module>`; [training_feedback.py L10–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_feedback/training_feedback.py#L10-L11) `TrainingFeedback`

---

<a id="h-recruit-perf-149"></a>

### H-RECRUIT-PERF-149 · Training Program: record type and naming

`naming` · trigger `validate` · applies to Training Program · confidence high

Training Program is a standalone record type that is not submittable. The record name is the value of `training_program`. The record is titled by `training_program`. Lists are sorted by `creation` in descending order by default. Changes to values are recorded in a version history. Records may be renamed. Records may be created by data import. Records appear in the global search.

**Evidence** [training_program.json L1–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_program/training_program.json#L1-L25) `<module>`; [training_program.json L106–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_program/training_program.json#L106-L141) `<module>`; [training_program.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_program/training_program.py#L8-L9) `TrainingProgram`; [training_program.json L134–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_program/training_program.json#L134-L134) `<module>`

---

<a id="h-recruit-perf-150"></a>

### H-RECRUIT-PERF-150 · Training Program: fields training_program to amended_from

`data-model` · trigger `validate` · applies to Training Program · confidence high

Field group 1 of Training Program is defined as follows. `training_program` is a short text, mandatory, unique across records. `status` is a choice among Scheduled, Completed, Cancelled, editable after submission. Its default is Scheduled. `company` is a link to Company, mandatory. `trainer_name` is a short text. `trainer_email` is a short text. `supplier` is a link to Supplier. `contact_number` is a short text. `description` is formatted text, mandatory. `amended_from` is a link to Training Program, read-only, not carried over when the record is copied or amended.

**Evidence** [training_program.json L27–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_program/training_program.json#L27-L104) `<module>`; [training_program.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_program/training_program.py#L8-L9) `TrainingProgram`

---

<a id="h-recruit-perf-151"></a>

### H-RECRUIT-PERF-151 · Training Program: role permissions

`permission` · trigger `validate` · applies to Training Program · confidence high

The Training Program definition grants rights by role as follows, and lists no right that is not named here. HR Manager may create, delete, email, export, print, read, report, share, write. HR User may read, report, write.

**Evidence** [training_program.json L113–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_program/training_program.json#L113-L132) `<module>`; [training_program.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_program/training_program.py#L8-L9) `TrainingProgram`

---

<a id="h-recruit-perf-152"></a>

### H-RECRUIT-PERF-152 · Training Result: record type and naming

`naming` · trigger `validate` · applies to Training Result · confidence high

Training Result is a standalone record type that is submittable, with draft, submitted and cancelled states. The record name is the fixed prefix HR-TRR- followed by the four digit year, a hyphen and a running number of 5 digits. The record is titled by `training_event`. Searching also matches `training_event`. Lists are sorted by `creation` in descending order by default. Records may be renamed. Records may be created by data import.

**Evidence** [training_result.json L1–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.json#L1-L17) `<module>`; [training_result.json L54–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.json#L54-L94) `<module>`; [training_result.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.py#L13-L14) `TrainingResult`

---

<a id="h-recruit-perf-153"></a>

### H-RECRUIT-PERF-153 · Training Result: fields training_event to employee_emails

`data-model` · trigger `validate` · applies to Training Result · confidence high

Field group 1 of Training Result is defined as follows. `training_event` is a link to Training Event, mandatory. `employees` is a table of Training Result Employee rows. `amended_from` is a link to Training Result, read-only, not carried over when the record is copied or amended. `employee_emails` is free text, hidden.

**Evidence** [training_result.json L19–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.json#L19-L52) `<module>`; [training_result.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.py#L13-L14) `TrainingResult`

---

<a id="h-recruit-perf-154"></a>

### H-RECRUIT-PERF-154 · Training Result: role permissions

`permission` · trigger `validate` · applies to Training Result · confidence high

The Training Result definition grants rights by role as follows, and lists no right that is not named here. HR Manager may amend, cancel, create, delete, email, export, print, read, report, share, submit, write. HR User may create, read, report, write.

**Evidence** [training_result.json L63–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.json#L63-L86) `<module>`; [training_result.py L13–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result/training_result.py#L13-L14) `TrainingResult`

---

<a id="h-recruit-perf-155"></a>

### H-RECRUIT-PERF-155 · Training Result Employee: record type and naming

`data-model` · trigger `validate` · applies to Training Result Employee · confidence high

Training Result Employee is a child table whose rows exist only inside a parent record.

**Evidence** [training_result_employee.json L1–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result_employee/training_result_employee.json#L1-L17) `<module>`; [training_result_employee.json L75–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result_employee/training_result_employee.json#L75-L87) `<module>`; [training_result_employee.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result_employee/training_result_employee.py#L8-L9) `TrainingResultEmployee`

---

<a id="h-recruit-perf-156"></a>

### H-RECRUIT-PERF-156 · Training Result Employee: fields employee to comments

`data-model` · trigger `validate` · applies to Training Result Employee · confidence high

Field group 1 of Training Result Employee is defined as follows. `employee` is a link to Employee. `employee_name` is a display-only value. It is filled from `employee_name` of the record chosen in `employee`. `department` is a link to Department, read-only. It is filled from `department` of the record chosen in `employee`. `hours` is a decimal number, not allowed to be negative, editable after submission. `grade` is a short text, editable after submission. `comments` is free text, editable after submission.

**Evidence** [training_result_employee.json L19–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result_employee/training_result_employee.json#L19-L73) `<module>`; [training_result_employee.py L8–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/training_result_employee/training_result_employee.py#L8-L9) `TrainingResultEmployee`

---

<a id="h-recruit-perf-157"></a>

### H-RECRUIT-PERF-157 · Appointment Letter: choices for job offer and employee

`defaulting` · trigger `client` · applies to Appointment Letter · confidence high

On the Appointment Letter form, the applicant email field (`applicant_email`) is the address used for email. The job offer choices (`job_offer`) are limited to submitted offers (`docstatus` 1) of the letter company, and the employee choices to employees of that company.

**Evidence** [appointment_letter.js L5–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L5-L18) `<module>`

---

<a id="h-recruit-perf-158"></a>

### H-RECRUIT-PERF-158 · Appointment Letter: default template on a new letter

`defaulting` · trigger `client` · applies to Appointment Letter · confidence high

When a new Appointment Letter opens with no body (`letter_body`) and no template (`appointment_letter_template`), the browser looks for the Appointment Letter Template marked `is_default` and selects it. If none is marked, nothing is filled in. Saved letters and letters that already have a body or a template are left alone.

**Evidence** [appointment_letter.js L9–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L9-L10) `<module>`; [appointment_letter.js L82–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L82-L90) `<module>`

---

<a id="h-recruit-perf-159"></a>

### H-RECRUIT-PERF-159 · Appointment Letter: template replaces the letter body

`defaulting` · trigger `client` · applies to Appointment Letter · confidence high

Choosing a template in `appointment_letter_template` reads its `letter_body` and writes it over the body of the letter, replacing any text already there. Clearing the template changes nothing.

**Evidence** [appointment_letter.js L63–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L63-L71) `<module>`

---

<a id="h-recruit-perf-160"></a>

### H-RECRUIT-PERF-160 · Appointment Letter: shift follows employee and appointment date

`defaulting` · trigger `client` · applies to Appointment Letter · confidence high

When the employee or the appointment date (`appointment_date`) changes and an employee is filled, the form calls the server method `set_shift_from_employee`, which decides the shift values.

**Evidence** [appointment_letter.js L47–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L47-L53) `<module>`

---

<a id="h-recruit-perf-161"></a>

### H-RECRUIT-PERF-161 · Appointment Letter: working hours from shift times

`calculation` · trigger `client` · applies to Appointment Letter · confidence high

When the start time or end time changes and both `start_time` and `end_time` are filled, `working_hours` is set to the time from start to end. The difference is taken modulo one day, so an end earlier than the start counts as running past midnight, and equal times give zero. The result is in hours, rounded to 2 decimals. If either time is missing, the existing value stays.

**Formula**

working_hours = round(((end - start) modulo one day) in seconds / 3600, 2)

**Evidence** [appointment_letter.js L55–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L55-L61) `<module>`; [appointment_letter.js L74–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L74-L80) `<module>`

---

<a id="h-recruit-perf-162"></a>

### H-RECRUIT-PERF-162 · Appointment Letter: print preview

`report` · trigger `client` · applies to Appointment Letter · confidence high

The form shows a preview of the letter in `appointment_letter_preview`, rendered with the print format in `appointment_letter_print_format`. It is redrawn on every refresh, when the printing tab is opened, and when the print format, letter head or signature changes. With no print format chosen the preview is emptied. The chosen letter head is used, and none when the field is empty. An answer to an older preview request is ignored.

**Evidence** [appointment_letter.js L20–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L20-L45) `<module>`; [appointment_letter.js L119–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L119-L125) `<module>`; [print_utils.js L12–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/print_utils.js#L12-L45) `render_print_preview`

---

<a id="h-recruit-perf-163"></a>

### H-RECRUIT-PERF-163 · Appointment Letter: emailing the appointment letter

`integration` · trigger `client` · applies to Appointment Letter · confidence high

A saved Appointment Letter offers a button that opens an email to `applicant_email` with the letter attached in the chosen print format. The subject names the letter of appointment and the applicant. The prepared body greets the applicant by name, says the attached letter from the company sets out the terms of employment, asks for a signed copy as acceptance and closes with a sign-off. The applicant name and company are HTML escaped.

**Evidence** [appointment_letter.js L20–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L20-L25) `<module>`; [appointment_letter.js L92–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appointment_letter/appointment_letter.js#L92-L117) `<module>`

---

<a id="h-recruit-perf-164"></a>

### H-RECRUIT-PERF-164 · Appraisal: form actions on a saved appraisal

`state` · trigger `client` · applies to Appraisal · confidence high

A saved Appraisal shows a button that opens the Goal tree filtered by the appraisal company, employee and `appraisal_cycle`, and also loads the feedback history and the score chart. On every refresh, for new and saved records alike, the sidebar image actions are hidden.

**Evidence** [appraisal.js L5–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.js#L5-L14) `<module>`; [appraisal.js L55–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.js#L55-L64) `<module>`

---

<a id="h-recruit-perf-165"></a>

### H-RECRUIT-PERF-165 · Appraisal: template fills key result areas

`defaulting` · trigger `client` · applies to Appraisal · confidence high

Choosing an appraisal template (`appraisal_template`) calls the server method `set_kras_and_rating_criteria`, and the key result area table and the rating table (`appraisal_kra`, `feedback_ratings`) are then redrawn.

**Evidence** [appraisal.js L16–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.js#L16-L23) `<module>`

---

<a id="h-recruit-perf-166"></a>

### H-RECRUIT-PERF-166 · Appraisal: choosing the appraisal cycle

`defaulting` · trigger `client` · applies to Appraisal · confidence medium

When `appraisal_cycle` is filled, an unsaved appraisal reads the cycle field `kra_evaluation_method` and, if it has a value, ticks `rate_goals_manually` only when that value is Manual Rating. The server method `set_appraisal_template` is then called for both new and saved appraisals. The two steps are started in that order, but the method call does not explicitly wait for the value read.

**Evidence** [appraisal.js L25–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.js#L25-L53) `<module>`

---

<a id="h-recruit-perf-167"></a>

### H-RECRUIT-PERF-167 · Appraisal: score chart

`report` · trigger `client` · applies to Appraisal · confidence high

The chart compares, per row of `appraisal_kra`, the key result area weightage (`per_weightage`) as the maximum score with the score obtained (`goal_score`), missing values counting as 0. It is drawn only when the table has rows. It is built from `appraisal_kra` also when goals are rated manually.

**Evidence** [appraisal.js L76–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.js#L76-L113) `<module>`

---

<a id="h-recruit-perf-168"></a>

### H-RECRUIT-PERF-168 · Appraisal: manual goal score may not exceed five

`validation` · trigger `client` · applies to Appraisal · confidence high

When a user enters a score on an Appraisal Goal row that is greater than 5, a message is shown and the score is reset to 0. The earned score of the row is not recomputed in that case. A score of 5 or less triggers recomputation.

**Refused when**

- A goal score above 5 is entered; the user is told the score must be 5 or less and it is reset to 0.

**Edge cases**

- Negative scores are not rejected by this browser check.

**Porting notes**

- This handler only runs in the browser.

**Open questions**

- After the reset the previously earned score of the row may stay unchanged until another edit.

**Evidence** [appraisal.js L126–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.js#L126-L137) `<module>`

---

<a id="h-recruit-perf-169"></a>

### H-RECRUIT-PERF-169 · Appraisal: earned score and total score in the browser

`calculation` · trigger `client` · applies to Appraisal · confidence high

When the score or weightage of a goal row changes, or a row is removed, the form sets the row `score_earned` to score times `per_weightage` divided by 100, with missing values taken as 0 and no rounding, and then sets `total_score` to the sum of `score_earned` over the rows of `goals`.

**Formula**

score_earned = score * per_weightage / 100; total_score = sum(score_earned)

**Evidence** [appraisal.js L115–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.js#L115-L124) `<module>`; [appraisal.js L139–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.js#L139-L155) `<module>`

---

<a id="h-recruit-perf-170"></a>

### H-RECRUIT-PERF-170 · Appraisal Cycle: department choices and goal view

`defaulting` · trigger `client` · applies to Appraisal Cycle · confidence high

Department choices on an Appraisal Cycle are limited to the cycle company. A saved cycle offers a button opening the Goal tree filtered by company and by the cycle.

**Evidence** [appraisal_cycle.js L5–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.js#L5-L28) `<module>`

---

<a id="h-recruit-perf-171"></a>

### H-RECRUIT-PERF-171 · Appraisal Cycle: buttons by cycle status

`state` · trigger `client` · applies to Appraisal Cycle · confidence high

On a saved cycle whose `status` is not Completed the user can create appraisals. A cycle that is Not Started can be started, which sets `status` to In Progress and saves. A cycle In Progress can be marked completed, and a Completed cycle can be set back to In Progress and saved. The flag `appraisals_created`, supplied by the server when the form loads, decides which action is the main button: before any appraisal exists, creating appraisals is primary; afterwards, starting or completing is primary.

**Evidence** [appraisal_cycle.js L19–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.js#L19-L72) `<module>`

---

<a id="h-recruit-perf-172"></a>

### H-RECRUIT-PERF-172 · Appraisal Cycle: fetching employees

`automation` · trigger `client` · applies to Appraisal Cycle · confidence high

The fetch employees button calls the server method `set_employees`, redraws the `appraisees` table and marks the form as changed so that the user has to save it.

**Evidence** [appraisal_cycle.js L104–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.js#L104-L115) `<module>`

---

<a id="h-recruit-perf-173"></a>

### H-RECRUIT-PERF-173 · Appraisal Cycle: creating appraisals and completing the cycle

`automation` · trigger `client` · applies to Appraisal Cycle · confidence high

Creating appraisals calls the server method `create_appraisals` and reloads the form on success. Completing a cycle first asks the user to confirm, warning that linked appraisal feedback and goals can no longer be changed, then calls `complete_cycle` and reloads on success.

**Evidence** [appraisal_cycle.js L117–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.js#L117-L147) `<module>`

---

<a id="h-recruit-perf-174"></a>

### H-RECRUIT-PERF-174 · Appraisal Cycle: appraisal summary indicators

`report` · trigger `client` · applies to Appraisal Cycle · confidence high

A saved cycle calls `get_appraisal_cycle_summary` and shows four counts: appraisees, pending self appraisals, employees without feedback and employees without goals.

**Evidence** [appraisal_cycle.js L149–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.js#L149-L176) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-175"></a>

### H-RECRUIT-PERF-175 · Appraisal Cycle: suggestions for the final score formula

`defaulting` · trigger `client` · applies to Appraisal Cycle · confidence high

The formula editor (`final_score_formula`) suggests the names `goal_score`, `average_feedback_score` and `self_appraisal_score`, followed by the field names of Employee, Appraisal Cycle and Appraisal.

**Evidence** [appraisal_cycle.js L74–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_cycle/appraisal_cycle.js#L74-L102) `<module>`

---

<a id="h-recruit-perf-176"></a>

### H-RECRUIT-PERF-176 · Appraisal Template: editable columns of rating criteria

`data-model` · trigger `client` · applies to Appraisal Template · confidence high

In the rating criteria grid of an Appraisal Template only the `criteria` and `per_weightage` columns are editable inline, so no rating is entered on a template.

**Evidence** [appraisal_template.js L4–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal_template/appraisal_template.js#L4-L11) `<module>`

---

<a id="h-recruit-perf-177"></a>

### H-RECRUIT-PERF-177 · Employee Grade: choices for grade defaults

`validation` · trigger `client` · applies to Employee Grade · confidence medium

The `default_salary_structure` choices are limited to submitted salary structures (`docstatus` 1) that are active (`is_active` Yes). A filter for `default_leave_policy`, limited to submitted records, is also registered.

**Edge cases**

- The Employee Grade definition in this package has no `default_leave_policy` field of its own.

**Evidence** [employee_grade.js L4–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grade/employee_grade.js#L4-L24) `<module>`

---

<a id="h-recruit-perf-178"></a>

### H-RECRUIT-PERF-178 · Employee Grievance: who a grievance may be against

`validation` · trigger `client` · applies to Employee Grievance · confidence high

The party type of a grievance (`grievance_against_party`) can only be Company, Department, Employee Group, Employee Grade or Employee. When it is Employee and `raised_by` is filled, the person raising the grievance is removed from the `grievance_against` choices. These limits exist in the form only.

**Edge cases**

- The `grievance_against` choices are narrowed only by a change of `grievance_against_party`: opening a saved grievance, or changing `raised_by` afterwards, does not reapply the filter.

**Evidence** [employee_grievance.js L5–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.js#L5-L15) `<module>`; [employee_grievance.js L42–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.js#L42-L52) `<module>`

---

<a id="h-recruit-perf-179"></a>

### H-RECRUIT-PERF-179 · Employee Grievance: associated document types

`validation` · trigger `client` · applies to Employee Grievance · confidence high

The associated document type choices (`associated_document_type`) exclude child tables (`istable`), single records (`issingle`) and document types of the modules Setup, Core, Integrations, Automation, Website, Utilities, Event Streaming, Social, Chat, Data Migration, Printing, Desk and Custom.

**Evidence** [employee_grievance.js L16–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance.js#L16-L39) `<module>`

---

<a id="h-recruit-perf-180"></a>

### H-RECRUIT-PERF-180 · Employee Grievance: list status colours

`state` · trigger `client` · applies to Employee Grievance · confidence high

The grievance list colours rows by `status`: Open red, Investigated orange, Resolved green and Invalid grey. Drafts also show this status indicator.

**Evidence** [employee_grievance_list.js L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_grievance/employee_grievance_list.js#L1-L12) `<module>`

---

<a id="h-recruit-perf-181"></a>

### H-RECRUIT-PERF-181 · Employee Performance Feedback: reviewer defaults to the signed in employee

`defaulting` · trigger `client` · applies to Employee Performance Feedback · confidence high

When the form loads without a `reviewer`, it looks up the Employee whose `user_id` is the signed in user and fills that employee as reviewer. If there is none, the field stays empty.

**Evidence** [employee_performance_feedback.js L5–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.js#L5-L7) `<module>`; [employee_performance_feedback.js L43–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.js#L43-L52) `<module>`

---

<a id="h-recruit-perf-182"></a>

### H-RECRUIT-PERF-182 · Employee Performance Feedback: appraisal and reviewer choices

`validation` · trigger `client` · applies to Employee Performance Feedback · confidence high

Changing the employee clears `appraisal`. Appraisal choices are limited to appraisals of that employee, and the reviewer choices exclude the employee being reviewed, so self review is not offered in this form.

**Evidence** [employee_performance_feedback.js L9–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.js#L9-L41) `<module>`

---

<a id="h-recruit-perf-183"></a>

### H-RECRUIT-PERF-183 · Employee Performance Feedback: feedback criteria from the appraisal

`defaulting` · trigger `client` · applies to Employee Performance Feedback · confidence high

Choosing an appraisal while an employee is filled calls `set_feedback_criteria` and redraws the `feedback_ratings` table.

**Evidence** [employee_performance_feedback.js L17–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_performance_feedback/employee_performance_feedback.js#L17-L23) `<module>`

---

<a id="h-recruit-perf-184"></a>

### H-RECRUIT-PERF-184 · Employee Referral: actions on a pending referral

`state` · trigger `client` · applies to Employee Referral · confidence high

A submitted referral (`docstatus` 1) whose `status` is Pending offers two actions. Rejecting asks for confirmation, sets `status` to Rejected in the browser and saves; declining the confirmation tries to close the browser window. The primary action creates a job applicant through the server method `create_job_applicant` with the referral name.

**Evidence** [employee_referral.js L5–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.js#L5-L29) `<module>`; [employee_referral.js L57–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.js#L57-L64) `<module>`

---

<a id="h-recruit-perf-185"></a>

### H-RECRUIT-PERF-185 · Employee Referral: referral bonus action

`automation` · trigger `client` · applies to Employee Referral · confidence high

For a submitted referral with `status` Accepted, the form counts submitted Additional Salary records that reference the referral. Only when `is_applicable_for_referral_bonus` is ticked and the count is zero does it offer to create the Additional Salary, through the server method `create_additional_salary`, and opens the returned draft document.

**Evidence** [employee_referral.js L32–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.js#L32-L55) `<module>`; [employee_referral.js L66–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral.js#L66-L77) `<module>`

---

<a id="h-recruit-perf-186"></a>

### H-RECRUIT-PERF-186 · Employee Referral: list status colours

`state` · trigger `client` · applies to Employee Referral · confidence high

The referral list colours `status`: Pending grey, In Process orange, Accepted green and Rejected red.

**Evidence** [employee_referral_list.js L1–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_referral/employee_referral_list.js#L1-L14) `<module>`

---

<a id="h-recruit-perf-187"></a>

### H-RECRUIT-PERF-187 · Goal: choices on the goal form

`validation` · trigger `client` · applies to Goal · confidence high

A parent goal (`parent_goal`) must be chosen from group goals of the same employee other than the goal itself. Key result area (`kra`) choices come from the server query `get_kras_for_employee` for the employee and `appraisal_cycle`. Cycle choices exclude completed cycles and are limited to the goal company.

**Evidence** [goal.js L18–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.js#L18-L47) `<module>`

---

<a id="h-recruit-perf-188"></a>

### H-RECRUIT-PERF-188 · Goal: status actions on a goal form

`state` · trigger `client` · applies to Goal · confidence high

A saved goal whose `status` is not Completed offers status actions. Each sets `status` and saves: an Archived goal can be unarchived and a Closed goal reopened, both by setting the status to blank; any goal that is not Archived can be archived; any goal that is not Closed can be closed. The server decides the status that results from a blank value.

**Evidence** [goal.js L49–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.js#L49-L96) `<module>`

---

<a id="h-recruit-perf-189"></a>

### H-RECRUIT-PERF-189 · Goal: changing the key result area

`validation` · trigger `client` · applies to Goal · confidence high

Changing `kra` while no `appraisal_cycle` is chosen clears the value and asks the user to choose the cycle first. On a saved group goal the user is warned that all child goals will be moved to the same key result area; declining restores the stored value.

**Refused when**

- A key result area is set without an appraisal cycle; the user is asked to choose the cycle first and the value is cleared.

**Evidence** [goal.js L98–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.js#L98-L127) `<module>`

---

<a id="h-recruit-perf-190"></a>

### H-RECRUIT-PERF-190 · Goal: progress of group goals

`defaulting` · trigger `client` · applies to Goal · confidence high

Ticking `is_group` on an unsaved goal sets `progress` to 0. On a group goal the form states that progress is calculated automatically from the child goals.

**Evidence** [goal.js L5–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.js#L5-L16) `<module>`; [goal.js L129–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal.js#L129-L133) `<module>`

---

<a id="h-recruit-perf-191"></a>

### H-RECRUIT-PERF-191 · Goal: list colours and due date

`report` · trigger `client` · applies to Goal · confidence high

The goal list colours `status`: Pending yellow, In Progress orange, Completed green, Archived gray and Closed red. The `end_date` column is empty for missing dates and for Completed or Archived goals; otherwise it shows the time relative to now, red when the date is past and green when it is not.

**Evidence** [goal_list.js L1–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_list.js#L1-L32) `<module>`

---

<a id="h-recruit-perf-192"></a>

### H-RECRUIT-PERF-192 · Goal: bulk status update

`state` · trigger `client` · applies to Goal · confidence high

The list offers bulk completing, archiving, closing, unarchiving and reopening of selected goals. Group goals are skipped, and only goals in an allowed current status are sent: completing takes Pending or In Progress; archiving takes Pending, In Progress or Closed; closing takes Pending, In Progress or Archived; unarchiving takes Archived; reopening takes Closed. The user confirms first. Unarchiving and reopening send a blank status, the other actions send Completed, Archived or Closed.

**Evidence** [goal_list.js L34–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_list.js#L34-L90) `<module>`; [goal_list.js L141–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_list.js#L141-L155) `<module>`

---

<a id="h-recruit-perf-193"></a>

### H-RECRUIT-PERF-193 · Goal: bulk update refusals and messages

`validation` · trigger `client` · applies to Goal · confidence high

If no selected goal qualifies, or after a confirmed update, the user is told what was skipped: an empty selection is refused, selected group goals cannot be updated, and goals in other statuses cannot be changed by that action. The update itself calls the server method `update_status` with the status and goal names, then clears the selection and refreshes the list.

**Refused when**

- No goal is selected; the action is refused.
- Group goals are among the selection; the user is told their status cannot be updated.
- Goals in a status the action does not accept are selected; the user is told which statuses are accepted.
- The server call returns no result; the user is told the goals could not be updated.

**Evidence** [goal_list.js L59–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_list.js#L59-L60) `<module>`; [goal_list.js L92–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_list.js#L92-L139) `<module>`

---

<a id="h-recruit-perf-194"></a>

### H-RECRUIT-PERF-194 · Goal: goal tree display

`report` · trigger `client` · applies to Goal · confidence high

The goal tree is loaded through `get_children` and can be filtered by `company`, `appraisal_cycle` (cycles of that company), `employee` and a date range (`date_range`). A node shows its key result area, then either its completion count (`completion_count`) or its status colour. A node whose title differs from its label also shows the employee name.

**Evidence** [goal_tree.js L3–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_tree.js#L3-L40) `<module>`; [goal_tree.js L175–231](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_tree.js#L175-L231) `<module>`

---

<a id="h-recruit-perf-195"></a>

### H-RECRUIT-PERF-195 · Goal: adding a goal from the tree

`defaulting` · trigger `client` · applies to Goal · confidence high

New goals added from the tree through `add_tree_node` require `goal_name` and `employee`, and a `start_date`. The employee defaults to that of the selected node, else the signed in user employee. The start and end dates default to the first and last day of the current month. The cycle defaults to the tree filter, else the node cycle, and is offered among cycles of the company that are not completed. The key result area defaults to the node value and is mandatory when a cycle is chosen and there is no parent goal.

**Evidence** [goal_tree.js L41–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_tree.js#L41-L162) `<module>`; [goal_tree.js L163–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_tree.js#L163-L174) `<module>`; [goal_tree.js L214–216](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_tree.js#L214-L216) `<module>`

---

<a id="h-recruit-perf-196"></a>

### H-RECRUIT-PERF-196 · Goal: updating progress from the tree

`state` · trigger `client` · applies to Goal · confidence high

For a goal that has no children the tree offers to update `progress` with a typed percentage, or to mark it completed by setting 100, the second only when the status is not Completed. Both call `update_progress` and reload the tree on success.

**Refused when**

- The server call returns no result; the user is told the goal could not be updated.

**Evidence** [goal_tree.js L232–271](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_tree.js#L232-L271) `<module>`; [goal_tree.js L275–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/goal/goal_tree.js#L275-L299) `<module>`

---

<a id="h-recruit-perf-197"></a>

### H-RECRUIT-PERF-197 · HR Settings: sender account choices

`validation` · trigger `client` · applies to HR Settings · confidence high

The two sender account choices (`sender`, `hiring_sender`) are limited to email accounts that have outgoing mail enabled (`enable_outgoing` 1).

**Evidence** [hr_settings.js L5–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.js#L5-L19) `<module>`

---

<a id="h-recruit-perf-198"></a>

### H-RECRUIT-PERF-198 · HR Settings: cloud settings button

`integration` · trigger `client` · applies to HR Settings · confidence high

When the boot information says cloud settings are enabled, HR Settings offers a button that loads and opens the cloud settings screen, and shows an error message if it cannot be opened.

**Conditions**

- `cloud_settings` is enabled in the boot data.

**Evidence** [hr_settings.js L20–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.js#L20-L40) `<module>`

---

<a id="h-recruit-perf-199"></a>

### H-RECRUIT-PERF-199 · Interview: applicant choices and feedback loading

`validation` · trigger `client` · applies to Interview · confidence high

Applicant choices exclude applicants whose status is Rejected and, when the interview has a `designation`, are limited to that designation. A saved interview then loads the skill averages and the feedback.

**Evidence** [interview.js L5–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.js#L5-L25) `<module>`

---

<a id="h-recruit-perf-200"></a>

### H-RECRUIT-PERF-200 · Interview: interview type, applicant and interviewers

`defaulting` · trigger `client` · applies to Interview · confidence high

Changing `interview_type` clears `job_applicant` and replaces the `interview_details` table with the interviewers returned by `get_interviewers` for the type. Choosing an applicant before a type clears the applicant and refuses. When the interview has no designation, the applicant designation is fetched.

**Refused when**

- An applicant is chosen before the interview type; the user is told to select the type first.

**Evidence** [interview.js L202–232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.js#L202-L232) `<module>`

---

<a id="h-recruit-perf-201"></a>

### H-RECRUIT-PERF-201 · Interview: rescheduling

`state` · trigger `client` · applies to Interview · confidence high

A saved interview that is not cancelled and has `status` Pending offers rescheduling. The dialog requires a date and both times, prefilled from `scheduled_on`, `from_time` and `to_time`, and calls the server method `reschedule_interview`.

**Evidence** [interview.js L27–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.js#L27-L39) `<module>`; [interview.js L85–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.js#L85-L128) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-202"></a>

### H-RECRUIT-PERF-202 · Interview: who is offered feedback submission

`permission` · trigger `client` · applies to Interview · confidence high

On a saved, not cancelled interview, a user who already has an Interview Feedback for it that is not cancelled gets no feedback button. Otherwise a user listed in `interview_details` gets an active button to submit feedback, and any other user sees it disabled with a note that only interviewers can submit.

**Evidence** [interview.js L27–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.js#L27-L29) `<module>`; [interview.js L41–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.js#L41-L70) `<module>`

---

<a id="h-recruit-perf-203"></a>

### H-RECRUIT-PERF-203 · Interview: feedback dialog

`automation` · trigger `client` · applies to Interview · confidence high

Submitting feedback loads the expected skills of the `interview_type` through `get_expected_skill_set` and shows a dialog with a mandatory skill assessment table built from the Skill Assessment fields, a mandatory `result` of Cleared or Rejected, and an optional comment. Confirming calls `create_interview_feedback` with the entered values, the interview, the signed in user as interviewer and the job applicant.

**Evidence** [interview.js L72–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.js#L72-L83) `<module>`; [interview.js L130–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.js#L130-L200) `<module>`

---

<a id="h-recruit-perf-204"></a>

### H-RECRUIT-PERF-204 · Interview: feedback summary on the interview

`calculation` · trigger `client` · applies to Interview · confidence high

The interview shows its feedback with the average rating converted to a five point scale (`average_rating` times 5, rounded to 2 decimals), the average per skill, and the share of feedbacks in each of five star buckets. The bucket of a feedback is the floor of its `total_score` minus 1, and each share is a percentage of all feedbacks rounded to 1 decimal. Feedback text is HTML escaped.

**Edge cases**

- A `total_score` below 1 falls outside the five buckets.
- With no feedback every share is computed from a zero count over zero.

**Formula**

bucket = floor(total_score - 1); share = round(count * 100 / number of feedbacks, 1)

**Evidence** [interview.js L234–283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview.js#L234-L283) `<module>`

---

<a id="h-recruit-perf-205"></a>

### H-RECRUIT-PERF-205 · Interview: interview calendar

`report` · trigger `client` · applies to Interview · confidence high

Interviews are shown on a calendar and Gantt view, fetched by `get_events` and ordered by `scheduled_on`, with the event start and end taken from the `from` and `to` values it returns.

**Evidence** [interview_calendar.js L1–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview_calendar.js#L1-L13) `<module>`

---

<a id="h-recruit-perf-206"></a>

### H-RECRUIT-PERF-206 · Interview: list status colours

`state` · trigger `client` · applies to Interview · confidence high

The interview list colours `status`: Pending orange, Under Review blue, Cleared green and Rejected red, including drafts.

**Evidence** [interview_list.js L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview/interview_list.js#L1-L12) `<module>`

---

<a id="h-recruit-perf-207"></a>

### H-RECRUIT-PERF-207 · Interview Feedback: interview, skills and interviewer choices

`defaulting` · trigger `client` · applies to Interview Feedback · confidence high

Interview choices exclude cancelled interviews. Choosing an interview limits `interviewer` choices to the users returned by `get_applicable_interviewers`. When `interview_type` changes, the skill assessment table is replaced with the expected skills of the type. Cancelling linked documents from this form does not include the Interview.

**Evidence** [interview_feedback.js L5–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.js#L5-L45) `<module>`

---

<a id="h-recruit-perf-208"></a>

### H-RECRUIT-PERF-208 · Interview Feedback: interview before interviewer

`validation` · trigger `client` · applies to Interview Feedback · confidence high

Setting the interviewer while no interview is chosen is refused with a request to select the interview first. The statement meant to clear the field comes after the refusal and so is never reached.

**Refused when**

- An interviewer is set before an interview is chosen.

**Evidence** [interview_feedback.js L47–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_feedback/interview_feedback.js#L47-L52) `<module>`

---

<a id="h-recruit-perf-209"></a>

### H-RECRUIT-PERF-209 · Interview Round: create an interview from the record

`automation` · trigger `client` · applies to Interview Round · confidence medium

A saved Interview Round form offers a button that calls the server method `interview_round.interview_round.create_interview` with the record name as `interview_round` and opens the returned interview draft.

**Edge cases**

- The package defines no Interview Round document type, so this script appears to be left over and has no form to run on.

**Evidence** [interview_round.js L5–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_round/interview_round.js#L5-L11) `<module>`; [interview_round.js L26–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_round/interview_round.js#L26-L38) `<module>`

---

<a id="h-recruit-perf-210"></a>

### H-RECRUIT-PERF-210 · Interview Round: skills copied from the designation

`defaulting` · trigger `client` · applies to Interview Round · confidence medium

Choosing a `designation` on the Interview Round form clears `expected_skill_set` and adds one row per skill listed on that Designation.

**Edge cases**

- The package defines no Interview Round document type, so this script appears to be left over.

**Evidence** [interview_round.js L12–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_round/interview_round.js#L12-L25) `<module>`

---

<a id="h-recruit-perf-211"></a>

### H-RECRUIT-PERF-211 · Interview Type: create an interview from the record

`automation` · trigger `client` · applies to Interview Type · confidence high

A saved Interview Type form offers a button that calls the server method `interview_type.interview_type.create_interview` with the record name as `docname` and opens the returned interview draft.

**Evidence** [interview_type.js L5–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.js#L5-L11) `<module>`; [interview_type.js L26–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.js#L26-L38) `<module>`

---

<a id="h-recruit-perf-212"></a>

### H-RECRUIT-PERF-212 · Interview Type: skills copied from the designation

`defaulting` · trigger `client` · applies to Interview Type · confidence high

Choosing a `designation` on the Interview Type form clears `expected_skill_set` and adds one row per skill listed on that Designation.

**Evidence** [interview_type.js L12–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/interview_type/interview_type.js#L12-L25) `<module>`

---

<a id="h-recruit-perf-213"></a>

### H-RECRUIT-PERF-213 · Job Applicant: form setup

`defaulting` · trigger `client` · applies to Job Applicant · confidence high

The applicant email address for messages is `email_id`. The job opening choices (`job_title`) are limited to openings with status Open. An Employee can be created from the applicant through the server method `make_employee`. The form also adds previous and next record navigation when the toolbar does not already have it.

**Evidence** [job_applicant.js L7–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.js#L7-L35) `<module>`

---

<a id="h-recruit-perf-214"></a>

### H-RECRUIT-PERF-214 · Job Applicant: resume preview

`report` · trigger `client` · applies to Job Applicant · confidence high

When `resume_link` is filled, a link ending in .pdf is previewed inside the form and any other link gets a button that opens it in a new tab. Without a link both are hidden. The comparison with the .pdf ending is case sensitive.

**Evidence** [job_applicant.js L37–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.js#L37-L65) `<module>`

---

<a id="h-recruit-perf-215"></a>

### H-RECRUIT-PERF-215 · Job Applicant: shortlist, reject and schedule actions

`state` · trigger `client` · applies to Job Applicant · confidence high

A saved applicant whose `status` is Open can be shortlisted or rejected, which sets the status to Shortlisted or Rejected and saves. Any applicant that is neither Rejected nor Accepted can have an interview scheduled.

**Evidence** [job_applicant.js L66–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.js#L66-L85) `<module>`

---

<a id="h-recruit-perf-216"></a>

### H-RECRUIT-PERF-216 · Job Applicant: actions for an accepted applicant

`state` · trigger `client` · applies to Job Applicant · confidence high

For a saved applicant with status Accepted the form offers to show the linked employee or, when there is none, to create one. It also offers to view the linked job offer or to create one, prefilled with the applicant, the name and a designation taken from `job_opening` or `designation`, and hides or shows the related onboarding and offer link buttons accordingly.

**Edge cases**

- The Job Applicant definition has no `job_opening` field, so the designation value comes from `designation` unless a custom field supplies the other.

**Evidence** [job_applicant.js L87–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.js#L87-L117) `<module>`

---

<a id="h-recruit-perf-217"></a>

### H-RECRUIT-PERF-217 · Job Applicant: interview summary on the applicant

`report` · trigger `client` · applies to Job Applicant · confidence high

A saved applicant loads `get_interview_details` and shows the interviews with star ratings in a summary section.

**Evidence** [job_applicant.js L119–144](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.js#L119-L144) `<module>`

---

<a id="h-recruit-perf-218"></a>

### H-RECRUIT-PERF-218 · Job Applicant: schedule interview dialog

`automation` · trigger `client` · applies to Job Applicant · confidence high

The schedule dialog requires `interview_type`, a date `scheduled_on` defaulting to today, `from_time` and `to_time`, and lets the user edit a list of interviewers. Interview type choices are limited, when the applicant has a `designation`, to types of that designation or with none. Picking a type replaces the interviewers with those returned by `get_interviewers`. Confirming calls `schedule_interview`; on success the dialog closes and the interview summary reloads.

**Evidence** [job_applicant.js L146–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant.js#L146-L236) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-recruit-perf-219"></a>

### H-RECRUIT-PERF-219 · Job Applicant: list status colours

`state` · trigger `client` · applies to Job Applicant · confidence high

The applicant list colours `status`: Accepted green, Shortlisted blue, Open and Replied orange, Hold and Rejected red.

**Evidence** [job_applicant_list.js L4–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant_list.js#L4-L22) `<module>`

---

<a id="h-recruit-perf-220"></a>

### H-RECRUIT-PERF-220 · Job Applicant: hiring pipeline board

`integration` · trigger `client` · applies to Job Applicant · confidence high

Creating a kanban board for job applicants skips the standard dialog, calls `create_kanban_board` with the board name Hiring Pipeline and opens that board. Adding a card on a Job Applicant board opens a new applicant whose `status` is the column value.

**Evidence** [job_applicant_list.js L26–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant_list.js#L26-L42) `<module>`; [job_applicant_list.js L112–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant_list.js#L112-L130) `<module>`

---

<a id="h-recruit-perf-221"></a>

### H-RECRUIT-PERF-221 · Job Applicant: star rating on kanban cards

`state` · trigger `client` · applies to Job Applicant · confidence high

Clicking a star on a Job Applicant kanban card writes `applicant_rating` as a fraction of 5 stars, using half a star when the left half is clicked. Clicking the current value again sets 0. The card is updated after a successful write and restored if the write fails.

**Formula**

applicant_rating = (star number, minus one half for the left half) / 5

**Evidence** [job_applicant_list.js L46–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_applicant/job_applicant_list.js#L46-L110) `<module>`

---

<a id="h-recruit-perf-222"></a>

### H-RECRUIT-PERF-222 · Job Offer: choices on the job offer form

`validation` · trigger `client` · applies to Job Offer · confidence high

Term choices are limited to terms flagged `hr`; salary structures to submitted active ones of the offer company; departments to the company; `reports_to` to active employees of the company; and print formats to enabled formats for Job Offer.

**Evidence** [job_offer.js L7–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L7-L35) `<module>`

---

<a id="h-recruit-perf-223"></a>

### H-RECRUIT-PERF-223 · Job Offer: offer email content

`integration` · trigger `client` · applies to Job Offer · confidence high

The offer email goes to `applicant_email` with the print format of the offer, or Job Offer Classic when empty, and a subject naming the offer and the `designation`. The body greets the applicant, states the position and company, asks for acceptance by `offer_valid_till` when set and otherwise at the earliest, mentions `date_of_joining` when set, and signs off. Names are HTML escaped.

**Evidence** [job_offer.js L37–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L37-L39) `<module>`; [job_offer.js L159–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L159-L166) `<module>`; [job_offer.js L176–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L176-L199) `<module>`

---

<a id="h-recruit-perf-224"></a>

### H-RECRUIT-PERF-224 · Job Offer: when the offer can be emailed

`state` · trigger `client` · applies to Job Offer · confidence high

The email action appears only on a submitted offer (`docstatus` 1) whose `status` is Ready to Send or Awaiting Response. In the second case it is labelled as a resend and is not highlighted as the main action.

**Evidence** [job_offer.js L142–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L142-L157) `<module>`

---

<a id="h-recruit-perf-225"></a>

### H-RECRUIT-PERF-225 · Job Offer: create or show the employee

`automation` · trigger `client` · applies to Job Offer · confidence high

A saved, submitted offer with `status` Accepted and no linked employee offers to create one through the server method `make_employee`. When the form data carries a linked employee, an action to show that employee is offered.

**Evidence** [job_offer.js L90–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L90-L113) `<module>`; [job_offer.js L201–206](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L201-L206) `<module>`

---

<a id="h-recruit-perf-226"></a>

### H-RECRUIT-PERF-226 · Job Offer: offer terms from a template

`defaulting` · trigger `client` · applies to Job Offer · confidence high

Choosing a `job_offer_term_template` replaces all rows of `offer_terms` with the rows of the template. Clearing it leaves the rows unchanged.

**Evidence** [job_offer.js L56–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L56-L68) `<module>`

---

<a id="h-recruit-perf-227"></a>

### H-RECRUIT-PERF-227 · Job Offer: terms text from a terms record

`defaulting` · trigger `client` · applies to Job Offer · confidence high

Choosing a value in `select_terms` asks the server to render those terms against the offer and writes the result into `terms` when the call has no error. Clearing the field makes no call and leaves `terms` as it is.

**Evidence** [job_offer.js L49–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L49-L55) `<module>`

---

<a id="h-recruit-perf-228"></a>

### H-RECRUIT-PERF-228 · Job Offer: latest holiday list and leave policy

`defaulting` · trigger `client` · applies to Job Offer · confidence high

On a new offer, an empty `holiday_list` and an empty `leave_policy` are filled with the most recently created Holiday List and Leave Policy the user can list. A value already present is kept.

**Evidence** [job_offer.js L34–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L34-L34) `<module>`; [job_offer.js L425–440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L425-L440) `<module>`

---

<a id="h-recruit-perf-229"></a>

### H-RECRUIT-PERF-229 · Job Offer: leave allocations from the policy

`defaulting` · trigger `client` · applies to Job Offer · confidence high

Changing `leave_policy` rebuilds `leave_allocations` from the server method `get_leave_allocations`; clearing the policy empties the table.

**Evidence** [job_offer.js L70–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L70-L72) `<module>`; [job_offer.js L391–407](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L391-L407) `<module>`

---

<a id="h-recruit-perf-230"></a>

### H-RECRUIT-PERF-230 · Job Offer: holiday summary

`defaulting` · trigger `client` · applies to Job Offer · confidence high

Changing `holiday_list` loads `get_holiday_summary` and writes the returned values, but only if the list is still the same when the answer arrives. Clearing the list sets `weekly_off_days` to empty and `total_public_holidays` to 0.

**Evidence** [job_offer.js L74–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L74-L76) `<module>`; [job_offer.js L409–423](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L409-L423) `<module>`

---

<a id="h-recruit-perf-231"></a>

### H-RECRUIT-PERF-231 · Job Offer: calculation basis follows the salary structure

`defaulting` · trigger `client` · applies to Job Offer · confidence high

When `salary_structure` changes, a structure with no basis gets `calculate_component_amount_from` set to Base and Variable, and removing the structure blanks the basis. When the basis is changed this way the recalculation follows from that change; otherwise it is run directly.

**Evidence** [job_offer.js L41–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L41-L47) `<module>`; [job_offer.js L208–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L208-L221) `<module>`

---

<a id="h-recruit-perf-232"></a>

### H-RECRUIT-PERF-232 · Job Offer: reselecting the grade restores base pay

`defaulting` · trigger `client` · applies to Job Offer · confidence high

Selecting again the grade already on the offer reads the grade `default_base_pay` and writes it to `base`, only if the basis is not CTC, the grade and base are unchanged while waiting, and the default is non-zero and different.

**Evidence** [job_offer.js L223–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L223-L245) `<module>`

---

<a id="h-recruit-perf-233"></a>

### H-RECRUIT-PERF-233 · Job Offer: when the pay breakup is recalculated

`calculation` · trigger `client` · applies to Job Offer · confidence high

Recalculation is skipped while one is already running, and is then queued. Without a `salary_structure` the breakup is cleared. Otherwise it runs only when a basis is chosen and the driving amount, `ctc` for the CTC basis or `base` for the other, is non-zero. The server method `get_compensation_details` receives the whole offer. Its answer is discarded if it is empty or the inputs changed meanwhile.

**Evidence** [job_offer.js L255–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L255-L282) `<module>`; [job_offer.js L284–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L284-L288) `<module>`

---

<a id="h-recruit-perf-234"></a>

### H-RECRUIT-PERF-234 · Job Offer: clearing the pay breakup

`state` · trigger `client` · applies to Job Offer · confidence high

Clearing compensation empties `ctc_breakup` and sets `gross` to 0, and does nothing when both are already empty.

**Evidence** [job_offer.js L247–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L247-L253) `<module>`

---

<a id="h-recruit-perf-235"></a>

### H-RECRUIT-PERF-235 · Job Offer: inputs that trigger recalculation

`automation` · trigger `client` · applies to Job Offer · confidence high

A change to any of `calculate_component_amount_from`, `base`, `variable`, `ctc`, `company`, `grade`, `branch`, `employment_type`, `department`, `designation`, `date_of_joining` or `offer_date` recalculates the pay. To detect stale answers, the form compares a snapshot of `salary_structure`, these inputs and bound custom fields, leaving out the amount being solved for (`base` under the CTC basis, `ctc` otherwise). A queued request is run after the current one only if the snapshot differs.

**Evidence** [job_offer.js L290–301](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L290-L301) `<module>`; [job_offer.js L360–389](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L360-L389) `<module>`

---

<a id="h-recruit-perf-236"></a>

### H-RECRUIT-PERF-236 · Job Offer: custom regional inputs

`automation` · trigger `client` · applies to Job Offer · confidence high

Every custom field on the Job Offer form is bound, once per browser session, so that changing it recalculates the pay breakup.

**Evidence** [job_offer.js L90–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L90-L95) `<module>`; [job_offer.js L328–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L328-L341) `<module>`

---

<a id="h-recruit-perf-237"></a>

### H-RECRUIT-PERF-237 · Job Offer: applying the calculated pay

`calculation` · trigger `client` · applies to Job Offer · confidence high

A returned calculation writes `base`, `ctc` and `gross`, then replaces `ctc_breakup` with the returned components. The first time a breakup appears the form scrolls to it. When the server flags `ctc_adjusted`, the user is told that CTC was set to the closest amount the salary structure can produce, shown in the offer currency.

**Evidence** [job_offer.js L303–326](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L303-L326) `<module>`

---

<a id="h-recruit-perf-238"></a>

### H-RECRUIT-PERF-238 · Job Offer: per cycle column label

`report` · trigger `client` · applies to Job Offer · confidence high

When a structure is chosen, and again on every refresh of an offer that has one, the `per_cycle` column of the breakup is relabelled with the `payroll_frequency` of the Salary Structure.

**Evidence** [job_offer.js L41–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L41-L43) `<module>`; [job_offer.js L343–358](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L343-L358) `<module>`; [job_offer.js L90–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L90-L91) `<module>`

---

<a id="h-recruit-perf-239"></a>

### H-RECRUIT-PERF-239 · Job Offer: offer letter preview

`report` · trigger `client` · applies to Job Offer · confidence high

The offer letter preview is redrawn on refresh, on opening the printing tab and when the print format, signature or letter head changes. The chosen letter head (`letter_head`) is sent with the preview request, and when the field is empty the request asks for no letter head (`no_letterhead`). The answer to an older preview request is discarded. For a cancelled offer (`docstatus` 2) no print format is passed, so the preview is left empty, as it also is when no print format is chosen.

**Evidence** [job_offer.js L78–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L78-L88) `<module>`; [job_offer.js L115–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L115-L119) `<module>`; [job_offer.js L168–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L168-L174) `<module>`; [print_utils.js L12–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/print_utils.js#L12-L45) `render_print_preview`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="h-recruit-perf-240"></a>

### H-RECRUIT-PERF-240 · Job Offer: usage telemetry

`integration` · trigger `client` · applies to Job Offer · confidence high

When telemetry is enabled, the form records once per document and tab that a tab was viewed, with whether the offer is new and its `docstatus`, and records the opening of the offer email.

**Edge cases**

- The email event is raised from the email button handler.

**Evidence** [job_offer.js L123–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.js#L123-L140) `<module>`

---
