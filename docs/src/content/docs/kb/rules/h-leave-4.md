---
title: "H-LEAVE: rules 361 to 398"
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

Leave Period has no separate submission state. Generate names from pattern `HR-LPR-.YYYY.-.#####`. The definition permits renaming. The definition enables import. Track changes to the document. Default sorting uses creation time descending.

**Evidence** [leave_period.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.py#L13-L13) `<module>`; [leave_period.json L64–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L64-L110) `<module>`; [leave_period.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L4-L4) `<module>`; [leave_period.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L3-L3) `<module>`; [leave_period.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L5-L5) `<module>`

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

The Leave Period field `from_date` uses Date and is required. The Leave Period field `to_date` uses Date and is required. The Leave Period field `is_active` uses Check and is defaulted to `0`. The Leave Period field `company` uses Link and is required and linked to Company.

**Settings**

- The Leave Period field `is_active` uses Check and is defaulted to `0`.

**Evidence** [leave_period.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.py#L13-L13) `<module>`; [leave_period.json L20–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L20-L26) `<module>`; [leave_period.json L27–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L27-L33) `<module>`; [leave_period.json L34–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L34-L39) `<module>`; [leave_period.json L44–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L44-L51) `<module>`

---

<a id="h-leave-364"></a>

### H-LEAVE-364 · Leave Period • fields from optional holiday list

`data-model` · trigger `document metadata` · applies to Leave Period · confidence high

The Leave Period field `optional_holiday_list` uses Link and is linked to Holiday List.

**Evidence** [leave_period.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.py#L13-L13) `<module>`; [leave_period.json L52–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_period/leave_period.json#L52-L57) `<module>`

---

<a id="h-leave-365"></a>

### H-LEAVE-365 · Leave Policy • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Policy · confidence high

Leave Policy supports submission and cancellation. Generate names from pattern `HR-LPOL-.YYYY.-.#####`. The definition enables import. Default sorting uses creation time descending.

**Evidence** [leave_policy.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.py#L10-L10) `<module>`; [leave_policy.json L61–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L61-L118) `<module>`; [leave_policy.json L56–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L56-L56) `<module>`; [leave_policy.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L3-L3) `<module>`; [leave_policy.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L4-L4) `<module>`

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

The Leave Policy field `leave_policy_details` uses Table and is required and linked to Leave Policy Detail. The Leave Policy field `amended_from` uses Link and is read-only, excluded from copies and linked to Leave Policy. The Leave Policy field `title` uses Data and is required and updatable after submission.

**Evidence** [leave_policy.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.py#L10-L10) `<module>`; [leave_policy.json L24–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L24-L30) `<module>`; [leave_policy.json L31–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L31-L39) `<module>`; [leave_policy.json L40–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy/leave_policy.json#L40-L47) `<module>`

---

<a id="h-leave-368"></a>

### H-LEAVE-368 · Leave Policy Assignment • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Policy Assignment · confidence high

Leave Policy Assignment supports submission and cancellation. Generate names from pattern `HR-LPOL-ASSGN-.#####`. Track changes to the document. Default sorting uses creation time descending.

**Evidence** [leave_policy_assignment.py L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L30-L30) `<module>`; [leave_policy_assignment.json L124–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L124-L176) `<module>`; [leave_policy_assignment.json L119–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L119-L119) `<module>`; [leave_policy_assignment.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L3-L3) `<module>`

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

The Leave Policy Assignment field `employee` uses Link and is required and linked to Employee. The Leave Policy Assignment field `employee_name` uses Data and is read-only and fetched from `employee.employee_name`. The Leave Policy Assignment field `leave_policy` uses Link and is required and linked to Leave Policy. The Leave Policy Assignment field `assignment_based_on` uses Select and is limited to blank, `Leave Period` and `Joining Date`.

**Evidence** [leave_policy_assignment.py L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L30-L30) `<module>`; [leave_policy_assignment.json L24–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L24-L32) `<module>`; [leave_policy_assignment.json L33–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L33-L39) `<module>`; [leave_policy_assignment.json L40–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L40-L48) `<module>`; [leave_policy_assignment.json L49–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L49-L55) `<module>`

---

<a id="h-leave-371"></a>

### H-LEAVE-371 · Leave Policy Assignment • fields from leave period

`data-model` · trigger `document metadata` · applies to Leave Policy Assignment · confidence high

The Leave Policy Assignment field `leave_period` uses Link and is linked to Leave Period. Display `leave_period` when `assignment_based_on` equals "Leave Period". Require `leave_period` when `assignment_based_on` equals "Leave Period". The Leave Policy Assignment field `effective_from` uses Date and is required. Lock `effective_from` when `assignment_based_on`. The Leave Policy Assignment field `effective_to` uses Date and is required. Lock `effective_to` when `assignment_based_on` equals "Leave Period". The Leave Policy Assignment field `company` uses Link and is read-only, fetched from `employee.company` and linked to Company.

**Conditions**

- Display `leave_period` when `assignment_based_on` equals "Leave Period".
- Require `leave_period` when `assignment_based_on` equals "Leave Period".
- Lock `effective_from` when `assignment_based_on`.
- Lock `effective_to` when `assignment_based_on` equals "Leave Period".

**Evidence** [leave_policy_assignment.py L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L30-L30) `<module>`; [leave_policy_assignment.json L56–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L56-L64) `<module>`; [leave_policy_assignment.json L65–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L65-L71) `<module>`; [leave_policy_assignment.json L72–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L72-L78) `<module>`; [leave_policy_assignment.json L79–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L79-L87) `<module>`

---

<a id="h-leave-372"></a>

### H-LEAVE-372 · Leave Policy Assignment • fields from amended from

`data-model` · trigger `document metadata` · applies to Leave Policy Assignment · confidence high

The Leave Policy Assignment field `amended_from` uses Link and is read-only, excluded from copies and linked to Leave Policy Assignment. The Leave Policy Assignment field `carry_forward` uses Check and is defaulted to `0`. The Leave Policy Assignment field `leaves_allocated` uses Check and is initially hidden, excluded from copies and defaulted to `0`.

**Settings**

- The Leave Policy Assignment field `carry_forward` uses Check and is defaulted to `0`.
- The Leave Policy Assignment field `leaves_allocated` uses Check and is initially hidden, excluded from copies and defaulted to `0`.

**Evidence** [leave_policy_assignment.py L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L30-L30) `<module>`; [leave_policy_assignment.json L92–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L92-L100) `<module>`; [leave_policy_assignment.json L101–107](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L101-L107) `<module>`; [leave_policy_assignment.json L108–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.json#L108-L116) `<module>`

---

<a id="h-leave-373"></a>

### H-LEAVE-373 · Leave Policy Detail • identity and lifecycle

`data-model` · trigger `document metadata` · applies to Leave Policy Detail · confidence high

The framework treats Leave Policy Detail as a child table without independent submission. The definition specifies no explicit naming pattern. Track changes to the document. Default sorting uses creation time descending.

**Evidence** [leave_policy_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.py#L8-L8) `<module>`; [leave_policy_detail.json L36–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L36-L44) `<module>`; [leave_policy_detail.json L31–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L31-L31) `<module>`

---

<a id="h-leave-374"></a>

### H-LEAVE-374 · Leave Policy Detail • fields from leave type

`data-model` · trigger `document metadata` · applies to Leave Policy Detail · confidence high

The Leave Policy Detail field `leave_type` uses Link and is required and linked to Leave Type. The Leave Policy Detail field `annual_allocation` uses Float and is required and nonnegative.

**Refused when**

- The nonnegative field constraint disallows a negative value for `annual_allocation`.

**Evidence** [leave_policy_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.py#L8-L8) `<module>`; [leave_policy_detail.json L12–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L12-L20) `<module>`; [leave_policy_detail.json L21–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_detail/leave_policy_detail.json#L21-L29) `<module>`

---

<a id="h-leave-375"></a>

### H-LEAVE-375 · Leave Type • identity and lifecycle

`naming` · trigger `document metadata` · applies to Leave Type · confidence high

Leave Type has no separate submission state. Use the value of `leave_type_name` as the record name. The definition permits renaming. The definition enables import. Track changes to the document. Default sorting uses creation time descending.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L271–307](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L271-L307) `<module>`; [leave_type.json L4–4](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L4-L4) `<module>`; [leave_type.json L3–3](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L3-L3) `<module>`; [leave_type.json L5–5](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L5-L5) `<module>`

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

The Leave Type field `leave_type_name` uses Data and is required and unique. The Leave Type field `max_leaves_allowed` uses Float and is nonnegative. The Leave Type field `applicable_after` uses Int and is nonnegative. The Leave Type field `max_continuous_days_allowed` uses Int and is nonnegative.

**Refused when**

- The uniqueness constraint disallows another record with the same `leave_type_name`.
- The nonnegative field constraint disallows a negative value for `max_leaves_allowed`.
- The nonnegative field constraint disallows a negative value for `applicable_after`.
- The nonnegative field constraint disallows a negative value for `max_continuous_days_allowed`.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L47–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L47-L56) `<module>`; [leave_type.json L57–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L57-L62) `<module>`; [leave_type.json L63–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L63-L69) `<module>`; [leave_type.json L70–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L70-L78) `<module>`

---

<a id="h-leave-378"></a>

### H-LEAVE-378 · Leave Type • fields from is carry forward

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The Leave Type field `is_carry_forward` uses Check and is defaulted to `0`. The Leave Type field `is_lwp` uses Check and is defaulted to `0`. Display `is_lwp` when `is_ppl` equals 0. The Leave Type field `is_optional_leave` uses Check and is defaulted to `0`. The Leave Type field `allow_negative` uses Check and is defaulted to `0`.

**Conditions**

- Display `is_lwp` when `is_ppl` equals 0.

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

The Leave Type field `include_holiday` uses Check and is defaulted to `0`. The Leave Type field `is_compensatory` uses Check and is defaulted to `0`. The Leave Type field `expire_carry_forwarded_leaves_after_days` uses Int and is nonnegative. Display `expire_carry_forwarded_leaves_after_days` when `is_carry_forward`. The Leave Type field `allow_encashment` uses Check and is defaulted to `0`.

**Conditions**

- Display `expire_carry_forwarded_leaves_after_days` when `is_carry_forward`.

**Settings**

- The Leave Type field `include_holiday` uses Check and is defaulted to `0`.
- The Leave Type field `is_compensatory` uses Check and is defaulted to `0`.
- The Leave Type field `allow_encashment` uses Check and is defaulted to `0`.

**Refused when**

- The nonnegative field constraint disallows a negative value for `expire_carry_forwarded_leaves_after_days`.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L112–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L112-L117) `<module>`; [leave_type.json L118–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L118-L123) `<module>`; [leave_type.json L124–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L124-L131) `<module>`; [leave_type.json L138–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L138-L143) `<module>`

---

<a id="h-leave-380"></a>

### H-LEAVE-380 · Leave Type • fields from earning component

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The Leave Type field `earning_component` uses Link and is linked to Salary Component. Display `earning_component` when `allow_encashment`. The Leave Type field `is_earned_leave` uses Check and is defaulted to `0`. The Leave Type field `earned_leave_frequency` uses Select and is limited to `Monthly`, `Quarterly`, `Half-Yearly` and `Yearly`. Display `earned_leave_frequency` when `is_earned_leave`. The Leave Type field `rounding` uses Select and is limited to blank, `0.25`, `0.5` and `1.0`. Display `rounding` when `is_earned_leave`.

**Conditions**

- Display `earning_component` when `allow_encashment`.
- Display `earned_leave_frequency` when `is_earned_leave`.
- Display `rounding` when `is_earned_leave`.

**Settings**

- The Leave Type field `is_earned_leave` uses Check and is defaulted to `0`.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L144–150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L144-L150) `<module>`; [leave_type.json L157–162](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L157-L162) `<module>`; [leave_type.json L163–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L163-L169) `<module>`; [leave_type.json L170–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L170-L176) `<module>`

---

<a id="h-leave-381"></a>

### H-LEAVE-381 · Leave Type • fields from maximum carry forwarded leaves

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The Leave Type field `maximum_carry_forwarded_leaves` uses Float and is nonnegative. Display `maximum_carry_forwarded_leaves` when `is_carry_forward`. The Leave Type field `is_ppl` uses Check and is defaulted to `0`. Display `is_ppl` when `is_lwp` equals 0. The Leave Type field `fraction_of_daily_salary_per_leave` uses Float. Display `fraction_of_daily_salary_per_leave` when `is_ppl` equals 1. Require `fraction_of_daily_salary_per_leave` when `is_ppl` equals 1. The Leave Type field `allow_over_allocation` uses Check and is defaulted to `0`.

**Conditions**

- Display `maximum_carry_forwarded_leaves` when `is_carry_forward`.
- Display `is_ppl` when `is_lwp` equals 0.
- Display `fraction_of_daily_salary_per_leave` when `is_ppl` equals 1.
- Require `fraction_of_daily_salary_per_leave` when `is_ppl` equals 1.

**Settings**

- The Leave Type field `is_ppl` uses Check and is defaulted to `0`.
- The Leave Type field `allow_over_allocation` uses Check and is defaulted to `0`.

**Refused when**

- The nonnegative field constraint disallows a negative value for `maximum_carry_forwarded_leaves`.

**Evidence** [leave_type.py L11–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.py#L11-L11) `<module>`; [leave_type.json L177–183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L177-L183) `<module>`; [leave_type.json L192–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L192-L198) `<module>`; [leave_type.json L199–206](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L199-L206) `<module>`; [leave_type.json L207–213](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_type/leave_type.json#L207-L213) `<module>`

---

<a id="h-leave-382"></a>

### H-LEAVE-382 · Leave Type • fields from allocate on day

`data-model` · trigger `document metadata` · applies to Leave Type · confidence high

The Leave Type field `allocate_on_day` uses Select and is defaulted to `Last Day` and limited to `First Day`, `Last Day` and `Date of Joining`. Display `allocate_on_day` when `is_earned_leave`. The Leave Type field `max_encashable_leaves` uses Int and is nonnegative. Display `max_encashable_leaves` when `allow_encashment`. The Leave Type field `non_encashable_leaves` uses Int and is nonnegative. Display `non_encashable_leaves` when `allow_encashment`. The Leave Type field `carry_forward_section` uses Section Break. Control collapsing of `carry_forward_section` when `is_carry_forward`.

**Conditions**

- Display `allocate_on_day` when `is_earned_leave`.
- Display `max_encashable_leaves` when `allow_encashment`.
- Display `non_encashable_leaves` when `allow_encashment`.
- Control collapsing of `carry_forward_section` when `is_carry_forward`.

**Settings**

- The Leave Type field `allocate_on_day` uses Select and is defaulted to `Last Day` and limited to `First Day`, `Last Day` and `Date of Joining`.

**Refused when**

- The nonnegative field constraint disallows a negative value for `max_encashable_leaves`.
- The nonnegative field constraint disallows a negative value for `non_encashable_leaves`.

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

For Leave Application include the enabled direct employee approver regardless of search text. For a resolved department include enabled departments enclosing its tree bounds including itself, descending by left boundary. For each join `leave_approvers` rows to enabled users whose identifiers contain the search text. Collect user identifier and first and last names without applying the supplied page offset or size.

**Conditions**

- For each join `leave_approvers` rows to enabled users whose identifiers contain the search text.
- Collect user identifier and first and last names without applying the supplied page offset or size.

**Steps**

1. For Leave Application include the enabled direct employee approver regardless of search text.
2. For a resolved department include enabled departments enclosing its tree bounds including itself, descending by left boundary.
3. For each join `leave_approvers` rows to enabled users whose identifiers contain the search text.
4. Collect user identifier and first and last names without applying the supplied page offset or size.

**Settings**

- For Leave Application include the enabled direct employee approver regardless of search text.
- For a resolved department include enabled departments enclosing its tree bounds including itself, descending by left boundary.
- For each join `leave_approvers` rows to enabled users whose identifiers contain the search text.

**Edge cases**

- Collect user identifier and first and last names without applying the supplied page offset or size.

**Evidence** [leave_application.js L5–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L5-L14) `<module>`; [department_approver.py L45–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L45-L67) `get_approvers`; [department_approver.py L85–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L85-L87) `get_approvers`; [department_approver.py L94–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/department_approver/department_approver.py#L94-L112) `get_approvers`

---

<a id="h-leave-387"></a>

### H-LEAVE-387 · Approver result access

`permission` · trigger `client` · applies to Leave Application · confidence high

Allow employee user, employee readers, any direct employee leave, expense or shift approver or anyone in the candidate set. Otherwise deny the search for lack of access. After that check refuse an empty set and request approver configuration on employee or also department if department candidates were searched. Return unique user tuples without preserving order.

**Conditions**

- Allow employee user, employee readers, any direct employee leave, expense or shift approver or anyone in the candidate set.
- Otherwise deny the search for lack of access.
- After that check refuse an empty set and request approver configuration on employee or also department if department candidates were searched.
- Return unique user tuples without preserving order.

**Steps**

1. Allow employee user, employee readers, any direct employee leave, expense or shift approver or anyone in the candidate set.
2. Otherwise deny the search for lack of access.
3. After that check refuse an empty set and request approver configuration on employee or also department if department candidates were searched.
4. Return unique user tuples without preserving order.

**Refused when**

- Otherwise deny the search for lack of access.
- After that check refuse an empty set and request approver configuration on employee or also department if department candidates were searched.

**Edge cases**

- Otherwise deny the search for lack of access.
- After that check refuse an empty set and request approver configuration on employee or also department if department candidates were searched.
- Return unique user tuples without preserving order.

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

Show ledger navigation only on persisted submitted documents, passing start, end, company, transaction type and name. On allocations show balance navigation for a persisted document with an employee regardless of submission status, passing employee, company and both dates.

**Conditions**

- Show ledger navigation only on persisted submitted documents, passing start, end, company, transaction type and name.
- On allocations show balance navigation for a persisted document with an employee regardless of submission status, passing employee, company and both dates.

**Steps**

1. Show ledger navigation only on persisted submitted documents, passing start, end, company, transaction type and name.
2. On allocations show balance navigation for a persisted document with an employee regardless of submission status, passing employee, company and both dates.

**Evidence** [leave_allocation.js L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L31-L34) `<module>`; [leave_adjustment.js L5–6](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.js#L5-L6) `<module>`; [leave_application.js L92–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L92-L94) `<module>`; [leave_encashment.js L67–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L67-L68) `<module>`; [leave_utils.js L1–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L1-L30) `<module>`

---

<a id="h-leave-391"></a>

### H-LEAVE-391 · Balance report defaults

`report` · trigger `client` · applies to Employee Leave Balance · confidence high

Require both dates and company defaulted to the user company. Load the first period covering today for that default company and copy its bounds without checking for an empty response. Clear employee on company change and filter employees by company. Default restricted users to current employee if found and none chosen. Offer department and blank, Active, Inactive, Suspended or Left employee status, default Active. Default consolidation on and expose it only without employee.

**Conditions**

- Require both dates and company defaulted to the user company.
- Load the first period covering today for that default company and copy its bounds without checking for an empty response.
- Clear employee on company change and filter employees by company.
- Default restricted users to current employee if found and none chosen.
- Default consolidation on and expose it only without employee.

**Steps**

1. Require both dates and company defaulted to the user company.
2. Load the first period covering today for that default company and copy its bounds without checking for an empty response.
3. Clear employee on company change and filter employees by company.
4. Default restricted users to current employee if found and none chosen.
5. Offer department and blank, Active, Inactive, Suspended or Left employee status, default Active.
6. Default consolidation on and expose it only without employee.

**Edge cases**

- Load the first period covering today for that default company and copy its bounds without checking for an empty response.
- Default consolidation on and expose it only without employee.

**Evidence** [leave_allocation.js L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L31-L34) `<module>`; [leave_utils.js L17–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L17-L29) `<module>`; [employee_leave_balance.js L4–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/employee_leave_balance/employee_leave_balance.js#L4-L97) `<module>`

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

**Conditions**

- For each employee and type sum submitted unexpired noncarry allocations and adjustments starting in range, separately summing submitted unexpired carried allocations starting in range.
- Expired days are the absolute sum of submitted expired allocation rows with either endpoint in range.
- If the preceding allocation ends the day before start use carry as opening and only new days as allocated.
- Otherwise use prior day leave balance as opening and add carry to new days allocated.
- Negate signed usage for taken, round expiry before computing closing and round all outputs with integer System Settings `float_precision`.

**Steps**

1. For each employee and type sum submitted unexpired noncarry allocations and adjustments starting in range, separately summing submitted unexpired carried allocations starting in range.
2. Expired days are the absolute sum of submitted expired allocation rows with either endpoint in range.
3. Default falsy sums to zero.
4. If the preceding allocation ends the day before start use carry as opening and only new days as allocated.
5. Otherwise use prior day leave balance as opening and add carry to new days allocated.
6. Negate signed usage for taken, round expiry before computing closing and round all outputs with integer System Settings `float_precision`.

**Settings**

- Negate signed usage for taken, round expiry before computing closing and round all outputs with integer System Settings `float_precision`.

**Edge cases**

- Default falsy sums to zero.
- Otherwise use prior day leave balance as opening and add carry to new days allocated.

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

Require dates defaulting to year bounds. If either missing load both from the first period covering today for user default company. Company defaults to that company and changes clear employee and refresh. Restrict employees to company. Offer department, type, employee status default Active or blank, Inactive, Suspended or Left, transaction name and blank or allocation, application, encashment or adjustment transaction type. Color negative days red and other amounts green.

**Conditions**

- Require dates defaulting to year bounds.
- If either missing load both from the first period covering today for user default company.

**Steps**

1. Require dates defaulting to year bounds.
2. If either missing load both from the first period covering today for user default company.
3. Company defaults to that company and changes clear employee and refresh.
4. Restrict employees to company.
5. Offer department, type, employee status default Active or blank, Inactive, Suspended or Left, transaction name and blank or allocation, application, encashment or adjustment transaction type.
6. Color negative days red and other amounts green.

**Edge cases**

- If either missing load both from the first period covering today for user default company.
- Color negative days red and other amounts green.

**Evidence** [leave_allocation.js L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.js#L31-L34) `<module>`; [leave_utils.js L2–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/leave_utils.js#L2-L15) `<module>`; [leave_ledger.js L4–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/report/leave_ledger/leave_ledger.js#L4-L119) `<module>`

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

For these ordinary allocation lists use permission checking and default metadata order by creation descending. Neither search passes a limit or offset. Absent page arguments convert to zero and apply no row limit. In contrast the framework `get_all` path sets permission bypass. If a truthy query limit is negative or noninteger at the engine boundary reject it as an invalid row limit.

**Conditions**

- Absent page arguments convert to zero and apply no row limit.
- If a truthy query limit is negative or noninteger at the engine boundary reject it as an invalid row limit.

**Steps**

1. For these ordinary allocation lists use permission checking and default metadata order by creation descending.
2. Neither search passes a limit or offset.
3. Absent page arguments convert to zero and apply no row limit.
4. In contrast the framework `get_all` path sets permission bypass.
5. If a truthy query limit is negative or noninteger at the engine boundary reject it as an invalid row limit.

**Refused when**

- If a truthy query limit is negative or noninteger at the engine boundary reject it as an invalid row limit.

**Edge cases**

- Absent page arguments convert to zero and apply no row limit.
- If a truthy query limit is negative or noninteger at the engine boundary reject it as an invalid row limit.

**Evidence** [leave_adjustment.py L103–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L103-L119) `get_leave_allocation_for_posting_date`; [leave_adjustment.py L124–141](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_adjustment/leave_adjustment.py#L124-L141) `get_allocated_leave_types`; [__init__.py L1402–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1404) `get_list`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [qb_query.py L26–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L46) `DatabaseQuery.execute`; [qb_query.py L155–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L155-L181) `DatabaseQuery.execute`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `DatabaseQuery.execute`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `Engine.get_query`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [leave_allocation.json L304–305](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.json#L304-L305) `<module>`

---
