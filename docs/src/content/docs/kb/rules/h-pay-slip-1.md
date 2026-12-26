---
title: "H-PAY-SLIP: rules 001 to 121"
description: "Rule catalogue for Salary structures, components and salary slip calculation, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Salary structures, components and salary slip calculation](/kb/payroll/h-pay-slip/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-slip-001"></a>

### H-PAY-SLIP-001 · Additional Salary identity

`naming` · trigger `schema` · applies to Additional Salary · confidence high

The schema defines Additional Salary as a submittable document. The naming directive is `naming_series:`. The definition enables import. The definition enables change tracking. The list title and the search field are both `employee_name`.

**Evidence** [additional_salary.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L13-L13) `<module>`; [additional_salary.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L1-L12) `<module>`; [additional_salary.json L206–206](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L206-L206) `<module>`; [additional_salary.json L211–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L211-L211) `<module>`; [additional_salary.json L259–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L259-L259) `<module>`; [additional_salary.json L254–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L254-L259) `<module>`

**Audit** round 2 (before the re-read): faithful

---

<a id="h-pay-slip-002"></a>

### H-PAY-SLIP-002 · Additional Salary role grants

`permission` · trigger `permission` · applies to Additional Salary · confidence high

The Additional Salary definition grants the following actions before any record restrictions. System Manager receives amend, cancel, create, delete, email, export, print, read, report, share, submit, write. HR User receives create, email, print, read, report, share, submit, write. HR Manager receives create, email, print, read, report, share, submit, write.

**Evidence** [additional_salary.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L13-L13) `<module>`; [additional_salary.json L214–260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L214-L260) `<module>`

---

<a id="h-pay-slip-003"></a>

### H-PAY-SLIP-003 · Additional Salary fields including `naming_series`

`data-model` · trigger `schema` · applies to Additional Salary · confidence high

The following field definitions apply to Additional Salary. `naming_series` uses Select with choices `HR-ADS-.YY.-.MM.-` and is required. `employee` uses Link with option `Employee` and is required. `employee` is indexed. `salary_component` uses Link with option `Salary Component` and is required. `salary_component` is indexed. `amount` uses Currency with option `currency` and is required. `overwrite_salary_structure_amount` uses Check, defaulting to `1`. `deduct_full_tax_on_selected_payroll_date` uses Check, defaulting to `0`. `payroll_date` uses Date. `payroll_date` is indexed. `employee_name` uses Data, fetching `employee.employee_name`. `employee_name` is read-only. `department` uses Link with option `Department`, fetching `employee.department`. `department` is read-only. `payroll_date` is shown when (`doc.is_recurring` equals 0). `payroll_date` becomes mandatory when (`doc.is_recurring` equals 0).

**Conditions**

- `payroll_date` is shown when (`doc.is_recurring` equals 0).
- `payroll_date` becomes mandatory when (`doc.is_recurring` equals 0).

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-004](/kb/rules/h-pay-slip-1/#h-pay-slip-004).

**Evidence** [additional_salary.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L13-L13) `<module>`; [additional_salary.json L28–122](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L28-L122) `<module>`

---

<a id="h-pay-slip-004"></a>

### H-PAY-SLIP-004 · Additional Salary fields including `company`

`data-model` · trigger `schema` · applies to Additional Salary · confidence high

The following field definitions apply to Additional Salary. `company` uses Link with option `Company` and is required. `type` uses Data, fetching `salary_component.type`. `type` is read-only. `amended_from` uses Link with option `Additional Salary`. `amended_from` is read-only, excluded from copying, suppressed in print. `is_recurring` uses Check, defaulting to `0`. `from_date` uses Date. `to_date` uses Date. `ref_doctype` uses Link with option `DocType`. `ref_doctype` is read-only. `ref_docname` uses Dynamic Link with option `ref_doctype`. `ref_docname` is read-only, excluded from copying. `currency` uses Link with option `Currency` and is required. `currency` is read-only, suppressed in print. `from_date` is shown when (`doc.is_recurring` equals 1). `from_date` becomes mandatory when (`doc.is_recurring` equals 1). `to_date` is shown when (`doc.is_recurring` equals 1). `to_date` becomes mandatory when (`doc.is_recurring` equals 1). `currency` is shown when (`doc.docstatus` equals 1 or `doc.employee`).

**Conditions**

- `from_date` is shown when (`doc.is_recurring` equals 1).
- `from_date` becomes mandatory when (`doc.is_recurring` equals 1).
- `to_date` is shown when (`doc.is_recurring` equals 1).
- `to_date` becomes mandatory when (`doc.is_recurring` equals 1).
- `currency` is shown when (`doc.docstatus` equals 1 or `doc.employee`).

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-003](/kb/rules/h-pay-slip-1/#h-pay-slip-003).

**Evidence** [additional_salary.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L13-L13) `<module>`; [additional_salary.json L105–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L105-L197) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-005"></a>

### H-PAY-SLIP-005 · Additional Salary fields including `disabled`

`data-model` · trigger `schema` · applies to Additional Salary · confidence high

The following field definitions apply to Additional Salary. `disabled` uses Check, defaulting to `0`. `disabled` is excluded from copying, allowed after submission. `disabled` is shown when `doc.is_recurring`.

**Conditions**

- `disabled` is shown when `doc.is_recurring`.

**Evidence** [additional_salary.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L13-L13) `<module>`; [additional_salary.json L178–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L178-L214) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-006"></a>

### H-PAY-SLIP-006 · Arrear identity

`naming` · trigger `schema` · applies to Arrear · confidence high

The schema defines Arrear as a submittable document. The naming directive is `format:{Arrear}/{employee}/{#####}`. The definition enables renaming. The record title is `employee_name`, and the form lists connected Additional Salary records that point back through `ref_docname`.

**Evidence** [arrear.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L16-L16) `<module>`; [arrear.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L1-L12) `<module>`; [arrear.json L146–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L146-L146) `<module>`; [arrear.json L156–156](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L156-L156) `<module>`; [arrear.json L147–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L147-L153) `<module>`; [arrear.json L192–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L192-L192) `<module>`

---

<a id="h-pay-slip-007"></a>

### H-PAY-SLIP-007 · Arrear role grants

`permission` · trigger `permission` · applies to Arrear · confidence high

The Arrear definition grants the following actions before any record restrictions. System Manager receives create, delete, email, export, print, read, report, share, submit, write. HR Manager receives cancel, create, delete, email, export, print, read, report, share, submit, write.

**Evidence** [arrear.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L16-L16) `<module>`; [arrear.json L159–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L159-L193) `<module>`

---

<a id="h-pay-slip-008"></a>

### H-PAY-SLIP-008 · Arrear fields including `amended_from`

`data-model` · trigger `schema` · applies to Arrear · confidence high

The following field definitions apply to Arrear. `amended_from` uses Link with option `Arrear`. `amended_from` is read-only, excluded from copying, suppressed in print, indexed. `employee` uses Link with option `Employee` and is required. `employee_name` uses Data, fetching `employee.employee_name`. `employee_name` is read-only. `company` uses Link with option `Company` and is required, fetching `employee.company`. `payroll_period` uses Link with option `Payroll Period` and is required. `payroll_date` uses Date and is required. `arrear_start_date` uses Date and is required. `salary_structure` uses Link with option `Salary Structure` and is required. `payroll_period` is shown when `doc.employee`. `payroll_date` is shown when `doc.salary_structure`. `arrear_start_date` is shown when `doc.salary_structure`. `salary_structure` is shown when `doc.payroll_period`.

**Conditions**

- `payroll_period` is shown when `doc.employee`.
- `payroll_date` is shown when `doc.salary_structure`.
- `arrear_start_date` is shown when `doc.salary_structure`.
- `salary_structure` is shown when `doc.payroll_period`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-009](/kb/rules/h-pay-slip-1/#h-pay-slip-009).

**Evidence** [arrear.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L16-L16) `<module>`; [arrear.json L20–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L20-L112) `<module>`

---

<a id="h-pay-slip-009"></a>

### H-PAY-SLIP-009 · Arrear fields including `currency`

`data-model` · trigger `schema` · applies to Arrear · confidence high

The following field definitions apply to Arrear. `currency` uses Link with option `Currency` and is required. `currency` is read-only. `earning_arrears` uses Table with option `Payroll Correction Child`. `deduction_arrears` uses Table with option `Payroll Correction Child`. `accrual_arrears` uses Table with option `Payroll Correction Child`. `currency` is shown when `doc.employee`. `earning_arrears` is shown when `earning_arrears`. `deduction_arrears` is shown when `deduction_arrears`. `accrual_arrears` is shown when `accrual_arrears`.

**Conditions**

- `currency` is shown when `doc.employee`.
- `earning_arrears` is shown when `earning_arrears`.
- `deduction_arrears` is shown when `deduction_arrears`.
- `accrual_arrears` is shown when `accrual_arrears`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-008](/kb/rules/h-pay-slip-1/#h-pay-slip-008).

**Evidence** [arrear.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L16-L16) `<module>`; [arrear.json L96–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.json#L96-L153) `<module>`

---

<a id="h-pay-slip-010"></a>

### H-PAY-SLIP-010 · Payroll Correction identity

`naming` · trigger `schema` · applies to Payroll Correction · confidence high

The schema defines Payroll Correction as a submittable document. The naming directive is `format:PAYCORR-{payroll_period}-{#####}`. The definition enables renaming. The record title is `employee_name`, and the form lists connected Additional Salary records that point back through `ref_docname`.

**Evidence** [payroll_correction.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L16-L16) `<module>`; [payroll_correction.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L1-L12) `<module>`; [payroll_correction.json L188–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L188-L188) `<module>`; [payroll_correction.json L198–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L198-L198) `<module>`; [payroll_correction.json L189–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L189-L194) `<module>`; [payroll_correction.json L259–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L259-L259) `<module>`

---

<a id="h-pay-slip-011"></a>

### H-PAY-SLIP-011 · Payroll Correction role grants

`permission` · trigger `permission` · applies to Payroll Correction · confidence high

The Payroll Correction definition grants the following actions before any record restrictions. System Manager receives create, delete, email, export, print, read, report, share, submit, write. HR Manager receives create, delete, email, export, print, read, report, select, share, submit, write. HR User receives create, delete, email, export, print, read, report, select, share, submit, write. Employee receives create, email, export, print, read, report, share, write.

**Evidence** [payroll_correction.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L16-L16) `<module>`; [payroll_correction.json L201–260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L201-L260) `<module>`

---

<a id="h-pay-slip-012"></a>

### H-PAY-SLIP-012 · Payroll Correction fields including `amended_from`

`data-model` · trigger `schema` · applies to Payroll Correction · confidence high

The following field definitions apply to Payroll Correction. `amended_from` uses Link with option `Payroll Correction`. `amended_from` is read-only, excluded from copying, suppressed in print, indexed. `employee` uses Link with option `Employee` and is required. `employee_name` uses Data, fetching `employee.employee_name`. `employee_name` is read-only. `company` uses Link with option `Company` and is required. `currency` uses Link with option `Currency`, fetching `company.default_currency`. `payroll_period` uses Link with option `Payroll Period` and is required. `month_for_lwp_reversal` uses Select and is required. `currency` is shown when `doc.company` and `doc.employee`. `month_for_lwp_reversal` is shown when `payroll_period`.

**Conditions**

- `currency` is shown when `doc.company` and `doc.employee`.
- `month_for_lwp_reversal` is shown when `payroll_period`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-013](/kb/rules/h-pay-slip-1/#h-pay-slip-013).

**Evidence** [payroll_correction.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L16-L16) `<module>`; [payroll_correction.json L25–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L25-L115) `<module>`

---

<a id="h-pay-slip-013"></a>

### H-PAY-SLIP-013 · Payroll Correction fields including `salary_slip_reference`

`data-model` · trigger `schema` · applies to Payroll Correction · confidence high

The following field definitions apply to Payroll Correction. `salary_slip_reference` uses Link with option `Salary Slip` and is required. `salary_slip_reference` is read-only. `working_days` uses Float. `working_days` is read-only. `lwp_days` uses Float. `lwp_days` is read-only. `days_to_reverse` uses Float and is required. `earning_arrears` uses Table with option `Payroll Correction Child`. `earning_arrears` is read-only. `deduction_arrears` uses Table with option `Payroll Correction Child`. `deduction_arrears` is read-only. `payroll_date` uses Date and is required. `accrual_arrears` uses Table with option `Payroll Correction Child`. `accrual_arrears` is read-only. `salary_slip_reference` is shown when `month_for_lwp_reversal`. `working_days` is shown when `salary_slip_reference`. `lwp_days` is shown when `salary_slip_reference`. `days_to_reverse` is shown when `salary_slip_reference`. `earning_arrears` is shown when `earning_arrears`. `deduction_arrears` is shown when `deduction_arrears`. `accrual_arrears` is shown when `accrual_arrears`.

**Conditions**

- `salary_slip_reference` is shown when `month_for_lwp_reversal`.
- `working_days` is shown when `salary_slip_reference`.
- `lwp_days` is shown when `salary_slip_reference`.
- `days_to_reverse` is shown when `salary_slip_reference`.
- `earning_arrears` is shown when `earning_arrears`.
- `deduction_arrears` is shown when `deduction_arrears`.
- `accrual_arrears` is shown when `accrual_arrears`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-014](/kb/rules/h-pay-slip-1/#h-pay-slip-014).

**Evidence** [payroll_correction.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L16-L16) `<module>`; [payroll_correction.json L99–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L99-L186) `<module>`

---

<a id="h-pay-slip-014"></a>

### H-PAY-SLIP-014 · Payroll Correction fields including `payment_days`

`data-model` · trigger `schema` · applies to Payroll Correction · confidence high

The following field definitions apply to Payroll Correction. `payment_days` uses Float. `payment_days` is read-only. `payment_days` is shown when `salary_slip_reference`.

**Conditions**

- `payment_days` is shown when `salary_slip_reference`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-013](/kb/rules/h-pay-slip-1/#h-pay-slip-013).

**Evidence** [payroll_correction.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L16-L16) `<module>`; [payroll_correction.json L170–194](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L170-L194) `<module>`

---

<a id="h-pay-slip-015"></a>

### H-PAY-SLIP-015 · Payroll Correction Child identity

`data-model` · trigger `schema` · applies to Payroll Correction Child · confidence high

The Payroll Correction Child definition marks the document as a child table and lists no independent role permissions. The definition enables renaming.

**Evidence** [payroll_correction_child.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction_child/payroll_correction_child.py#L8-L8) `<module>`; [payroll_correction_child.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction_child/payroll_correction_child.json#L1-L12) `<module>`; [payroll_correction_child.json L32–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction_child/payroll_correction_child.json#L32-L32) `<module>`; [payroll_correction_child.json L37–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction_child/payroll_correction_child.json#L37-L37) `<module>`; [payroll_correction_child.json L39–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction_child/payroll_correction_child.json#L39-L39) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-016"></a>

### H-PAY-SLIP-016 · Payroll Correction Child fields including `salary_component`

`data-model` · trigger `schema` · applies to Payroll Correction Child · confidence high

The following field definitions apply to Payroll Correction Child. `salary_component` uses Link with option `Salary Component` and is required. `amount` uses Float and is required. `amount` is restricted to nonnegative values.

**Evidence** [payroll_correction_child.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction_child/payroll_correction_child.py#L8-L8) `<module>`; [payroll_correction_child.json L5–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction_child/payroll_correction_child.json#L5-L37) `<module>`

---

<a id="h-pay-slip-017"></a>

### H-PAY-SLIP-017 · Salary Component identity

`naming` · trigger `schema` · applies to Salary Component · confidence high

The schema defines Salary Component as a non-submittable master. The naming directive is `field:salary_component`. The definition enables import. The definition enables renaming. The definition enables change tracking.

**Evidence** [salary_component.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L14-L14) `<module>`; [salary_component.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L1-L12) `<module>`; [salary_component.json L304–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L304-L304) `<module>`; [salary_component.json L340–340](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L340-L340) `<module>`

**Audit** round 2 (before the re-read): faithful

---

<a id="h-pay-slip-018"></a>

### H-PAY-SLIP-018 · Salary Component role grants

`permission` · trigger `permission` · applies to Salary Component · confidence high

The Salary Component definition grants the following actions before any record restrictions. HR User receives create, email, export, print, read, report, share, write. Employee receives read. HR Manager receives create, delete, email, export, print, read, report, share, write.

**Evidence** [salary_component.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L14-L14) `<module>`; [salary_component.json L307–341](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L307-L341) `<module>`

---

<a id="h-pay-slip-019"></a>

### H-PAY-SLIP-019 · Salary Component fields including `salary_component`

`data-model` · trigger `schema` · applies to Salary Component · confidence high

The following field definitions apply to Salary Component. `salary_component` uses Data and is required. `salary_component` is unique. `salary_component_abbr` uses Data and is required. `type` uses Select with choices `Earning`, `Deduction`, `Employer Contribution` and is required. `is_tax_applicable` uses Check, defaulting to `1`. `depends_on_payment_days` uses Check, defaulting to `1`. `depends_on_payment_days` is suppressed in print. `do_not_include_in_total` uses Check, defaulting to `0`. `deduct_full_tax_on_selected_payroll_date` uses Check, defaulting to `0`. `disabled` uses Check, defaulting to `0`. `description` uses Small Text. `is_tax_applicable` is shown when `doc.type` equals `Earning`. `depends_on_payment_days` becomes read-only when `doc.arrear_component` and not `doc.amount_based_on_formula`. `do_not_include_in_total` is shown when `doc.type` differs from `Employer Contribution`. `deduct_full_tax_on_selected_payroll_date` is shown when `doc.is_tax_applicable` and `doc.type` equals `Earning`.

**Conditions**

- `is_tax_applicable` is shown when `doc.type` equals `Earning`.
- `depends_on_payment_days` becomes read-only when `doc.arrear_component` and not `doc.amount_based_on_formula`.
- `do_not_include_in_total` is shown when `doc.type` differs from `Employer Contribution`.
- `deduct_full_tax_on_selected_payroll_date` is shown when `doc.is_tax_applicable` and `doc.type` equals `Earning`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-020](/kb/rules/h-pay-slip-1/#h-pay-slip-020).

**Evidence** [salary_component.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L14-L14) `<module>`; [salary_component.json L43–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L43-L131) `<module>`

---

<a id="h-pay-slip-020"></a>

### H-PAY-SLIP-020 · Salary Component fields including `statistical_component`

`data-model` · trigger `schema` · applies to Salary Component · confidence high

The following field definitions apply to Salary Component. `statistical_component` uses Check, defaulting to `0`. `is_flexible_benefit` uses Check, defaulting to `0`. `max_benefit_amount` uses Currency. `max_benefit_amount` is restricted to nonnegative values. `variable_based_on_taxable_salary` uses Check, defaulting to `0`. `variable_based_on_taxable_salary` is indexed. `section_break_5` uses Section Break. `accounts` uses Table with option `Salary Component Account`. `condition_and_formula` uses Section Break. `condition` uses Code with option `PythonExpression`. `amount_based_on_formula` uses Check, defaulting to `0`. `statistical_component` is shown when `doc.type` differs from `Employer Contribution`. `is_flexible_benefit` is shown when `doc.type` differs from `Employer Contribution`. `max_benefit_amount` is shown when `is_flexible_benefit`. `variable_based_on_taxable_salary` is shown when `doc.type` equals `Deduction`. `section_break_5` is shown when `doc.statistical_component` differs from 1. `condition_and_formula` is shown when `doc.is_flexible_benefit` differs from 1 and `doc.variable_based_on_taxable_salary` differs from 1.

**Conditions**

- `statistical_component` is shown when `doc.type` differs from `Employer Contribution`.
- `is_flexible_benefit` is shown when `doc.type` differs from `Employer Contribution`.
- `max_benefit_amount` is shown when `is_flexible_benefit`.
- `variable_based_on_taxable_salary` is shown when `doc.type` equals `Deduction`.
- `section_break_5` is shown when `doc.statistical_component` differs from 1.
- `condition_and_formula` is shown when `doc.is_flexible_benefit` differs from 1 and `doc.variable_based_on_taxable_salary` differs from 1.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-019](/kb/rules/h-pay-slip-1/#h-pay-slip-019), rule [H-PAY-SLIP-021](/kb/rules/h-pay-slip-1/#h-pay-slip-021).

**Evidence** [salary_component.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L14-L14) `<module>`; [salary_component.json L116–197](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L116-L197) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-021"></a>

### H-PAY-SLIP-021 · Salary Component fields including `formula`

`data-model` · trigger `schema` · applies to Salary Component · confidence high

The following field definitions apply to Salary Component. `formula` uses Code with option `PythonExpression`. `amount` uses Currency. `amount` is restricted to nonnegative values. `round_to_the_nearest_integer` uses Check, defaulting to `0`. `exempted_from_income_tax` uses Check, defaulting to `0`. `is_income_tax_component` uses Check, defaulting to `0`. `flexible_benefits_tab` uses Tab Break. `formula` is shown when `amount_based_on_formula`. `amount` is shown when `doc.amount_based_on_formula` differs strictly from 1. `exempted_from_income_tax` is shown when `doc.type` equals `Deduction` and not `doc.variable_based_on_taxable_salary`. `is_income_tax_component` is shown when `doc.type` equals `Deduction`. `flexible_benefits_tab` is shown when `doc.type` equals `Earning` and `doc.statistical_component` differs from 1. The formula switch `amount_based_on_formula` defaults to 0, so a new component holds a fixed `amount` until the switch is turned on. `help` uses HTML.

**Conditions**

- `formula` is shown when `amount_based_on_formula`.
- `amount` is shown when `doc.amount_based_on_formula` differs strictly from 1.
- `exempted_from_income_tax` is shown when `doc.type` equals `Deduction` and not `doc.variable_based_on_taxable_salary`.
- `is_income_tax_component` is shown when `doc.type` equals `Deduction`.
- `flexible_benefits_tab` is shown when `doc.type` equals `Earning` and `doc.statistical_component` differs from 1.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-022](/kb/rules/h-pay-slip-1/#h-pay-slip-022).

**Evidence** [salary_component.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L14-L14) `<module>`; [salary_component.json L179–259](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L179-L259) `<module>`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-022"></a>

### H-PAY-SLIP-022 · Salary Component fields including `remove_if_zero_valued`

`data-model` · trigger `schema` · applies to Salary Component · confidence high

The following field definitions apply to Salary Component. `remove_if_zero_valued` uses Check, defaulting to `1`. `do_not_include_in_accounts` uses Check, defaulting to `0`. `arrear_component` uses Check, defaulting to `0`. `accrual_component` uses Check, defaulting to `0`. `payout_method` uses Select with choices blank, `Accrue and payout at end of payroll period`, `Accrue per cycle, pay only on claim`, `Allow claim for full benefit amount`. `final_cycle_accrual_payout` uses Check, defaulting to `0`. `remove_if_zero_valued` is shown when not `doc.statistical_component` and `doc.type` differs from `Employer Contribution`. `do_not_include_in_accounts` is shown when `doc.do_not_include_in_total`. `arrear_component` is shown when `doc.type` differs from `Employer Contribution`. `arrear_component` becomes read-only when `variable_based_on_taxable_salary`. `accrual_component` is shown when `doc.type` equals `Earning`. `accrual_component` becomes read-only when `doc.is_flexible_benefit` equals 1. `payout_method` is shown when `is_flexible_benefit`. `payout_method` becomes mandatory when `is_flexible_benefit`. `final_cycle_accrual_payout` is shown when (`doc.is_flexible_benefit` and `doc.payout_method` equals `Accrue per cycle, pay only on claim`).

**Conditions**

- `remove_if_zero_valued` is shown when not `doc.statistical_component` and `doc.type` differs from `Employer Contribution`.
- `do_not_include_in_accounts` is shown when `doc.do_not_include_in_total`.
- `arrear_component` is shown when `doc.type` differs from `Employer Contribution`.
- `arrear_component` becomes read-only when `variable_based_on_taxable_salary`.
- `accrual_component` is shown when `doc.type` equals `Earning`.
- `accrual_component` becomes read-only when `doc.is_flexible_benefit` equals 1.
- `payout_method` is shown when `is_flexible_benefit`.
- `payout_method` becomes mandatory when `is_flexible_benefit`.
- `final_cycle_accrual_payout` is shown when (`doc.is_flexible_benefit` and `doc.payout_method` equals `Accrue per cycle, pay only on claim`).

**Evidence** [salary_component.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L14-L14) `<module>`; [salary_component.json L243–308](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.json#L243-L308) `<module>`

---

<a id="h-pay-slip-023"></a>

### H-PAY-SLIP-023 · Salary Component Account identity

`data-model` · trigger `schema` · applies to Salary Component Account · confidence high

The Salary Component Account definition marks the document as a child table and lists no independent role permissions.

**Evidence** [salary_component_account.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component_account/salary_component_account.py#L8-L8) `<module>`; [salary_component_account.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component_account/salary_component_account.json#L1-L12) `<module>`; [salary_component_account.json L38–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component_account/salary_component_account.json#L38-L38) `<module>`; [salary_component_account.json L43–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component_account/salary_component_account.json#L43-L43) `<module>`; [salary_component_account.json L45–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component_account/salary_component_account.json#L45-L45) `<module>`

**Audit** round 1 (before the re-read): wrong-citation, then corrected

---

<a id="h-pay-slip-024"></a>

### H-PAY-SLIP-024 · Salary Component Account fields including `company`

`data-model` · trigger `schema` · applies to Salary Component Account · confidence high

The following field definitions apply to Salary Component Account. `company` uses Link with option `Company`. `account` uses Link with option `Account`. `liability_account` uses Link with option `Account`. `liability_account` is shown when `parent.type` equals `Employer Contribution`.

**Conditions**

- `liability_account` is shown when `parent.type` equals `Employer Contribution`.

**Evidence** [salary_component_account.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component_account/salary_component_account.py#L8-L8) `<module>`; [salary_component_account.json L5–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component_account/salary_component_account.json#L5-L46) `<module>`

---

<a id="h-pay-slip-025"></a>

### H-PAY-SLIP-025 · Salary Detail identity

`data-model` · trigger `schema` · applies to Salary Detail · confidence high

The Salary Detail definition marks the document as a child table and lists no independent role permissions.

**Evidence** [salary_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.py#L8-L8) `<module>`; [salary_detail.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.json#L1-L12) `<module>`; [salary_detail.json L277–277](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.json#L277-L277) `<module>`; [salary_detail.json L282–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.json#L282-L282) `<module>`; [salary_detail.json L284–284](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.json#L284-L284) `<module>`

---

<a id="h-pay-slip-026"></a>

### H-PAY-SLIP-026 · Salary Detail fields including `salary_component`

`data-model` · trigger `schema` · applies to Salary Detail · confidence high

The following field definitions apply to Salary Detail. `salary_component` uses Link with option `Salary Component` and is required. `salary_component` is indexed. `abbr` uses Data, fetching `salary_component.salary_component_abbr`. `abbr` is read-only, suppressed in print. `statistical_component` uses Check, defaulting to `0`, fetching `salary_component.statistical_component`. `is_tax_applicable` uses Check, defaulting to `0`, fetching `salary_component.is_tax_applicable`. `is_tax_applicable` is read-only, suppressed in print, indexed. `is_flexible_benefit` uses Check, defaulting to `0`, fetching `salary_component.is_flexible_benefit`. `is_flexible_benefit` is read-only, suppressed in print. `variable_based_on_taxable_salary` uses Check, defaulting to `0`, fetching `salary_component.variable_based_on_taxable_salary`. `variable_based_on_taxable_salary` is read-only, suppressed in print, indexed. `depends_on_payment_days` uses Check, defaulting to `0`, fetching `salary_component.depends_on_payment_days`. `depends_on_payment_days` is read-only, suppressed in print. `deduct_full_tax_on_selected_payroll_date` uses Check, defaulting to `0`. `deduct_full_tax_on_selected_payroll_date` is read-only, suppressed in print. `section_break_2` uses Section Break. `abbr` is shown when `doc.parenttype` equals `Salary Structure`. `is_tax_applicable` is shown when `doc.parentfield` equals `earnings`. `is_flexible_benefit` is shown when `doc.parentfield` equals `earnings`. `variable_based_on_taxable_salary` is shown when `doc.parentfield` equals `deductions`. `section_break_2` is shown when `doc.is_flexible_benefit` differs strictly from 1.

**Conditions**

- `abbr` is shown when `doc.parenttype` equals `Salary Structure`.
- `is_tax_applicable` is shown when `doc.parentfield` equals `earnings`.
- `is_flexible_benefit` is shown when `doc.parentfield` equals `earnings`.
- `variable_based_on_taxable_salary` is shown when `doc.parentfield` equals `deductions`.
- `section_break_2` is shown when `doc.is_flexible_benefit` differs strictly from 1.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-027](/kb/rules/h-pay-slip-1/#h-pay-slip-027).

**Evidence** [salary_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.py#L8-L8) `<module>`; [salary_detail.json L33–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.json#L33-L142) `<module>`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="h-pay-slip-027"></a>

### H-PAY-SLIP-027 · Salary Detail fields including `condition`

`data-model` · trigger `schema` · applies to Salary Detail · confidence high

The following field definitions apply to Salary Detail. `condition` uses Code with option `PythonExpression`. `condition` is allowed after submission. `amount_based_on_formula` uses Check, defaulting to `0`. `formula` uses Code with option `PythonExpression`. `formula` is allowed after submission. `amount` uses Currency with option `currency`. `do_not_include_in_total` uses Check, defaulting to `0`, fetching `salary_component.do_not_include_in_total`. `default_amount` uses Currency with option `currency`. `default_amount` is suppressed in print. `additional_amount` uses Currency with option `currency`. `additional_amount` is read-only, hidden, excluded from copying, suppressed in print. `tax_on_flexible_benefit` uses Currency with option `currency`. `tax_on_flexible_benefit` is read-only. `tax_on_additional_salary` uses Currency with option `currency`. `tax_on_additional_salary` is read-only. `additional_salary` uses Link with option `Additional Salary`. `additional_salary` is read-only. `condition` is shown when `doc.parenttype` equals `Salary Structure`. `amount_based_on_formula` is shown when `doc.parenttype` equals `Salary Structure`. `formula` is shown when `doc.amount_based_on_formula` differs strictly from 0 and `doc.parenttype` equals strictly `Salary Structure`. `amount` is shown when `doc.amount_based_on_formula` differs strictly from 1 or `doc.parenttype` equals strictly `Salary Slip`. `default_amount` is shown when `doc.parenttype` equals `Salary Structure`. `tax_on_flexible_benefit` is shown when `doc.parenttype` equals `Salary Slip` and `doc.parentfield` equals `deductions` and `doc.variable_based_on_taxable_salary` equals 1. `tax_on_additional_salary` is shown when `doc.parenttype` equals `Salary Slip` and `doc.parentfield` equals `deductions` and `doc.variable_based_on_taxable_salary` equals 1.

**Conditions**

- `condition` is shown when `doc.parenttype` equals `Salary Structure`.
- `amount_based_on_formula` is shown when `doc.parenttype` equals `Salary Structure`.
- `formula` is shown when `doc.amount_based_on_formula` differs strictly from 0 and `doc.parenttype` equals strictly `Salary Structure`.
- `amount` is shown when `doc.amount_based_on_formula` differs strictly from 1 or `doc.parenttype` equals strictly `Salary Slip`.
- `default_amount` is shown when `doc.parenttype` equals `Salary Structure`.
- `tax_on_flexible_benefit` is shown when `doc.parenttype` equals `Salary Slip` and `doc.parentfield` equals `deductions` and `doc.variable_based_on_taxable_salary` equals 1.
- `tax_on_additional_salary` is shown when `doc.parenttype` equals `Salary Slip` and `doc.parentfield` equals `deductions` and `doc.variable_based_on_taxable_salary` equals 1.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-028](/kb/rules/h-pay-slip-1/#h-pay-slip-028).

**Evidence** [salary_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.py#L8-L8) `<module>`; [salary_detail.json L125–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.json#L125-L219) `<module>`

---

<a id="h-pay-slip-028"></a>

### H-PAY-SLIP-028 · Salary Detail fields including `exempted_from_income_tax`

`data-model` · trigger `schema` · applies to Salary Detail · confidence high

The following field definitions apply to Salary Detail. `exempted_from_income_tax` uses Check, defaulting to `0`, fetching `salary_component.exempted_from_income_tax`. `exempted_from_income_tax` is read-only, indexed. `year_to_date` uses Currency with option `currency`. `year_to_date` is read-only. `is_recurring_additional_salary` uses Check, defaulting to `0`. `is_recurring_additional_salary` is read-only. `do_not_include_in_accounts` uses Check, defaulting to `0`, fetching `salary_component.do_not_include_in_accounts`. `accrual_component` uses Check, defaulting to `0`, fetching `salary_component.accrual_component`. `accrual_component` is read-only. `exempted_from_income_tax` is shown when `doc.parentfield` equals `deductions`. `is_recurring_additional_salary` is shown when `doc.parenttype` equals `Salary Slip` and `doc.additional_salary`. `do_not_include_in_accounts` is shown when `doc.do_not_include_in_total`.

**Conditions**

- `exempted_from_income_tax` is shown when `doc.parentfield` equals `deductions`.
- `is_recurring_additional_salary` is shown when `doc.parenttype` equals `Salary Slip` and `doc.additional_salary`.
- `do_not_include_in_accounts` is shown when `doc.do_not_include_in_total`.

**Evidence** [salary_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.py#L8-L8) `<module>`; [salary_detail.json L205–285](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_detail/salary_detail.json#L205-L285) `<module>`

---

<a id="h-pay-slip-029"></a>

### H-PAY-SLIP-029 · Salary Slip identity

`naming` · trigger `schema` · applies to Salary Slip · confidence high

The schema defines Salary Slip as a submittable document. The definition enables import. `employee_name` is both the title and the search field, `employee` is the timeline field and records appear in global search. The list states colour Draft red, Submitted blue, Cancelled gray and Withheld yellow. The schema declares no naming rule: the controller allocates the name from its default series unless a `Property Setter` for `autoname` exists on Salary Slip (see [H-PAY-SLIP-217](/kb/rules/h-pay-slip-2/#h-pay-slip-217)).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L1-L12) `<module>`; [salary_slip.json L780–780](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L780-L780) `<module>`; [salary_slip.json L785–785](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L785-L785) `<module>`; [salary_slip.json L820–844](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L820-L844) `<module>`; [salary_slip.py L87–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L87-L89) `SalarySlip.autoname`; [salary_slip.py L92–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L92-L99) `SalarySlip.has_custom_naming_series`

---

<a id="h-pay-slip-030"></a>

### H-PAY-SLIP-030 · Salary Slip role grants

`permission` · trigger `permission` · applies to Salary Slip · confidence high

The Salary Slip definition grants the following actions before any record restrictions. HR User receives create, email, print, read, report, share, submit, write. HR Manager receives amend, cancel, create, delete, email, print, read, report, share, submit, write. Employee receives print, read.

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L787–844](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L787-L844) `<module>`

**Tests cited** `TestSalarySlip.test_employee_salary_slip_read_permission`

---

<a id="h-pay-slip-031"></a>

### H-PAY-SLIP-031 · Salary Slip fields including `posting_date`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `posting_date` uses Date and is required, defaulting to `Today`. `employee` uses Link with option `Employee` and is required. `employee` is indexed. `employee_name` uses Read Only and is required, fetching `employee.employee_name`. `department` uses Link with option `Department`, fetching `employee.department`. `department` is read-only. `designation` uses Link with option `Designation`, fetching `employee.designation`. `designation` is read-only. `branch` uses Link with option `Branch`, fetching `employee.branch`. `branch` is read-only. `status` uses Select with choices `Draft`, `Submitted`, `Cancelled`, `Withheld`. `status` is read-only. `journal_entry` uses Link with option `Journal Entry`. `payroll_entry` uses Link with option `Payroll Entry`. `payroll_entry` is read-only, indexed. `company` uses Link with option `Company` and is required, fetching `employee.company`. `designation` is shown when `doc.designation`.

**Conditions**

- `designation` is shown when `doc.designation`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-032](/kb/rules/h-pay-slip-1/#h-pay-slip-032).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L104–214](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L104-L214) `<module>`

---

<a id="h-pay-slip-032"></a>

### H-PAY-SLIP-032 · Salary Slip fields including `letter_head`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `letter_head` uses Link with option `Letter Head`. `letter_head` is allowed after submission, suppressed in print, exempt from user permission filtering. `salary_slip_based_on_timesheet` uses Check, defaulting to `0`. `salary_slip_based_on_timesheet` is read-only. `start_date` uses Date. `start_date` is indexed. `end_date` uses Date. `end_date` is indexed. `salary_structure` uses Link with option `Salary Structure` and is required. `salary_structure` is read-only, indexed. `payroll_frequency` uses Select with choices blank, `Monthly`, `Fortnightly`, `Bimonthly`, `Weekly`, `Daily`. `total_working_days` uses Float and is required. `total_working_days` is read-only. `leave_without_pay` uses Float. `payment_days` uses Float and is required. `payment_days` is read-only. `timesheets` uses Table with option `Salary Slip Timesheet`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-033](/kb/rules/h-pay-slip-1/#h-pay-slip-033).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L200–293](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L200-L293) `<module>`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="h-pay-slip-033"></a>

### H-PAY-SLIP-033 · Salary Slip fields including `total_working_hours`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `total_working_hours` uses Float. `total_working_hours` is omitted from print when empty. `hour_rate` uses Currency with option `currency`. `hour_rate` is omitted from print when empty. `bank_name` uses Data. `bank_account_no` uses Data. `deduct_tax_for_unsubmitted_tax_exemption_proof` uses Check, defaulting to `0`. `earnings` uses Table with option `Salary Detail`. `deductions` uses Table with option `Salary Detail`. `gross_pay` uses Currency with option `currency`. `gross_pay` is read-only.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-032](/kb/rules/h-pay-slip-1/#h-pay-slip-032), rule [H-PAY-SLIP-034](/kb/rules/h-pay-slip-1/#h-pay-slip-034).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L275–357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L275-L357) `<module>`

---

<a id="h-pay-slip-034"></a>

### H-PAY-SLIP-034 · Salary Slip fields including `net_pay`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `net_pay` uses Currency with option `currency`. `net_pay` is read-only. `rounded_total` uses Currency with option `currency`. `rounded_total` is read-only. `amended_from` uses Link with option `Salary Slip`. `amended_from` is read-only, excluded from copying, suppressed in print, exempt from user permission filtering. `mode_of_payment` uses Select. `mode_of_payment` is read-only. `absent_days` uses Float. `absent_days` is read-only. `unmarked_days` uses Float. `unmarked_days` is hidden. `currency` uses Link with option `Currency` and is required, fetching `salary_structure.currency`. `currency` is read-only, suppressed in print. `currency` is shown when (`doc.docstatus` equals 1 or `doc.salary_structure`).

**Conditions**

- `currency` is shown when (`doc.docstatus` equals 1 or `doc.salary_structure`).

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-035](/kb/rules/h-pay-slip-1/#h-pay-slip-035).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L337–421](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L337-L421) `<module>`

---

<a id="h-pay-slip-035"></a>

### H-PAY-SLIP-035 · Salary Slip fields including `total_deduction`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `total_deduction` uses Currency with option `currency`. `total_deduction` is read-only. `total_in_words` uses Data, with length 240. `total_in_words` is read-only. `base_hour_rate` uses Currency with option `Company:company:default_currency`. `base_hour_rate` is omitted from print when empty. `base_gross_pay` uses Currency with option `Company:company:default_currency`. `base_gross_pay` is read-only. `exchange_rate` uses Float and is required, defaulting to `1.0`. `exchange_rate` is hidden, suppressed in print. `base_total_deduction` uses Currency with option `Company:company:default_currency`. `base_total_deduction` is read-only. `base_net_pay` uses Currency with option `Company:company:default_currency`. `base_net_pay` is read-only. `base_rounded_total` uses Currency with option `Company:company:default_currency`. `base_rounded_total` is read-only. `base_total_in_words` uses Data, with length 240. `base_total_in_words` is read-only.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-036](/kb/rules/h-pay-slip-1/#h-pay-slip-036).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L406–494](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L406-L494) `<module>`

---

<a id="h-pay-slip-036"></a>

### H-PAY-SLIP-036 · Salary Slip fields including `year_to_date`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `year_to_date` uses Currency with option `currency`. `year_to_date` is read-only. `month_to_date` uses Currency with option `currency`. `month_to_date` is read-only. `base_year_to_date` uses Currency with option `Company:company:default_currency`. `base_year_to_date` is read-only. `base_month_to_date` uses Currency with option `Company:company:default_currency`. `base_month_to_date` is read-only. `leave_details` uses Table with option `Salary Slip Leave`. `leave_details` is read-only. `gross_year_to_date` uses Currency with option `currency`. `gross_year_to_date` is read-only. `base_gross_year_to_date` uses Currency with option `Company:company:default_currency`. `base_gross_year_to_date` is read-only.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-035](/kb/rules/h-pay-slip-1/#h-pay-slip-035).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L477–561](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L477-L561) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-037"></a>

### H-PAY-SLIP-037 · Salary Slip fields including `income_tax_calculation_breakup_section`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `income_tax_calculation_breakup_section` uses Tab Break. `ctc` uses Currency with option `currency`. `ctc` is read-only. `income_tax_calculation_breakup_section` is shown when `doc.ctc`.

**Conditions**

- `income_tax_calculation_breakup_section` is shown when `doc.ctc`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-038](/kb/rules/h-pay-slip-1/#h-pay-slip-038).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L542–606](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L542-L606) `<module>`

---

<a id="h-pay-slip-038"></a>

### H-PAY-SLIP-038 · Salary Slip fields including `income_from_other_sources`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `income_from_other_sources` uses Currency with option `currency`. `income_from_other_sources` is read-only. `total_earnings` uses Currency with option `currency`. `total_earnings` is read-only. `non_taxable_earnings` uses Currency with option `currency`. `non_taxable_earnings` is read-only. `deductions_before_tax_calculation` uses Currency with option `currency`. `deductions_before_tax_calculation` is read-only. `tax_exemption_declaration` uses Currency with option `currency`. `tax_exemption_declaration` is read-only. `standard_tax_exemption_amount` uses Currency with option `currency`. `standard_tax_exemption_amount` is read-only. `annual_taxable_amount` uses Currency with option `currency`. `annual_taxable_amount` is read-only. `income_tax_deducted_till_date` uses Currency with option `currency`. `income_tax_deducted_till_date` is read-only.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-037](/kb/rules/h-pay-slip-1/#h-pay-slip-037), rule [H-PAY-SLIP-039](/kb/rules/h-pay-slip-1/#h-pay-slip-039).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L589–673](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L589-L673) `<module>`

---

<a id="h-pay-slip-039"></a>

### H-PAY-SLIP-039 · Salary Slip fields including `future_income_tax_deductions`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `future_income_tax_deductions` uses Currency with option `currency`. `future_income_tax_deductions` is read-only. `current_month_income_tax` uses Currency with option `currency`. `current_month_income_tax` is read-only. `total_income_tax` uses Currency with option `currency`. `total_income_tax` is read-only. `timesheets_section` uses Section Break. `timesheets_section` is shown when `doc.salary_slip_based_on_timesheet`. `payment_days_calculation_help` uses HTML.

**Conditions**

- `timesheets_section` is shown when `doc.salary_slip_based_on_timesheet`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-040](/kb/rules/h-pay-slip-1/#h-pay-slip-040).

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L654–727](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L654-L727) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-040"></a>

### H-PAY-SLIP-040 · Salary Slip fields including `salary_withholding`

`data-model` · trigger `schema` · applies to Salary Slip · confidence high

The following field definitions apply to Salary Slip. `salary_withholding` uses Link with option `Salary Withholding`. `salary_withholding` is read-only, excluded from copying, suppressed in print. `salary_withholding_cycle` uses Data. `salary_withholding_cycle` is read-only, hidden, excluded from copying, suppressed in print. `current_payroll_period` uses Link with option `Payroll Period`. `current_payroll_period` is read-only, hidden, indexed. `accrued_benefits` uses Table with option `Employee Benefit Detail`. `accrued_benefits` is read-only, suppressed in print. `employer_contributions_section` uses Section Break. `employer_contributions` uses Table with option `Salary Detail`. `employer_contributions` is suppressed in print. `employer_contributions_section` is shown when `doc.employer_contributions` and `doc.employer_contributions.length`. `payment_days_calculation_help` uses HTML.

**Conditions**

- `employer_contributions_section` is shown when `doc.employer_contributions` and `doc.employer_contributions.length`.

**Evidence** [salary_slip.py L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L78-L78) `<module>`; [salary_slip.json L707–787](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.json#L707-L787) `<module>`

**Tests cited** `TestSalarySlipEmployerContributions.test_employer_contributions_not_printed`

---

<a id="h-pay-slip-041"></a>

### H-PAY-SLIP-041 · Salary Slip Leave identity

`data-model` · trigger `schema` · applies to Salary Slip Leave · confidence high

The Salary Slip Leave definition marks the document as a child table and lists no independent role permissions. The definition enables change tracking.

**Evidence** [salary_slip_leave.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_leave/salary_slip_leave.py#L9-L9) `<module>`; [salary_slip_leave.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_leave/salary_slip_leave.json#L1-L12) `<module>`; [salary_slip_leave.json L67–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_leave/salary_slip_leave.json#L67-L67) `<module>`; [salary_slip_leave.json L72–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_leave/salary_slip_leave.json#L72-L72) `<module>`; [salary_slip_leave.json L78–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_leave/salary_slip_leave.json#L78-L78) `<module>`; [salary_slip_leave.json L74–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_leave/salary_slip_leave.json#L74-L74) `<module>`

**Audit** round 2 (before the re-read): faithful

---

<a id="h-pay-slip-042"></a>

### H-PAY-SLIP-042 · Salary Slip Leave fields including `leave_type`

`data-model` · trigger `schema` · applies to Salary Slip Leave · confidence high

The following field definitions apply to Salary Slip Leave. `leave_type` uses Link with option `Leave Type`. `leave_type` is read-only, excluded from copying. `total_allocated_leaves` uses Float. `total_allocated_leaves` is read-only, excluded from copying. `expired_leaves` uses Float. `expired_leaves` is read-only, excluded from copying. `used_leaves` uses Float. `used_leaves` is read-only, excluded from copying. `pending_leaves` uses Float. `pending_leaves` is read-only, excluded from copying. `available_leaves` uses Float. `available_leaves` is read-only, excluded from copying.

**Evidence** [salary_slip_leave.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_leave/salary_slip_leave.py#L9-L9) `<module>`; [salary_slip_leave.json L8–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_leave/salary_slip_leave.json#L8-L73) `<module>`

---

<a id="h-pay-slip-043"></a>

### H-PAY-SLIP-043 · Salary Slip Loan identity

`data-model` · trigger `schema` · applies to Salary Slip Loan · confidence high

The Salary Slip Loan definition marks the document as a child table and lists no independent role permissions. The definition enables change tracking.

**Evidence** [salary_slip_loan.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_loan/salary_slip_loan.py#L9-L9) `<module>`; [salary_slip_loan.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_loan/salary_slip_loan.json#L1-L12) `<module>`; [salary_slip_loan.json L88–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_loan/salary_slip_loan.json#L88-L88) `<module>`; [salary_slip_loan.json L93–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_loan/salary_slip_loan.json#L93-L93) `<module>`; [salary_slip_loan.json L100–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_loan/salary_slip_loan.json#L100-L100) `<module>`; [salary_slip_loan.json L95–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_loan/salary_slip_loan.json#L95-L95) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-044"></a>

### H-PAY-SLIP-044 · Salary Slip Loan fields including `loan`

`data-model` · trigger `schema` · applies to Salary Slip Loan · confidence high

The following field definitions apply to Salary Slip Loan. `loan` uses Link with option `Loan` and is required. `loan` is read-only. `loan_account` uses Link with option `Account`. `loan_account` is read-only. `interest_income_account` uses Link with option `Account`. `interest_income_account` is read-only. `principal_amount` uses Currency with option `Company:company:default_currency`. `principal_amount` is read-only. `interest_amount` uses Currency with option `Company:company:default_currency`. `interest_amount` is read-only. `total_payment` uses Currency with option `Company:company:default_currency`. `loan_repayment_entry` uses Link with option `Loan Repayment`. `loan_repayment_entry` is read-only, excluded from copying. `loan_product` uses Link with option `Loan Product`, fetching `loan.loan_product`. `loan_product` is read-only.

**Evidence** [salary_slip_loan.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_loan/salary_slip_loan.py#L9-L9) `<module>`; [salary_slip_loan.json L11–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_loan/salary_slip_loan.json#L11-L95) `<module>`

---

<a id="h-pay-slip-045"></a>

### H-PAY-SLIP-045 · Salary Slip Timesheet identity

`data-model` · trigger `schema` · applies to Salary Slip Timesheet · confidence high

The Salary Slip Timesheet definition marks the document as a child table and lists no independent role permissions.

**Evidence** [salary_slip_timesheet.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_timesheet/salary_slip_timesheet.py#L9-L9) `<module>`; [salary_slip_timesheet.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_timesheet/salary_slip_timesheet.json#L1-L12) `<module>`; [salary_slip_timesheet.json L30–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_timesheet/salary_slip_timesheet.json#L30-L30) `<module>`; [salary_slip_timesheet.json L35–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_timesheet/salary_slip_timesheet.json#L35-L35) `<module>`; [salary_slip_timesheet.json L37–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_timesheet/salary_slip_timesheet.json#L37-L37) `<module>`

---

<a id="h-pay-slip-046"></a>

### H-PAY-SLIP-046 · Salary Slip Timesheet fields including `time_sheet`

`data-model` · trigger `schema` · applies to Salary Slip Timesheet · confidence high

The following field definitions apply to Salary Slip Timesheet. `time_sheet` uses Link with option `Timesheet` and is required. `working_hours` uses Float, fetching `time_sheet.total_hours`. `working_hours` is read-only, excluded from copying.

**Evidence** [salary_slip_timesheet.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_timesheet/salary_slip_timesheet.py#L9-L9) `<module>`; [salary_slip_timesheet.json L4–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip_timesheet/salary_slip_timesheet.json#L4-L37) `<module>`

---

<a id="h-pay-slip-047"></a>

### H-PAY-SLIP-047 · Salary Structure identity

`naming` · trigger `schema` · applies to Salary Structure · confidence high

The schema defines Salary Structure as a submittable document. The naming directive is `Prompt`. The definition enables import. The definition enables renaming. The definition enables change tracking. Salary Structure records appear in global search.

**Evidence** [salary_structure.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L18-L18) `<module>`; [salary_structure.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L1-L12) `<module>`; [salary_structure.json L267–267](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L267-L267) `<module>`; [salary_structure.json L272–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L272-L272) `<module>`; [salary_structure.json L312–312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L312-L312) `<module>`; [salary_structure.json L308–308](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L308-L308) `<module>`

---

<a id="h-pay-slip-048"></a>

### H-PAY-SLIP-048 · Salary Structure role grants

`permission` · trigger `permission` · applies to Salary Structure · confidence high

The Salary Structure definition grants the following actions before any record restrictions. HR User receives amend, cancel, create, delete, email, print, read, report, share, submit, write. HR Manager receives amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write.

**Evidence** [salary_structure.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L18-L18) `<module>`; [salary_structure.json L275–313](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L275-L313) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-049"></a>

### H-PAY-SLIP-049 · Salary Structure fields including `company`

`data-model` · trigger `schema` · applies to Salary Structure · confidence high

The following field definitions apply to Salary Structure. `company` uses Link with option `Company` and is required. `company` is indexed, remembered after selection. `letter_head` uses Link with option `Letter Head`, fetching `company.default_letter_head` only when empty. `letter_head` is allowed after submission. `is_active` uses Select with choices blank, `Yes`, `No` and is required, defaulting to `Yes`. `is_active` is allowed after submission. `payroll_frequency` uses Select with choices blank, `Monthly`, `Fortnightly`, `Bimonthly`, `Weekly`, `Daily`, defaulting to `Monthly`. `payroll_frequency` is indexed. `is_default` uses Select with choices `Yes`, `No`, defaulting to `No`. `is_default` is read-only, hidden, excluded from copying, suppressed in print. `salary_slip_based_on_timesheet` uses Check, defaulting to `0`. `salary_slip_based_on_timesheet` is indexed. `salary_component` uses Link with option `Salary Component`. `payroll_frequency` is shown when `doc.salary_slip_based_on_timesheet` equals 0.

**Conditions**

- `payroll_frequency` is shown when `doc.salary_slip_based_on_timesheet` equals 0.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-050](/kb/rules/h-pay-slip-1/#h-pay-slip-050).

**Evidence** [salary_structure.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L18-L18) `<module>`; [salary_structure.json L37–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L37-L133) `<module>`

---

<a id="h-pay-slip-050"></a>

### H-PAY-SLIP-050 · Salary Structure fields including `hour_rate`

`data-model` · trigger `schema` · applies to Salary Structure · confidence high

The following field definitions apply to Salary Structure. `hour_rate` uses Currency with option `currency`. `hour_rate` is restricted to nonnegative values. `leave_encashment_amount_per_day` uses Currency with option `currency`. `leave_encashment_amount_per_day` is allowed after submission, restricted to nonnegative values. `max_benefits` uses Currency with option `currency`. `max_benefits` is restricted to nonnegative values. `earnings` uses Table with option `Salary Detail`. `deductions` uses Table with option `Salary Detail`. `employer_contributions` uses Table with option `Salary Detail`. `total_earning` uses Currency with option `currency`. `total_earning` is read-only, hidden.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-049](/kb/rules/h-pay-slip-1/#h-pay-slip-049), rule [H-PAY-SLIP-051](/kb/rules/h-pay-slip-1/#h-pay-slip-051).

**Evidence** [salary_structure.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L18-L18) `<module>`; [salary_structure.json L115–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L115-L202) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-051"></a>

### H-PAY-SLIP-051 · Salary Structure fields including `total_deduction`

`data-model` · trigger `schema` · applies to Salary Structure · confidence high

The following field definitions apply to Salary Structure. `total_deduction` uses Currency with option `currency`. `total_deduction` is read-only, hidden. `net_pay` uses Currency with option `currency`. `net_pay` is read-only, hidden. `mode_of_payment` uses Link with option `Mode of Payment`. `payment_account` uses Link with option `Account`. `amended_from` uses Link with option `Salary Structure`. `amended_from` is read-only, excluded from copying, suppressed in print. `currency` uses Link with option `Currency` and is required. `currency` is indexed. `employee_benefits` uses Table with option `Employee Benefit Detail`. `conditions_and_formula_variable_and_example` uses HTML.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-050](/kb/rules/h-pay-slip-1/#h-pay-slip-050).

**Evidence** [salary_structure.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L18-L18) `<module>`; [salary_structure.json L186–270](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.json#L186-L270) `<module>`

**Tests cited** `TestSalaryStructure.test_multi_currency_salary_structure`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="h-pay-slip-052"></a>

### H-PAY-SLIP-052 · Salary Structure Assignment identity

`naming` · trigger `schema` · applies to Salary Structure Assignment · confidence high

The schema defines Salary Structure Assignment as a submittable document. The naming directive is `HR-SSA-.YY.-.MM.-.#####`. The definition enables import. The definition enables change tracking. The title field is `employee_name`, and searching matches `employee_name` and `salary_structure`.

**Evidence** [salary_structure_assignment.py L52–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L52-L52) `<module>`; [salary_structure_assignment.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L1-L12) `<module>`; [salary_structure_assignment.json L282–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L282-L282) `<module>`; [salary_structure_assignment.json L287–287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L287-L287) `<module>`; [salary_structure_assignment.json L342–342](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L342-L342) `<module>`; [salary_structure_assignment.json L337–342](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L337-L342) `<module>`

---

<a id="h-pay-slip-053"></a>

### H-PAY-SLIP-053 · Salary Structure Assignment role grants

`permission` · trigger `permission` · applies to Salary Structure Assignment · confidence high

The Salary Structure Assignment definition grants the following actions before any record restrictions. System Manager receives create, delete, email, export, print, read, report, share, write. HR Manager receives amend, cancel, create, delete, email, export, print, read, report, share, submit, write. HR User receives create, email, export, print, read, report, share, submit, write. Employee receives read, select.

**Evidence** [salary_structure_assignment.py L52–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L52-L52) `<module>`; [salary_structure_assignment.json L290–343](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L290-L343) `<module>`

---

<a id="h-pay-slip-054"></a>

### H-PAY-SLIP-054 · Salary Structure Assignment fields including `employee`

`data-model` · trigger `schema` · applies to Salary Structure Assignment · confidence high

The following field definitions apply to Salary Structure Assignment. `employee` uses Link with option `Employee` and is required. `employee` is indexed. `employee_name` uses Data, fetching `employee.employee_name`. `employee_name` is read-only. `department` uses Link with option `Department`, fetching `employee.department`. `department` is read-only. `designation` uses Link with option `Designation`, fetching `employee.designation`. `designation` is read-only. `salary_structure` uses Link with option `Salary Structure` and is required, fetching `grade.default_salary_structure` only when empty. `salary_structure` is indexed. `from_date` uses Date and is required. `company` uses Link with option `Company` and is required, fetching `employee.company`. `base` uses Currency with option `currency`, fetching `grade.default_base_pay` only when empty. `base` is restricted to nonnegative values.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-055](/kb/rules/h-pay-slip-1/#h-pay-slip-055).

**Evidence** [salary_structure_assignment.py L52–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L52-L52) `<module>`; [salary_structure_assignment.json L37–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L37-L133) `<module>`

**Tests cited** `TestSalaryStructure.test_employee_grade_defaults`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="h-pay-slip-055"></a>

### H-PAY-SLIP-055 · Salary Structure Assignment fields including `annual_gross_earning`

`data-model` · trigger `schema` · applies to Salary Structure Assignment · confidence high

The following field definitions apply to Salary Structure Assignment. `annual_gross_earning` uses Currency with option `currency`. `annual_gross_earning` is read-only. `ctc` uses Currency. `ctc` is read-only, allowed after submission. `variable` uses Currency with option `currency`. `variable` is restricted to nonnegative values. `amended_from` uses Link with option `Salary Structure Assignment`. `amended_from` is read-only, excluded from copying, suppressed in print. `income_tax_slab` uses Link with option `Income Tax Slab`. `employee_promotion` uses Link with option `Employee Promotion`. `employee_promotion` is read-only, excluded from copying, indexed. `currency` uses Link with option `Currency` and is required, fetching `salary_structure.currency`. `currency` is read-only, suppressed in print. `payroll_payable_account` uses Link with option `Account`. `section_break_17` uses Section Break. `income_tax_slab` is shown when `salary_structure`. `employee_promotion` is shown when `employee_promotion`. `currency` is shown when (`doc.docstatus` equals 1 or `doc.salary_structure`). `payroll_payable_account` is shown when `employee`. `section_break_17` is shown when `employee`.

**Conditions**

- `income_tax_slab` is shown when `salary_structure`.
- `employee_promotion` is shown when `employee_promotion`.
- `currency` is shown when (`doc.docstatus` equals 1 or `doc.salary_structure`).
- `payroll_payable_account` is shown when `employee`.
- `section_break_17` is shown when `employee`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-054](/kb/rules/h-pay-slip-1/#h-pay-slip-054), rule [H-PAY-SLIP-056](/kb/rules/h-pay-slip-1/#h-pay-slip-056).

**Evidence** [salary_structure_assignment.py L52–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L52-L52) `<module>`; [salary_structure_assignment.json L116–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L116-L211) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-056"></a>

### H-PAY-SLIP-056 · Salary Structure Assignment fields including `payroll_cost_centers`

`data-model` · trigger `schema` · applies to Salary Structure Assignment · confidence high

The following field definitions apply to Salary Structure Assignment. `payroll_cost_centers` uses Table with option `Employee Cost Center`. `payroll_cost_centers` is allowed after submission. `grade` uses Link with option `Employee Grade`, fetching `employee.grade`. `grade` is read-only. `tax_deducted_till_date` uses Currency with option `currency`. `tax_deducted_till_date` is allowed after submission, restricted to nonnegative values. `taxable_earnings_till_date` uses Currency with option `currency`. `taxable_earnings_till_date` is allowed after submission, restricted to nonnegative values. `opening_balances_section` uses Section Break. `opening_balances_section` is hidden. `employee_benefits` uses Table with option `Employee Benefit Detail`. `max_benefits` uses Currency with option `currency`, fetching `salary_structure.max_benefits` only when empty. `max_benefits` is restricted to nonnegative values. `opening_balances_section` has a collapse condition `doc.taxable_earnings_till_date` and `doc.tax_deducted_till_date`.

**Conditions**

- `opening_balances_section` has a collapse condition `doc.taxable_earnings_till_date` and `doc.tax_deducted_till_date`.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-057](/kb/rules/h-pay-slip-1/#h-pay-slip-057).

**Evidence** [salary_structure_assignment.py L52–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L52-L52) `<module>`; [salary_structure_assignment.json L193–276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L193-L276) `<module>`

---

<a id="h-pay-slip-057"></a>

### H-PAY-SLIP-057 · Salary Structure Assignment fields including `leave_encashment_amount_per_day`

`data-model` · trigger `schema` · applies to Salary Structure Assignment · confidence high

The following field definitions apply to Salary Structure Assignment. `leave_encashment_amount_per_day` uses Currency with option `currency`, fetching `salary_structure.leave_encashment_amount_per_day` only when empty. `leave_encashment_amount_per_day` is restricted to nonnegative values.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-056](/kb/rules/h-pay-slip-1/#h-pay-slip-056).

**Evidence** [salary_structure_assignment.py L52–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L52-L52) `<module>`; [salary_structure_assignment.json L259–289](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.json#L259-L289) `<module>`

---

<a id="h-pay-slip-058"></a>

### H-PAY-SLIP-058 · Salary Withholding identity

`naming` · trigger `schema` · applies to Salary Withholding · confidence high

The schema defines Salary Withholding as a submittable document. The naming directive is `format:SAL-WTH-{#####}`. The definition enables import. The record title is `employee_name`, the form lists connected Salary Slip records through their `salary_withholding` field, and the states colour Draft red, Withheld yellow, Released green and Cancelled red.

**Evidence** [salary_withholding.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L14-L14) `<module>`; [salary_withholding.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L1-L12) `<module>`; [salary_withholding.json L174–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L174-L174) `<module>`; [salary_withholding.json L184–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L184-L184) `<module>`; [salary_withholding.json L175–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L175-L180) `<module>`; [salary_withholding.json L226–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L226-L244) `<module>`

---

<a id="h-pay-slip-059"></a>

### H-PAY-SLIP-059 · Salary Withholding role grants

`permission` · trigger `permission` · applies to Salary Withholding · confidence high

The Salary Withholding definition grants the following actions before any record restrictions. System Manager receives create, delete, email, export, print, read, report, share, submit, write. HR Manager receives cancel, create, delete, email, export, print, read, report, share, submit, write. Employee receives export, print, read, report, share.

**Evidence** [salary_withholding.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L14-L14) `<module>`; [salary_withholding.json L187–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L187-L245) `<module>`

---

<a id="h-pay-slip-060"></a>

### H-PAY-SLIP-060 · Salary Withholding fields including `employee`

`data-model` · trigger `schema` · applies to Salary Withholding · confidence high

The following field definitions apply to Salary Withholding. `employee` uses Link with option `Employee` and is required. `employee` is indexed. `employee_name` uses Data, fetching `employee.employee_name`. `employee_name` is read-only. `company` uses Link with option `Company`, fetching `employee.company`. `company` is read-only. `payroll_frequency` uses Select with choices blank, `Monthly`, `Fortnightly`, `Bimonthly`, `Weekly`, `Daily`. `payroll_frequency` is read-only. `number_of_withholding_cycles` uses Int and is required. `number_of_withholding_cycles` is restricted to nonnegative values. `posting_date` uses Date and is required, defaulting to `Today`. `from_date` uses Date and is required.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-061](/kb/rules/h-pay-slip-1/#h-pay-slip-061).

**Evidence** [salary_withholding.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L14-L14) `<module>`; [salary_withholding.json L24–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L24-L108) `<module>`

---

<a id="h-pay-slip-061"></a>

### H-PAY-SLIP-061 · Salary Withholding fields including `to_date`

`data-model` · trigger `schema` · applies to Salary Withholding · confidence high

The following field definitions apply to Salary Withholding. `to_date` uses Date and is required. `to_date` is read-only. `date_of_joining` uses Date, fetching `employee.date_of_joining`. `date_of_joining` is read-only. `relieving_date` uses Date, fetching `employee.relieving_date`. `relieving_date` is read-only. `reason_for_withholding_salary` uses Small Text. `cycles` uses Table with option `Salary Withholding Cycle`. `cycles` is read-only. `amended_from` uses Link with option `Salary Withholding`. `amended_from` is read-only, excluded from copying, suppressed in print, indexed. `status` uses Select with choices blank, `Draft`, `Withheld`, `Released`, `Cancelled`, defaulting to `Draft`. `status` is read-only. `relieving_date` is shown in the list view, and `status` is both a list column and a standard filter.

**Edge cases**

- Other fields that fall inside the cited lines are defined in rule [H-PAY-SLIP-060](/kb/rules/h-pay-slip-1/#h-pay-slip-060).

**Evidence** [salary_withholding.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L14-L14) `<module>`; [salary_withholding.json L90–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.json#L90-L172) `<module>`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-062"></a>

### H-PAY-SLIP-062 · Salary Withholding Cycle identity

`data-model` · trigger `schema` · applies to Salary Withholding Cycle · confidence high

The Salary Withholding Cycle definition marks the document as a child table and lists no independent role permissions. The definition enables renaming.

**Evidence** [salary_withholding_cycle.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding_cycle/salary_withholding_cycle.py#L8-L8) `<module>`; [salary_withholding_cycle.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding_cycle/salary_withholding_cycle.json#L1-L12) `<module>`; [salary_withholding_cycle.json L51–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding_cycle/salary_withholding_cycle.json#L51-L51) `<module>`; [salary_withholding_cycle.json L56–56](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding_cycle/salary_withholding_cycle.json#L56-L56) `<module>`; [salary_withholding_cycle.json L58–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding_cycle/salary_withholding_cycle.json#L58-L58) `<module>`

---

<a id="h-pay-slip-063"></a>

### H-PAY-SLIP-063 · Salary Withholding Cycle fields including `from_date`

`data-model` · trigger `schema` · applies to Salary Withholding Cycle · confidence high

The following field definitions apply to Salary Withholding Cycle. `from_date` uses Date and is required. `to_date` uses Date and is required. `is_salary_released` uses Check, defaulting to `0`. `is_salary_released` is read-only, excluded from copying. `journal_entry` uses Link with option `Journal Entry`. `journal_entry` is read-only.

**Evidence** [salary_withholding_cycle.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding_cycle/salary_withholding_cycle.py#L8-L8) `<module>`; [salary_withholding_cycle.json L8–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding_cycle/salary_withholding_cycle.json#L8-L57) `<module>`

**Audit** round 2 (before the re-read): faithful

---

<a id="h-pay-slip-064"></a>

### H-PAY-SLIP-064 · Exclusive date modes

`defaulting` · trigger `before_validate` · applies to Additional Salary · confidence high

Before an Additional Salary is validated, the system keeps only the date fields that match its mode. A recurring record (`is_recurring` set) has its payroll date (`payroll_date`) cleared. A non-recurring record has both `from_date` and `to_date` cleared. All later date checks therefore see only the retained fields.

**Conditions**

- This runs on every ordinary save and on submission, before the other validations.

**Edge cases**

- Switching the mode on a draft discards the dates of the other mode without warning.

**Evidence** [additional_salary.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L14-L19) `AdditionalSalary.before_validate`; [document.py L1745–1747](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1747) `Document.run_before_save_methods`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-065"></a>

### H-PAY-SLIP-065 · Validation sequence and amount

`validation` · trigger `validate` · applies to Additional Salary · confidence high

On validation the system checks, in this order: the employee is not Inactive, dates, salary structure assignment, recurring overlap, referral eligibility, duplicate overwrite, variable tax component and accrual component. It then refuses an `amount` below zero, while zero is accepted. Last, only when `ref_doctype` is Employee Advance, it checks the amount against the advance balance. The first failing check stops the save or submission.

**Conditions**

- The checks run on draft saves and again on submission.

**Refused when**

- The employee is marked Inactive, so no transaction can be created for them.
- The amount is below zero.

**Evidence** [additional_salary.py L27–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L27-L41) `AdditionalSalary.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

**Tests cited** `TestAdditionalSalary.test_zero_overwrite_sets_structure_amount_to_zero`

---

<a id="h-pay-slip-066"></a>

### H-PAY-SLIP-066 · Effective assignment

`validation` · trigger `validate` · applies to Additional Salary · confidence high

An Additional Salary requires the employee to have a salary structure. The system takes the submitted Salary Structure Assignment of the employee with the latest `from_date` that is on or before `payroll_date`, or on or before `from_date` when there is no payroll date. It reads that assignment’s `salary_structure`. No company filter is applied, and the rule applies to earnings and deductions alike.

**Conditions**

- The record is being validated.

**Refused when**

- If no structure is found the user must assign one first.

**Edge cases**

- A structure assigned only after the payroll date or range start does not count.

**Evidence** [additional_salary.py L43–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L43-L60) `AdditionalSalary.validate_salary_structure`

---

<a id="h-pay-slip-067"></a>

### H-PAY-SLIP-067 · Disable impossible replacement

`defaulting` · trigger `validate` · applies to Additional Salary · confidence high

When `overwrite_salary_structure_amount` is set, the system looks for a Salary Detail row for the salary component in the salary structure found by the assignment check (any table of that structure). If there is none, it clears the overwrite flag and shows a message; the save continues. If there is one, the flag is kept.

**Conditions**

- The overwrite flag is set and a salary structure was found.

**Edge cases**

- The flag is on by default for a new record, so a component outside the structure has it switched off on first save.
- The later duplicate-overwrite and tax-component checks see the cleared value.

**Evidence** [additional_salary.py L62–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L62-L78) `AdditionalSalary.validate_salary_structure`; [additional_salary.json L70–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.json#L70-L76) `<module>`

---

<a id="h-pay-slip-068"></a>

### H-PAY-SLIP-068 · Overlapping recurrence

`validation` · trigger `validate, before_update_after_submit` · applies to Additional Salary · confidence high

For a recurring Additional Salary the system refuses another submitted, enabled (`disabled` = 0), recurring record of the same employee and salary component whose `to_date` is on or after this `from_date` and whose `from_date` is on or before this `to_date`, so touching ranges overlap. The record itself is excluded. The check also runs before an update of a submitted record, unless that record is being left disabled.

**Conditions**

- The record is recurring.

**Refused when**

- An overlapping record exists; the message names the records, the component and the two dates.

**Edge cases**

- Non-recurring records and records of other components never count as overlaps.
- Re-enabling a disabled submitted record repeats only this overlap check, not the duplicate-overwrite check.
- The record’s own `disabled` value is not consulted during ordinary validation.

**Evidence** [additional_salary.py L80–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L80-L109) `AdditionalSalary.validate_recurring_additional_salary_overlap`; [additional_salary.py L297–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L297-L299) `AdditionalSalary.before_update_after_submit`; [additional_salary.py L27–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L27-L31) `AdditionalSalary.validate`

**Tests cited** `TestAdditionalSalary.test_disabled_recurring_additional_salary`, `TestAdditionalSalary.test_validate_duplicate_or_overlapping_additional_salary`

---

<a id="h-pay-slip-069"></a>

### H-PAY-SLIP-069 · Date requirements

`validation` · trigger `validate` · applies to Additional Salary · confidence high

First, when both `from_date` and `to_date` are present, `to_date` must not be earlier than `from_date`; equal dates are allowed. Then a recurring record must have both dates, and a non-recurring record must have `payroll_date`.

**Conditions**

- The record is being validated.

**Refused when**

- A reversed interval requires correction of the end date.
- Recurring pay missing either boundary requires both dates.
- One-time pay missing its date requires a payroll date.

**Evidence** [additional_salary.py L111–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L111-L121) `AdditionalSalary.validate_dates`; [document.py L2272–2293](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2293) `Document.validate_from_to_dates`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-070"></a>

### H-PAY-SLIP-070 · Employment bounds

`validation` · trigger `validate` · applies to Additional Salary · confidence high

The Additional Salary dates must lie within the employee’s service. When the employee has a joining date, a `payroll_date` before it is refused, and otherwise a `from_date` before it is refused. When the employee has a relieving date, a `to_date` after it is refused, and a `payroll_date` after it is refused. Dates equal to either boundary are allowed.

**Conditions**

- Each comparison applies only when both the employee date and the record date are present.

**Refused when**

- A payroll date before joining is too early.
- A range starting before joining starts too early.
- A range ending after relief ends too late.
- A payroll date after relief is too late.

**Edge cases**

- A missing joining date or relieving date skips the corresponding checks.

**Evidence** [additional_salary.py L111–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L111-L114) `AdditionalSalary.validate_dates`; [additional_salary.py L123–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L123-L133) `AdditionalSalary.validate_dates`

---

<a id="h-pay-slip-071"></a>

### H-PAY-SLIP-071 · Referral qualification

`validation` · trigger `validate` · applies to Additional Salary · confidence high

When `ref_doctype` is Employee Referral, the system reads that referral and applies three checks in order. The referral must be applicable for a referral bonus (`is_applicable_for_referral_bonus`). The record `type` must not be Deduction. The referral status must be Accepted.

**Conditions**

- The record references an Employee Referral.

**Refused when**

- Ineligible referrals cannot earn a bonus.
- A deduction prompts the user to choose an earning.
- Any status other than Accepted requires acceptance first.

**Edge cases**

- Only the Deduction type is rejected, so a component of any other type passes the second check.
- These checks do not look at whether a bonus was already created or paid for the referral.

**Evidence** [additional_salary.py L135–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L135-L157) `AdditionalSalary.validate_employee_referral`

---

<a id="h-pay-slip-072"></a>

### H-PAY-SLIP-072 · Competing replacements

`validation` · trigger `validate` · applies to Additional Salary · confidence high

When `overwrite_salary_structure_amount` is set, the system refuses the record if another submitted, enabled record with the overwrite flag exists for the same employee and salary component, where that record’s `payroll_date` equals this record’s `payroll_date` or its `from_date` to `to_date` range contains it inclusively. Only one match is fetched and shown. The check always compares against this record’s `payroll_date`, even for a recurring record, whose payroll date has been cleared.

**Conditions**

- Only for overwrite, seek one other enabled submitted overwrite for this employee and component with equal payroll date or a range containing that date inclusively.
- This uses the payroll date even for records lacking one.

**Refused when**

- A match blocks duplicate replacement and supplies a reference.

**Edge cases**

- A new recurring record has no payroll date, so the date comparisons receive an empty value; its range is never compared with other ranges here.
- A recurring record that overlaps is still caught by the recurrence overlap check against other recurring records.

**Open questions**

- What an equality against an empty `payroll_date` matches depends on the query builder and database, which were not traced.

**Evidence** [additional_salary.py L159–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L159-L196) `AdditionalSalary.validate_duplicate_additional_salary`

**Tests cited** `TestAdditionalSalary.test_validate_duplicate_or_overlapping_additional_salary`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-slip-073"></a>

### H-PAY-SLIP-073 · Variable tax override

`validation` · trigger `validate` · applies to Additional Salary · confidence high

For a salary component with `variable_based_on_taxable_salary` set, the Additional Salary must overwrite the structure amount. With `overwrite_salary_structure_amount` set, the system only warns that the manual value replaces the slab-based tax. Without it, the record is refused. Because the earlier structure check clears the flag when the component is not a row of the assigned salary structure, such a tax component cannot be recorded at all for that employee.

**Conditions**

- The salary component is computed from taxable salary.

**Refused when**

- Without overwrite the user must enable replacement for this tax component.

**Edge cases**

- Components that are not variable tax components skip this check.

**Evidence** [additional_salary.py L198–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L198-L220) `AdditionalSalary.validate_tax_component_overwrite`; [additional_salary.py L27–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L27-L35) `AdditionalSalary.validate`; [additional_salary.py L62–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L62-L73) `AdditionalSalary.validate_salary_structure`

**Tests cited** `TestAdditionalSalary.test_overwrite_tax_component`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-074"></a>

### H-PAY-SLIP-074 · Payout warning

`integration` · trigger `validate` · applies to Additional Salary · confidence high

If the component accrues benefits, warn that the extra payment represents a benefit ledger payout. Other components receive no such warning.

**Conditions**

- If the component accrues benefits, warn that the extra payment represents a benefit ledger payout.

**Steps**

1. If the component accrues benefits, warn that the extra payment represents a benefit ledger payout.
2. Other components receive no such warning.

**Evidence** [additional_salary.py L222–230](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L222-L230) `AdditionalSalary.validate_accrual_component`

---

<a id="h-pay-slip-075"></a>

### H-PAY-SLIP-075 · Advance return ceiling

`validation` · trigger `validate` · applies to Additional Salary · confidence high

For an Additional Salary that references a named Employee Advance, the proposed amount must not exceed what remains returnable. Available is `paid_amount` minus `claimed_amount`, rounded to the `amount` field precision. Scheduled is the rounded sum of the individually rounded amounts of all other submitted Additional Salary records for the same advance, whether or not disabled. Remaining is available minus scheduled, rounded again. The rounded proposed amount may equal remaining but not exceed it.

**Conditions**

- `ref_doctype` is Employee Advance and `ref_docname` is set; otherwise nothing is checked.

**Refused when**

- An excess reports remaining money in the record currency and, when rounded scheduled less already returned is positive, that pending amount and the scheduled records.

**Edge cases**

- The advance’s `return_amount` is not subtracted from the available figure; it only selects the wording of the refusal, so money returned by other means does not lower the ceiling.
- When remaining is negative even a zero amount is refused.
- Draft records do not reserve any balance.

**Porting notes**

- Concurrent checks do not reserve the balance.

**Formula**

remaining = round(round(paid − claimed) − round(sum(round(each scheduled amount))))

**Evidence** [additional_salary.py L232–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L232-L278) `AdditionalSalary.validate_employee_advance_return`

---

<a id="h-pay-slip-076"></a>

### H-PAY-SLIP-076 · Referral settlement

`state` · trigger `on_submit, on_cancel` · applies to Additional Salary · confidence high

When an Additional Salary that references an Employee Referral is submitted, the system sets the referral’s `referral_payment_status` to Paid. When it is cancelled, the status is set to Unpaid. The value is written directly to the database, without validating or saving the referral. Other reference types are not touched.

**Conditions**

- `ref_doctype` is Employee Referral.

**Edge cases**

- Cancellation sets Unpaid without checking for other submitted records that reference the same referral.
- The status changes to Paid at submission of the Additional Salary, before any salary slip pays it.

**Evidence** [additional_salary.py L21–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L21-L25) `AdditionalSalary.on_submit`; [additional_salary.py L280–283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L280-L283) `AdditionalSalary.update_employee_referral`; [additional_salary.py L24–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L24-L25) `AdditionalSalary.on_cancel`

---

<a id="h-pay-slip-077"></a>

### H-PAY-SLIP-077 · Inclusive daily allocation

`calculation` · trigger `called-by: no caller exists in the sources (method on the Additional Salary document)` · applies to Additional Salary · confidence medium

The method returns the share of a ranged Additional Salary that falls in a given period. It divides `amount` by the number of days from `from_date` to `to_date` inclusive. It multiplies this by the inclusive days from the later of the two start dates to the earlier of the two end dates. The result is not rounded and has no floor at zero. Salary slip selection does not use it and takes the stored amount.

**Conditions**

- The record has both `from_date` and `to_date`.

**Edge cases**

- Disjoint input intervals are not clamped and can yield a negative amount.

**Formula**

amount ÷ (end − start + 1) × (minimum end − maximum start + 1)

**Evidence** [additional_salary.py L285–295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L285-L295) `AdditionalSalary.get_amount`

---

<a id="h-pay-slip-078"></a>

### H-PAY-SLIP-078 · Select extra pay

`integration` · trigger `called-by:SalarySlip.add_additional_salary_components` · applies to Additional Salary · confidence high

For a salary slip period the system selects the employee’s submitted, enabled Additional Salary records of type Earning (for the earnings table) or Deduction (for any other request). A recurring record qualifies only when `from_date` is on or before the slip end and `to_date` is on or after the slip end. A non-recurring record qualifies when `payroll_date` lies between slip start and slip end inclusively. Each result carries name, component, type, the full stored amount, recurrence, overwrite flag, full-tax flag and reference type. There is no proration, company filter or ordering.

**Conditions**

- Read enabled submitted records for the employee.
- Request Earning for earnings and Deduction otherwise.
- Include a recurrence only if it covers the slip end inclusively, or a single payment dated within the inclusive period.
- Return name, component, type, stored amount, recurrence, overwrite, full-tax choice and reference type without proration.

**Edge cases**

- A recurrence that ends before the slip end is left out even though it covers part of the period.
- A recurrence that starts inside the period is taken at its full amount.
- Records whose type is neither Earning nor Deduction are never selected.

**Evidence** [additional_salary.py L302–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L302-L349) `get_additional_salaries`

**Tests cited** `TestAdditionalSalary.test_recurring_additional_salary`, `TestAdditionalSalary.test_disabled_recurring_additional_salary`, `TestAdditionalSalary.test_non_recurring_additional_salary`

---

<a id="h-pay-slip-079"></a>

### H-PAY-SLIP-079 · Period overwrite collision

`validation` · trigger `called-by:SalarySlip.add_additional_salary_components` · applies to Additional Salary · confidence high

While collecting the records selected for one slip period and one component type, the system remembers each component that has a record with the overwrite flag. A second overwriting record for the same component stops the calculation. Non-overwriting records are unaffected, and all accepted rows keep the order returned by the query.

**Conditions**

- At least two selected records of one component have the overwrite flag.

**Refused when**

- A second overwrite for the same component blocks the period and identifies its boundaries.

**Evidence** [additional_salary.py L351–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L351-L368) `get_additional_salaries`

---

<a id="h-pay-slip-080"></a>

### H-PAY-SLIP-080 · Employee and component choices

`defaulting` · trigger `client` · applies to Additional Salary · confidence high

Limit employees to the company excluding Inactive. On selection request employee currency then company, applying returned values. Clearing the employee clears company. On load or company change with a company, limit components to enabled records. Fetch the full-tax choice from the component.

**Conditions**

- On selection request employee currency then company, applying returned values.
- On load or company change with a company, limit components to enabled records.

**Steps**

1. Limit employees to the company excluding Inactive.
2. On selection request employee currency then company, applying returned values.
3. Clearing the employee clears company.
4. On load or company change with a company, limit components to enabled records.
5. Fetch the full-tax choice from the component.

**Edge cases**

- The component picker is limited only by `disabled`; it is not narrowed to the chosen company or to a component type, and no filter is installed while `company` is empty.

**Evidence** [additional_salary.js L4–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.js#L4-L84) `<module>`

---

<a id="h-pay-slip-081"></a>

### H-PAY-SLIP-081 · Pay inputs

`defaulting` · trigger `client` · applies to Additional Salary · confidence high

Switching to recurrence clears the payroll date and switching back clears both range dates. A component change fetches its amount only without a reference type and on a successful lookup writes the component's `amount` into the form's `amount`.

**Conditions**

- Switching to recurrence clears the payroll date and switching back clears both range dates.
- A component change fetches its amount only without a reference type and applies it on successful lookup.

**Steps**

1. Switching to recurrence clears the payroll date and switching back clears both range dates.
2. A component change fetches its amount only without a reference type and applies it on successful lookup.

**Evidence** [additional_salary.js L86–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.js#L86-L118) `<module>`

---

<a id="h-pay-slip-082"></a>

### H-PAY-SLIP-082 · Start within period

`validation` · trigger `validate` · applies to Arrear · confidence high

Arrear validation checks the dates first, then the salary structure assignment, then duplicates, and then recalculates the arrears. When both `arrear_start_date` and `payroll_period` are set, the arrear start must lie between the start and end dates of the Payroll Period, both inclusive; otherwise the date check is skipped.

**Conditions**

- Validation runs on draft saves and on submission.

**Refused when**

- A start earlier than the period requires a later start.
- A start later than the period requires an earlier start.

**Edge cases**

- The pay date of the arrear is not checked here.

**Porting notes**

- The cached Payroll Period property tests for an unmangled attribute name but stores a class-private one, so the period document is reloaded on every access.

**Evidence** [arrear.py L18–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L18-L21) `Arrear.payroll_period_details`; [arrear.py L23–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L23-L27) `Arrear.validate`; [arrear.py L37–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L37-L50) `Arrear.validate_dates`

---

<a id="h-pay-slip-083"></a>

### H-PAY-SLIP-083 · Forward assignment check

`validation` · trigger `validate` · applies to Arrear · confidence high

With employee, structure and period selected, seek a submitted assignment for that employee and structure effective on or after the arrear start. There is no upper date bound.

**Conditions**

- With employee, structure and period selected, seek a submitted assignment for that employee and structure effective on or after the arrear start.

**Refused when**

- No qualifying assignment blocks the arrear and identifies the required start.

**Edge cases**

- An assignment of the structure that starts before the arrear start does not qualify, even if it is the one in force.
- The check is skipped when employee, salary structure or payroll period is missing.

**Evidence** [arrear.py L52–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L52-L78) `Arrear.validate_salary_structure_assignment`

---

<a id="h-pay-slip-084"></a>

### H-PAY-SLIP-084 · Unique arrear

`validation` · trigger `validate` · applies to Arrear · confidence high

Check other submitted arrears for the same employee, structure and period regardless of pay date. Drafts do not block this check.

**Conditions**

- Check other submitted arrears for the same employee, structure and period regardless of pay date.

**Refused when**

- A match is refused as an existing arrear for that combination.

**Evidence** [arrear.py L80–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L80-L99) `Arrear.validate_duplicate_doc`

---

<a id="h-pay-slip-085"></a>

### H-PAY-SLIP-085 · Historical population

`integration` · trigger `validate` · applies to Arrear · confidence high

Arrear reads the employee’s submitted salary slips whose `start_date` is on or after `arrear_start_date`, ordered by start date, with their name, posting date and period dates. There is no upper date, company or salary structure filter. When none are found, or when the employee or the arrear start date is missing (so no search is made), validation is refused. The found slips then feed the historical totals, the preview and the difference tables.

**Conditions**

- The record is being validated.

**Steps**

1. Read the qualifying slips.
2. Total the historical component amounts.
3. Calculate preview amounts under the new salary structure.
4. Take the positive differences and rebuild the tables.

**Refused when**

- No salary slip was found from the arrear start date, including the case where employee or start date is blank.

**Edge cases**

- Cancelled and draft slips are ignored.

**Evidence** [arrear.py L101–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L101-L116) `Arrear.calculate_salary_structure_arrears`; [arrear.py L118–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L118-L139) `Arrear.get_existing_salary_slips`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-086"></a>

### H-PAY-SLIP-086 · Historical salary basis

`calculation` · trigger `validate` · applies to Arrear · confidence high

The historical earnings and deductions are read from the Salary Detail rows of the selected slips. A row counts when its salary component has `arrear_component` set, the row has no `additional_salary` link and its `variable_based_on_taxable_salary` flag is zero. Amounts are summed per component, separately for the `earnings` and `deductions` tables. Rows of any other table are ignored.

**Conditions**

- The slips are those selected by the history search (see [H-PAY-SLIP-085](/kb/rules/h-pay-slip-1/#h-pay-slip-085)).

**Edge cases**

- An eligible row contributes its stored amount without rounding.
- Slips made with any salary structure are included.

**Formula**

historical amount = sum of eligible detail amounts

**Evidence** [arrear.py L141–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L141-L177) `Arrear.fetch_existing_salary_components`; [arrear.py L101–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L101-L112) `Arrear.calculate_salary_structure_arrears`; [arrear.py L118–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L118-L133) `Arrear.get_existing_salary_slips`; [arrear.py L178–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L178-L182) `Arrear.fetch_existing_salary_components`

**Tests cited** `TestArrear.test_arrear_calculation`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-087"></a>

### H-PAY-SLIP-087 · Historical benefit basis

`calculation` · trigger `validate` · applies to Arrear · confidence high

The historical accrual total comes from the Employee Benefit Detail rows whose parent is one of the selected slip names and whose salary component has `arrear_component` set. Amounts are added into one total per component across all those slips, without rounding. A row lacking the amount key counts as zero, but an explicit empty value is kept and would make the addition fail. No slips or no matching rows give an empty result.

**Conditions**

- The slips are those selected by the history search (see [H-PAY-SLIP-085](/kb/rules/h-pay-slip-1/#h-pay-slip-085)).

**Edge cases**

- No parent type, parent field or per-row accrual flag is tested.
- A zero amount still creates an entry for the component.

**Formula**

historical accrual = sum of matching benefit amounts

**Evidence** [arrear.py L198–223](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L198-L223) `Arrear.fetch_existing_accrual_components`; [arrear.py L101–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L101-L112) `Arrear.calculate_salary_structure_arrears`; [arrear.py L118–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L118-L133) `Arrear.get_existing_salary_slips`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-088"></a>

### H-PAY-SLIP-088 · Earlier corrections

`calculation` · trigger `validate` · applies to Arrear · confidence high

Historical totals also include earlier Payroll Corrections. The system reads the child rows of submitted corrections whose `salary_slip_reference` is one of the selected slips and whose component has `arrear_component` set. Rows in `earning_arrears`, `deduction_arrears` and `accrual_arrears` are summed per component into earnings, deductions and accruals. A missing amount counts as zero. With no slips the three results are empty.

**Conditions**

- The slips are those selected by the history search (see [H-PAY-SLIP-085](/kb/rules/h-pay-slip-1/#h-pay-slip-085)).

**Edge cases**

- Draft and cancelled corrections are ignored.

**Formula**

correction = sum of matching child amounts

**Evidence** [arrear.py L225–269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L225-L269) `Arrear.fetch_existing_payroll_corrections`; [arrear.py L101–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L101-L112) `Arrear.calculate_salary_structure_arrears`; [arrear.py L118–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L118-L133) `Arrear.get_existing_salary_slips`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-089"></a>

### H-PAY-SLIP-089 · Adjust historical totals

`calculation` · trigger `validate` · applies to Arrear · confidence high

Add each correction subtotal to the corresponding earnings, deductions or accruals balance by component, starting absent keys at zero. A key with zero value still counts as present.

**Conditions**

- Add each correction subtotal to the corresponding earnings, deductions or accruals balance by component, starting absent keys at zero.
- A key with zero value still counts as present.

**Steps**

1. Add each correction subtotal to the corresponding earnings, deductions or accruals balance by component, starting absent keys at zero.
2. A key with zero value still counts as present.

**Refused when**

- If all three maps are empty the slips lack usable arrear components.

**Formula**

adjusted history = original total + correction total

**Evidence** [arrear.py L178–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L178-L196) `Arrear.fetch_existing_salary_components`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-090"></a>

### H-PAY-SLIP-090 · Reprice past cycles

`calculation` · trigger `validate` · applies to Arrear · confidence high

Arrear selects submitted employee slips starting on or after the arrear start, without a payroll-period end cutoff. Return an empty map without slips. Otherwise construct one slip per historical record using the employee, new structure and original posting and period dates. Pass the sum of reversed days from submitted corrections referencing that slip, defaulting to zero, as `lwp_days_corrected` to `make_salary_slip`. The mapper leaves preview mode off, so corrected days reach the normal day calculation. A positive correction must equal the submitted employee reversal total across slips with both dates equal to this interval.

**Conditions**

- Selection requires an employee and arrear start.
- Only a positive total requests correction verification.

**Refused when**

- A mismatch reports requested and recorded days for that employee and period.

**Edge cases**

- Payment days of each preview come from the attendance, leave and settings data as they are now, plus the corrected days.
- The preview sum is taken by slip name, while the verification sums all submitted corrections of the employee whose slip has the same start and end dates, without excluding cancelled slips; a correction tied to a cancelled slip with the same dates therefore makes the two differ and refuses the arrear.
- The preview slip is built in memory only and is not saved.
- The mapper requires read permission on the Employee.

**Porting notes**

- Each slip requires an aggregate and a fresh calculation.

**Formula**

corrected days = sum of submitted reversals for that slip

**Evidence** [arrear.py L271–314](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L271-L314) `Arrear.generate_preview_components`; [arrear.py L101–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L101-L112) `Arrear.calculate_salary_structure_arrears`; [arrear.py L118–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L118-L133) `Arrear.get_existing_salary_slips`; [salary_structure.py L349–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L349-L368) `make_salary_slip`; [salary_structure.py L385–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L385-L393) `_make_salary_slip`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L501–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L505) `SalarySlip.get_working_days_details`; [salary_slip.py L581–583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L581-L583) `SalarySlip.get_working_days_details`; [salary_slip.py L2755–2783](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2755-L2783) `verify_lwp_days_corrected`; [salary_slip.py L2757–2773](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2757-L2773) `verify_lwp_days_corrected`; [salary_structure.py L383–385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L383-L385) `_make_salary_slip`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-091"></a>

### H-PAY-SLIP-091 · Repriced totals

`calculation` · trigger `validate` · applies to Arrear · confidence high

For each preview slip the system adds up, per salary component, the amounts of components whose master has `arrear_component` set. In earnings it skips rows linked to an Additional Salary. In deductions it skips those rows and variable tax rows. All qualifying `accrued_benefits` rows are added to accruals. A row without an amount attribute counts as zero. Totals are summed across slips without rounding.

**Conditions**

- Sum preview amounts per component across slips only where the cached master enables arrears.
- Ignore linked additional pay in earnings and deductions and variable tax in deductions.
- Include qualifying accrued benefits separately, defaulting missing amounts to zero.

**Edge cases**

- Other component tables of the preview slip are not compared.
- The arrear flag is read from the cached Salary Component master.

**Formula**

preview total = sum of eligible amounts per category and component

**Evidence** [arrear.py L280–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L280-L281) `Arrear.generate_preview_components.is_arrear_component`; [arrear.py L315–342](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L315-L342) `Arrear.generate_preview_components`

**Tests cited** `TestArrear.test_arrear_calculation`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-092"></a>

### H-PAY-SLIP-092 · Positive arrears only

`calculation` · trigger `validate` · applies to Arrear · confidence high

For every component of the preview, in each of earnings, deductions and accruals, the arrear is the preview total minus the adjusted historical total (zero when absent). Only differences strictly greater than zero are kept. No rounding or tolerance is applied. If nothing remains in any group, validation is refused.

**Conditions**

- For each preview component in each of the three groups, subtract corresponding history or zero.
- Keep strictly positive results only.
- Missing maps behave as empty and historical components absent in the preview contribute nothing.

**Refused when**

- Without any positive difference the user is told there are no arrears.

**Edge cases**

- A reduction in pay never produces a recovery, and a component present only in history is ignored.
- A higher deduction under the new structure becomes a deduction arrear.
- A tiny positive floating-point residue counts as a difference.

**Formula**

difference = preview − adjusted history, retained if positive

**Evidence** [arrear.py L344–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L344-L387) `Arrear.compute_component_differences`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-093"></a>

### H-PAY-SLIP-093 · Replace arrear detail

`state` · trigger `validate` · applies to Arrear · confidence high

Every validation clears `earning_arrears`, `deduction_arrears` and `accrual_arrears` and appends one row per component with a positive difference, holding the component and the total difference. This happens on draft saves and again on submission, so rows edited by hand are replaced by the recalculated values before submission acts on them.

**Conditions**

- The difference calculation found at least one positive difference.

**Edge cases**

- Data that changed after the last draft save (slips, corrections, attendance or structure) changes the submitted amounts.

**Evidence** [arrear.py L389–402](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L389-L402) `Arrear.populate_arrear_tables`; [arrear.py L23–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L23-L27) `Arrear.validate`; [document.py L1755–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1755-L1757) `Document.run_before_save_methods`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-094"></a>

### H-PAY-SLIP-094 · Submission gate

`validation` · trigger `on_submit` · applies to Arrear · confidence high

Require at least one earning, deduction or accrual row before creating additional pay followed by benefit entries.

**Conditions**

- Require at least one earning, deduction or accrual row before creating additional pay followed by benefit entries.

**Refused when**

- An empty breakdown prevents submission because there is nothing to process.

**Evidence** [arrear.py L29–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L29-L32) `Arrear.on_submit`; [arrear.py L404–407](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L404-L407) `Arrear.validate_arrear_details`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-095"></a>

### H-PAY-SLIP-095 · Schedule arrear pay

`automation` · trigger `on_submit` · applies to Arrear · confidence high

On submission, after the empty-table check, each earning arrear row and then each deduction arrear row becomes its own Additional Salary, inserted and submitted at once. A row with no component or a zero amount is skipped. The new record copies the employee, company, `payroll_date`, component, currency and amount, references the Arrear (`ref_doctype`, `ref_docname`) and has `overwrite_salary_structure_amount` set to 0, so it adds to the structure amount.

**Conditions**

- Process earnings then deductions, skipping missing components or falsy amounts.

**Edge cases**

- Each new record passes through the ordinary Additional Salary validations; if one is refused, the Arrear submission fails.
- Cancelling the Arrear is refused while these records stay submitted (see [H-PAY-SLIP-387](/kb/rules/h-pay-slip-4/#h-pay-slip-387)).

**Evidence** [arrear.py L409–429](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L409-L429) `Arrear.create_additional_salary`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-096"></a>

### H-PAY-SLIP-096 · Accrue retroactive benefits

`posting` · trigger `on_submit, on_cancel` · applies to Arrear · confidence high

On submission of an Arrear, each accrual row with a component and a nonzero amount is inserted into the Employee Benefit Ledger as an Accrual. The entry carries the employee and employee name, company, payroll period, component, amount, the component’s `is_flexible_benefit` value, the Arrear as reference and a fixed remark saying it comes from arrears. No salary slip is recorded on it. When the Arrear is cancelled, ledger rows whose `reference_document` equals the Arrear name are deleted. The row is inserted without bypassing permissions, and the shipped Employee Benefit Ledger definition grants `create` to no role, so by code reading only the user Administrator passes the insert unless the site adds a custom permission. No posting date is supplied, so `posting_date` takes the definition's default, Today.

**Conditions**

- For each accrual with component and nonzero amount insert an Accrual in Employee Benefit Ledger with employee identity, company, period, component, master flexible flag and Arrear reference.
- Cancellation deletes ledger rows matching `reference_document` by name alone.

**Refused when**

- The ledger rejects components other than earnings.
- The submitting user lacks `create` permission on Employee Benefit Ledger: the insert raises a permission error and the submission fails.

**Edge cases**

- The delete is not limited by reference type.
- A cancellation that is later refused because of linked submitted records is rolled back with this delete.

**Porting notes**

- The cancel handler deletes ledger rows by reference name without a reference type constraint. It does not explicitly cancel generated Additional Salary records.

**Open questions**

- Whether real sites grant `create` on Employee Benefit Ledger through custom permissions; this was established by reading code, not by running it.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | No account is specified. | Employee benefit accrual increases. | Use the row amount without conversion. | Delete entries by reference name. |

**Evidence** [arrear.py L431–455](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L431-L455) `Arrear.create_benefit_ledger_entry`; [arrear.py L34–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.py#L34-L35) `Arrear.on_cancel`; [employee_benefit_ledger.py L11–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L11-L18) `EmployeeBenefitLedger.validate`; [employee_benefit_ledger.py L76–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L76-L81) `delete_employee_benefit_ledger_entry`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`; [document.py L725–730](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L725-L730) `Document.insert`; [permissions.py L105–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L105-L110) `has_permission`; [employee_benefit_ledger.json L148–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L148-L190) `<module>`; [employee_benefit_ledger.json L57–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L57-L61) `<module>`

**Tests cited** `TestArrear.test_arrear_calculation`

---

<a id="h-pay-slip-097"></a>

### H-PAY-SLIP-097 · Arrear form

`defaulting` · trigger `client` · applies to Arrear · confidence high

When company is present restrict employee, period and structure to it. Selecting an employee requests currency and company and applies available results. Removing the employee clears company.

**Conditions**

- When company is present restrict employee, period and structure to it.

**Steps**

1. When company is present restrict employee, period and structure to it.
2. Selecting an employee requests currency and company and applies available results.
3. Removing the employee clears company.

**Evidence** [arrear.js L4–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/arrear/arrear.js#L4-L47) `<module>`

---

<a id="h-pay-slip-098"></a>

### H-PAY-SLIP-098 · Positive correction

`validation` · trigger `validate` · applies to Payroll Correction · confidence high

Reject nonpositive reversal days before checking the balance and rebuilding the component breakdown.

**Conditions**

- Reject nonpositive reversal days before checking the balance and rebuilding the component breakdown.

**Refused when**

- Zero or negative days require a positive reversal.

**Evidence** [payroll_correction.py L17–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L17-L21) `PayrollCorrection.validate`

---

<a id="h-pay-slip-099"></a>

### H-PAY-SLIP-099 · Reversal capacity

`calculation` · trigger `validate` · applies to Payroll Correction · confidence high

When both `days_to_reverse` and `salary_slip_reference` are set, the correction copies the slip’s total working days to `working_days` and its payment days to `payment_days`, and sets `lwp_days` to the difference, floored at zero. It sums `days_to_reverse` of the other submitted corrections with the same payroll period, salary slip and employee. That sum plus the requested days must not exceed `lwp_days`; equality is allowed.

**Conditions**

- With reversal days and slip reference, copy working and payment days and floor their difference at zero for unpaid days.
- Sum reversal days on other submitted corrections for the same period, slip and employee.

**Refused when**

- If the requested days exceed capacity, report total unpaid and previously reversed days.

**Edge cases**

- The figure `lwp_days` is every non-paid day of the slip, not only leave without pay.
- This step does not check that the slip is submitted or belongs to the employee, company or payroll period.
- Draft corrections do not use up capacity.
- Fractional days are compared without rounding.

**Formula**

available = max(working days − payment days, 0) − prior reversals

**Evidence** [payroll_correction.py L28–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L28-L51) `PayrollCorrection.validate_days`

**Tests cited** `TestPayrollCorrection.test_payroll_correction`

---

<a id="h-pay-slip-101"></a>

### H-PAY-SLIP-101 · Month choices

`integration` · trigger `api:hrms.payroll.doctype.payroll_correction.payroll_correction.PayrollCorrection.fetch_salary_slip_details; client` · applies to Payroll Correction · confidence high

When the form is refreshed or the employee or payroll period changes, the correction can fetch the slips that have unpaid leave. Without employee, payroll period and company it returns empty month and detail lists. Otherwise it reads submitted salary slips of the employee and company whose `current_payroll_period` is this period and whose `leave_without_pay` is greater than zero. With no match it shows a message and returns nothing. Otherwise it returns the distinct start-month names, sorted alphabetically, and one detail per slip with the slip reference, month name, `working_days`, `payment_days` and start date.

**Conditions**

- The call is made on the Payroll Correction document.

**Edge cases**

- The query does not select absent days or leave without pay, so those two values in each detail are empty.
- No order is requested, so details come in the framework default order.
- Two slips starting in the same month share one month name; the form then takes the first matching detail.

**Evidence** [payroll_correction.py L57–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L57-L109) `PayrollCorrection.fetch_salary_slip_details`; [payroll_correction.js L4–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.js#L4-L27) `<module>`; [payroll_correction.js L47–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.js#L47-L50) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-102"></a>

### H-PAY-SLIP-102 · Rebuild component basis

`defaulting` · trigger `validate` · applies to Payroll Correction, Payroll Correction Child · confidence high

Payroll Correction loads the referenced slip and takes the first truthy precision from gross pay, System Settings currency precision and 2. Numeric zero therefore falls through. The explicit missing-slip check follows precision resolution. The correction clears the earning, deduction and accrual tables. It indexes earnings then deductions without an Additional Salary link by component using the default amount or zero, then indexes accrued benefits using their actual amount or zero and marks them as accruals. Each later occurrence replaces the entire basis and destination for that component.

**Conditions**

- Only unlinked pay rows qualify, whereas all accrued benefits enter the map.

**Steps**

1. Resolve precision on the referenced slip before its explicit existence check.
2. Clear the three tables and index unlinked earnings followed by deductions.
3. Replace matching entries with accrued benefit amounts and their destination.

**Settings**

- System Settings `currency_precision` supplies the fallback if gross pay precision is falsy.

**Refused when**

- A falsy slip is reported missing if execution reaches that check.

**Evidence** [payroll_correction.py L111–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L111-L142) `PayrollCorrection.populate_breakup_table`

**Tests cited** `TestPayrollCorrection.test_payroll_correction`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-slip-103"></a>

### H-PAY-SLIP-103 · Eligible correction components

`validation` · trigger `validate` · applies to Payroll Correction, Payroll Correction Child · confidence high

For a nonempty component map, Payroll Correction requests only matching, enabled Salary Components marked for arrears with variable tax disabled. The list query respects the caller’s access, so hidden components cannot enter the breakdown. An empty map or a successful lookup with no matches produces an advisory and leaves the cleared tables empty.

**Conditions**

- The query runs only for a populated map and applies list permissions.

**Refused when**

- If the caller lacks read and select roles and has no shared records, the query reports insufficient access.

**Evidence** [payroll_correction.py L144–164](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L144-L164) `PayrollCorrection.populate_breakup_table`; [payroll_correction.py L123–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L123-L125) `PayrollCorrection.populate_breakup_table`; [database.py L850–851](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L850-L851) `Database.get_list`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L40–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L40-L40) `DatabaseQuery.execute`; [qb_query.py L195–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L195-L213) `DatabaseQuery.execute`; [query.py L1684–1699](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1684-L1699) `Engine.add_permission_conditions`; [query.py L1718–1740](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1740) `Engine.get_permission_conditions`

---

<a id="h-pay-slip-104"></a>

### H-PAY-SLIP-104 · Correction value

`calculation` · trigger `validate` · applies to Payroll Correction, Payroll Correction Child · confidence high

For each qualifying component divide its stored basis by payment days for accruals or total working days otherwise. The lookup fallback is one. Float-convert the quotient and its product with reversal days, then append the product rounded at slip gross precision, falling back to system currency precision then 2.

**Conditions**

- For each qualifying component divide its stored basis by payment days for accruals or total working days otherwise.
- Float-convert the quotient and its product with reversal days, then append the product rounded at slip gross precision, falling back to system currency precision then 2.

**Steps**

1. For each qualifying component divide its stored basis by payment days for accruals or total working days otherwise.
2. The lookup fallback is one.
3. Float-convert the quotient and its product with reversal days, then append the product rounded at slip gross precision, falling back to system currency precision then 2.

**Settings**

- System Settings `currency_precision` supplies fallback precision.

**Refused when**

- A falsy divisor blocks the calculation and identifies the component, slip and missing day basis.

**Edge cases**

- A row is appended even when the computed amount is zero.
- For earnings and deductions the basis is the row’s default amount, not the amount actually paid.
- Neither the quotient nor the product is rounded before the final rounding.

**Formula**

arrear = round(basis ÷ applicable days × days to reverse, precision)

**Evidence** [payroll_correction.py L115–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L115-L119) `PayrollCorrection.populate_breakup_table`; [payroll_correction.py L166–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L166-L193) `PayrollCorrection.populate_breakup_table`

**Tests cited** `TestPayrollCorrection.test_payroll_correction`, `TestPayrollCorrection.test_payroll_correction_with_zero_payment_days`

---

<a id="h-pay-slip-105"></a>

### H-PAY-SLIP-105 · Require correction rows

`validation` · trigger `on_submit` · applies to Payroll Correction, Payroll Correction Child · confidence high

On submission, before creating the Additional Salary records (rule [H-PAY-SLIP-106](/kb/rules/h-pay-slip-1/#h-pay-slip-106)) and then the benefit ledger entries (rule [H-PAY-SLIP-107](/kb/rules/h-pay-slip-1/#h-pay-slip-107)), the correction checks all three arrear tables and refuses when all are empty. Any populated table suffices.

**Conditions**

- Before scheduling pay then recording benefits on submission, check all three arrear tables.
- Any populated table suffices.

**Refused when**

- Without a single row the correction has no breakdown to submit.

**Edge cases**

- Submission runs validation first, so the tables tested are the ones just rebuilt from the salary slip.

**Evidence** [payroll_correction.py L23–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L23-L26) `PayrollCorrection.on_submit`; [payroll_correction.py L195–198](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L195-L198) `PayrollCorrection.validate_arrear_details`; [document.py L1755–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1755-L1757) `Document.run_before_save_methods`; [payroll_correction.py L17–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L17-L21) `PayrollCorrection.validate`

---

<a id="h-pay-slip-106"></a>

### H-PAY-SLIP-106 · Schedule correction

`automation` · trigger `on_submit` · applies to Payroll Correction, Payroll Correction Child · confidence high

On submission of a Payroll Correction, every earning arrear row and then every deduction arrear row is inserted and submitted as its own Additional Salary. It copies the employee, company, `payroll_date`, component, currency and amount, references the correction and does not overwrite the structure amount. Rows are not skipped for a zero amount.

**Conditions**

- For every earning then deduction row insert and submit an additive Additional Salary with employee, company, payroll date, component, currency, amount and correction reference.
- There is no local zero skip.

**Edge cases**

- The currency of the correction is fetched from the company default currency, not from the employee’s salary currency.
- Each new record passes through the ordinary Additional Salary validations; a refusal fails the submission.
- Cancelling the correction is refused while these records stay submitted (see [H-PAY-SLIP-387](/kb/rules/h-pay-slip-4/#h-pay-slip-387)).

**Evidence** [payroll_correction.py L200–217](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L200-L217) `PayrollCorrection.create_additional_salary`; [payroll_correction.json L78–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.json#L78-L84) `<module>`

**Tests cited** `TestPayrollCorrection.test_payroll_correction`

---

<a id="h-pay-slip-107"></a>

### H-PAY-SLIP-107 · Correct benefit balance

`posting` · trigger `on_submit, on_cancel` · applies to Payroll Correction, Payroll Correction Child · confidence high

On submission of a Payroll Correction, each accrual row with a component and a nonzero amount is inserted into the Employee Benefit Ledger as an Accrual, with employee and employee name, company, payroll period, component, amount, the component’s `is_flexible_benefit` value, the original salary slip, the correction as reference and a fixed remark. On cancellation the ledger rows whose `reference_document` equals the correction name are deleted. The row is inserted without bypassing permissions, and the shipped Employee Benefit Ledger definition grants `create` to no role, so by code reading only the user Administrator passes the insert unless the site adds a custom permission. No posting date is supplied, so `posting_date` takes the definition's default, Today.

**Conditions**

- For accrual rows with a component and nonzero amount insert an Employee Benefit Ledger Accrual with employee identity, company, period, component, flexible flag, original slip and correction reference.
- Cancellation deletes rows by `reference_document` alone.

**Refused when**

- Only earnings are accepted by the ledger.
- The submitting user lacks `create` permission on Employee Benefit Ledger: the insert raises a permission error and the submission fails.

**Edge cases**

- The delete is not limited by reference type.
- A cancellation that is later refused because of linked submitted records is rolled back with this delete.

**Porting notes**

- The cancel handler deletes ledger rows by reference name without a reference type constraint. It does not explicitly cancel generated Additional Salary records.

**Open questions**

- Whether real sites grant `create` on Employee Benefit Ledger through custom permissions; this was established by reading code, not by running it.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | No account is specified. | Employee benefit accrual increases. | Use the component amount unchanged. | Delete by correction name. |

**Evidence** [payroll_correction.py L219–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L219-L244) `PayrollCorrection.create_benefit_ledger_entry`; [payroll_correction.py L53–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.py#L53-L54) `PayrollCorrection.on_cancel`; [employee_benefit_ledger.py L11–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L11-L18) `EmployeeBenefitLedger.validate`; [employee_benefit_ledger.py L76–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L76-L81) `delete_employee_benefit_ledger_entry`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`; [document.py L725–730](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L725-L730) `Document.insert`; [permissions.py L105–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L105-L110) `has_permission`; [employee_benefit_ledger.json L148–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L148-L190) `<module>`; [employee_benefit_ledger.json L57–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L57-L61) `<module>`

**Tests cited** `TestPayrollCorrection.test_payroll_correction`

---

<a id="h-pay-slip-108"></a>

### H-PAY-SLIP-108 · Reversal month list

`defaulting` · trigger `client` · applies to Payroll Correction · confidence high

On refresh, employee or period change clear month, slip and day figures if employee, company or period is missing. Otherwise cache returned details and prefix months with a blank option. No response clears options and cached rows.

**Conditions**

- On refresh, employee or period change clear month, slip and day figures if employee, company or period is missing.
- Otherwise cache returned details and prefix months with a blank option.

**Steps**

1. On refresh, employee or period change clear month, slip and day figures if employee, company or period is missing.
2. Otherwise cache returned details and prefix months with a blank option.
3. No response clears options and cached rows.

**Edge cases**

- A change of `company` alone does not reload the list; only refresh and changes of `employee` or `payroll_period` do.
- Clearing for missing inputs does not touch `days_to_reverse`.

**Evidence** [payroll_correction.js L4–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.js#L4-L45) `<module>`; [payroll_correction.js L62–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.js#L62-L64) `<module>`

---

<a id="h-pay-slip-109"></a>

### H-PAY-SLIP-109 · Select correction slip

`defaulting` · trigger `client` · applies to Payroll Correction · confidence high

On month change take the first matching month, copying reference and day counts and computing unpaid days as working less paid floored at zero. No match leaves these fields unchanged. Reset a nonzero reversal to zero on drafts regardless of match.

**Conditions**

- On month change take the first matching month, copying reference and day counts and computing unpaid days as working less paid floored at zero.
- Reset a nonzero reversal to zero on drafts regardless of match.

**Steps**

1. On month change take the first matching month, copying reference and day counts and computing unpaid days as working less paid floored at zero.
2. No match leaves these fields unchanged.
3. Reset a nonzero reversal to zero on drafts regardless of match.

**Edge cases**

- The unpaid day count shown (`lwp_days`) is derived in the browser from working days less payment days.

**Evidence** [payroll_correction.js L47–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_correction/payroll_correction.js#L47-L65) `<module>`

---

<a id="h-pay-slip-110"></a>

### H-PAY-SLIP-110 · Normalize expressions

`defaulting` · trigger `called-by:SalaryStructure.sanitize_condition_and_formula_fields, called-by:SalaryComponent.before_validate, called-by:SalaryStructureAssignment._evaluate_component_table, called-by:Appraisal.calculate_final_score` · applies to Salary Component, Salary Structure · confidence high

The expression normalizer returns no value for falsy input. Otherwise it trims outside whitespace, splits at line boundaries and joins the pieces with one space, keeping indentation inside the text. It is applied to component and structure expressions before saving, again when an assignment evaluates structure rows, and to appraisal formulas.

**Conditions**

- Falsy input, including an empty string, yields no value.

**Steps**

1. Trim the whole string.
2. Split it into lines.
3. Join the lines with single spaces.

**Edge cases**

- Text made only of whitespace passes the falsy check, is trimmed and comes back as an empty string rather than no value.
- The assignment evaluator flattens expressions in memory only, so it does not depend on the stored text already being a single line.

**Evidence** [utils.py L23–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L23-L45) `sanitize_expression`; [salary_structure_assignment.py L485–488](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L485-L488) `SalaryStructureAssignment._evaluate_component_table`; [appraisal.py L205–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/appraisal/appraisal.py#L205-L205) `Appraisal.calculate_final_score`; [salary_component.py L15–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L15-L17) `SalaryComponent.before_validate`

**Tests cited** `TestSalaryStructure.test_whitespaces_in_formula_conditions_fields`

---

<a id="h-pay-slip-111"></a>

### H-PAY-SLIP-111 · Component groups and expression functions

`data-model` · trigger `called-by:SalaryStructureAssignment._evaluate_component_table` · applies to Salary Structure Assignment, Salary Slip · confidence high

Map Earning, Deduction and Employer Contribution in that order to earnings, deductions and `employer_contributions`. Expose integer conversion including long, floating conversion, ordinary round and framework rounded, date construction, getdate, `get_first_day`, `get_last_day`, ceiling, floor, minimum and maximum to component expressions.

**Evidence** [utils.py L48–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L71) `<module>`

---

<a id="h-pay-slip-112"></a>

### H-PAY-SLIP-112 · Abbreviation seeds

`defaulting` · trigger `called-by:get_component_eval_context` · applies to Salary Structure Assignment, Salary Slip · confidence high

Cache a map of all component abbreviations initialized to zero under `salary_component_values`. On a cache miss read all components without filtering disabled records.

**Conditions**

- Cache a map of all component abbreviations initialized to zero under `salary_component_values`.
- On a cache miss read all components without filtering disabled records.

**Steps**

1. Cache a map of all component abbreviations initialized to zero under `salary_component_values`.
2. On a cache miss read all components without filtering disabled records.

**Edge cases**

- Saving or otherwise clearing the cache of a Salary Component deletes this cached map, so the next evaluation rebuilds it; writes that bypass that controller leave the map stale.

**Evidence** [utils.py L74–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L74-L86) `get_component_abbr_map`; [utils.py L83–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L83-L84) `get_component_abbr_map._fetch_component_values`; [salary_component.py L31–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_component/salary_component.py#L31-L40) `SalaryComponent.clear_cache`

---

<a id="h-pay-slip-113"></a>

### H-PAY-SLIP-113 · Slip field seeds

`defaulting` · trigger `called-by:get_component_eval_context` · applies to Salary Slip · confidence high

Start with new Salary Slip defaults. For every numeric metadata field whose default is null seed zero, preserving existing values including custom defaults.

**Conditions**

- Start with new Salary Slip defaults.
- For every numeric metadata field whose default is null seed zero, preserving existing values including custom defaults.

**Steps**

1. Start with new Salary Slip defaults.
2. For every numeric metadata field whose default is null seed zero, preserving existing values including custom defaults.

**Evidence** [utils.py L89–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L89-L96) `get_salary_slip_field_defaults`

**Tests cited** `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_uncovered_slip_fields`, `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_salary_slip_custom_field`, `TestSalaryStructureAssignment.test_get_evaluated_components_uses_declared_field_defaults`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-114"></a>

### H-PAY-SLIP-114 · Evaluation precedence

`defaulting` · trigger `called-by:SalarySlip.get_data_for_eval, called-by:SalaryStructureAssignment._get_component_eval_context` · applies to Salary Structure Assignment, Salary Slip · confidence high

The shared formula context is built for both salary slip evaluation and assignment evaluation. It layers, in order, a zero value for every component abbreviation, the defaults of a new Salary Slip with unset numeric fields as zero, then the assignment data. If an employee is supplied, its full dictionary is applied last, taken from the passed document or from a cached lookup by name. Each caller then adds its own period values on top.

**Conditions**

- Employee values are applied only when an employee is supplied.

**Steps**

1. Seed component abbreviations.
2. Overlay salary slip field defaults.
3. Overlay assignment data.
4. Overlay employee data.

**Edge cases**

- On a name collision the employee value replaces the assignment value.
- The assignment preview passes its own document dictionary as the assignment data and then sets cycle dates and day counts.

**Evidence** [utils.py L99–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L99-L115) `get_component_eval_context`; [salary_structure_assignment.py L438–439](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L438-L439) `SalaryStructureAssignment._get_component_eval_context`; [salary_structure_assignment.py L352–357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L357) `SalaryStructureAssignment._evaluate_all_components`; [salary_structure_assignment.py L448–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L448-L456) `SalaryStructureAssignment._get_component_eval_context`; [salary_slip.py L1386–1386](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1386-L1386) `SalarySlip.get_data_for_eval`

**Tests cited** `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_salary_slip_fields`, `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_uncovered_slip_fields`, `TestSalaryStructureAssignment.test_get_evaluated_components_resolves_salary_slip_custom_field`, `TestSalaryStructureAssignment.test_get_evaluated_components_uses_declared_field_defaults`

**Audit** round 2 (before the re-read): incomplete

---

<a id="h-pay-slip-115"></a>

### H-PAY-SLIP-115 · Forbidden expression substrings

`validation` · trigger `called-by:_safe_eval` · applies to Salary Slip · confidence high

Reject double underscores and any occurrence of `gi_frame`, `gi_code`, `gi_yieldfrom`, `cr_frame`, `cr_code`, `cr_origin`, `cr_await`, `ag_code`, `ag_frame`, `tb_frame`, `tb_next`, `format_map`, `f_back`, `f_builtins`, `f_code`, `f_globals`, `f_locals` or `f_trace`. Exempt format from this substring pass.

**Conditions**

- Reject double underscores and any occurrence of `gi_frame`, `gi_code`, `gi_yieldfrom`, `cr_frame`, `cr_code`, `cr_origin`, `cr_await`, `ag_code`, `ag_frame`, `tb_frame`, `tb_next`, `format_map`, `f_back`, `f_builtins`, `f_code`, `f_globals`, `f_locals` or `f_trace`.
- Test each forbidden substring even inside other text.

**Refused when**

- A match raises a syntax error identifying the expression and forbidden text.

**Evidence** [utils.py L118–127](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L118-L127) `_check_attributes`; [safe_exec.py L923–949](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L923-L949) `<module>`

**Tests cited** `TestSalarySlipSafeEval.test_safe_eval_for_salary_slip`

---

<a id="h-pay-slip-116"></a>

### H-PAY-SLIP-116 · Expression syntax restrictions

`validation` · trigger `called-by:_safe_eval` · applies to Salary Slip · confidence high

Parse as one expression. Inspect all nodes, prohibiting assignment expressions and lambdas. For attribute access reject exact membership in `UNSAFE_ATTRIBUTES` including format even though that word may occur inside ordinary text.

**Conditions**

- For attribute access reject exact membership in `UNSAFE_ATTRIBUTES` including format even though that word may occur inside ordinary text.

**Refused when**

- A blocked node produces a syntax error identifying its location.
- A forbidden attribute produces a syntax error identifying the expression and attribute.

**Evidence** [utils.py L129–136](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L129-L136) `_check_attributes`; [safe_exec.py L923–949](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/safe_exec.py#L923-L949) `<module>`

**Tests cited** `TestSalarySlipSafeEval.test_safe_eval_for_salary_slip`

---

<a id="h-pay-slip-117"></a>

### H-PAY-SLIP-117 · Evaluate trusted expressions

`integration` · trigger `called-by:SalarySlip.eval_condition_and_formula, called-by:SalaryStructureAssignment._evaluate_component_table` · applies to Salary Slip, Salary Structure Assignment · confidence high

Apply Unicode NFKC normalization before checking attributes. Use the given globals or an empty map, overwrite builtins with an empty map and inject int, float, long as integer conversion and round. Evaluate with the supplied locals.

**Conditions**

- Apply Unicode NFKC normalization before checking attributes.
- Use the given globals or an empty map, overwrite builtins with an empty map and inject int, float, long as integer conversion and round.
- Evaluate with the supplied locals.

**Steps**

1. Apply Unicode NFKC normalization before checking attributes.
2. Use the given globals or an empty map, overwrite builtins with an empty map and inject int, float, long as integer conversion and round.
3. Evaluate with the supplied locals.
4. Salary slips and assignments pass a copy of the component helpers as globals: `int`, `float`, `long`, `round`, `rounded`, `date`, `getdate`, `get_first_day`, `get_last_day`, `ceil`, `floor`, `min` and `max`.

**Porting notes**

- This denylist assumes trusted formula authors. A nonempty caller globals map is mutated.

**Evidence** [utils.py L139–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L139-L158) `_safe_eval`; [salary_structure_assignment.py L492–498](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L492-L498) `SalaryStructureAssignment._evaluate_component_table`; [utils.py L57–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L57-L72) `<module>`; [salary_slip.py L81–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L81-L81) `SalarySlip.__init__`

**Tests cited** `TestSalarySlipSafeEval.test_safe_eval_for_salary_slip`

---

<a id="h-pay-slip-118"></a>

### H-PAY-SLIP-118 · Explain evaluation failures

`validation` · trigger `called-by:SalarySlip.eval_condition_and_formula, called-by:SalaryStructureAssignment._evaluate_component_table` · applies to Salary Slip, Salary Structure Assignment · confidence high

When invoked for a failed row, construct a diagnostic with parent type and link, row index, error and optional hint defaulting to empty text.

**Conditions**

- When invoked for a failed row, construct a diagnostic with parent type and link, row index, error and optional hint defaulting to empty text.

**Refused when**

- The calculation stops with the supplied title and row diagnostic.

**Evidence** [utils.py L161–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L161-L178) `throw_error_message`; [salary_structure_assignment.py L502–523](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L502-L523) `SalaryStructureAssignment._evaluate_component_table`

---

<a id="h-pay-slip-119"></a>

### H-PAY-SLIP-119 · Probe base pay

`calculation` · trigger `called-by:EmployeePromotion.solve_revised_base, called-by:_resolve_base_for_target` · applies to Salary Structure Assignment · confidence high

Employee Promotion passes its revised cost and a new assignment to the base solver. A Job Offer using target cost calls it for a positive target unless an existing nonzero base already achieves the target within tolerance. The solver returns two zeros for a nonpositive float target. For a positive target, divide by annual periods from cached structure frequency, using Monthly 12, Fortnightly 26, Bimonthly 24, Weekly 52, Daily 365 and otherwise 12. Evaluate half that scale and then the full scale, each time setting the assignment base rounded to 2 places, recalculating gross and cost and reading cost as a float. If cost rises, try the linear candidate first and bisect if it fails, using default tolerance 0.01.

**Conditions**

- The solver probes only positive targets.
- The linear attempt comes first only when the second cost exceeds the first.

**Edge cases**

- The solver works on the assignment object it is given and overwrites its base, annual gross and cost with each probe, so callers must treat that object as scratch.

**Formula**

scale = target ÷ periods

**Evidence** [utils.py L181–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L181-L210) `solve_base_for_ctc`; [utils.py L198–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L198-L201) `solve_base_for_ctc.ctc_at`; [job_offer.py L309–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L309-L315) `compute_compensation`; [job_offer.py L339–348](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L339-L348) `_resolve_base_for_target`; [employee_promotion.py L84–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L84-L85) `EmployeePromotion.solve_revised_base`; [salary_structure_assignment.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L39-L45) `<module>`; [salary_structure_assignment.py L342–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L342-L350) `SalaryStructureAssignment.calculate_ctc_and_gross`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-slip-120"></a>

### H-PAY-SLIP-120 · Flat or declining probes

`calculation` · trigger `called-by:EmployeePromotion.solve_revised_base, called-by:_resolve_base_for_target` · applies to Salary Structure Assignment · confidence high

For a positive target with full-scale cost at or below half-scale cost, the solver first bisects. If achieved cost differs from the initial full-scale cost by at most the tolerance, it returns the initial half-scale base rounded to 2 places and its recalculated cost. Otherwise it tries linear interpolation from half the bisected base and the bisected base. If that fails, it evaluates the bisected base again and returns that pair.

**Conditions**

- The second probe cost must be no greater than the first.
- The tolerance defaults to 0.01.

**Formula**

flat test = absolute difference between achieved and high cost ≤ tolerance

**Evidence** [utils.py L212–218](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L212-L218) `solve_base_for_ctc`; [utils.py L181–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L181-L184) `<module>`; [utils.py L187–211](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L187-L211) `solve_base_for_ctc`; [job_offer.py L309–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L309-L315) `compute_compensation`; [job_offer.py L339–348](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L339-L348) `_resolve_base_for_target`; [employee_promotion.py L84–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L84-L85) `EmployeePromotion.solve_revised_base`

---

<a id="h-pay-slip-121"></a>

### H-PAY-SLIP-121 · Linear base candidate

`calculation` · trigger `called-by:solve_base_for_ctc` · applies to Salary Structure Assignment · confidence high

Divide cost change by base change and decline a nonpositive slope. Round the projected base to 2 places, reject negative candidates and accept the evaluated pair only within inclusive absolute target tolerance.

**Conditions**

- Round the projected base to 2 places, reject negative candidates and accept the evaluated pair only within inclusive absolute target tolerance.

**Steps**

1. Divide cost change by base change and decline a nonpositive slope.
2. Round the projected base to 2 places, reject negative candidates and accept the evaluated pair only within inclusive absolute target tolerance.

**Formula**

candidate = round(lower base + (target − lower cost) ÷ slope, 2)

**Evidence** [utils.py L221–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L221-L233) `_solve_on_line`; [utils.py L181–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L181-L184) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---
