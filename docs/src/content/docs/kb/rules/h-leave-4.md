---
title: "H-LEAVE: rules 361 to 404"
description: "Rule catalogue for Leave management and holidays, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Leave management and holidays](/kb/hr/h-leave/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-leave-361"></a>

### H-LEAVE-361 · Leave Period • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Period · confidence high

Leave Period has no submit or cancel step. Its name is generated from the pattern `HR-LPR-.YYYY.-.#####`. Link search also looks at and shows `from_date`, `to_date` and `company`. It allows renaming and data import. Changes to it are version tracked. Lists are sorted by creation time, newest first.

**Evidence** [leave_period.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.py#L13-L13) `<module>`; [leave_period.json L64–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L64-L64) `<module>`; [leave_period.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L5-L5) `<module>`; [leave_period.json L65–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L65-L65) `<module>`; [leave_period.json L105–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L105-L105) `<module>`; [leave_period.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L4-L4) `<module>`; [leave_period.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L3-L3) `<module>`; [leave_period.json L109–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L109-L109) `<module>`; [leave_period.json L106–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L106-L106) `<module>`; [leave_period.json L107–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L107-L107) `<module>`

---

<a id="h-leave-362"></a>

### H-LEAVE-362 · Leave Period • role grants

`permission` · trigger `document metadata` · applies to Leave Period · confidence high

The Leave Period permission table lists System Manager, HR Manager and HR User at base level with create, delete, email, export, print, read, report, share and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_period.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.py#L13-L13) `<module>`; [leave_period.json L67–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L67-L104) `<module>`

---

<a id="h-leave-363"></a>

### H-LEAVE-363 · Leave Period • fields from from date

`data-model` · trigger `document metadata` · applies to Leave Period · confidence high

The field `from_date` of Leave Period is a Date field. It is mandatory. The field `to_date` of Leave Period is a Date field. It is mandatory. The field `is_active` of Leave Period is a Check field. It defaults to `0`. The field `company` of Leave Period is a Link field pointing to Company. It is mandatory.

**Settings**

- The Leave Period field `is_active` uses Check and is defaulted to `0`.

**Evidence** [leave_period.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.py#L13-L13) `<module>`; [leave_period.json L20–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L20-L26) `<module>`; [leave_period.json L27–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L27-L33) `<module>`; [leave_period.json L34–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L34-L39) `<module>`; [leave_period.json L44–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L44-L51) `<module>`

---

<a id="h-leave-364"></a>

### H-LEAVE-364 · Leave Period • fields from optional holiday list

`data-model` · trigger `document metadata` · applies to Leave Period · confidence high

The field `optional_holiday_list` of Leave Period is a Link field pointing to Holiday List.

**Evidence** [leave_period.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.py#L13-L13) `<module>`; [leave_period.json L52–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L52-L57) `<module>`

---

<a id="h-leave-365"></a>

### H-LEAVE-365 · Leave Policy • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Policy · confidence high

Leave Policy can be submitted and cancelled. Its name is generated from the pattern `HR-LPOL-.YYYY.-.#####`. The record title is taken from `title`. Links to it display that title instead of the name. Link search also looks at and shows `title`. It allows data import. The form toolbar is hidden. Lists are sorted by creation time, newest first.

**Evidence** [leave_policy.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.py#L10-L10) `<module>`; [leave_policy.json L56–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L56-L56) `<module>`; [leave_policy.json L61–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L61-L61) `<module>`; [leave_policy.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L4-L4) `<module>`; [leave_policy.json L62–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L62-L62) `<module>`; [leave_policy.json L117–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L117-L117) `<module>`; [leave_policy.json L113–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L113-L113) `<module>`; [leave_policy.json L112–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L112-L112) `<module>`; [leave_policy.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L3-L3) `<module>`; [leave_policy.json L54–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L54-L54) `<module>`; [leave_policy.json L114–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L114-L114) `<module>`; [leave_policy.json L115–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L115-L115) `<module>`

---

<a id="h-leave-366"></a>

### H-LEAVE-366 · Leave Policy • role grants

`permission` · trigger `document metadata` · applies to Leave Policy · confidence high

The Leave Policy permission table lists System Manager, HR Manager and HR User at base level with amend, cancel, create, delete, email, export, print, read, report, share, submit and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_policy.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.py#L10-L10) `<module>`; [leave_policy.json L64–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L64-L110) `<module>`

---

<a id="h-leave-367"></a>

### H-LEAVE-367 · Leave Policy • fields from leave policy details

`data-model` · trigger `document metadata` · applies to Leave Policy · confidence high

The field `leave_policy_details` of Leave Policy is a Table field holding Leave Policy Detail rows. It is mandatory. The field `amended_from` of Leave Policy is a Link field pointing to Leave Policy. It is read-only, is not carried into a duplicated record and is left out of printed output. The field `title` of Leave Policy is a Data field. It is mandatory and can still be changed after submission.

**Evidence** [leave_policy.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.py#L10-L10) `<module>`; [leave_policy.json L24–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L24-L30) `<module>`; [leave_policy.json L31–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L31-L39) `<module>`; [leave_policy.json L40–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L40-L47) `<module>`

---

<a id="h-leave-368"></a>

### H-LEAVE-368 · Leave Policy Assignment • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Policy Assignment · confidence high

Leave Policy Assignment can be submitted and cancelled. Its name is generated from the pattern `HR-LPOL-ASSGN-.#####`. The record title is taken from `employee_name`. Changes to it are version tracked. Lists are sorted by creation time, newest first.

**Evidence** [leave_policy_assignment.py L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L30-L30) `<module>`; [leave_policy_assignment.json L119–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L119-L119) `<module>`; [leave_policy_assignment.json L124–124](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L124-L124) `<module>`; [leave_policy_assignment.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L3-L3) `<module>`; [leave_policy_assignment.json L125–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L125-L125) `<module>`; [leave_policy_assignment.json L174–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L174-L174) `<module>`; [leave_policy_assignment.json L175–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L175-L175) `<module>`; [leave_policy_assignment.json L171–171](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L171-L171) `<module>`; [leave_policy_assignment.json L172–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L172-L172) `<module>`

---

<a id="h-leave-369"></a>

### H-LEAVE-369 · Leave Policy Assignment • role grants

`permission` · trigger `document metadata` · applies to Leave Policy Assignment · confidence high

The Leave Policy Assignment permission table lists HR Manager, HR User and System Manager at base level with cancel, create, delete, email, export, print, read, report, share, submit and write rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_policy_assignment.py L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L30-L30) `<module>`; [leave_policy_assignment.json L127–170](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L127-L170) `<module>`

---

<a id="h-leave-370"></a>

### H-LEAVE-370 · Leave Policy Assignment • fields from employee

`data-model` · trigger `document metadata` · applies to Leave Policy Assignment · confidence high

The field `employee` of Leave Policy Assignment is a Link field pointing to Employee. It is mandatory. The field `employee_name` of Leave Policy Assignment is a Data field. It is read-only and is filled from `employee.employee_name` of the linked record. The field `leave_policy` of Leave Policy Assignment is a Link field pointing to Leave Policy. It is mandatory. The field `assignment_based_on` of Leave Policy Assignment is a Select field with the choices `Leave Period` and `Joining Date` or blank. It is offered in the quick entry form.

**Evidence** [leave_policy_assignment.py L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L30-L30) `<module>`; [leave_policy_assignment.json L24–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L24-L32) `<module>`; [leave_policy_assignment.json L33–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L33-L39) `<module>`; [leave_policy_assignment.json L40–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L40-L48) `<module>`; [leave_policy_assignment.json L49–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L49-L55) `<module>`

---

<a id="h-leave-371"></a>

### H-LEAVE-371 · Leave Policy Assignment • fields from leave period

`data-model` · trigger `document metadata` · applies to Leave Policy Assignment · confidence high

The field `leave_period` of Leave Policy Assignment is a Link field pointing to Leave Period. It is offered in the quick entry form. It is shown only when `assignment_based_on` is Leave Period. It becomes mandatory when `assignment_based_on` is Leave Period. The field `effective_from` of Leave Policy Assignment is a Date field. It is mandatory. It becomes read-only when `assignment_based_on` has any value. The field `effective_to` of Leave Policy Assignment is a Date field. It is mandatory. It becomes read-only when `assignment_based_on` is Leave Period. The field `company` of Leave Policy Assignment is a Link field pointing to Company. It is read-only and is filled from `employee.company` of the linked record.

**Evidence** [leave_policy_assignment.py L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L30-L30) `<module>`; [leave_policy_assignment.json L56–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L56-L64) `<module>`; [leave_policy_assignment.json L65–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L65-L71) `<module>`; [leave_policy_assignment.json L72–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L72-L78) `<module>`; [leave_policy_assignment.json L79–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L79-L87) `<module>`

---

<a id="h-leave-372"></a>

### H-LEAVE-372 · Leave Policy Assignment • fields from amended from

`data-model` · trigger `document metadata` · applies to Leave Policy Assignment · confidence high

The field `amended_from` of Leave Policy Assignment is a Link field pointing to Leave Policy Assignment. It is read-only, is not carried into a duplicated record and is left out of printed output. The field `carry_forward` of Leave Policy Assignment is a Check field. It defaults to `0` and is offered in the quick entry form. The field `leaves_allocated` of Leave Policy Assignment is a Check field. It is hidden, defaults to `0`, is not carried into a duplicated record and is left out of printed output.

**Settings**

- The Leave Policy Assignment field `carry_forward` uses Check and is defaulted to `0`.
- The Leave Policy Assignment field `leaves_allocated` uses Check and is initially hidden, excluded from copies and defaulted to `0`.

**Evidence** [leave_policy_assignment.py L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L30-L30) `<module>`; [leave_policy_assignment.json L92–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L92-L100) `<module>`; [leave_policy_assignment.json L101–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L101-L107) `<module>`; [leave_policy_assignment.json L108–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L108-L116) `<module>`

---

<a id="h-leave-373"></a>

### H-LEAVE-373 · Leave Policy Detail • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Policy Detail · confidence high

Leave Policy Detail is a child table whose rows live inside a parent document and are not submitted on their own. Changes to it are version tracked. It offers a quick entry form. Lists are sorted by creation time, newest first.

**Evidence** [leave_policy_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.py#L8-L8) `<module>`; [leave_policy_detail.json L31–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L31-L31) `<module>`; [leave_policy_detail.json L36–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L36-L36) `<module>`; [leave_policy_detail.json L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L43-L43) `<module>`; [leave_policy_detail.json L39–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L39-L39) `<module>`; [leave_policy_detail.json L40–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L40-L40) `<module>`; [leave_policy_detail.json L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L41-L41) `<module>`

---

<a id="h-leave-374"></a>

### H-LEAVE-374 · Leave Policy Detail • fields from leave type

`data-model` · trigger `document metadata` · applies to Leave Policy Detail · confidence high

The field `leave_type` of Leave Policy Detail is a Link field pointing to Leave Type. It is mandatory. The field `annual_allocation` of Leave Policy Detail is a Float field. It is mandatory and may not be negative.

**Refused when**

- A negative `annual_allocation` is rejected by the field's non-negative constraint.

**Evidence** [leave_policy_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.py#L8-L8) `<module>`; [leave_policy_detail.json L12–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L12-L20) `<module>`; [leave_policy_detail.json L21–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L21-L29) `<module>`

---

<a id="h-leave-375"></a>

### H-LEAVE-375 · Leave Type • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Type · confidence high

Leave Type has no submit or cancel step. Its name is the value of `leave_type_name`. It allows renaming and data import. Changes to it are version tracked. Lists are sorted by creation time, newest first. The form sections `encashment` and `earned_leave` can be collapsed. The `connections_tab` shows the dashboard of linked records.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L271–271](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L271-L271) `<module>`; [leave_type.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L5-L5) `<module>`; [leave_type.json L272–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L272-L272) `<module>`; [leave_type.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L4-L4) `<module>`; [leave_type.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L3-L3) `<module>`; [leave_type.json L306–306](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L306-L306) `<module>`; [leave_type.json L303–303](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L303-L303) `<module>`; [leave_type.json L304–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L304-L304) `<module>`; [leave_type.json L132–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L132-L137) `<module>`; [leave_type.json L151–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L151-L156) `<module>`; [leave_type.json L254–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L254-L259) `<module>`

---

<a id="h-leave-376"></a>

### H-LEAVE-376 · Leave Type • role grants

`permission` · trigger `document metadata` · applies to Leave Type · confidence high

The Leave Type permission table lists HR User and HR Manager at base level with create, delete, email, print, read, report, share and write rights. The Leave Type permission table lists Employee at base level with read rights.

**Conditions**

- Apply each grant at its indicated permission level and ownership scope.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L274–301](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L274-L301) `<module>`

---

<a id="h-leave-377"></a>

### H-LEAVE-377 · Leave Type • fields from leave type name

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The field `leave_type_name` of Leave Type is a Data field. It is mandatory and must be unique. The field `max_leaves_allowed` of Leave Type is a Float field. It may not be negative. The field `applicable_after` of Leave Type is a Int field. It may not be negative. It is the minimum number of calendar days since the date of joining before this leave may be applied for. The field `max_continuous_days_allowed` of Leave Type is a Int field. It may not be negative.

**Refused when**

- A second record with the same `leave_type_name` is rejected as a duplicate.
- A negative `max_leaves_allowed` is rejected by the field's non-negative constraint.
- A negative `applicable_after` is rejected by the field's non-negative constraint.
- A negative `max_continuous_days_allowed` is rejected by the field's non-negative constraint.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L47–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L47-L56) `<module>`; [leave_type.json L57–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L57-L62) `<module>`; [leave_type.json L63–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L63-L69) `<module>`; [leave_type.json L70–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L70-L78) `<module>`

---

<a id="h-leave-378"></a>

### H-LEAVE-378 · Leave Type • fields from is carry forward

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The field `is_carry_forward` of Leave Type is a Check field. It defaults to `0`. The field `is_lwp` of Leave Type is a Check field. It defaults to `0`. It is shown only when `is_ppl` is 0. The field `is_optional_leave` of Leave Type is a Check field. It defaults to `0`. Its help text says these are company-permitted holidays that an employee may choose to take. The field `allow_negative` of Leave Type is a Check field. It defaults to `0`.

**Settings**

- The Leave Type field `is_carry_forward` uses Check and is defaulted to `0`.
- The Leave Type field `is_lwp` uses Check and is defaulted to `0`.
- The Leave Type field `is_optional_leave` uses Check and is defaulted to `0`.
- The Leave Type field `allow_negative` uses Check and is defaulted to `0`.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L83–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L83-L91) `<module>`; [leave_type.json L92–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L92-L98) `<module>`; [leave_type.json L99–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L99-L105) `<module>`; [leave_type.json L106–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L106-L111) `<module>`

---

<a id="h-leave-379"></a>

### H-LEAVE-379 · Leave Type • fields from include holiday

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The field `include_holiday` of Leave Type is a Check field. It defaults to `0`. The field `is_compensatory` of Leave Type is a Check field. It defaults to `0`. The field `expire_carry_forwarded_leaves_after_days` of Leave Type is a Int field. It may not be negative. It is shown only when `is_carry_forward` is ticked. The value is a number of days. The field `allow_encashment` of Leave Type is a Check field. It defaults to `0`.

**Settings**

- The Leave Type field `include_holiday` uses Check and is defaulted to `0`.
- The Leave Type field `is_compensatory` uses Check and is defaulted to `0`.
- The Leave Type field `allow_encashment` uses Check and is defaulted to `0`.

**Refused when**

- A negative `expire_carry_forwarded_leaves_after_days` is rejected by the field's non-negative constraint.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L112–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L112-L117) `<module>`; [leave_type.json L118–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L118-L123) `<module>`; [leave_type.json L124–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L124-L131) `<module>`; [leave_type.json L138–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L138-L143) `<module>`

---

<a id="h-leave-380"></a>

### H-LEAVE-380 · Leave Type • fields from earning component

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The field `earning_component` of Leave Type is a Link field pointing to Salary Component. It is shown only when `allow_encashment` is ticked. The field `is_earned_leave` of Leave Type is a Check field. It defaults to `0`. The field `earned_leave_frequency` of Leave Type is a Select field with the choices `Monthly`, `Quarterly`, `Half-Yearly` and `Yearly`. It is shown only when `is_earned_leave` is ticked. The field `rounding` of Leave Type is a Select field with the choices `0.25`, `0.5` and `1.0` or blank. It is shown only when `is_earned_leave` is ticked.

**Settings**

- The Leave Type field `is_earned_leave` uses Check and is defaulted to `0`.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L144–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L144-L150) `<module>`; [leave_type.json L157–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L157-L162) `<module>`; [leave_type.json L163–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L163-L169) `<module>`; [leave_type.json L170–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L170-L176) `<module>`

---

<a id="h-leave-381"></a>

### H-LEAVE-381 · Leave Type • fields from maximum carry forwarded leaves

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The field `maximum_carry_forwarded_leaves` of Leave Type is a Float field. It may not be negative. It is shown only when `is_carry_forward` is ticked. The field `is_ppl` of Leave Type is a Check field. It defaults to `0`. It is shown only when `is_lwp` is 0. The field `fraction_of_daily_salary_per_leave` of Leave Type is a Float field. It is shown only when `is_ppl` is 1. It becomes mandatory when `is_ppl` is 1. It is the fraction of one day's salary paid for each day of this leave, the rest being deducted as leave without pay; 1 means fully paid and 0 fully unpaid. The field `allow_over_allocation` of Leave Type is a Check field. It defaults to `0`. Its help text says it permits allocating more days than the allocation period contains.

**Settings**

- The Leave Type field `is_ppl` uses Check and is defaulted to `0`.
- The Leave Type field `allow_over_allocation` uses Check and is defaulted to `0`.

**Refused when**

- A negative `maximum_carry_forwarded_leaves` is rejected by the field's non-negative constraint.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L177–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L177-L183) `<module>`; [leave_type.json L192–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L192-L198) `<module>`; [leave_type.json L199–206](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L199-L206) `<module>`; [leave_type.json L207–213](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L207-L213) `<module>`

---

<a id="h-leave-382"></a>

### H-LEAVE-382 · Leave Type • fields from allocate on day

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The field `allocate_on_day` of Leave Type is a Select field with the choices `First Day`, `Last Day` and `Date of Joining`. It defaults to `Last Day`. It is shown only when `is_earned_leave` is ticked. It chooses the day of the month on which leave is allocated. The field `max_encashable_leaves` of Leave Type is a Int field. It may not be negative. It is shown only when `allow_encashment` is ticked. The field `non_encashable_leaves` of Leave Type is a Int field. It may not be negative. It is shown only when `allow_encashment` is ticked. It is the part of the leave balance that cannot be encashed and remains to be carried forward or to expire. The field `carry_forward_section` of Leave Type is a Section Break field. The section stays expanded when `is_carry_forward` is ticked.

**Settings**

- The Leave Type field `allocate_on_day` uses Select and is defaulted to `Last Day` and limited to `First Day`, `Last Day` and `Date of Joining`.

**Refused when**

- A negative `max_encashable_leaves` is rejected by the field's non-negative constraint.
- A negative `non_encashable_leaves` is rejected by the field's non-negative constraint.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L214–222](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L214-L222) `<module>`; [leave_type.json L223–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L223-L229) `<module>`; [leave_type.json L230–237](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L230-L237) `<module>`; [leave_type.json L243–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L243-L249) `<module>`

---

<a id="h-leave-383"></a>

### H-LEAVE-383 · Precision for paid status

`calculation` · trigger `called-by:set_status` · applies to Leave Encashment · confidence high

Cache precision per document, parent context and field. A truthy field precision takes precedence as an integer. For `paid_amount`, a Currency field without explicit precision or currency options, use integer `currency_precision` if set including zero. Otherwise use number format precision, preferring the cached currency format when `use_number_format_from_currency` is enabled and a format is found. Ordinary float fields without explicit precision use integer default `float_precision` or 3.

**Conditions**

- For `paid_amount`, a Currency field without explicit precision or currency options, use integer `currency_precision` if set including zero.
- Otherwise use number format precision, preferring the cached currency format when `use_number_format_from_currency` is enabled and a format is found.
- Ordinary float fields without explicit precision use integer default `float_precision` or 3.

**Steps**

1. Cache precision per document, parent context and field.
2. A truthy field precision takes precedence as an integer.
3. For `paid_amount`, a Currency field without explicit precision or currency options, use integer `currency_precision` if set including zero.
4. Otherwise use number format precision, preferring the cached currency format when `use_number_format_from_currency` is enabled and a format is found.
5. Ordinary float fields without explicit precision use integer default `float_precision` or 3.

**Settings**

- Otherwise use number format precision, preferring the cached currency format when `use_number_format_from_currency` is enabled and a format is found.

**Edge cases**

- For `paid_amount`, a Currency field without explicit precision or currency options, use integer `currency_precision` if set including zero.
- Otherwise use number format precision, preferring the cached currency format when `use_number_format_from_currency` is enabled and a format is found.
- Ordinary float fields without explicit precision use integer default `float_precision` or 3.

**Formula**

compared paid amount = rounded floating payment at resolved precision

**Evidence** [leave_encashment.py L207–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L207-L215) `LeaveEncashment.set_status`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [meta.py L940–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L967) `<module>`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`; [meta.py L888–896](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L888-L896) `get_field_currency`; [leave_encashment.json L211–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.json#L211-L220) `<module>`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="h-leave-384"></a>

### H-LEAVE-384 · Advance voucher callback

`automation` · trigger `called-by:update_voucher_outstanding` · applies to Leave Encashment · confidence high

When updating outstanding with both voucher identifiers, combine receivable and payable advance type registrations. Leave Encashment is registered as payable. Load the matching reference lazily, invoke `set_total_advance_paid` and return immediately for advance types. Missing identifiers stop processing.

**Conditions**

- When updating outstanding with both voucher identifiers, combine receivable and payable advance type registrations.
- Missing identifiers stop processing.

**Steps**

1. When updating outstanding with both voucher identifiers, combine receivable and payable advance type registrations.
2. Leave Encashment is registered as payable.
3. Load the matching reference lazily, invoke `set_total_advance_paid` and return immediately for advance types.
4. Missing identifiers stop processing.

**Edge cases**

- Missing identifiers stop processing.

**Evidence** [leave_encashment.py L273–286](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L273-L286) `LeaveEncashment.set_total_advance_paid`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`; [utils.py L2319–2330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2330) `update_voucher_outstanding`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="h-leave-385"></a>

### H-LEAVE-385 · Approver search prerequisites

`permission` · trigger `client` · applies to Leave Application · confidence high

Refuse a missing employee filter and request employee selection. Refuse an unknown employee and identify the missing record. Use supplied department or employee department. For a different department deny lookup without department read permission. In that case also deny lookup without employee read permission.

**Conditions**

- Refuse a missing employee filter and request employee selection.
- Refuse an unknown employee and identify the missing record.
- For a different department deny lookup without department read permission.
- In that case also deny lookup without employee read permission.

**Steps**

1. Refuse a missing employee filter and request employee selection.
2. Refuse an unknown employee and identify the missing record.
3. Use supplied department or employee department.
4. For a different department deny lookup without department read permission.
5. In that case also deny lookup without employee read permission.

**Refused when**

- Refuse a missing employee filter and request employee selection.
- Refuse an unknown employee and identify the missing record.
- For a different department deny lookup without department read permission.
- In that case also deny lookup without employee read permission.

**Edge cases**

- Refuse a missing employee filter and request employee selection.
- Refuse an unknown employee and identify the missing record.
- For a different department deny lookup without department read permission.
- In that case also deny lookup without employee read permission.

**Evidence** [leave_application.js L5–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L5-L14) `<module>`; [department_approver.py L16–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L16-L48) `get_approvers`

---

<a id="h-leave-386"></a>

### H-LEAVE-386 · Approver search candidates

`integration` · trigger `client` · applies to Leave Application · confidence high

For a Leave Application the approver search first includes the employee's own `leave_approver`, if that user is enabled, whatever the search text. When a department is resolved, it takes the enabled departments whose tree bounds enclose it, itself included, ordered by left boundary descending. For each it adds the enabled users listed in `leave_approvers` whose user identifier contains the search text. Each candidate is the user identifier with first and last name; the offset and page size passed by the picker are not applied.

**Conditions**

- The requesting document type is Leave Application.

**Edge cases**

- A disabled department is not searched even if it is the employee's own.

**Evidence** [leave_application.js L5–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L5-L14) `<module>`; [department_approver.py L45–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L45-L67) `get_approvers`; [department_approver.py L85–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L85-L87) `get_approvers`; [department_approver.py L94–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L94-L112) `get_approvers`

---

<a id="h-leave-387"></a>

### H-LEAVE-387 · Approver result access

`permission` · trigger `client` · applies to Leave Application · confidence high

After collecting candidates the approver search lets the caller through if the session user is the employee's user, may read the employee, is the employee's leave, expense or shift request approver, or is among the candidates; anyone else is refused. Only after that check is an empty candidate list refused, asking for an approver on the employee, and also mentioning the department when departments were searched. The result is a set of user tuples, so order is not kept.

**Conditions**

- The check runs after all candidates are collected.

**Refused when**

- The session user is none of the allowed persons: the search is refused as not permitted.
- No candidate was found: the user is asked to set the approver on the employee, or also on the department when departments were searched.

**Edge cases**

- Candidates are already narrowed by the search text, so a department approver whose own identifier does not contain the typed text is not counted by this check.

**Evidence** [leave_application.js L5–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L5-L14) `<module>`; [department_approver.py L112–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L112-L125) `get_approvers`; [department_approver.py L128–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L128-L137) `validate_approver_access`

---

<a id="h-leave-388"></a>

### H-LEAVE-388 · Panel selection reset

`state` · trigger `client` · applies to Leave Control Panel · confidence high

On candidate rendering keep quick and advanced filters expanded. If the table exists clear the checked row map and refresh data and columns. Otherwise create a checkbox table with inline filtering, dynamic row heights and column reordering disabled.

**Conditions**

- On candidate rendering keep quick and advanced filters expanded.
- If the table exists clear the checked row map and refresh data and columns.
- Otherwise create a checkbox table with inline filtering, dynamic row heights and column reordering disabled.

**Steps**

1. On candidate rendering keep quick and advanced filters expanded.
2. If the table exists clear the checked row map and refresh data and columns.
3. Otherwise create a checkbox table with inline filtering, dynamic row heights and column reordering disabled.

**Edge cases**

- Otherwise create a checkbox table with inline filtering, dynamic row heights and column reordering disabled.

**Evidence** [leave_control_panel.js L136–147](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L136-L147) `<module>`; [index.js L76–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L76-L113) `<module>`

---

<a id="h-leave-389"></a>

### H-LEAVE-389 · Panel result notifications

`automation` · trigger `client` · applies to Leave Control Panel · confidence high

Replace existing handlers for each completion event. Show a minimizable result listing failures and linked error log in red, switching to orange when successes coexist, otherwise green for no failures. Include successes with employee and document links. Use processing wording only when flagged. Refresh on truthy success, which includes an empty browser array.

**Conditions**

- Replace existing handlers for each completion event.
- Show a minimizable result listing failures and linked error log in red, switching to orange when successes coexist, otherwise green for no failures.
- Include successes with employee and document links.
- Use processing wording only when flagged.
- Refresh on truthy success, which includes an empty browser array.

**Steps**

1. Replace existing handlers for each completion event.
2. Show a minimizable result listing failures and linked error log in red, switching to orange when successes coexist, otherwise green for no failures.
3. Include successes with employee and document links.
4. Use processing wording only when flagged.
5. Refresh on truthy success, which includes an empty browser array.

**Edge cases**

- Show a minimizable result listing failures and linked error log in red, switching to orange when successes coexist, otherwise green for no failures.
- Refresh on truthy success, which includes an empty browser array.

**Evidence** [leave_control_panel.js L11–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L11-L26) `<module>`; [index.js L115–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L115-L180) `<module>`

---

<a id="h-leave-390"></a>

### H-LEAVE-390 · Report button conditions

`integration` · trigger `client` · applies to Leave Adjustment, Leave Allocation, Leave Application, Leave Encashment · confidence high

The View Ledger button appears only on a saved, submitted document (`docstatus` 1) and opens the Leave Ledger report with the document's `from_date`, `to_date`, type, name and company. The View Leave Balance button appears on a saved Leave Allocation that has an employee, whatever its status, and passes the dates, company and employee to the Employee Leave Balance report. The ledger button is added on allocation, adjustment, application and encashment forms.

**Conditions**

- Ledger button: the document is saved and submitted.
- Balance button: the document is saved and has an employee.

**Edge cases**

- A Leave Encashment has no `from_date` or `to_date`, so empty dates are passed; the ledger report then keeps or loads its own ([H-LEAVE-395](/kb/rules/h-leave-4/#h-leave-395)).

**Evidence** [leave_allocation.js L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L31-L34) `<module>`; [leave_adjustment.js L5–6](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.js#L5-L6) `<module>`; [leave_application.js L92–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L92-L94) `<module>`; [leave_encashment.js L67–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L67-L68) `<module>`; [leave_utils.js L1–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L1-L30) `<module>`

---

<a id="h-leave-391"></a>

### H-LEAVE-391 · Balance report defaults

`report` · trigger `client` · applies to Employee Leave Balance · confidence high

The Employee Leave Balance report requires `from_date`, `to_date` and `company`, the company defaulting to the user's company. On load it asks for the leave periods of that company that are active and cover today, and copies the dates of the first one. A user restricted by Employee permissions gets their own employee preselected if none is chosen. Changing the company clears `employee`, and the employee choices are limited to the company. Filters also offer department, employee status (default Active, or blank, Inactive, Suspended, Left) and `consolidate_leave_types` (default on, shown only without an employee).

**Conditions**

- The report is loaded in the browser.

**Edge cases**

- When no active period covers today the lookup returns nothing and the script reads the first element of a missing result, which fails in the browser.
- The period lookup has no explicit ordering, so with overlapping active periods the first row is whatever the database returns.

**Evidence** [leave_allocation.js L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L31-L34) `<module>`; [leave_utils.js L17–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L17-L29) `<module>`; [employee_leave_balance.js L4–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.js#L4-L97) `<module>`; [utils.py L329–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L329-L352) `get_leave_period`

---

<a id="h-leave-392"></a>

### H-LEAVE-392 · Balance report population

`report` · trigger `report:Employee Leave Balance` · applies to Employee Leave Balance · confidence high

Refuse an end on or before the start and request a later end. Read visible employees by populated company, department, employee name key and status. Iterate types by ascending name then employees, skipping pairs without a submitted ledger row starting by end and rows with all figures falsy. Indent employee rows one level. With multiple employees and consolidation enabled put type in a header only for each nonempty group, otherwise on each row.

**Conditions**

- Refuse an end on or before the start and request a later end.
- Iterate types by ascending name then employees, skipping pairs without a submitted ledger row starting by end and rows with all figures falsy.
- With multiple employees and consolidation enabled put type in a header only for each nonempty group, otherwise on each row.

**Steps**

1. Refuse an end on or before the start and request a later end.
2. Read visible employees by populated company, department, employee name key and status.
3. Iterate types by ascending name then employees, skipping pairs without a submitted ledger row starting by end and rows with all figures falsy.
4. Indent employee rows one level.
5. With multiple employees and consolidation enabled put type in a header only for each nonempty group, otherwise on each row.

**Refused when**

- Refuse an end on or before the start and request a later end.

**Edge cases**

- Iterate types by ascending name then employees, skipping pairs without a submitted ledger row starting by end and rows with all figures falsy.
- With multiple employees and consolidation enabled put type in a header only for each nonempty group, otherwise on each row.

**Evidence** [leave_allocation.py L459–481](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L459-L481) `get_previous_allocation`; [employee_leave_balance.py L21–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L21-L28) `execute`; [employee_leave_balance.py L87–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L87-L116) `get_data`; [employee_leave_balance.py L145–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L145-L190) `<module>`

---

<a id="h-leave-393"></a>

### H-LEAVE-393 · Balance report movement

`calculation` · trigger `report:Employee Leave Balance` · applies to Employee Leave Balance · confidence high

For each employee and type sum submitted unexpired noncarry allocations and adjustments starting in range, separately summing submitted unexpired carried allocations starting in range. Expired days are the absolute sum of submitted expired allocation rows with either endpoint in range. Default falsy sums to zero. If the preceding allocation ends the day before start use carry as opening and only new days as allocated. Otherwise use prior day leave balance as opening and add carry to new days allocated. Negate signed usage for taken, round expiry before computing closing and round all outputs with integer System Settings `float_precision`.

**Settings**

- System Settings `float_precision`: rounding of all figures.

**Edge cases**

- The precision is the integer System Settings `float_precision` without fallback, so when it is unset every output is rounded to whole days.
- Falsy sums are zero; only the expired figure is rounded before the closing is computed, the other inputs are rounded on output.

**Porting notes**

- Related rules are [H-LEAVE-061](/kb/rules/h-leave-1/#h-leave-061), [H-LEAVE-141](/kb/rules/h-leave-2/#h-leave-141), [H-LEAVE-143](/kb/rules/h-leave-2/#h-leave-143), [H-LEAVE-144](/kb/rules/h-leave-2/#h-leave-144), [H-LEAVE-145](/kb/rules/h-leave-2/#h-leave-145).

**Formula**

closing = opening + allocated − (rounded expiry + taken)

**Evidence** [leave_allocation.py L459–481](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L459-L481) `get_previous_allocation`; [employee_leave_balance.py L119–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L119-L142) `get_balance_details`; [employee_leave_balance.py L193–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L193-L289) `<module>`; [employee_leave_balance.py L92–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L92-L93) `<module>`

---

<a id="h-leave-394"></a>

### H-LEAVE-394 · Balance report chart

`report` · trigger `report:Employee Leave Balance` · applies to Employee Leave Balance · confidence high

Return type, employee, employee name, opening days, grants, taken, expired and closing days. With no rows return no chart. Otherwise supply a bar chart, populating it only for an employee filter. Group sorted employee names and collect nonzero closings as single-value series per type. Label each group if any series has accumulated.

**Conditions**

- With no rows return no chart.
- Otherwise supply a bar chart, populating it only for an employee filter.
- Group sorted employee names and collect nonzero closings as single-value series per type.
- Label each group if any series has accumulated.

**Steps**

1. Return type, employee, employee name, opening days, grants, taken, expired and closing days.
2. With no rows return no chart.
3. Otherwise supply a bar chart, populating it only for an employee filter.
4. Group sorted employee names and collect nonzero closings as single-value series per type.
5. Label each group if any series has accumulated.

**Edge cases**

- With no rows return no chart.
- Otherwise supply a bar chart, populating it only for an employee filter.
- Group sorted employee names and collect nonzero closings as single-value series per type.

**Evidence** [leave_allocation.py L459–481](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L459-L481) `get_previous_allocation`; [employee_leave_balance.py L31–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L31-L84) `get_columns`; [employee_leave_balance.py L292–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.py#L292-L327) `<module>`

---

<a id="h-leave-395"></a>

### H-LEAVE-395 · Ledger report defaults

`report` · trigger `client` · applies to Leave Ledger · confidence high

The Leave Ledger report requires `from_date` and `to_date`, defaulting to the fiscal year bounds held in user defaults. If either is empty on load, both are taken from the first active leave period of the default company that covers today. The company filter defaults to the user's company; changing it clears `employee` and refreshes, and the employee choices are limited to the company. Further filters are leave type, department, employee status (default Active, or blank, Inactive, Suspended, Left), transaction name and transaction type (blank, Leave Allocation, Leave Application, Leave Encashment or Leave Adjustment). Negative values in the `leaves` column are shown in red and all others in green.

**Conditions**

- The period lookup runs only when a date is empty on load.

**Edge cases**

- When no active period covers today, the script reads the first element of a missing result and fails in the browser.

**Evidence** [leave_allocation.js L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L31-L34) `<module>`; [leave_utils.js L2–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L2-L15) `<module>`; [leave_ledger.js L4–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.js#L4-L119) `<module>`; [utils.py L329–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L329-L352) `get_leave_period`

---

<a id="h-leave-396"></a>

### H-LEAVE-396 · Ledger detail report

`report` · trigger `report:Leave Ledger` · applies to Leave Ledger · confidence high

Inner join submitted ledger entries to employees and require both endpoints within the inclusive filter interval. Match supplied employee, type, company, transaction type and name on ledger and department and status on Employee. Order by employee, type and start. Return hidden ledger identifier and employee name, employee, creation date, bounds, signed days, leave type, transaction type and link, carry, expired and unpaid flags, company and holiday list.

**Conditions**

- Inner join submitted ledger entries to employees and require both endpoints within the inclusive filter interval.
- Match supplied employee, type, company, transaction type and name on ledger and department and status on Employee.

**Steps**

1. Inner join submitted ledger entries to employees and require both endpoints within the inclusive filter interval.
2. Match supplied employee, type, company, transaction type and name on ledger and department and status on Employee.
3. Order by employee, type and start.
4. Return hidden ledger identifier and employee name, employee, creation date, bounds, signed days, leave type, transaction type and link, carry, expired and unpaid flags, company and holiday list.

**Evidence** [leave_allocation.js L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L31-L34) `<module>`; [leave_utils.js L2–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L2-L15) `<module>`; [leave_ledger.py L18–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L18-L116) `get_columns`; [leave_ledger.py L119–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L119-L166) `get_data`

---

<a id="h-leave-397"></a>

### H-LEAVE-397 · Ledger total row

`report` · trigger `report:Leave Ledger` · applies to Leave Ledger · confidence high

When both employee and type filters are supplied append a total even for empty results. Otherwise require an employee filter or exactly one resulting employee and in either case exactly one resulting type. Put the type-specific total label in the employee column and sum signed days with missing quantities treated as zero.

**Conditions**

- When both employee and type filters are supplied append a total even for empty results.
- Otherwise require an employee filter or exactly one resulting employee and in either case exactly one resulting type.
- Put the type-specific total label in the employee column and sum signed days with missing quantities treated as zero.

**Steps**

1. When both employee and type filters are supplied append a total even for empty results.
2. Otherwise require an employee filter or exactly one resulting employee and in either case exactly one resulting type.
3. Put the type-specific total label in the employee column and sum signed days with missing quantities treated as zero.

**Edge cases**

- When both employee and type filters are supplied append a total even for empty results.
- Otherwise require an employee filter or exactly one resulting employee and in either case exactly one resulting type.
- Put the type-specific total label in the employee column and sum signed days with missing quantities treated as zero.

**Formula**

total = sum of returned signed days

**Evidence** [leave_allocation.js L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L31-L34) `<module>`; [leave_utils.js L2–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L2-L15) `<module>`; [leave_ledger.py L169–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.py#L169-L196) `add_total_row`

---

<a id="h-leave-398"></a>

### H-LEAVE-398 · Database lists for adjustment search

`integration` · trigger `called-by:get_allocated_leave_types` · applies to Leave Adjustment · confidence high

The two list queries behind Leave Adjustment (the covering allocation for a posting date, and the allocated leave types for the employee) use the permission-checked `get_list` path. No order is requested, so the Leave Allocation default of `creation` descending applies, and no limit or offset is passed, so every matching visible row is returned. The `get_all` variant, by contrast, sets `ignore_permissions`.

**Evidence** [leave_adjustment.py L103–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L103-L119) `get_leave_allocation_for_posting_date`; [leave_adjustment.py L124–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L124-L141) `get_allocated_leave_types`; [__init__.py L1402–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1404) `get_list`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [qb_query.py L26–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L46) `DatabaseQuery.execute`; [qb_query.py L155–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L155-L181) `DatabaseQuery.execute`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `DatabaseQuery.execute`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `Engine.get_query`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [leave_allocation.json L304–305](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L304-L305) `<module>`

---

<a id="h-leave-399"></a>

### H-LEAVE-399 · Leave balance table on the application form

`report` · trigger `client` · applies to Leave Application · confidence high

The allocated leave section of the Leave Application dashboard shows one row per leave type with the total allocated (`total_leaves`), expired (`expired_leaves`), used (`leaves_taken`), pending approval (`leaves_pending_approval`) and available (`remaining_leaves`) figures as supplied by the server. The available figure is green when its integer value is above 0 and red otherwise. With no allocations the section says that none exist.

**Conditions**

- The section is built by the dashboard refresh of [H-LEAVE-160](/kb/rules/h-leave-2/#h-leave-160).

**Edge cases**

- The colour test truncates to an integer, so a remaining balance below 1, such as a half day, is shown red.

**Evidence** [leave_application_dashboard.html L2–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application_dashboard.html#L2-L30) `<module>`; [leave_application.js L72–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L72-L77) `<module>`

---

<a id="h-leave-400"></a>

### H-LEAVE-400 · Compensatory changes revalidate the whole allocation

`validation` · trigger `called-by:CompensatoryLeaveRequest.on_submit / on_cancel` · applies to Compensatory Leave Request, Leave Allocation · confidence high

Before a compensatory request changes an existing allocation (on submission or cancellation), it runs the complete Leave Allocation validation on that allocation with the changed `new_leaves_allocated`. Dates, overlap, unpaid type, carried and total days, later carry-forward allocation, calendar length and leave type maximum are all re-tested, and when `carry_forward` is set the carried counter of the previous allocation is rewritten. Any refusal aborts the request submission or cancellation.

**Conditions**

- An existing allocation is being topped up or reduced.

**Refused when**

- Any allocation validation refusal ([H-LEAVE-055](/kb/rules/h-leave-1/#h-leave-055) to [H-LEAVE-060](/kb/rules/h-leave-1/#h-leave-060), [H-LEAVE-066](/kb/rules/h-leave-1/#h-leave-066)) stops the request action.

**Edge cases**

- Carried days are recomputed from the ledger at this moment, so the total can change by more than the compensatory days, and the recomputed total alone is written back, into both `new_leaves_allocated` and `total_leaves_allocated`; `unused_leaves` is not written.

**Evidence** [compensatory_leave_request.py L82–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L82-L87) `CompensatoryLeaveRequest.on_submit`; [compensatory_leave_request.py L114–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/compensatory_leave_request/compensatory_leave_request.py#L114-L119) `CompensatoryLeaveRequest.on_cancel`; [leave_allocation.py L41–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L41-L55) `LeaveAllocation.validate`; [leave_allocation.py L245–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L245-L249) `LeaveAllocation.calculate_total_leaves_allocated`

---

<a id="h-leave-401"></a>

### H-LEAVE-401 · Access check for allocation document methods

`permission` · trigger `api:run_doc_method` · applies to Leave Allocation · confidence medium

The framework handler that runs a whitelisted document method from the form checks read permission on the document and the allowed HTTP verb, not write or submit permission. The manual allocation method (`allocate_leaves_manually`, POST only) adds no permission or document status check of its own: it writes the new total directly and posts a ledger row through a helper that ignores permissions. A re-implementation has to decide which right is required. The adjustment method saves and submits the new record and then reports success.

**Conditions**

- The method is invoked through the document method handler with a document.

**Edge cases**

- The adjustment method differs because saving and submitting the new Leave Adjustment apply the normal permissions of that document type.

**Open questions**

- Whether deployment-level controls restrict the call further was not established.
- The ledger helper setting that ignores permissions is stated by [H-LEAVE-045](/kb/rules/h-leave-1/#h-leave-045).

**Evidence** [handler.py L323–343](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L323-L343) `run_doc_method`; [leave_allocation.py L329–330](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L329-L330) `LeaveAllocation.allocate_leaves_manually`; [leave_allocation.py L361–364](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L361-L364) `LeaveAllocation.allocate_leaves_manually`; [leave_allocation.py L416–428](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L416-L428) `LeaveAllocation.create_leave_adjustment`

---

<a id="h-leave-402"></a>

### H-LEAVE-402 · Cancellation of split leave postings follows the recomputed segments

`posting` · trigger `on_cancel` · applies to Leave Application · confidence high

On cancellation of an application that is split (by carry expiry or across allocations), ledger deletion is invoked once per segment whose recomputed day count is non-zero, and not at all for a zero segment. Each invocation removes every row of the application by its name, plus one matched expiry row ([H-LEAVE-047](/kb/rules/h-leave-1/#h-leave-047)). If both segments now recount to zero, for example because holidays changed, no ledger row is removed.

**Conditions**

- A split path applies at the time of cancellation ([H-LEAVE-134](/kb/rules/h-leave-2/#h-leave-134)).

**Edge cases**

- Two non-zero segments invoke deletion twice, so a second unrelated expired row of the employee and leave type can be removed ([H-LEAVE-046](/kb/rules/h-leave-1/#h-leave-046)).

**Evidence** [leave_application.py L849–864](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L849-L864) `LeaveApplication.create_separate_ledger_entries`; [leave_application.py L884–899](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L884-L899) `LeaveApplication.create_ledger_entry_for_intermediate_allocation_expiry`; [leave_application.py L901–918](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L901-L918) `LeaveApplication.create_ledger_entry_for_intermediate_allocation_expiry`; [leave_ledger_entry.py L88–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L88-L99) `delete_ledger_entry`

---

<a id="h-leave-403"></a>

### H-LEAVE-403 · Allocations with several credits escape automatic expiry

`automation` · trigger `scheduler:daily_long` · applies to Leave Allocation, Leave Ledger Entry · confidence medium

The nightly expiry scan never selects an allocation row that has another submitted allocation row with the same transaction name and the same carry forward flag. An allocation that has received more than one noncarried credit is therefore not expired by the scan at all on its noncarried side. This happens to every allocation whose days were added after submission: earned leave accrual, and an edit of `new_leaves_allocated` on the submitted document, each post a further noncarried row, while submission already posted one even for zero days.

**Conditions**

- The allocation has two or more submitted noncarried allocation rows.

**Edge cases**

- The balance of such an allocation is still expired if a later carry forward allocation of the same employee and type is submitted, or if a user expires it by hand ([H-LEAVE-050](/kb/rules/h-leave-1/#h-leave-050)).

**Porting notes**

- This follows from the sibling test of [H-LEAVE-048](/kb/rules/h-leave-1/#h-leave-048). A re-implementation must choose whether to reproduce it.

**Open questions**

- Whether this is intended, and whether another process covers it, cannot be established from the scan itself.

**Evidence** [leave_ledger_entry.py L149–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_ledger_entry/leave_ledger_entry.py#L149-L181) `process_expired_allocation`; [leave_allocation.py L321–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L321-L327) `LeaveAllocation.create_leave_ledger_entry`; [leave_allocation.py L97–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L97-L117) `LeaveAllocation.on_update_after_submit`; [utils.py L634–639](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L634-L639) `create_additional_leave_ledger_entry`; [leave_allocation.py L83–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L83-L86) `LeaveAllocation.on_submit`

---

<a id="h-leave-404"></a>

### H-LEAVE-404 · Joining based draft gets today as end date

`defaulting` · trigger `api:hrms.hr.doctype.leave_policy_assignment.leave_policy_assignment.create_assignment` · applies to Leave Policy Assignment · confidence medium

When an assignment is created through `create_assignment` ([H-LEAVE-183](/kb/rules/h-leave-2/#h-leave-183)) with `assignment_based_on` Joining Date and no `effective_to`, the date parser turns the missing value into today. Validation then finds an end date already present and does not apply the default of the month end twelve months after joining ([H-LEAVE-165](/kb/rules/h-leave-2/#h-leave-165)). The assignment therefore ends on the day it is created.

**Conditions**

- The basis is Joining Date.
- No `effective_to` value is supplied.

**Edge cases**

- The same parsing gives today for a missing `effective_from`, but validation overwrites the start with the joining date.

**Porting notes**

- The `or None` fallback after the parser never takes effect for a missing input.

**Open questions**

- Whether callers are expected always to send the end date for this basis cannot be established here.

**Evidence** [leave_policy_assignment.py L535–545](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L535-L545) `create_assignment`; [leave_policy_assignment.py L44–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L44-L47) `LeavePolicyAssignment.set_dates`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

---
