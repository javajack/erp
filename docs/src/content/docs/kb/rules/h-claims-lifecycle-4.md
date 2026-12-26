---
title: "H-CLAIMS-LIFECYCLE: rules 361 to 480"
description: "Rule catalogue for Expense claims, advances, full and final settlement and employee lifecycle, part 4 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 6 for [Expense claims, advances, full and final settlement and employee lifecycle](/kb/hr/h-claims-lifecycle/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-claims-lifecycle-361"></a>

### H-CLAIMS-LIFECYCLE-361 · Employee Boarding Activity · User

`data-model` · trigger `called-by:DocType` · applies to Employee Boarding Activity · confidence high

The Link field `user` links to User. Show it when `role` is empty.

**Conditions**

- Show it when `role` is empty.

**Edge cases**

- Show it when `role` is empty.

**Evidence** [employee_boarding_activity.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.py#L8-L8) `<module>`; [employee_boarding_activity.json L29–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L29-L37) `<module>`

---

<a id="h-claims-lifecycle-362"></a>

### H-CLAIMS-LIFECYCLE-362 · Employee Boarding Activity · Role

`data-model` · trigger `called-by:DocType` · applies to Employee Boarding Activity · confidence high

The Link field `role` links to Role. Show it when `user` is empty.

**Conditions**

- Show it when `user` is empty.

**Edge cases**

- Show it when `user` is empty.

**Evidence** [employee_boarding_activity.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.py#L8-L8) `<module>`; [employee_boarding_activity.json L38–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L38-L45) `<module>`

---

<a id="h-claims-lifecycle-363"></a>

### H-CLAIMS-LIFECYCLE-363 · Employee Boarding Activity · Task and Task Weight

`data-model` · trigger `called-by:DocType` · applies to Employee Boarding Activity · confidence high

The Link field `task` links to Task and is read-only, excluded on copy. The Float field `task_weight` holds a numeric value and is restricted to nonnegative values.

**Conditions**

- The Link field `task` links to Task and is read-only, excluded on copy.

**Evidence** [employee_boarding_activity.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.py#L8-L8) `<module>`; [employee_boarding_activity.json L50–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L50-L63) `<module>`

---

<a id="h-claims-lifecycle-364"></a>

### H-CLAIMS-LIFECYCLE-364 · Employee Boarding Activity · Required for Employee Creation

`data-model` · trigger `called-by:DocType` · applies to Employee Boarding Activity · confidence high

The Check field `required_for_employee_creation` holds a boolean choice. Its default is 0. Show it when the parent is Employee Onboarding or Employee Onboarding Template.

**Conditions**

- Show it when the parent is Employee Onboarding or Employee Onboarding Template.

**Evidence** [employee_boarding_activity.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.py#L8-L8) `<module>`; [employee_boarding_activity.json L64–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L64-L71) `<module>`

---

<a id="h-claims-lifecycle-365"></a>

### H-CLAIMS-LIFECYCLE-365 · Employee Boarding Activity · Description and Duration (Days)

`data-model` · trigger `called-by:DocType` · applies to Employee Boarding Activity · confidence high

The Text Editor field `description` holds text or display content. The Int field `duration` holds a numeric value and is restricted to nonnegative values.

**Evidence** [employee_boarding_activity.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.py#L8-L8) `<module>`; [employee_boarding_activity.json L76–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L76-L88) `<module>`

---

<a id="h-claims-lifecycle-366"></a>

### H-CLAIMS-LIFECYCLE-366 · Employee Boarding Activity · Begin On (Days)

`data-model` · trigger `called-by:DocType` · applies to Employee Boarding Activity · confidence high

The Int field `begin_on` holds a numeric value and is restricted to nonnegative values.

**Evidence** [employee_boarding_activity.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.py#L8-L8) `<module>`; [employee_boarding_activity.json L89–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_boarding_activity/employee_boarding_activity.json#L89-L96) `<module>`

---

<a id="h-claims-lifecycle-367"></a>

### H-CLAIMS-LIFECYCLE-367 · Employee Onboarding · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

Employee Onboarding is defined as a submittable document. Generate identifiers with the pattern `HR-EMP-ONB-.YYYY.-.#####`, where the hash positions form the counter. Use `employee_name` for display. The definition enables change tracking. Default ordering is by `creation` descending.

**Conditions**

- Generate identifiers with the pattern `HR-EMP-ONB-.YYYY.-.#####`, where the hash positions form the counter.

**Steps**

1. Employee Onboarding is defined as a submittable document.
2. Generate identifiers with the pattern `HR-EMP-ONB-.YYYY.-.#####`, where the hash positions form the counter.
3. Use `employee_name` for display.
4. The definition enables change tracking.
5. Default ordering is by `creation` descending.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L183–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L183-L183) `<module>`; [employee_onboarding.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L3-L3) `<module>`; [employee_onboarding.json L226–226](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L226-L226) `<module>`; [employee_onboarding.json L227–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L227-L228) `<module>`; [employee_onboarding.json L178–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L178-L178) `<module>`; [employee_onboarding.json L223–223](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L223-L223) `<module>`; [employee_onboarding.json L224–224](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L224-L224) `<module>`

---

<a id="h-claims-lifecycle-368"></a>

### H-CLAIMS-LIFECYCLE-368 · Employee Onboarding · role grants

`permission` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

At permission level 0 the System Manager role receives the following rights on Employee Onboarding — amend, cancel, create, delete, email, export, print, read, report, share, submit, write. At permission level 0 the HR Manager role receives the following rights on Employee Onboarding — amend, cancel, create, export, print, read, share, submit, write. At permission level 0 the HR User role receives the following rights on Employee Onboarding — create, read, report, write.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L186–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L186-L221) `<module>`

---

<a id="h-claims-lifecycle-369"></a>

### H-CLAIMS-LIFECYCLE-369 · Employee Onboarding · Job Offer

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

The Link field `job_offer` links to Job Offer and is required.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L33–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L33-L39) `<module>`

---

<a id="h-claims-lifecycle-370"></a>

### H-CLAIMS-LIFECYCLE-370 · Employee Onboarding · Job Applicant

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

The Link field `job_applicant` links to Job Applicant. Fetch its value from `job_offer.job_applicant`. Show it when `job_applicant` is set.

**Conditions**

- Show it when `job_applicant` is set.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L40–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L40-L47) `<module>`

---

<a id="h-claims-lifecycle-371"></a>

### H-CLAIMS-LIFECYCLE-371 · Employee Onboarding · Employee Name and Employee

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

The Data field `employee_name` holds text or display content and is required. Fetch its value from `job_offer.applicant_name`. The Link field `employee` links to Employee and is read-only.

**Conditions**

- The Link field `employee` links to Employee and is read-only.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L48–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L48-L62) `<module>`

---

<a id="h-claims-lifecycle-372"></a>

### H-CLAIMS-LIFECYCLE-372 · Employee Onboarding · Date of Joining and Boarding Status

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

The Date field `date_of_joining` holds a calendar date and is required. The Select field `boarding_status` offers Pending, In Process, Completed and is read-only, allowed to change after submission. Its default is Pending.

**Conditions**

- The Select field `boarding_status` offers Pending, In Process, Completed and is read-only, allowed to change after submission.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L63–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L63-L78) `<module>`

---

<a id="h-claims-lifecycle-373"></a>

### H-CLAIMS-LIFECYCLE-373 · Employee Onboarding · Notify users by email and Employee Onboarding Template

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

The Check field `notify_users_by_email` holds a boolean choice and is allowed to change after submission. Its default is 0. The Link field `employee_onboarding_template` links to Employee Onboarding Template.

**Conditions**

- The Check field `notify_users_by_email` holds a boolean choice and is allowed to change after submission.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L79–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L79-L95) `<module>`

---

<a id="h-claims-lifecycle-374"></a>

### H-CLAIMS-LIFECYCLE-374 · Employee Onboarding · Company and Department

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

The Link field `company` links to Company and is required. Fetch its value from `employee_onboarding_template.company`. The Link field `department` links to Department. Fetch its value from `employee_onboarding_template.department`.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L96–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L96-L111) `<module>`

---

<a id="h-claims-lifecycle-375"></a>

### H-CLAIMS-LIFECYCLE-375 · Employee Onboarding · Designation and Employee Grade

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

The Link field `designation` links to Designation. Fetch its value from `employee_onboarding_template.designation`. The Link field `employee_grade` links to Employee Grade. Fetch its value from `employee_onboarding_template.employee_grade`.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L112–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L112-L126) `<module>`

---

<a id="h-claims-lifecycle-376"></a>

### H-CLAIMS-LIFECYCLE-376 · Employee Onboarding · Project and Activities

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

The Link field `project` links to Project and is read-only. The Table field `activities` contains Employee Boarding Activity and is allowed to change after submission.

**Conditions**

- The Link field `project` links to Project and is read-only.
- The Table field `activities` contains Employee Boarding Activity and is allowed to change after submission.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L127–145](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L127-L145) `<module>`

---

<a id="h-claims-lifecycle-377"></a>

### H-CLAIMS-LIFECYCLE-377 · Employee Onboarding · Amended From and Onboarding Begins On

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

The Link field `amended_from` links to Employee Onboarding and is read-only, excluded on copy. The Date field `boarding_begins_on` holds a calendar date and is required.

**Conditions**

- The Link field `amended_from` links to Employee Onboarding and is read-only, excluded on copy.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L146–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L146-L169) `<module>`

---

<a id="h-claims-lifecycle-378"></a>

### H-CLAIMS-LIFECYCLE-378 · Employee Onboarding · Holiday List

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding · confidence high

On Employee Onboarding, the Link field `holiday_list` links to Holiday List.

**Evidence** [employee_onboarding.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.py#L17-L17) `<module>`; [employee_onboarding.json L170–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding/employee_onboarding.json#L170-L175) `<module>`

---

<a id="h-claims-lifecycle-379"></a>

### H-CLAIMS-LIFECYCLE-379 · Employee Onboarding Template · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Employee Onboarding Template · confidence high

Employee Onboarding Template is defined as a standalone record without submission. Generate identifiers with the pattern `HR-EMP-ONT-.#####`, where the hash positions form the counter. Use `title` for display. The definition enables import, change tracking. Default ordering is by `creation` descending. Links to this record display its title (`show_title_field_in_link`).

**Conditions**

- Employee Onboarding Template is defined as a standalone record without submission.
- Generate identifiers with the pattern `HR-EMP-ONT-.#####`, where the hash positions form the counter.

**Steps**

1. Employee Onboarding Template is defined as a standalone record without submission.
2. Generate identifiers with the pattern `HR-EMP-ONT-.#####`, where the hash positions form the counter.
3. Use `title` for display.
4. The definition enables import, change tracking.
5. Default ordering is by `creation` descending.
6. Links to this record display its title (`show_title_field_in_link`).

**Evidence** [employee_onboarding_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.py#L8-L8) `<module>`; [employee_onboarding_template.json L77–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L77-L77) `<module>`; [employee_onboarding_template.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L4-L4) `<module>`; [employee_onboarding_template.json L114–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L114-L114) `<module>`; [employee_onboarding_template.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L3-L3) `<module>`; [employee_onboarding_template.json L115–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L115-L116) `<module>`; [employee_onboarding_template.json L111–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L111-L111) `<module>`; [employee_onboarding_template.json L112–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L112-L112) `<module>`; [employee_onboarding_template.json L110–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L110-L110) `<module>`

---

<a id="h-claims-lifecycle-380"></a>

### H-CLAIMS-LIFECYCLE-380 · Employee Onboarding Template · role grants

`permission` · trigger `called-by:DocType` · applies to Employee Onboarding Template · confidence high

At permission level 0 the System Manager role receives the following rights on Employee Onboarding Template — create, delete, email, export, print, read, report, share, write. At permission level 0 the HR User role receives the following rights on Employee Onboarding Template — create, read, report, write. At permission level 0 the HR Manager role receives the following rights on Employee Onboarding Template — create, delete, export, read, report, write.

**Evidence** [employee_onboarding_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.py#L8-L8) `<module>`; [employee_onboarding_template.json L79–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L79-L108) `<module>`

---

<a id="h-claims-lifecycle-381"></a>

### H-CLAIMS-LIFECYCLE-381 · Employee Onboarding Template · Title and Company

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding Template · confidence high

The Data field `title` holds text or display content and is required. The Link field `company` links to Company. The `title` value is translatable.

**Evidence** [employee_onboarding_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.py#L8-L8) `<module>`; [employee_onboarding_template.json L21–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L21-L34) `<module>`

---

<a id="h-claims-lifecycle-382"></a>

### H-CLAIMS-LIFECYCLE-382 · Employee Onboarding Template · Department and Designation

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding Template · confidence high

The Link field `department` links to Department. The Link field `designation` links to Designation.

**Evidence** [employee_onboarding_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.py#L8-L8) `<module>`; [employee_onboarding_template.json L35–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L35-L52) `<module>`

---

<a id="h-claims-lifecycle-383"></a>

### H-CLAIMS-LIFECYCLE-383 · Employee Onboarding Template · Employee Grade and Activities

`data-model` · trigger `called-by:DocType` · applies to Employee Onboarding Template · confidence high

The Link field `employee_grade` links to Employee Grade. The Table field `activities` contains Employee Boarding Activity.

**Evidence** [employee_onboarding_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.py#L8-L8) `<module>`; [employee_onboarding_template.json L53–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_onboarding_template/employee_onboarding_template.json#L53-L70) `<module>`

---

<a id="h-claims-lifecycle-384"></a>

### H-CLAIMS-LIFECYCLE-384 · Employee Promotion · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

Employee Promotion is defined as a submittable document. Generate identifiers with the pattern `HR-EMP-PRO-.YYYY.-.#####`, where the hash positions form the counter. Use `employee_name` for display. The definition enables change tracking. Default ordering is by `creation` descending.

**Conditions**

- Generate identifiers with the pattern `HR-EMP-PRO-.YYYY.-.#####`, where the hash positions form the counter.

**Steps**

1. Employee Promotion is defined as a submittable document.
2. Generate identifiers with the pattern `HR-EMP-PRO-.YYYY.-.#####`, where the hash positions form the counter.
3. Use `employee_name` for display.
4. The definition enables change tracking.
5. Default ordering is by `creation` descending.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L292–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L292-L292) `<module>`; [employee_promotion.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L3-L3) `<module>`; [employee_promotion.json L337–337](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L337-L337) `<module>`; [employee_promotion.json L338–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L338-L339) `<module>`; [employee_promotion.json L287–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L287-L287) `<module>`; [employee_promotion.json L334–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L334-L334) `<module>`; [employee_promotion.json L335–335](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L335-L335) `<module>`

---

<a id="h-claims-lifecycle-385"></a>

### H-CLAIMS-LIFECYCLE-385 · Employee Promotion · role grants

`permission` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

At permission level 0 the Employee role receives the following rights on Employee Promotion — email, export, print, read, report, share. At permission level 0 the HR User role receives the following rights on Employee Promotion — create, email, export, print, read, report, share, submit, write. At permission level 0 the HR Manager role receives the following rights on Employee Promotion — amend, cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L295–332](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L295-L332) `<module>`

---

<a id="h-claims-lifecycle-386"></a>

### H-CLAIMS-LIFECYCLE-386 · Employee Promotion · Employee and Employee Name

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Link field `employee` links to Employee and is required. The Data field `employee_name` holds text or display content and is read-only. Fetch its value from `employee.employee_name`.

**Conditions**

- The Data field `employee_name` holds text or display content and is read-only.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L48–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L48-L62) `<module>`

---

<a id="h-claims-lifecycle-387"></a>

### H-CLAIMS-LIFECYCLE-387 · Employee Promotion · Employee Email and Department

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Data field `employee_email` uses format Email and is read-only, hidden. The Link field `department` links to Department and is read-only. Fetch its value from `employee.department`.

**Conditions**

- The Data field `employee_email` uses format Email and is read-only, hidden.
- The Link field `department` links to Department and is read-only.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L63–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L63-L78) `<module>`

---

<a id="h-claims-lifecycle-388"></a>

### H-CLAIMS-LIFECYCLE-388 · Employee Promotion · Promotion Date and Company

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Date field `promotion_date` holds a calendar date and is required. Its default is Today. The Link field `company` links to Company. Fetch its value from `employee.company`.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L83-L96) `<module>`

---

<a id="h-claims-lifecycle-389"></a>

### H-CLAIMS-LIFECYCLE-389 · Employee Promotion · promotion_details and Amended From

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Table field `promotion_details` contains Employee Property History. The Link field `amended_from` links to Employee Promotion and is read-only, excluded on copy.

**Conditions**

- The Link field `amended_from` links to Employee Promotion and is read-only, excluded on copy.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L103–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L103-L116) `<module>`

---

<a id="h-claims-lifecycle-390"></a>

### H-CLAIMS-LIFECYCLE-390 · Employee Promotion · Salary Currency

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Link field `salary_currency` links to Currency and is read-only. Fetch its value from `employee.salary_currency`.

**Conditions**

- The Link field `salary_currency` links to Currency and is read-only.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L126–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L126-L133) `<module>`

---

<a id="h-claims-lifecycle-391"></a>

### H-CLAIMS-LIFECYCLE-391 · Employee Promotion · Current CTC

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Currency field `current_ctc` uses the currency specified by `salary_currency` and is restricted to nonnegative values, read-only. Show it when `current_ctc` is set.

**Conditions**

- Show it when `current_ctc` is set.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L134–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L134-L142) `<module>`

---

<a id="h-claims-lifecycle-392"></a>

### H-CLAIMS-LIFECYCLE-392 · Employee Promotion · Revised CTC

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Currency field `revised_ctc` uses the currency specified by `salary_currency` and is restricted to nonnegative values.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L143–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L143-L149) `<module>`

---

<a id="h-claims-lifecycle-393"></a>

### H-CLAIMS-LIFECYCLE-393 · Employee Promotion · ctc_breakup_section

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The `ctc_breakup_section` section groups related form fields. Show it when the `ctc_breakup` table contains rows.

**Conditions**

- Show it when the `ctc_breakup` table contains rows.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L150–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L150-L154) `<module>`

---

<a id="h-claims-lifecycle-394"></a>

### H-CLAIMS-LIFECYCLE-394 · Employee Promotion · Revised CTC Break-up and Print Format

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Table field `ctc_breakup` contains Job Offer Component and is read-only. The Link field `letter_print_format` links to Print Format and is allowed to change after submission. Its default is Promotion Letter with Salary Break-up.

**Conditions**

- The Table field `ctc_breakup` contains Job Offer Component and is read-only.
- The Link field `letter_print_format` links to Print Format and is allowed to change after submission.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L155–185](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L155-L185) `<module>`

---

<a id="h-claims-lifecycle-395"></a>

### H-CLAIMS-LIFECYCLE-395 · Employee Promotion · Sign to show on promotion letter and Letter Head

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Attach Image field `signature` holds an attachment and is allowed to change after submission. The Link field `letter_head` links to Letter Head and is allowed to change after submission. Fetch its value from `company.default_letter_head` only when empty.

**Conditions**

- Fetch its value from `company.default_letter_head` only when empty.

**Edge cases**

- Fetch its value from `company.default_letter_head` only when empty.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L186–206](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L186-L206) `<module>`

---

<a id="h-claims-lifecycle-396"></a>

### H-CLAIMS-LIFECYCLE-396 · Employee Promotion · Select Terms and Conditions and Terms and Conditions

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Link field `select_terms` links to Terms and Conditions and is allowed to change after submission. The Text Editor field `terms` holds text or display content and is allowed to change after submission.

**Conditions**

- The Link field `select_terms` links to Terms and Conditions and is allowed to change after submission.
- The Text Editor field `terms` holds text or display content and is allowed to change after submission.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L207–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L207-L220) `<module>`

---

<a id="h-claims-lifecycle-397"></a>

### H-CLAIMS-LIFECYCLE-397 · Employee Promotion · letter_preview_section

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The `letter_preview_section` section groups related form fields. Show it when `letter_print_format` is set.

**Conditions**

- Show it when `letter_print_format` is set.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L221–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L221-L225) `<module>`

---

<a id="h-claims-lifecycle-398"></a>

### H-CLAIMS-LIFECYCLE-398 · Employee Promotion · Preview and Current Salary Structure Assignment

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The HTML field `letter_preview` holds text or display content. The Link field `current_salary_structure_assignment` links to Salary Structure Assignment and is read-only.

**Conditions**

- The Link field `current_salary_structure_assignment` links to Salary Structure Assignment and is read-only.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L226–238](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L226-L238) `<module>`

---

<a id="h-claims-lifecycle-399"></a>

### H-CLAIMS-LIFECYCLE-399 · Employee Promotion · Current Salary Structure

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Link field `current_salary_structure` links to Salary Structure and is read-only. Show it when `current_salary_structure_assignment` is set.

**Conditions**

- Show it when `current_salary_structure_assignment` is set.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L239–246](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L239-L246) `<module>`

---

<a id="h-claims-lifecycle-400"></a>

### H-CLAIMS-LIFECYCLE-400 · Employee Promotion · Current Base

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Currency field `current_base` uses the currency specified by `salary_currency` and is restricted to nonnegative values, read-only. Show it when `current_salary_structure_assignment` is set.

**Conditions**

- Show it when `current_salary_structure_assignment` is set.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L247–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L247-L255) `<module>`

---

<a id="h-claims-lifecycle-401"></a>

### H-CLAIMS-LIFECYCLE-401 · Employee Promotion · Salary Structure

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Link field `salary_structure` links to Salary Structure. Require it when `revised_base` is set.

**Conditions**

- Require it when `revised_base` is set.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L256–262](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L256-L262) `<module>`

---

<a id="h-claims-lifecycle-402"></a>

### H-CLAIMS-LIFECYCLE-402 · Employee Promotion · Revised Base

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The Currency field `revised_base` uses the currency specified by `salary_currency` and is restricted to nonnegative values.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L263–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L263-L269) `<module>`

---

<a id="h-claims-lifecycle-403"></a>

### H-CLAIMS-LIFECYCLE-403 · Employee Promotion · Revised Salary Structure Assignment

`data-model` · trigger `called-by:DocType` · applies to Employee Promotion · confidence high

The HTML field `revised_salary_structure_assignment` holds text or display content. Show it when the document is submitted.

**Conditions**

- Show it when the document is submitted.

**Evidence** [employee_promotion.py L24–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L24-L24) `<module>`; [employee_promotion.json L279–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.json#L279-L284) `<module>`

---

<a id="h-claims-lifecycle-404"></a>

### H-CLAIMS-LIFECYCLE-404 · Employee Property History · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Employee Property History · confidence high

Employee Property History is defined as a child table. The definition enables change tracking. Default ordering is by `creation` descending.

**Evidence** [employee_property_history.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.py#L8-L8) `<module>`; [employee_property_history.json L51–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.json#L51-L51) `<module>`; [employee_property_history.json L58–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.json#L58-L59) `<module>`; [employee_property_history.json L46–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.json#L46-L46) `<module>`; [employee_property_history.json L55–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.json#L55-L55) `<module>`; [employee_property_history.json L56–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.json#L56-L56) `<module>`

---

<a id="h-claims-lifecycle-405"></a>

### H-CLAIMS-LIFECYCLE-405 · Employee Property History · Property and Current

`data-model` · trigger `called-by:DocType` · applies to Employee Property History · confidence high

The Data field `property` holds text or display content and is read-only. The Data field `current` holds text or display content and is read-only.

**Conditions**

- The Data field `property` holds text or display content and is read-only.
- The Data field `current` holds text or display content and is read-only.

**Evidence** [employee_property_history.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.py#L8-L8) `<module>`; [employee_property_history.json L14–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.json#L14-L29) `<module>`

---

<a id="h-claims-lifecycle-406"></a>

### H-CLAIMS-LIFECYCLE-406 · Employee Property History · New and Field Name

`data-model` · trigger `called-by:DocType` · applies to Employee Property History · confidence high

The Data field `new` holds text or display content and is read-only. The Data field `fieldname` holds text or display content and is read-only, hidden.

**Conditions**

- The Data field `new` holds text or display content and is read-only.
- The Data field `fieldname` holds text or display content and is read-only, hidden.

**Evidence** [employee_property_history.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.py#L8-L8) `<module>`; [employee_property_history.json L30–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_property_history/employee_property_history.json#L30-L44) `<module>`

---

<a id="h-claims-lifecycle-407"></a>

### H-CLAIMS-LIFECYCLE-407 · Employee Separation · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

Employee Separation is defined as a submittable document. Generate identifiers with the pattern `HR-EMP-SEP-.YYYY.-.#####`, where the hash positions form the counter. Use `employee_name` for display. The definition enables change tracking. Default ordering is by `creation` descending. Quick entry is enabled (`quick_entry`).

**Conditions**

- Generate identifiers with the pattern `HR-EMP-SEP-.YYYY.-.#####`, where the hash positions form the counter.

**Steps**

1. Employee Separation is defined as a submittable document.
2. Generate identifiers with the pattern `HR-EMP-SEP-.YYYY.-.#####`, where the hash positions form the counter.
3. Use `employee_name` for display.
4. The definition enables change tracking.
5. Default ordering is by `creation` descending.
6. Quick entry is enabled (`quick_entry`).

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L163–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L163-L163) `<module>`; [employee_separation.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L3-L3) `<module>`; [employee_separation.json L200–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L200-L200) `<module>`; [employee_separation.json L201–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L201-L202) `<module>`; [employee_separation.json L158–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L158-L158) `<module>`; [employee_separation.json L197–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L197-L197) `<module>`; [employee_separation.json L198–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L198-L198) `<module>`; [employee_separation.json L195–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L195-L195) `<module>`

---

<a id="h-claims-lifecycle-408"></a>

### H-CLAIMS-LIFECYCLE-408 · Employee Separation · role grants

`permission` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

At permission level 0 the System Manager role receives the following rights on Employee Separation — amend, cancel, create, delete, email, export, print, read, report, share, submit, write. At permission level 0 the HR Manager role receives the following rights on Employee Separation — create, read, report, write. At permission level 0 the HR User role receives the following rights on Employee Separation — create, read, write.

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L165–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L165-L194) `<module>`

---

<a id="h-claims-lifecycle-409"></a>

### H-CLAIMS-LIFECYCLE-409 · Employee Separation · Employee and Employee Name

`data-model` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

The Link field `employee` links to Employee and is required. The Data field `employee_name` holds text or display content and is read-only. Fetch its value from `employee.employee_name`.

**Conditions**

- The Data field `employee_name` holds text or display content and is read-only.

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L30–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L30-L44) `<module>`

---

<a id="h-claims-lifecycle-410"></a>

### H-CLAIMS-LIFECYCLE-410 · Employee Separation · Resignation Letter Date and Status

`data-model` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

The Date field `resignation_letter_date` holds a calendar date and is read-only. Fetch its value from `employee.resignation_letter_date`. The Select field `boarding_status` offers Pending, In Process, Completed and is read-only, allowed to change after submission. Its default is Pending.

**Conditions**

- The Date field `resignation_letter_date` holds a calendar date and is read-only.
- The Select field `boarding_status` offers Pending, In Process, Completed and is read-only, allowed to change after submission.

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L45–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L45-L61) `<module>`

---

<a id="h-claims-lifecycle-411"></a>

### H-CLAIMS-LIFECYCLE-411 · Employee Separation · Notify users by email and Employee Separation Template

`data-model` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

The Check field `notify_users_by_email` holds a boolean choice and is allowed to change after submission. Its default is 0. The Link field `employee_separation_template` links to Employee Separation Template.

**Conditions**

- The Check field `notify_users_by_email` holds a boolean choice and is allowed to change after submission.

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L62–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L62-L78) `<module>`

---

<a id="h-claims-lifecycle-412"></a>

### H-CLAIMS-LIFECYCLE-412 · Employee Separation · Company and Project

`data-model` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

The Link field `company` links to Company and is required. Fetch its value from `employee.company`. The Link field `project` links to Project and is read-only.

**Conditions**

- The Link field `project` links to Project and is read-only.

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L79–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L79-L93) `<module>`

---

<a id="h-claims-lifecycle-413"></a>

### H-CLAIMS-LIFECYCLE-413 · Employee Separation · Department and Designation

`data-model` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

The Link field `department` links to Department and is read-only. Fetch its value from `employee.department`. The Link field `designation` links to Designation and is read-only. Fetch its value from `employee.designation`.

**Conditions**

- The Link field `department` links to Department and is read-only.
- The Link field `designation` links to Designation and is read-only.

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L94–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L94-L111) `<module>`

---

<a id="h-claims-lifecycle-414"></a>

### H-CLAIMS-LIFECYCLE-414 · Employee Separation · Employee Grade and Activities

`data-model` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

The Link field `employee_grade` links to Employee Grade and is read-only. Fetch its value from `employee.grade`. The Table field `activities` contains Employee Boarding Activity and is allowed to change after submission.

**Conditions**

- The Link field `employee_grade` links to Employee Grade and is read-only.
- The Table field `activities` contains Employee Boarding Activity and is allowed to change after submission.

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L112–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L112-L131) `<module>`

---

<a id="h-claims-lifecycle-415"></a>

### H-CLAIMS-LIFECYCLE-415 · Employee Separation · Exit Interview Summary and Amended From

`data-model` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

The Text Editor field `exit_interview` holds text or display content. The Link field `amended_from` links to Employee Separation and is read-only, excluded on copy.

**Conditions**

- The Link field `amended_from` links to Employee Separation and is read-only, excluded on copy.

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L136–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L136-L149) `<module>`

---

<a id="h-claims-lifecycle-416"></a>

### H-CLAIMS-LIFECYCLE-416 · Employee Separation · Separation Begins On

`data-model` · trigger `called-by:DocType` · applies to Employee Separation · confidence high

The Date field `boarding_begins_on` holds a calendar date and is required.

**Evidence** [employee_separation.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.py#L8-L8) `<module>`; [employee_separation.json L150–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation/employee_separation.json#L150-L155) `<module>`

---

<a id="h-claims-lifecycle-417"></a>

### H-CLAIMS-LIFECYCLE-417 · Employee Separation Template · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Employee Separation Template · confidence high

Employee Separation Template is defined as a standalone record without submission. Generate identifiers with the pattern `HR-EMP-STP-.#####`, where the hash positions form the counter. Use `title` for display. The definition enables import, change tracking. Default ordering is by `creation` descending. Links to this record display its title (`show_title_field_in_link`).

**Conditions**

- Employee Separation Template is defined as a standalone record without submission.
- Generate identifiers with the pattern `HR-EMP-STP-.#####`, where the hash positions form the counter.

**Steps**

1. Employee Separation Template is defined as a standalone record without submission.
2. Generate identifiers with the pattern `HR-EMP-STP-.#####`, where the hash positions form the counter.
3. Use `title` for display.
4. The definition enables import, change tracking.
5. Default ordering is by `creation` descending.
6. Links to this record display its title (`show_title_field_in_link`).

**Evidence** [employee_separation_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.py#L8-L8) `<module>`; [employee_separation_template.json L77–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L77-L77) `<module>`; [employee_separation_template.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L4-L4) `<module>`; [employee_separation_template.json L109–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L109-L109) `<module>`; [employee_separation_template.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L3-L3) `<module>`; [employee_separation_template.json L110–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L110-L111) `<module>`; [employee_separation_template.json L106–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L106-L106) `<module>`; [employee_separation_template.json L107–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L107-L107) `<module>`; [employee_separation_template.json L105–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L105-L105) `<module>`

---

<a id="h-claims-lifecycle-418"></a>

### H-CLAIMS-LIFECYCLE-418 · Employee Separation Template · role grants

`permission` · trigger `called-by:DocType` · applies to Employee Separation Template · confidence high

At permission level 0 the System Manager role receives the following rights on Employee Separation Template — create, delete, email, export, print, read, report, share, write. At permission level 0 the HR Manager role receives the following rights on Employee Separation Template — create, delete, read, write. At permission level 0 the HR User role receives the following rights on Employee Separation Template — read.

**Evidence** [employee_separation_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.py#L8-L8) `<module>`; [employee_separation_template.json L79–103](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L79-L103) `<module>`

---

<a id="h-claims-lifecycle-419"></a>

### H-CLAIMS-LIFECYCLE-419 · Employee Separation Template · Title and Company

`data-model` · trigger `called-by:DocType` · applies to Employee Separation Template · confidence high

The Data field `title` holds text or display content and is required. The Link field `company` links to Company. The `title` value is translatable.

**Evidence** [employee_separation_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.py#L8-L8) `<module>`; [employee_separation_template.json L21–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L21-L34) `<module>`

---

<a id="h-claims-lifecycle-420"></a>

### H-CLAIMS-LIFECYCLE-420 · Employee Separation Template · Department and Designation

`data-model` · trigger `called-by:DocType` · applies to Employee Separation Template · confidence high

The Link field `department` links to Department. The Link field `designation` links to Designation.

**Evidence** [employee_separation_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.py#L8-L8) `<module>`; [employee_separation_template.json L35–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L35-L52) `<module>`

---

<a id="h-claims-lifecycle-421"></a>

### H-CLAIMS-LIFECYCLE-421 · Employee Separation Template · Employee Grade and Activities

`data-model` · trigger `called-by:DocType` · applies to Employee Separation Template · confidence high

The Link field `employee_grade` links to Employee Grade. The Table field `activities` contains Employee Boarding Activity.

**Evidence** [employee_separation_template.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.py#L8-L8) `<module>`; [employee_separation_template.json L53–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_separation_template/employee_separation_template.json#L53-L70) `<module>`

---

<a id="h-claims-lifecycle-422"></a>

### H-CLAIMS-LIFECYCLE-422 · Employee Skill · identity and lifecycle

`data-model` · trigger `called-by:DocType` · applies to Employee Skill · confidence high

Employee Skill is defined as a child table. The definition enables change tracking. Default ordering is by `creation` ascending.

**Evidence** [employee_skill.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.py#L9-L9) `<module>`; [employee_skill.json L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.json#L41-L41) `<module>`; [employee_skill.json L48–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.json#L48-L49) `<module>`; [employee_skill.json L36–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.json#L36-L36) `<module>`; [employee_skill.json L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.json#L45-L45) `<module>`; [employee_skill.json L46–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.json#L46-L46) `<module>`

---

<a id="h-claims-lifecycle-423"></a>

### H-CLAIMS-LIFECYCLE-423 · Employee Skill · Skill and Proficiency

`data-model` · trigger `called-by:DocType` · applies to Employee Skill · confidence high

The Link field `skill` links to Skill and is required. The Rating field `proficiency` holds a numeric value and is required.

**Evidence** [employee_skill.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.py#L9-L9) `<module>`; [employee_skill.json L13–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.json#L13-L27) `<module>`

---

<a id="h-claims-lifecycle-424"></a>

### H-CLAIMS-LIFECYCLE-424 · Employee Skill · Evaluation Date

`data-model` · trigger `called-by:DocType` · applies to Employee Skill · confidence high

The Date field `evaluation_date` holds a calendar date. Its default is Today.

**Evidence** [employee_skill.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.py#L9-L9) `<module>`; [employee_skill.json L28–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill/employee_skill.json#L28-L34) `<module>`

---

<a id="h-claims-lifecycle-425"></a>

### H-CLAIMS-LIFECYCLE-425 · Employee Skill Map · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Employee Skill Map · confidence high

Employee Skill Map is defined as a standalone record without submission. Use the value of `employee` as identifier. Use `employee_name` for display. Default ordering is by `creation` ascending. Quick entry is enabled (`quick_entry`).

**Conditions**

- Employee Skill Map is defined as a standalone record without submission.

**Steps**

1. Employee Skill Map is defined as a standalone record without submission.
2. Use the value of `employee` as identifier.
3. Use `employee_name` for display.
4. Default ordering is by `creation` ascending.
5. Quick entry is enabled (`quick_entry`).

**Evidence** [employee_skill_map.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.py#L9-L9) `<module>`; [employee_skill_map.json L70–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L70-L70) `<module>`; [employee_skill_map.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L3-L3) `<module>`; [employee_skill_map.json L107–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L107-L108) `<module>`; [employee_skill_map.json L104–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L104-L104) `<module>`; [employee_skill_map.json L105–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L105-L105) `<module>`; [employee_skill_map.json L102–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L102-L102) `<module>`

---

<a id="h-claims-lifecycle-426"></a>

### H-CLAIMS-LIFECYCLE-426 · Employee Skill Map · role grants

`permission` · trigger `called-by:DocType` · applies to Employee Skill Map · confidence high

At permission level 0 the System Manager role receives the following rights on Employee Skill Map — create, delete, email, export, print, read, report, share, write. At permission level 0 the HR User role receives the following rights on Employee Skill Map — create, read, report, write. At permission level 0 the HR Manager role receives the following rights on Employee Skill Map — create, delete, export, read, report, write.

**Evidence** [employee_skill_map.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.py#L9-L9) `<module>`; [employee_skill_map.json L72–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L72-L101) `<module>`

---

<a id="h-claims-lifecycle-427"></a>

### H-CLAIMS-LIFECYCLE-427 · Employee Skill Map · Employee and Employee Name

`data-model` · trigger `called-by:DocType` · applies to Employee Skill Map · confidence high

The Link field `employee` links to Employee and is unique. The Read Only field `employee_name` holds text or display content. Fetch its value from `employee.employee_name`.

**Conditions**

- The Read Only field `employee_name` holds text or display content.

**Evidence** [employee_skill_map.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.py#L9-L9) `<module>`; [employee_skill_map.json L19–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L19-L31) `<module>`

---

<a id="h-claims-lifecycle-428"></a>

### H-CLAIMS-LIFECYCLE-428 · Employee Skill Map · Designation and Employee Skills

`data-model` · trigger `called-by:DocType` · applies to Employee Skill Map · confidence high

The Read Only field `designation` holds text or display content. Fetch its value from `employee.designation`. The Table field `employee_skills` contains Employee Skill.

**Conditions**

- The Read Only field `designation` holds text or display content.

**Evidence** [employee_skill_map.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.py#L9-L9) `<module>`; [employee_skill_map.json L32–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L32-L48) `<module>`

---

<a id="h-claims-lifecycle-429"></a>

### H-CLAIMS-LIFECYCLE-429 · Employee Skill Map · Trainings

`data-model` · trigger `called-by:DocType` · applies to Employee Skill Map · confidence high

On Employee Skill Map, the Table field `trainings` contains Employee Training.

**Evidence** [employee_skill_map.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.py#L9-L9) `<module>`; [employee_skill_map.json L54–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_skill_map/employee_skill_map.json#L54-L59) `<module>`

---

<a id="h-claims-lifecycle-430"></a>

### H-CLAIMS-LIFECYCLE-430 · Employee Transfer · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Employee Transfer · confidence high

Employee Transfer is defined as a submittable document. Generate identifiers with the pattern `HR-EMP-TRN-.YYYY.-.#####`, where the hash positions form the counter. Use `employee_name` for display. The definition enables change tracking. Default ordering is by `creation` descending. Quick entry is enabled (`quick_entry`).

**Conditions**

- Generate identifiers with the pattern `HR-EMP-TRN-.YYYY.-.#####`, where the hash positions form the counter.

**Steps**

1. Employee Transfer is defined as a submittable document.
2. Generate identifiers with the pattern `HR-EMP-TRN-.YYYY.-.#####`, where the hash positions form the counter.
3. Use `employee_name` for display.
4. The definition enables change tracking.
5. Default ordering is by `creation` descending.
6. Quick entry is enabled (`quick_entry`).

**Evidence** [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L121–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L121-L121) `<module>`; [employee_transfer.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L3-L3) `<module>`; [employee_transfer.json L165–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L165-L165) `<module>`; [employee_transfer.json L166–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L166-L167) `<module>`; [employee_transfer.json L116–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L116-L116) `<module>`; [employee_transfer.json L162–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L162-L162) `<module>`; [employee_transfer.json L163–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L163-L163) `<module>`; [employee_transfer.json L161–161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L161-L161) `<module>`

---

<a id="h-claims-lifecycle-431"></a>

### H-CLAIMS-LIFECYCLE-431 · Employee Transfer · role grants

`permission` · trigger `called-by:DocType` · applies to Employee Transfer · confidence high

At permission level 0 the Employee role receives the following rights on Employee Transfer — email, export, print, read, report, share. At permission level 0 the HR User role receives the following rights on Employee Transfer — create, email, export, print, read, report, share, submit, write. At permission level 0 the HR Manager role receives the following rights on Employee Transfer — amend, cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L123–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L123-L160) `<module>`

---

<a id="h-claims-lifecycle-432"></a>

### H-CLAIMS-LIFECYCLE-432 · Employee Transfer · Employee and Employee Name

`data-model` · trigger `called-by:DocType` · applies to Employee Transfer · confidence high

The Link field `employee` links to Employee and is required. The Data field `employee_name` holds text or display content and is read-only. Fetch its value from `employee.employee_name`.

**Conditions**

- The Data field `employee_name` holds text or display content and is read-only.

**Evidence** [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L25–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L25-L39) `<module>`

---

<a id="h-claims-lifecycle-433"></a>

### H-CLAIMS-LIFECYCLE-433 · Employee Transfer · Transfer Date and Company

`data-model` · trigger `called-by:DocType` · applies to Employee Transfer · confidence high

The Date field `transfer_date` holds a calendar date and is required. The Link field `company` links to Company. Fetch its value from `employee.company`.

**Evidence** [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L40–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L40-L56) `<module>`

---

<a id="h-claims-lifecycle-434"></a>

### H-CLAIMS-LIFECYCLE-434 · Employee Transfer · New Company and Department

`data-model` · trigger `called-by:DocType` · applies to Employee Transfer · confidence high

The Link field `new_company` links to Company. The Link field `department` links to Department and is read-only. Fetch its value from `employee.department`.

**Conditions**

- The Link field `department` links to Department and is read-only.

**Evidence** [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L57–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L57-L71) `<module>`

---

<a id="h-claims-lifecycle-435"></a>

### H-CLAIMS-LIFECYCLE-435 · Employee Transfer · Employee Transfer Detail and Re-allocate Leaves

`data-model` · trigger `called-by:DocType` · applies to Employee Transfer · confidence high

The Table field `transfer_details` contains Employee Property History and is required. The Check field `reallocate_leaves` holds a boolean choice and is hidden. Its default is 0.

**Evidence** [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L77–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L77-L90) `<module>`

---

<a id="h-claims-lifecycle-436"></a>

### H-CLAIMS-LIFECYCLE-436 · Employee Transfer · Create New Employee Id and New Employee ID

`data-model` · trigger `called-by:DocType` · applies to Employee Transfer · confidence high

The Check field `create_new_employee_id` holds a boolean choice. Its default is 0. The Link field `new_employee_id` links to Employee and is read-only, allowed to change after submission.

**Conditions**

- The Link field `new_employee_id` links to Employee and is read-only, allowed to change after submission.

**Evidence** [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L91–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L91-L104) `<module>`

---

<a id="h-claims-lifecycle-437"></a>

### H-CLAIMS-LIFECYCLE-437 · Employee Transfer · Amended From

`data-model` · trigger `called-by:DocType` · applies to Employee Transfer · confidence high

The Link field `amended_from` links to Employee Transfer and is read-only, excluded on copy.

**Conditions**

- The Link field `amended_from` links to Employee Transfer and is read-only, excluded on copy.

**Evidence** [employee_transfer.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.py#L13-L13) `<module>`; [employee_transfer.json L105–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_transfer/employee_transfer.json#L105-L113) `<module>`

---

<a id="h-claims-lifecycle-438"></a>

### H-CLAIMS-LIFECYCLE-438 · Exit Interview · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

Exit Interview is defined as a submittable document. Use the selected naming series. Use `employee_name` for display. The definition enables import, renaming, change tracking. Default ordering is by `creation` descending. Incoming email can be appended to this type (`email_append_to`), with `email` as the `sender_field`.

**Steps**

1. Exit Interview is defined as a submittable document.
2. Use the selected naming series.
3. Use `employee_name` for display.
4. The definition enables import, renaming, change tracking.
5. Default ordering is by `creation` descending.
6. Incoming email can be appended to this type (`email_append_to`), with `email` as the `sender_field`.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L227–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L227-L227) `<module>`; [exit_interview.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L5-L5) `<module>`; [exit_interview.json L263–263](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L263-L263) `<module>`; [exit_interview.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L3-L3) `<module>`; [exit_interview.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L4-L4) `<module>`; [exit_interview.json L264–265](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L264-L265) `<module>`; [exit_interview.json L222–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L222-L222) `<module>`; [exit_interview.json L260–260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L260-L260) `<module>`; [exit_interview.json L261–261](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L261-L261) `<module>`; [exit_interview.json L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L10-L10) `<module>`; [exit_interview.json L259–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L259-L259) `<module>`

---

<a id="h-claims-lifecycle-439"></a>

### H-CLAIMS-LIFECYCLE-439 · Exit Interview · role grants

`permission` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

At permission level 0 the System Manager role receives the following rights on Exit Interview — create, delete, email, export, print, read, report, share, write. At permission level 0 the HR User role receives the following rights on Exit Interview — read. At permission level 0 the HR Manager role receives the following rights on Exit Interview — create, email, print, read, report, share, write.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L230–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L230-L257) `<module>`

---

<a id="h-claims-lifecycle-440"></a>

### H-CLAIMS-LIFECYCLE-440 · Exit Interview · Employee and Employee Name

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Link field `employee` links to Employee and is required. The Data field `employee_name` holds text or display content and is read-only. Fetch its value from `employee.employee_name`.

**Conditions**

- The Data field `employee_name` holds text or display content and is read-only.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L41–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L41-L56) `<module>`

---

<a id="h-claims-lifecycle-441"></a>

### H-CLAIMS-LIFECYCLE-441 · Exit Interview · Department and Relieving Date

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Link field `department` links to Department and is read-only. Fetch its value from `employee.department`. The Date field `relieving_date` holds a calendar date and is read-only. Fetch its value from `employee.relieving_date`.

**Conditions**

- The Link field `department` links to Department and is read-only.
- The Date field `relieving_date` holds a calendar date and is read-only.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L57–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L57-L73) `<module>`

---

<a id="h-claims-lifecycle-442"></a>

### H-CLAIMS-LIFECYCLE-442 · Exit Interview · Company

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

On Exit Interview, the Link field `company` links to Company and is required.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L78–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L78-L85) `<module>`

---

<a id="h-claims-lifecycle-443"></a>

### H-CLAIMS-LIFECYCLE-443 · Exit Interview · Date

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Date field `date` holds a calendar date. Require it when the status is Scheduled.

**Conditions**

- Require it when the status is Scheduled.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L86–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L86-L93) `<module>`

---

<a id="h-claims-lifecycle-444"></a>

### H-CLAIMS-LIFECYCLE-444 · Exit Interview · Reference Document Type and Reference Document Name

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Link field `ref_doctype` links to DocType. The Dynamic Link field `reference_document_name` targets the type specified by `ref_doctype`.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L99–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L99-L111) `<module>`

---

<a id="h-claims-lifecycle-445"></a>

### H-CLAIMS-LIFECYCLE-445 · Exit Interview · Interviewers

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Table MultiSelect field `interviewers` contains Interviewer. Require it when the status is Scheduled.

**Conditions**

- Require it when the status is Scheduled.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L121–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L121-L127) `<module>`

---

<a id="h-claims-lifecycle-446"></a>

### H-CLAIMS-LIFECYCLE-446 · Exit Interview · Date of Joining and Reports To

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Date field `date_of_joining` holds a calendar date and is read-only. Fetch its value from `employee.date_of_joining`. The Link field `reports_to` links to Employee and is read-only. Fetch its value from `employee.reports_to`.

**Conditions**

- The Date field `date_of_joining` holds a calendar date and is read-only.
- The Link field `reports_to` links to Employee and is read-only.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L128–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L128-L143) `<module>`

---

<a id="h-claims-lifecycle-447"></a>

### H-CLAIMS-LIFECYCLE-447 · Exit Interview · Designation and Naming Series

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Link field `designation` links to Designation and is read-only. Fetch its value from `employee.designation`. The Select field `naming_series` offers HR-EXIT-INT-.

**Conditions**

- The Link field `designation` links to Designation and is read-only.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L149–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L149-L166) `<module>`

---

<a id="h-claims-lifecycle-448"></a>

### H-CLAIMS-LIFECYCLE-448 · Exit Interview · Questionnaire Email Sent and Email ID

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Check field `questionnaire_email_sent` holds a boolean choice and is read-only, excluded on copy. Its default is 0. The Data field `email` uses format Email and is read-only.

**Conditions**

- The Check field `questionnaire_email_sent` holds a boolean choice and is read-only, excluded on copy.
- The Data field `email` uses format Email and is read-only.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L167–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L167-L182) `<module>`

---

<a id="h-claims-lifecycle-449"></a>

### H-CLAIMS-LIFECYCLE-449 · Exit Interview · Status

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Select field `status` offers Pending, Scheduled, Completed, Cancelled and is required.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L183–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L183-L191) `<module>`

---

<a id="h-claims-lifecycle-450"></a>

### H-CLAIMS-LIFECYCLE-450 · Exit Interview · Final Decision

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Select field `employee_status` offers a blank option, Employee Retained, Exit Confirmed. Require it when the status is Completed.

**Conditions**

- Require it when the status is Completed.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L196–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L196-L204) `<module>`

---

<a id="h-claims-lifecycle-451"></a>

### H-CLAIMS-LIFECYCLE-451 · Exit Interview · Amended From and Interview Summary

`data-model` · trigger `called-by:DocType` · applies to Exit Interview · confidence high

The Link field `amended_from` links to Exit Interview and is read-only, excluded on copy. The Text Editor field `interview_summary` holds text or display content.

**Conditions**

- The Link field `amended_from` links to Exit Interview and is read-only, excluded on copy.

**Evidence** [exit_interview.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.py#L12-L12) `<module>`; [exit_interview.json L205–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/exit_interview/exit_interview.json#L205-L218) `<module>`

---

<a id="h-claims-lifecycle-452"></a>

### H-CLAIMS-LIFECYCLE-452 · Expense Claim · identity and lifecycle

`naming` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

Expense Claim is defined as a submittable document. Use the selected naming series. Use `employee_name` for display. The definition enables import. Default ordering is by `creation` descending. List search uses `employee` and `employee_name`, the timeline is attached to the `employee` record, records appear in global search, and the title is `employee_name`. State colours are declared for Draft (Gray), Submitted (Blue), Cancelled (Red), Paid (Green), Partially Paid (Blue) and Unpaid (Yellow); change tracking is not enabled.

**Steps**

1. Expense Claim is defined as a submittable document.
2. Use the selected naming series.
3. Use `employee_name` for display.
4. The definition enables import.
5. Default ordering is by `creation` descending.
6. List search uses `employee` and `employee_name`, the timeline is attached to the `employee` record, records appear in global search, and the title is `employee_name`. State colours are declared for Draft (Gray), Submitted (Blue), Cancelled (Red), Paid (Green), Partially Paid (Blue) and Unpaid (Yellow); change tracking is not enabled.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L515–515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L515-L515) `<module>`; [expense_claim.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L4-L4) `<module>`; [expense_claim.json L642–643](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L642-L643) `<module>`; [expense_claim.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L3-L3) `<module>`; [expense_claim.json L510–510](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L510-L510) `<module>`; [expense_claim.json L609–609](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L609-L609) `<module>`; [expense_claim.json L610–610](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L610-L610) `<module>`; [expense_claim.json L607–642](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L607-L642) `<module>`

---

<a id="h-claims-lifecycle-453"></a>

### H-CLAIMS-LIFECYCLE-453 · Expense Claim · role grants

`permission` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

At permission level 0 the HR Manager role receives the following rights on Expense Claim — amend, cancel, create, delete, email, export, print, read, report, share, submit, write. At permission level 0 the Employee role receives the following rights on Expense Claim — create, email, print, read, report, share, write. At permission level 0 the Expense Approver role receives the following rights on Expense Claim — amend, cancel, create, delete, email, print, read, report, share, submit, write. At permission level 0 the HR User role receives the following rights on Expense Claim — amend, cancel, create, delete, email, print, read, report, share, submit, write. At permission level 1 the HR Manager role receives the following rights on Expense Claim — read, write. At permission level 1 the HR User role receives the following rights on Expense Claim — read, write. At permission level 1 the Expense Approver role receives the following rights on Expense Claim — delete, email, print, read, report, share, write. At permission level 1 the All role receives the following rights on Expense Claim — email, export, print, read, report, share.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L518–605](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L518-L605) `<module>`

---

<a id="h-claims-lifecycle-454"></a>

### H-CLAIMS-LIFECYCLE-454 · Expense Claim · Series and From Employee

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Select field `naming_series` offers HR-EXP-.YYYY.- and is required, excluded on copy, set only once. The Link field `employee` links to Employee and is required.

**Conditions**

- The Select field `naming_series` offers HR-EXP-.YYYY.- and is required, excluded on copy, set only once.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L72–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L72-L93) `<module>`

---

<a id="h-claims-lifecycle-455"></a>

### H-CLAIMS-LIFECYCLE-455 · Expense Claim · Employee Name and Department

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Data field `employee_name` holds text or display content and is read-only. Fetch its value from `employee.employee_name`. The Link field `department` links to Department. Fetch its value from `employee.department` only when empty.

**Conditions**

- Fetch its value from `employee.department` only when empty.

**Edge cases**

- Fetch its value from `employee.department` only when empty.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L94–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L94-L112) `<module>`

---

<a id="h-claims-lifecycle-456"></a>

### H-CLAIMS-LIFECYCLE-456 · Expense Claim · Expense Approver and Approval Status

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `expense_approver` links to User. The Select field `approval_status` offers Draft, Approved, Rejected, Cancelled and is excluded on copy. Access requires permission level 1. Its default is Draft.

**Conditions**

- Access requires permission level 1.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L117–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L117-L132) `<module>`

---

<a id="h-claims-lifecycle-457"></a>

### H-CLAIMS-LIFECYCLE-457 · Expense Claim · Total Claimed Amount and Total Sanctioned Amount

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Currency field `total_claimed_amount` uses the currency specified by `currency` and is read-only, excluded on copy. The Currency field `total_sanctioned_amount` uses the currency specified by `currency` and is read-only, excluded on copy.

**Conditions**

- The Currency field `total_claimed_amount` uses the currency specified by `currency` and is read-only, excluded on copy.
- The Currency field `total_sanctioned_amount` uses the currency specified by `currency` and is read-only, excluded on copy.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L133–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L133-L155) `<module>`

---

<a id="h-claims-lifecycle-458"></a>

### H-CLAIMS-LIFECYCLE-458 · Expense Claim · Is Paid

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Check field `is_paid` holds a boolean choice. Its default is 0. Show it when the document is a draft or marked paid.

**Conditions**

- Show it when the document is a draft or marked paid.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L156–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L156-L162) `<module>`

---

<a id="h-claims-lifecycle-459"></a>

### H-CLAIMS-LIFECYCLE-459 · Expense Claim · Expenses and Posting Date

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Table field `expenses` contains Expense Claim Detail and is required. The Date field `posting_date` holds a calendar date and is required. Its default is Today.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L168–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L168-L186) `<module>`

---

<a id="h-claims-lifecycle-460"></a>

### H-CLAIMS-LIFECYCLE-460 · Expense Claim · Vehicle Log and Project

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `vehicle_log` links to Vehicle Log and is read-only. The Link field `project` links to Project and is allowed to change after submission.

**Conditions**

- The Link field `vehicle_log` links to Vehicle Log and is read-only.
- The Link field `project` links to Project and is allowed to change after submission.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L187–200](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L187-L200) `<module>`

---

<a id="h-claims-lifecycle-461"></a>

### H-CLAIMS-LIFECYCLE-461 · Expense Claim · Task and Total Amount Reimbursed

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `task` links to Task and is configured to remember the last selection. The Currency field `total_amount_reimbursed` uses the currency specified by `currency` and is read-only, excluded on copy.

**Conditions**

- The Currency field `total_amount_reimbursed` uses the currency specified by `currency` and is read-only, excluded on copy.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L201–216](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L201-L216) `<module>`

---

<a id="h-claims-lifecycle-462"></a>

### H-CLAIMS-LIFECYCLE-462 · Expense Claim · Remark and Company

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Small Text field `remark` holds text or display content and is excluded on copy. The Link field `company` links to Company and is required. Fetch its value from `employee.company` only when empty.

**Conditions**

- Fetch its value from `employee.company` only when empty.

**Edge cases**

- Fetch its value from `employee.company` only when empty.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L217–241](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L217-L241) `<module>`

---

<a id="h-claims-lifecycle-463"></a>

### H-CLAIMS-LIFECYCLE-463 · Expense Claim · Mode of Payment

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `mode_of_payment` links to Mode of Payment. Show it when `is_paid` is set.

**Conditions**

- Show it when `is_paid` is set.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L242–248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L242-L248) `<module>`

---

<a id="h-claims-lifecycle-464"></a>

### H-CLAIMS-LIFECYCLE-464 · Expense Claim · Clearance Date

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

On Expense Claim, the Date field `clearance_date` holds a calendar date.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L249–253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L249-L253) `<module>`

---

<a id="h-claims-lifecycle-465"></a>

### H-CLAIMS-LIFECYCLE-465 · Expense Claim · Payable Account

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `payable_account` links to Account. Fetch its value from `company.default_expense_claim_payable_account` only when empty. Require it when `is_paid` is empty.

**Conditions**

- Fetch its value from `company.default_expense_claim_payable_account` only when empty.
- Require it when `is_paid` is empty.

**Edge cases**

- Fetch its value from `company.default_expense_claim_payable_account` only when empty.
- Require it when `is_paid` is empty.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L258–266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L258-L266) `<module>`

---

<a id="h-claims-lifecycle-466"></a>

### H-CLAIMS-LIFECYCLE-466 · Expense Claim · Cost Center and Status

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `cost_center` links to Cost Center and is allowed to change after submission. Fetch its value from `company.cost_center` only when empty. The Select field `status` offers Draft, Paid, Partially Paid, Unpaid, Rejected, Submitted, Cancelled and is read-only, excluded on copy. Its default is Draft.

**Conditions**

- Fetch its value from `company.cost_center` only when empty.

**Edge cases**

- Fetch its value from `company.cost_center` only when empty.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L267–290](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L267-L290) `<module>`

---

<a id="h-claims-lifecycle-467"></a>

### H-CLAIMS-LIFECYCLE-467 · Expense Claim · Amended From

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `amended_from` links to Expense Claim and is read-only, excluded on copy, exempt from user permission filtering.

**Conditions**

- The Link field `amended_from` links to Expense Claim and is read-only, excluded on copy, exempt from user permission filtering.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L291–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L291-L304) `<module>`

---

<a id="h-claims-lifecycle-468"></a>

### H-CLAIMS-LIFECYCLE-468 · Expense Claim · Advance Payments

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The `advance_payments_sb` section is collapsible. It opens expanded when the `advances` table has rows and is otherwise collapsed, unless it holds a missing mandatory value or the user expanded it.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L305–311](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L305-L311) `<module>`; [layout.js L505–525](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L525) `<module>`

---

<a id="h-claims-lifecycle-469"></a>

### H-CLAIMS-LIFECYCLE-469 · Expense Claim · Advances and Total Advance Amount

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Table field `advances` contains Expense Claim Advance. The Currency field `total_advance_amount` uses the currency specified by `currency` and is read-only.

**Conditions**

- The Currency field `total_advance_amount` uses the currency specified by `currency` and is read-only.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L312–324](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L312-L324) `<module>`

---

<a id="h-claims-lifecycle-470"></a>

### H-CLAIMS-LIFECYCLE-470 · Expense Claim · Expense Taxes and Charges and Grand Total

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Table field `taxes` contains Expense Taxes and Charges. The Currency field `grand_total` uses the currency specified by `currency` and is read-only.

**Conditions**

- The Currency field `grand_total` uses the currency specified by `currency` and is read-only.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L334–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L334-L352) `<module>`

---

<a id="h-claims-lifecycle-471"></a>

### H-CLAIMS-LIFECYCLE-471 · Expense Claim · Total Taxes and Charges

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Currency field `total_taxes_and_charges` uses the currency specified by `currency` and is read-only.

**Conditions**

- The Currency field `total_taxes_and_charges` uses the currency specified by `currency` and is read-only.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L353–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L353-L359) `<module>`

---

<a id="h-claims-lifecycle-472"></a>

### H-CLAIMS-LIFECYCLE-472 · Expense Claim · Delivery Trip

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `delivery_trip` links to Delivery Trip. Show it when `delivery_trip` is set.

**Conditions**

- Show it when `delivery_trip` is set.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L360–366](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L360-L366) `<module>`

---

<a id="h-claims-lifecycle-473"></a>

### H-CLAIMS-LIFECYCLE-473 · Expense Claim · Taxes &amp; Charges

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The `taxes_and_charges_sb` section is collapsible. It opens expanded when the `taxes` table has rows and is otherwise collapsed, unless it holds a missing mandatory value or the user expanded it.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L392–399](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L392-L399) `<module>`; [layout.js L505–525](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L525) `<module>`

---

<a id="h-claims-lifecycle-474"></a>

### H-CLAIMS-LIFECYCLE-474 · Expense Claim · Currency

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `currency` links to Currency and is required. Fetch its value from `employee.salary_currency` only when empty. Show it when the document is submitted or an employee is selected.

**Conditions**

- Fetch its value from `employee.salary_currency` only when empty.
- Show it when the document is submitted or an employee is selected.

**Edge cases**

- Fetch its value from `employee.salary_currency` only when empty.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L406–415](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L406-L415) `<module>`

---

<a id="h-claims-lifecycle-475"></a>

### H-CLAIMS-LIFECYCLE-475 · Expense Claim · Exchange Rate

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Float field `exchange_rate` holds a numeric value and is required. Its precision is 9 decimal places. Show it when `currency` is set.

**Conditions**

- Show it when `currency` is set.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L420–428](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L420-L428) `<module>`

---

<a id="h-claims-lifecycle-476"></a>

### H-CLAIMS-LIFECYCLE-476 · Expense Claim · Total Sanctioned Amount (Company Currency) and Grand Total (Company Currency)

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Currency field `base_total_sanctioned_amount` uses company default currency and is read-only, excluded on copy. The Currency field `base_grand_total` uses company default currency and is read-only.

**Conditions**

- The Currency field `base_total_sanctioned_amount` uses company default currency and is read-only, excluded on copy.
- The Currency field `base_grand_total` uses company default currency and is read-only.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L429–446](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L429-L446) `<module>`

---

<a id="h-claims-lifecycle-477"></a>

### H-CLAIMS-LIFECYCLE-477 · Expense Claim · Total Advance Amount (Company Currency) and Total Taxes and Charges (Company Currency)

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Currency field `base_total_advance_amount` uses company default currency and is read-only. The Currency field `base_total_taxes_and_charges` uses company default currency and is read-only.

**Conditions**

- The Currency field `base_total_advance_amount` uses company default currency and is read-only.
- The Currency field `base_total_taxes_and_charges` uses company default currency and is read-only.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L451–464](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L451-L464) `<module>`

---

<a id="h-claims-lifecycle-478"></a>

### H-CLAIMS-LIFECYCLE-478 · Expense Claim · Total Claimed Amount (Company Currency)

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Currency field `base_total_claimed_amount` uses company default currency and is read-only, excluded on copy.

**Conditions**

- The Currency field `base_total_claimed_amount` uses company default currency and is read-only, excluded on copy.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L465–475](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L465-L475) `<module>`

---

<a id="h-claims-lifecycle-479"></a>

### H-CLAIMS-LIFECYCLE-479 · Expense Claim · Bank / Cash Account

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `bank_or_cash_account` links to Account. Show it when `mode_of_payment` is set.

**Conditions**

- Show it when `mode_of_payment` is set.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L480–486](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L480-L486) `<module>`

---

<a id="h-claims-lifecycle-480"></a>

### H-CLAIMS-LIFECYCLE-480 · Expense Claim · Gain Loss Account

`data-model` · trigger `called-by:DocType` · applies to Expense Claim · confidence high

The Link field `gain_loss_account` links to Account. Show it when `total_exchange_gain_loss` is set.

**Conditions**

- Show it when `total_exchange_gain_loss` is set.

**Evidence** [expense_claim.py L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L45-L45) `<module>`; [expense_claim.json L492–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.json#L492-L498) `<module>`

---
