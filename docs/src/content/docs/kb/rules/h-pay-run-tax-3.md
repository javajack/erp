---
title: "H-PAY-RUN-TAX: rules 241 to 360"
description: "Rule catalogue for Payroll runs, income tax, benefits, gratuity and payroll reports, part 3 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 6 for [Payroll runs, income tax, benefits, gratuity and payroll reports](/kb/payroll/h-pay-run-tax/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-run-tax-241"></a>

### H-PAY-RUN-TAX-241 · Bulk Salary Structure Assignment · department

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `department` is optional. It refers to `Department`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L74–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L74-L79) `<module>`

---

<a id="h-pay-run-tax-242"></a>

### H-PAY-RUN-TAX-242 · Bulk Salary Structure Assignment · designation

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `designation` is optional. It refers to `Designation`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L84–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L84-L89) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-243"></a>

### H-PAY-RUN-TAX-243 · Bulk Salary Structure Assignment · company

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `company` is required. It refers to `Company`. Fetch its value from `salary_structure.company`. It is read only.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L111–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L111-L119) `<module>`

---

<a id="h-pay-run-tax-244"></a>

### H-PAY-RUN-TAX-244 · Bulk Salary Structure Assignment · employment type

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `employment_type` is optional. It refers to `Employment Type`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L120–125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L120-L125) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-245"></a>

### H-PAY-RUN-TAX-245 · Bulk Salary Structure Assignment · grade

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `grade` is optional. It refers to `Employee Grade`.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L126–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L126-L131) `<module>`

---

<a id="h-pay-run-tax-246"></a>

### H-PAY-RUN-TAX-246 · Bulk Salary Structure Assignment · currency

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

On Bulk Salary Structure Assignment, the link field `currency` is optional. It refers to `Currency`. Fetch its value from `salary_structure.currency`. Show it when `salary_structure` is set. It is read only.

**Conditions**

- The display condition is met when `salary_structure` is set.

**Evidence** [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`; [bulk_salary_structure_assignment.json L138–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L138-L146) `<module>`

---

<a id="h-pay-run-tax-247"></a>

### H-PAY-RUN-TAX-247 · Employee Benefit Application lifecycle

`naming` · trigger `metadata` · applies to Employee Benefit Application · confidence high

Employee Benefit Application is a submittable document. The default naming expression is `HR-BEN-APP-.YY.-.MM.-.#####`. The definition enables import. The definition enables renaming. The definition enables change tracking. During normal insertion naming follows the before-insert event. A retained import name, an amendment name, a document naming rule or the controller can supply the name before the expression is used. Quick entry is enabled. The row layout is dynamic.

**Conditions**

- Use the expression only when no earlier step has assigned a name.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L1–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L1-L32) `<module>`; [employee_benefit_application.json L152–232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L152-L232) `<module>`; [document.py L730–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L734) `Document.insert`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L193) `set_new_name`

---

<a id="h-pay-run-tax-248"></a>

### H-PAY-RUN-TAX-248 · Employee Benefit Application roles

`permission` · trigger `permission` · applies to Employee Benefit Application · confidence high

The Employee Benefit Application definition grants System Manager, HR Manager and HR User these rights at the base permission level. They may amend, cancel, create, delete, email, export, print, read, report, share, submit and write. The Employee Benefit Application definition grants Employee these rights at the base permission level. They may create, delete, email, export, print, read, report, share and write.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L165–232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L165-L232) `<module>`

---

<a id="h-pay-run-tax-249"></a>

### H-PAY-RUN-TAX-249 · Employee Benefit Application · employee

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the link field `employee` is required. It refers to `Employee`.

**Refused when**

- The document requires a value for `employee` and rejects a missing value.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L33–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L33-L40) `<module>`

---

<a id="h-pay-run-tax-250"></a>

### H-PAY-RUN-TAX-250 · Employee Benefit Application · employee name

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L41–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L41-L47) `<module>`

---

<a id="h-pay-run-tax-251"></a>

### H-PAY-RUN-TAX-251 · Employee Benefit Application · max benefits

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the currency field `max_benefits` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L48–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L48-L54) `<module>`

---

<a id="h-pay-run-tax-252"></a>

### H-PAY-RUN-TAX-252 · Employee Benefit Application · remaining benefit

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the currency field `remaining_benefit` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L55–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L55-L61) `<module>`

---

<a id="h-pay-run-tax-253"></a>

### H-PAY-RUN-TAX-253 · Employee Benefit Application · date

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the date field `date` is required. Its default is `Today`.

**Refused when**

- The document requires a value for `date` and rejects a missing value.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L66–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L66-L72) `<module>`

---

<a id="h-pay-run-tax-254"></a>

### H-PAY-RUN-TAX-254 · Employee Benefit Application · payroll period

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the link field `payroll_period` is required. It refers to `Payroll Period`.

**Refused when**

- The document requires a value for `payroll_period` and rejects a missing value.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L73–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L73-L80) `<module>`

---

<a id="h-pay-run-tax-255"></a>

### H-PAY-RUN-TAX-255 · Employee Benefit Application · department

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the link field `department` is optional. It refers to `Department`. Fetch its value from `employee.department`. It is read only.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L81–88](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L81-L88) `<module>`

---

<a id="h-pay-run-tax-256"></a>

### H-PAY-RUN-TAX-256 · Employee Benefit Application · amended from

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the link field `amended_from` is optional. It refers to `Employee Benefit Application`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L89–97](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L89-L97) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-257"></a>

### H-PAY-RUN-TAX-257 · Employee Benefit Application · employee benefits

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the table field `employee_benefits` is required. It refers to `Employee Benefit Application Detail`.

**Refused when**

- The document requires a value for `employee_benefits` and rejects a missing value.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L103–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L103-L109) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-258"></a>

### H-PAY-RUN-TAX-258 · Employee Benefit Application · total amount

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the currency field `total_amount` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L115–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L115-L121) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-259"></a>

### H-PAY-RUN-TAX-259 · Employee Benefit Application · currency

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the link field `currency` is required. It refers to `Currency`. Show it when `docstatus` equals 1 or `employee` is set. It is read only.

**Conditions**

- The display condition is met when `docstatus` equals 1 or `employee` is set.

**Refused when**

- The document requires a value for `currency` and rejects a missing value.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L122–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L122-L130) `<module>`

---

<a id="h-pay-run-tax-260"></a>

### H-PAY-RUN-TAX-260 · Employee Benefit Application · company

`data-model` · trigger `metadata` · applies to Employee Benefit Application · confidence high

On Employee Benefit Application, the link field `company` is required. It refers to `Company`. Fetch its value from `employee.company`.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [employee_benefit_application.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.py#L16-L16) `<module>`; [employee_benefit_application.json L131–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application/employee_benefit_application.json#L131-L138) `<module>`

---

<a id="h-pay-run-tax-261"></a>

### H-PAY-RUN-TAX-261 · Employee Benefit Application Detail lifecycle

`data-model` · trigger `metadata` · applies to Employee Benefit Application Detail · confidence high

Employee Benefit Application Detail is a child table. The definition enables change tracking. The child definition grants no separate role rights. Quick entry is enabled. The row layout is dynamic. The definition enables grid editing.

**Evidence** [employee_benefit_application_detail.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application_detail/employee_benefit_application_detail.py#L9-L9) `<module>`; [employee_benefit_application_detail.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application_detail/employee_benefit_application_detail.json#L1-L12) `<module>`; [employee_benefit_application_detail.json L32–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application_detail/employee_benefit_application_detail.json#L32-L55) `<module>`

**Audit** round 1: inaccurate, then corrected

---

<a id="h-pay-run-tax-262"></a>

### H-PAY-RUN-TAX-262 · Employee Benefit Application Detail · max benefit amount

`data-model` · trigger `metadata` · applies to Employee Benefit Application Detail · confidence high

On Employee Benefit Application Detail, the currency field `max_benefit_amount` is required. It uses `currency` as its currency source. It is read only.

**Refused when**

- The document requires a value for `max_benefit_amount` and rejects a missing value.

**Evidence** [employee_benefit_application_detail.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application_detail/employee_benefit_application_detail.py#L9-L9) `<module>`; [employee_benefit_application_detail.json L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application_detail/employee_benefit_application_detail.json#L13-L21) `<module>`

---

<a id="h-pay-run-tax-263"></a>

### H-PAY-RUN-TAX-263 · Employee Benefit Application Detail · amount

`data-model` · trigger `metadata` · applies to Employee Benefit Application Detail · confidence high

On Employee Benefit Application Detail, the currency field `amount` is required. It uses `currency` as its currency source. It cannot be negative.

**Refused when**

- The document requires a value for `amount` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_benefit_application_detail.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application_detail/employee_benefit_application_detail.py#L9-L9) `<module>`; [employee_benefit_application_detail.json L22–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application_detail/employee_benefit_application_detail.json#L22-L30) `<module>`

---

<a id="h-pay-run-tax-264"></a>

### H-PAY-RUN-TAX-264 · Employee Benefit Application Detail · salary component

`data-model` · trigger `metadata` · applies to Employee Benefit Application Detail · confidence high

On Employee Benefit Application Detail, the link field `salary_component` is required. It refers to `Salary Component`. It is read only.

**Refused when**

- The document requires a value for `salary_component` and rejects a missing value.

**Evidence** [employee_benefit_application_detail.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application_detail/employee_benefit_application_detail.py#L9-L9) `<module>`; [employee_benefit_application_detail.json L31–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_application_detail/employee_benefit_application_detail.json#L31-L39) `<module>`

---

<a id="h-pay-run-tax-265"></a>

### H-PAY-RUN-TAX-265 · Employee Benefit Claim lifecycle

`naming` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

Employee Benefit Claim is a submittable document. The default naming expression is `HR-BEN-CLM-.YY.-.MM.-.#####`. The definition enables import. The definition enables change tracking. Link Additional Salary through `ref_docname`. During normal insertion naming follows the before-insert event. A retained import name, an amendment name, a document naming rule or the controller can supply the name before the expression is used. The row layout is dynamic.

**Conditions**

- Use the expression only when no earlier step has assigned a name.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L1–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L1-L28) `<module>`; [employee_benefit_claim.json L134–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L134-L220) `<module>`; [document.py L730–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L734) `Document.insert`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L193) `set_new_name`

---

<a id="h-pay-run-tax-266"></a>

### H-PAY-RUN-TAX-266 · Employee Benefit Claim roles

`permission` · trigger `permission` · applies to Employee Benefit Claim · confidence high

The Employee Benefit Claim definition grants System Manager, HR Manager and HR User these rights at the base permission level. They may amend, cancel, create, delete, email, export, print, read, report, share, submit and write. The Employee Benefit Claim definition grants Employee these rights at the base permission level. They may create, delete, email, export, print, read, report, share and write.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L154–220](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L154-L220) `<module>`

---

<a id="h-pay-run-tax-267"></a>

### H-PAY-RUN-TAX-267 · Employee Benefit Claim · employee

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the link field `employee` is required. It refers to `Employee`. Limit choices to records where `status` equals Active.

**Conditions**

- Each linked record must satisfy the selector restrictions.

**Refused when**

- The document requires a value for `employee` and rejects a missing value.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L29–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L29-L37) `<module>`

---

<a id="h-pay-run-tax-268"></a>

### H-PAY-RUN-TAX-268 · Employee Benefit Claim · employee name

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L38–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L38-L44) `<module>`

---

<a id="h-pay-run-tax-269"></a>

### H-PAY-RUN-TAX-269 · Employee Benefit Claim · department

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the link field `department` is optional. It refers to `Department`. Fetch its value from `employee.department`. It is read only.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L45–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L45-L52) `<module>`

---

<a id="h-pay-run-tax-270"></a>

### H-PAY-RUN-TAX-270 · Employee Benefit Claim · earning component

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the link field `earning_component` is required. It refers to `Salary Component`.

**Refused when**

- The document requires a value for `earning_component` and rejects a missing value.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L62–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L62-L69) `<module>`

---

<a id="h-pay-run-tax-271"></a>

### H-PAY-RUN-TAX-271 · Employee Benefit Claim · max amount eligible

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the currency field `max_amount_eligible` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L70–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L70-L76) `<module>`

---

<a id="h-pay-run-tax-272"></a>

### H-PAY-RUN-TAX-272 · Employee Benefit Claim · claimed amount

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the currency field `claimed_amount` is required. It uses `currency` as its currency source. It cannot be negative.

**Refused when**

- The document requires a value for `claimed_amount` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L77–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L77-L85) `<module>`

---

<a id="h-pay-run-tax-273"></a>

### H-PAY-RUN-TAX-273 · Employee Benefit Claim · amended from

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the link field `amended_from` is optional. It refers to `Employee Benefit Claim`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L86–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L86-L94) `<module>`

---

<a id="h-pay-run-tax-274"></a>

### H-PAY-RUN-TAX-274 · Employee Benefit Claim · attachments

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the attach field `attachments` is optional.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L100–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L100-L104) `<module>`

---

<a id="h-pay-run-tax-275"></a>

### H-PAY-RUN-TAX-275 · Employee Benefit Claim · currency

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the link field `currency` is required. It refers to `Currency`. Show it when `employee` is set. It is read only.

**Conditions**

- The display condition is met when `employee` is set.

**Refused when**

- The document requires a value for `currency` and rejects a missing value.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L105–113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L105-L113) `<module>`

---

<a id="h-pay-run-tax-276"></a>

### H-PAY-RUN-TAX-276 · Employee Benefit Claim · company

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the link field `company` is required. It refers to `Company`. Fetch its value from `employee.company`.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L114–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L114-L121) `<module>`

---

<a id="h-pay-run-tax-277"></a>

### H-PAY-RUN-TAX-277 · Employee Benefit Claim · payroll date

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the date field `payroll_date` is required. Its default is `Today`.

**Refused when**

- The document requires a value for `payroll_date` and rejects a missing value.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L126–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L126-L132) `<module>`

---

<a id="h-pay-run-tax-278"></a>

### H-PAY-RUN-TAX-278 · Employee Benefit Claim · yearly benefit

`data-model` · trigger `metadata` · applies to Employee Benefit Claim · confidence high

On Employee Benefit Claim, the currency field `yearly_benefit` is optional. It is read only.

**Evidence** [employee_benefit_claim.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L16-L16) `<module>`; [employee_benefit_claim.json L133–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.json#L133-L138) `<module>`

---

<a id="h-pay-run-tax-279"></a>

### H-PAY-RUN-TAX-279 · Employee Benefit Detail lifecycle

`data-model` · trigger `metadata` · applies to Employee Benefit Detail · confidence high

Employee Benefit Detail is a child table. The definition enables renaming. The child definition grants no separate role rights. The row layout is dynamic. The grid page length is 50. The definition enables grid editing.

**Evidence** [employee_benefit_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_detail/employee_benefit_detail.py#L8-L8) `<module>`; [employee_benefit_detail.json L1–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_detail/employee_benefit_detail.json#L1-L13) `<module>`; [employee_benefit_detail.json L28–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_detail/employee_benefit_detail.json#L28-L50) `<module>`

---

<a id="h-pay-run-tax-280"></a>

### H-PAY-RUN-TAX-280 · Employee Benefit Detail · salary component

`data-model` · trigger `metadata` · applies to Employee Benefit Detail · confidence high

On Employee Benefit Detail, the link field `salary_component` is required. It refers to `Salary Component`. Limit choices to records where `type` equals Earning and `is_flexible_benefit` equals 1.

**Conditions**

- Each linked record must satisfy the selector restrictions.

**Refused when**

- The document requires a value for `salary_component` and rejects a missing value.

**Evidence** [employee_benefit_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_detail/employee_benefit_detail.py#L8-L8) `<module>`; [employee_benefit_detail.json L14–22](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_detail/employee_benefit_detail.json#L14-L22) `<module>`

---

<a id="h-pay-run-tax-281"></a>

### H-PAY-RUN-TAX-281 · Employee Benefit Detail · amount

`data-model` · trigger `metadata` · applies to Employee Benefit Detail · confidence high

On Employee Benefit Detail, the currency field `amount` is required. It cannot be negative.

**Refused when**

- The document requires a value for `amount` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_benefit_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_detail/employee_benefit_detail.py#L8-L8) `<module>`; [employee_benefit_detail.json L27–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_detail/employee_benefit_detail.json#L27-L34) `<module>`

---

<a id="h-pay-run-tax-282"></a>

### H-PAY-RUN-TAX-282 · Employee Benefit Ledger lifecycle

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

Employee Benefit Ledger is a standalone record without submission. The definition enables renaming. The row layout is dynamic. The grid page length is 50.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L1–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L1-L26) `<module>`; [employee_benefit_ledger.json L132–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L132-L196) `<module>`

---

<a id="h-pay-run-tax-283"></a>

### H-PAY-RUN-TAX-283 · Employee Benefit Ledger roles

`permission` · trigger `permission` · applies to Employee Benefit Ledger · confidence high

The Employee Benefit Ledger definition grants System Manager, Employee, HR Manager and Administrator these rights at the base permission level. They may email, export, print, read, report and share. The Employee Benefit Ledger definition grants HR User these rights at the base permission level. They may read and report.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L148–196](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L148-L196) `<module>`

---

<a id="h-pay-run-tax-284"></a>

### H-PAY-RUN-TAX-284 · Employee Benefit Ledger · employee

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the link field `employee` is optional. It refers to `Employee`.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L27–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L27-L35) `<module>`

---

<a id="h-pay-run-tax-285"></a>

### H-PAY-RUN-TAX-285 · Employee Benefit Ledger · employee name

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L36–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L36-L41) `<module>`

---

<a id="h-pay-run-tax-286"></a>

### H-PAY-RUN-TAX-286 · Employee Benefit Ledger · company

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the data field `company` is optional. Fetch its value from `employee.company`.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L42–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L42-L47) `<module>`

---

<a id="h-pay-run-tax-287"></a>

### H-PAY-RUN-TAX-287 · Employee Benefit Ledger · transaction type

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the select field `transaction_type` is optional. Its choices are `Accrual` and `Payout`.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L48–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L48-L55) `<module>`

---

<a id="h-pay-run-tax-288"></a>

### H-PAY-RUN-TAX-288 · Employee Benefit Ledger · posting date

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the date field `posting_date` is optional. Its default is `Today`.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L56–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L56-L61) `<module>`

---

<a id="h-pay-run-tax-289"></a>

### H-PAY-RUN-TAX-289 · Employee Benefit Ledger · yearly benefit

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the currency field `yearly_benefit` is optional. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L71–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L71-L76) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-290"></a>

### H-PAY-RUN-TAX-290 · Employee Benefit Ledger · payroll period

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the link field `payroll_period` is optional. It refers to `Payroll Period`.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L77–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L77-L84) `<module>`

---

<a id="h-pay-run-tax-291"></a>

### H-PAY-RUN-TAX-291 · Employee Benefit Ledger · remarks

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the data field `remarks` is optional.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L85–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L85-L89) `<module>`

---

<a id="h-pay-run-tax-292"></a>

### H-PAY-RUN-TAX-292 · Employee Benefit Ledger · amount

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the currency field `amount` is optional. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L94–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L94-L100) `<module>`

---

<a id="h-pay-run-tax-293"></a>

### H-PAY-RUN-TAX-293 · Employee Benefit Ledger · salary component

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the link field `salary_component` is optional. It refers to `Salary Component`. Limit choices to records where `accrual_component` equals 1.

**Conditions**

- Each linked record must satisfy the selector restrictions.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L101–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L101-L110) `<module>`

---

<a id="h-pay-run-tax-294"></a>

### H-PAY-RUN-TAX-294 · Employee Benefit Ledger · salary slip

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the link field `salary_slip` is optional. It refers to `Salary Slip`.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L111–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L111-L116) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-295"></a>

### H-PAY-RUN-TAX-295 · Employee Benefit Ledger · flexible benefit

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the check field `flexible_benefit` is optional. Its default is `0`.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L117–123](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L117-L123) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-296"></a>

### H-PAY-RUN-TAX-296 · Employee Benefit Ledger · reference doctype

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the link field `reference_doctype` is optional. It refers to `DocType`. Show it when `flexible_benefit` is set.

**Conditions**

- The display condition is met when `flexible_benefit` is set.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L124–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L124-L130) `<module>`

---

<a id="h-pay-run-tax-297"></a>

### H-PAY-RUN-TAX-297 · Employee Benefit Ledger · reference document

`data-model` · trigger `metadata` · applies to Employee Benefit Ledger · confidence high

On Employee Benefit Ledger, the dynamic link field `reference_document` is optional. It refers to `reference_doctype`. Show it when `flexible_benefit` is set.

**Conditions**

- The display condition is met when `flexible_benefit` is set.

**Evidence** [employee_benefit_ledger.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L10-L10) `<module>`; [employee_benefit_ledger.json L131–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L131-L137) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-298"></a>

### H-PAY-RUN-TAX-298 · Employee Cost Center lifecycle

`data-model` · trigger `metadata` · applies to Employee Cost Center · confidence high

Employee Cost Center is a child table. The child definition grants no separate role rights. The definition enables grid editing.

**Evidence** [employee_cost_center.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_cost_center/employee_cost_center.py#L8-L8) `<module>`; [employee_cost_center.json L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_cost_center/employee_cost_center.json#L1-L11) `<module>`; [employee_cost_center.json L22–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_cost_center/employee_cost_center.json#L22-L43) `<module>`

---

<a id="h-pay-run-tax-299"></a>

### H-PAY-RUN-TAX-299 · Employee Cost Center · cost center

`data-model` · trigger `metadata` · applies to Employee Cost Center · confidence high

On Employee Cost Center, the link field `cost_center` is required. It refers to `Cost Center`. It can change after submission.

**Refused when**

- The document requires a value for `cost_center` and rejects a missing value.

**Evidence** [employee_cost_center.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_cost_center/employee_cost_center.py#L8-L8) `<module>`; [employee_cost_center.json L12–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_cost_center/employee_cost_center.json#L12-L20) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-300"></a>

### H-PAY-RUN-TAX-300 · Employee Cost Center · percentage

`data-model` · trigger `metadata` · applies to Employee Cost Center · confidence high

On Employee Cost Center, the int field `percentage` is required. It can change after submission. It cannot be negative.

**Refused when**

- The document requires a value for `percentage` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_cost_center.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_cost_center/employee_cost_center.py#L8-L8) `<module>`; [employee_cost_center.json L21–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_cost_center/employee_cost_center.json#L21-L29) `<module>`

---

<a id="h-pay-run-tax-301"></a>

### H-PAY-RUN-TAX-301 · Employee Incentive lifecycle

`naming` · trigger `metadata` · applies to Employee Incentive · confidence high

Employee Incentive is a submittable document. The default naming expression is `HR-EINV-.YY.-.MM.-.#####`. The definition enables change tracking. During normal insertion naming follows the before-insert event. A retained import name, an amendment name, a document naming rule or the controller can supply the name before the expression is used.

**Conditions**

- Use the expression only when no earlier step has assigned a name.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L1–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L1-L24) `<module>`; [employee_incentive.json L110–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L110-L166) `<module>`; [document.py L730–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L734) `Document.insert`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L193) `set_new_name`

---

<a id="h-pay-run-tax-302"></a>

### H-PAY-RUN-TAX-302 · Employee Incentive roles

`permission` · trigger `permission` · applies to Employee Incentive · confidence high

The Employee Incentive definition grants HR Manager these rights at the base permission level. They may amend, cancel, create, delete, email, export, print, read, report, share, submit and write. The Employee Incentive definition grants Employee these rights at the base permission level. They may email, export, print, read, report and share. The Employee Incentive definition grants HR User these rights at the base permission level. They may create, email, export, print, read, report, share and write.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L123–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L123-L166) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-303"></a>

### H-PAY-RUN-TAX-303 · Employee Incentive · employee

`data-model` · trigger `metadata` · applies to Employee Incentive · confidence high

On Employee Incentive, the link field `employee` is required. It refers to `Employee`.

**Refused when**

- The document requires a value for `employee` and rejects a missing value.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L25–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L25-L32) `<module>`

---

<a id="h-pay-run-tax-304"></a>

### H-PAY-RUN-TAX-304 · Employee Incentive · incentive amount

`data-model` · trigger `metadata` · applies to Employee Incentive · confidence high

On Employee Incentive, the currency field `incentive_amount` is required. It uses `currency` as its currency source. It cannot be negative.

**Refused when**

- The document requires a value for `incentive_amount` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L33–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L33-L40) `<module>`

---

<a id="h-pay-run-tax-305"></a>

### H-PAY-RUN-TAX-305 · Employee Incentive · payroll date

`data-model` · trigger `metadata` · applies to Employee Incentive · confidence high

On Employee Incentive, the date field `payroll_date` is required.

**Refused when**

- The document requires a value for `payroll_date` and rejects a missing value.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L41–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L41-L46) `<module>`

---

<a id="h-pay-run-tax-306"></a>

### H-PAY-RUN-TAX-306 · Employee Incentive · amended from

`data-model` · trigger `metadata` · applies to Employee Incentive · confidence high

On Employee Incentive, the link field `amended_from` is optional. It refers to `Employee Incentive`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L47–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L47-L55) `<module>`

---

<a id="h-pay-run-tax-307"></a>

### H-PAY-RUN-TAX-307 · Employee Incentive · employee name

`data-model` · trigger `metadata` · applies to Employee Incentive · confidence high

On Employee Incentive, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L60–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L60-L66) `<module>`

---

<a id="h-pay-run-tax-308"></a>

### H-PAY-RUN-TAX-308 · Employee Incentive · department

`data-model` · trigger `metadata` · applies to Employee Incentive · confidence high

On Employee Incentive, the link field `department` is optional. It refers to `Department`. Fetch its value from `employee.department`. It is read only.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L67–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L67-L74) `<module>`

---

<a id="h-pay-run-tax-309"></a>

### H-PAY-RUN-TAX-309 · Employee Incentive · salary component

`data-model` · trigger `metadata` · applies to Employee Incentive · confidence high

On Employee Incentive, the link field `salary_component` is required. It refers to `Salary Component`.

**Refused when**

- The document requires a value for `salary_component` and rejects a missing value.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L75–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L75-L81) `<module>`

---

<a id="h-pay-run-tax-310"></a>

### H-PAY-RUN-TAX-310 · Employee Incentive · currency

`data-model` · trigger `metadata` · applies to Employee Incentive · confidence high

On Employee Incentive, the link field `currency` is required. It refers to `Currency`. Show it when `docstatus` equals 1 or `employee` is set. It is read only. Hide this field in print.

**Conditions**

- The display condition is met when `docstatus` equals 1 or `employee` is set.

**Refused when**

- The document requires a value for `currency` and rejects a missing value.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L82–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L82-L91) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="h-pay-run-tax-311"></a>

### H-PAY-RUN-TAX-311 · Employee Incentive · company

`data-model` · trigger `metadata` · applies to Employee Incentive · confidence high

On Employee Incentive, the link field `company` is required. It refers to `Company`.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [employee_incentive.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.py#L12-L12) `<module>`; [employee_incentive.json L92–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_incentive/employee_incentive.json#L92-L98) `<module>`

---

<a id="h-pay-run-tax-312"></a>

### H-PAY-RUN-TAX-312 · Employee Other Income lifecycle

`naming` · trigger `metadata` · applies to Employee Other Income · confidence high

Employee Other Income is a submittable document. The default naming expression is `HR-INCOME-.######`. The definition enables import. The definition enables change tracking. During normal insertion naming follows the before-insert event. A retained import name, an amendment name, a document naming rule or the controller can supply the name before the expression is used. Quick entry is enabled.

**Conditions**

- Use the expression only when no earlier step has assigned a name.

**Evidence** [employee_other_income.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.py#L9-L9) `<module>`; [employee_other_income.json L1–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L1-L23) `<module>`; [employee_other_income.json L96–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L96-L163) `<module>`; [document.py L730–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L734) `Document.insert`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L193) `set_new_name`

---

<a id="h-pay-run-tax-313"></a>

### H-PAY-RUN-TAX-313 · Employee Other Income roles

`permission` · trigger `permission` · applies to Employee Other Income · confidence high

The Employee Other Income definition grants HR Manager, HR User and Employee these rights at the base permission level. They may amend, cancel, create, delete, email, export, print, read, report, share, submit and write.

**Evidence** [employee_other_income.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.py#L9-L9) `<module>`; [employee_other_income.json L109–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L109-L163) `<module>`

---

<a id="h-pay-run-tax-314"></a>

### H-PAY-RUN-TAX-314 · Employee Other Income · employee

`data-model` · trigger `metadata` · applies to Employee Other Income · confidence high

On Employee Other Income, the link field `employee` is required. It refers to `Employee`.

**Refused when**

- The document requires a value for `employee` and rejects a missing value.

**Evidence** [employee_other_income.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.py#L9-L9) `<module>`; [employee_other_income.json L24–32](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L24-L32) `<module>`

---

<a id="h-pay-run-tax-315"></a>

### H-PAY-RUN-TAX-315 · Employee Other Income · payroll period

`data-model` · trigger `metadata` · applies to Employee Other Income · confidence high

On Employee Other Income, the link field `payroll_period` is required. It refers to `Payroll Period`.

**Refused when**

- The document requires a value for `payroll_period` and rejects a missing value.

**Evidence** [employee_other_income.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.py#L9-L9) `<module>`; [employee_other_income.json L33–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L33-L41) `<module>`

---

<a id="h-pay-run-tax-316"></a>

### H-PAY-RUN-TAX-316 · Employee Other Income · company

`data-model` · trigger `metadata` · applies to Employee Other Income · confidence high

On Employee Other Income, the link field `company` is required. It refers to `Company`.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [employee_other_income.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.py#L9-L9) `<module>`; [employee_other_income.json L46–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L46-L54) `<module>`

---

<a id="h-pay-run-tax-317"></a>

### H-PAY-RUN-TAX-317 · Employee Other Income · source

`data-model` · trigger `metadata` · applies to Employee Other Income · confidence high

On Employee Other Income, the data field `source` is optional.

**Evidence** [employee_other_income.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.py#L9-L9) `<module>`; [employee_other_income.json L55–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L55-L59) `<module>`

---

<a id="h-pay-run-tax-318"></a>

### H-PAY-RUN-TAX-318 · Employee Other Income · amount

`data-model` · trigger `metadata` · applies to Employee Other Income · confidence high

On Employee Other Income, the currency field `amount` is required. It uses `Company:company:default_currency` as its currency source. It cannot be negative.

**Refused when**

- The document requires a value for `amount` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_other_income.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.py#L9-L9) `<module>`; [employee_other_income.json L60–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L60-L68) `<module>`

---

<a id="h-pay-run-tax-319"></a>

### H-PAY-RUN-TAX-319 · Employee Other Income · employee name

`data-model` · trigger `metadata` · applies to Employee Other Income · confidence high

On Employee Other Income, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [employee_other_income.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.py#L9-L9) `<module>`; [employee_other_income.json L69–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L69-L75) `<module>`

---

<a id="h-pay-run-tax-320"></a>

### H-PAY-RUN-TAX-320 · Employee Other Income · amended from

`data-model` · trigger `metadata` · applies to Employee Other Income · confidence high

On Employee Other Income, the link field `amended_from` is optional. It refers to `Employee Other Income`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [employee_other_income.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.py#L9-L9) `<module>`; [employee_other_income.json L76–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_other_income/employee_other_income.json#L76-L84) `<module>`

---

<a id="h-pay-run-tax-321"></a>

### H-PAY-RUN-TAX-321 · Employee Tax Exemption Category lifecycle

`naming` · trigger `metadata` · applies to Employee Tax Exemption Category · confidence high

Employee Tax Exemption Category is a standalone record without submission. The user supplies its name. The definition enables import. The definition enables renaming.

**Evidence** [employee_tax_exemption_category.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.py#L8-L8) `<module>`; [employee_tax_exemption_category.json L1–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.json#L1-L16) `<module>`; [employee_tax_exemption_category.json L31–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.json#L31-L84) `<module>`

---

<a id="h-pay-run-tax-322"></a>

### H-PAY-RUN-TAX-322 · Employee Tax Exemption Category roles

`permission` · trigger `permission` · applies to Employee Tax Exemption Category · confidence high

The Employee Tax Exemption Category definition grants System Manager, HR Manager and HR User these rights at the base permission level. They may create, delete, email, export, print, read, report, share and write.

**Evidence** [employee_tax_exemption_category.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.py#L8-L8) `<module>`; [employee_tax_exemption_category.json L43–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.json#L43-L84) `<module>`

---

<a id="h-pay-run-tax-323"></a>

### H-PAY-RUN-TAX-323 · Employee Tax Exemption Category · max amount

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Category · confidence high

On Employee Tax Exemption Category, the currency field `max_amount` is optional. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_tax_exemption_category.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.py#L8-L8) `<module>`; [employee_tax_exemption_category.json L17–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.json#L17-L23) `<module>`

---

<a id="h-pay-run-tax-324"></a>

### H-PAY-RUN-TAX-324 · Employee Tax Exemption Category · is active

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Category · confidence high

On Employee Tax Exemption Category, the check field `is_active` is optional. Its default is `1`.

**Evidence** [employee_tax_exemption_category.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.py#L8-L8) `<module>`; [employee_tax_exemption_category.json L24–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.json#L24-L29) `<module>`

---

<a id="h-pay-run-tax-325"></a>

### H-PAY-RUN-TAX-325 · Employee Tax Exemption Category · description

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Category · confidence high

On Employee Tax Exemption Category, the small text field `description` is optional.

**Evidence** [employee_tax_exemption_category.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.py#L8-L8) `<module>`; [employee_tax_exemption_category.json L30–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_category/employee_tax_exemption_category.json#L30-L34) `<module>`

---

<a id="h-pay-run-tax-326"></a>

### H-PAY-RUN-TAX-326 · Employee Tax Exemption Declaration lifecycle

`naming` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

Employee Tax Exemption Declaration is a submittable document. The default naming expression is `HR-TAX-DEC-.YYYY.-.#####`. The definition enables import. The definition enables renaming. The definition enables change tracking. During normal insertion naming follows the before-insert event. A retained import name, an amendment name, a document naming rule or the controller can supply the name before the expression is used.

**Conditions**

- Use the expression only when no earlier step has assigned a name.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L1–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L1-L27) `<module>`; [employee_tax_exemption_declaration.json L113–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L113-L199) `<module>`; [document.py L730–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L734) `Document.insert`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L193) `set_new_name`

---

<a id="h-pay-run-tax-327"></a>

### H-PAY-RUN-TAX-327 · Employee Tax Exemption Declaration roles

`permission` · trigger `permission` · applies to Employee Tax Exemption Declaration · confidence high

The Employee Tax Exemption Declaration definition grants System Manager, HR Manager, HR User and Employee these rights at the base permission level. They may amend, cancel, create, delete, email, export, print, read, report, share, submit and write.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L131–199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L131-L199) `<module>`

---

<a id="h-pay-run-tax-328"></a>

### H-PAY-RUN-TAX-328 · Employee Tax Exemption Declaration · employee

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the link field `employee` is required. It refers to `Employee`.

**Refused when**

- The document requires a value for `employee` and rejects a missing value.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L28–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L28-L35) `<module>`

---

<a id="h-pay-run-tax-329"></a>

### H-PAY-RUN-TAX-329 · Employee Tax Exemption Declaration · employee name

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L36–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L36-L42) `<module>`

---

<a id="h-pay-run-tax-330"></a>

### H-PAY-RUN-TAX-330 · Employee Tax Exemption Declaration · department

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the link field `department` is optional. It refers to `Department`. Fetch its value from `employee.department`. It is read only.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L43–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L43-L50) `<module>`

---

<a id="h-pay-run-tax-331"></a>

### H-PAY-RUN-TAX-331 · Employee Tax Exemption Declaration · payroll period

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the link field `payroll_period` is required. It refers to `Payroll Period`.

**Refused when**

- The document requires a value for `payroll_period` and rejects a missing value.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L55–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L55-L62) `<module>`

---

<a id="h-pay-run-tax-332"></a>

### H-PAY-RUN-TAX-332 · Employee Tax Exemption Declaration · company

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the link field `company` is optional. It refers to `Company`. Fetch its value from `employee.company`.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L63–69](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L63-L69) `<module>`

---

<a id="h-pay-run-tax-333"></a>

### H-PAY-RUN-TAX-333 · Employee Tax Exemption Declaration · amended from

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the link field `amended_from` is optional. It refers to `Employee Tax Exemption Declaration`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L70–78](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L70-L78) `<module>`

---

<a id="h-pay-run-tax-334"></a>

### H-PAY-RUN-TAX-334 · Employee Tax Exemption Declaration · declarations

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the table field `declarations` is optional. It refers to `Employee Tax Exemption Declaration Category`.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L84–89](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L84-L89) `<module>`

---

<a id="h-pay-run-tax-335"></a>

### H-PAY-RUN-TAX-335 · Employee Tax Exemption Declaration · total declared amount

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the currency field `total_declared_amount` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L94–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L94-L100) `<module>`

---

<a id="h-pay-run-tax-336"></a>

### H-PAY-RUN-TAX-336 · Employee Tax Exemption Declaration · total exemption amount

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the currency field `total_exemption_amount` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L105–111](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L105-L111) `<module>`

---

<a id="h-pay-run-tax-337"></a>

### H-PAY-RUN-TAX-337 · Employee Tax Exemption Declaration · currency

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration · confidence high

On Employee Tax Exemption Declaration, the link field `currency` is required. It refers to `Currency`. Show it when `employee` is set. Hide this field in print.

**Conditions**

- The display condition is met when `employee` is set.

**Refused when**

- The document requires a value for `currency` and rejects a missing value.

**Evidence** [employee_tax_exemption_declaration.py L19–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L19-L19) `<module>`; [employee_tax_exemption_declaration.json L112–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.json#L112-L120) `<module>`

---

<a id="h-pay-run-tax-338"></a>

### H-PAY-RUN-TAX-338 · Employee Tax Exemption Declaration Category lifecycle

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration Category · confidence high

Employee Tax Exemption Declaration Category is a child table. The definition enables change tracking. The child definition grants no separate role rights. Quick entry is enabled. The definition enables grid editing.

**Evidence** [employee_tax_exemption_declaration_category.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.py#L9-L9) `<module>`; [employee_tax_exemption_declaration_category.json L1–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.json#L1-L13) `<module>`; [employee_tax_exemption_declaration_category.json L43–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.json#L43-L65) `<module>`

---

<a id="h-pay-run-tax-339"></a>

### H-PAY-RUN-TAX-339 · Employee Tax Exemption Declaration Category · exemption sub category

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration Category · confidence high

On Employee Tax Exemption Declaration Category, the link field `exemption_sub_category` is required. It refers to `Employee Tax Exemption Sub Category`.

**Refused when**

- The document requires a value for `exemption_sub_category` and rejects a missing value.

**Evidence** [employee_tax_exemption_declaration_category.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.py#L9-L9) `<module>`; [employee_tax_exemption_declaration_category.json L14–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.json#L14-L21) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="h-pay-run-tax-340"></a>

### H-PAY-RUN-TAX-340 · Employee Tax Exemption Declaration Category · exemption category

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration Category · confidence high

On Employee Tax Exemption Declaration Category, the link field `exemption_category` is required. It refers to `Employee Tax Exemption Category`. Fetch its value from `exemption_sub_category.exemption_category`. It is read only.

**Refused when**

- The document requires a value for `exemption_category` and rejects a missing value.

**Evidence** [employee_tax_exemption_declaration_category.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.py#L9-L9) `<module>`; [employee_tax_exemption_declaration_category.json L22–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.json#L22-L31) `<module>`

---

<a id="h-pay-run-tax-341"></a>

### H-PAY-RUN-TAX-341 · Employee Tax Exemption Declaration Category · max amount

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration Category · confidence high

On Employee Tax Exemption Declaration Category, the currency field `max_amount` is required. It uses `currency` as its currency source. Fetch its value from `exemption_sub_category.max_amount`. It is read only.

**Refused when**

- The document requires a value for `max_amount` and rejects a missing value.

**Evidence** [employee_tax_exemption_declaration_category.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.py#L9-L9) `<module>`; [employee_tax_exemption_declaration_category.json L32–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.json#L32-L41) `<module>`

---

<a id="h-pay-run-tax-342"></a>

### H-PAY-RUN-TAX-342 · Employee Tax Exemption Declaration Category · amount

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Declaration Category · confidence high

On Employee Tax Exemption Declaration Category, the currency field `amount` is required. It uses `currency` as its currency source. It cannot be negative.

**Refused when**

- The document requires a value for `amount` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [employee_tax_exemption_declaration_category.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.py#L9-L9) `<module>`; [employee_tax_exemption_declaration_category.json L42–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration_category/employee_tax_exemption_declaration_category.json#L42-L50) `<module>`

---

<a id="h-pay-run-tax-343"></a>

### H-PAY-RUN-TAX-343 · Employee Tax Exemption Proof Submission lifecycle

`naming` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

Employee Tax Exemption Proof Submission is a submittable document. The default naming expression is `HR-TAX-PRF-.YYYY.-.#####`. The definition enables import. The definition enables renaming. The definition enables change tracking. During normal insertion naming follows the before-insert event. A retained import name, an amendment name, a document naming rule or the controller can supply the name before the expression is used.

**Conditions**

- Use the expression only when no earlier step has assigned a name.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L1–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L1-L31) `<module>`; [employee_tax_exemption_proof_submission.json L146–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L146-L228) `<module>`; [document.py L730–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L734) `Document.insert`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L193) `set_new_name`

**Audit** round 1: inaccurate, then corrected

---

<a id="h-pay-run-tax-344"></a>

### H-PAY-RUN-TAX-344 · Employee Tax Exemption Proof Submission roles

`permission` · trigger `permission` · applies to Employee Tax Exemption Proof Submission · confidence high

The Employee Tax Exemption Proof Submission definition grants System Manager, HR Manager, HR User and Employee these rights at the base permission level. They may amend, cancel, create, delete, email, export, print, read, report, share, submit and write.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L160–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L160-L228) `<module>`

---

<a id="h-pay-run-tax-345"></a>

### H-PAY-RUN-TAX-345 · Employee Tax Exemption Proof Submission · employee

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the link field `employee` is required. It refers to `Employee`.

**Refused when**

- The document requires a value for `employee` and rejects a missing value.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L32–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L32-L40) `<module>`

---

<a id="h-pay-run-tax-346"></a>

### H-PAY-RUN-TAX-346 · Employee Tax Exemption Proof Submission · employee name

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L41–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L41-L47) `<module>`

---

<a id="h-pay-run-tax-347"></a>

### H-PAY-RUN-TAX-347 · Employee Tax Exemption Proof Submission · department

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the link field `department` is optional. It refers to `Department`. Fetch its value from `employee.department`. It is read only.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L48–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L48-L55) `<module>`

---

<a id="h-pay-run-tax-348"></a>

### H-PAY-RUN-TAX-348 · Employee Tax Exemption Proof Submission · submission date

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the date field `submission_date` is required. Its default is `Today`.

**Refused when**

- The document requires a value for `submission_date` and rejects a missing value.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L60–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L60-L66) `<module>`

---

<a id="h-pay-run-tax-349"></a>

### H-PAY-RUN-TAX-349 · Employee Tax Exemption Proof Submission · payroll period

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the link field `payroll_period` is required. It refers to `Payroll Period`.

**Refused when**

- The document requires a value for `payroll_period` and rejects a missing value.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L67–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L67-L75) `<module>`

---

<a id="h-pay-run-tax-350"></a>

### H-PAY-RUN-TAX-350 · Employee Tax Exemption Proof Submission · company

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the link field `company` is required. It refers to `Company`. Fetch its value from `employee.company`. It is read only.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L76–84](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L76-L84) `<module>`

---

<a id="h-pay-run-tax-351"></a>

### H-PAY-RUN-TAX-351 · Employee Tax Exemption Proof Submission · tax exemption proofs

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the table field `tax_exemption_proofs` is optional. It refers to `Employee Tax Exemption Proof Submission Detail`.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L85–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L85-L90) `<module>`

---

<a id="h-pay-run-tax-352"></a>

### H-PAY-RUN-TAX-352 · Employee Tax Exemption Proof Submission · total actual amount

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the currency field `total_actual_amount` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L95–101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L95-L101) `<module>`

---

<a id="h-pay-run-tax-353"></a>

### H-PAY-RUN-TAX-353 · Employee Tax Exemption Proof Submission · exemption amount

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the currency field `exemption_amount` is optional. It uses `currency` as its currency source. It is read only.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L106–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L106-L112) `<module>`

---

<a id="h-pay-run-tax-354"></a>

### H-PAY-RUN-TAX-354 · Employee Tax Exemption Proof Submission · attachments

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the attach field `attachments` is optional.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L117–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L117-L121) `<module>`

---

<a id="h-pay-run-tax-355"></a>

### H-PAY-RUN-TAX-355 · Employee Tax Exemption Proof Submission · amended from

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the link field `amended_from` is optional. It refers to `Employee Tax Exemption Proof Submission`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L122–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L122-L130) `<module>`

---

<a id="h-pay-run-tax-356"></a>

### H-PAY-RUN-TAX-356 · Employee Tax Exemption Proof Submission · currency

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission · confidence high

On Employee Tax Exemption Proof Submission, the link field `currency` is required. It refers to `Currency`. Show it when `employee` is set. Hide this field in print.

**Conditions**

- The display condition is met when `employee` is set.

**Refused when**

- The document requires a value for `currency` and rejects a missing value.

**Evidence** [employee_tax_exemption_proof_submission.py L17–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L17-L17) `<module>`; [employee_tax_exemption_proof_submission.json L131–139](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.json#L131-L139) `<module>`

---

<a id="h-pay-run-tax-357"></a>

### H-PAY-RUN-TAX-357 · Employee Tax Exemption Proof Submission Detail lifecycle

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission Detail · confidence high

Employee Tax Exemption Proof Submission Detail is a child table. The definition enables change tracking. The child definition grants no separate role rights. Quick entry is enabled. The definition enables grid editing.

**Evidence** [employee_tax_exemption_proof_submission_detail.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission_detail/employee_tax_exemption_proof_submission_detail.py#L9-L9) `<module>`; [employee_tax_exemption_proof_submission_detail.json L1–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission_detail/employee_tax_exemption_proof_submission_detail.json#L1-L15) `<module>`; [employee_tax_exemption_proof_submission_detail.json L63–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission_detail/employee_tax_exemption_proof_submission_detail.json#L63-L83) `<module>`

---

<a id="h-pay-run-tax-358"></a>

### H-PAY-RUN-TAX-358 · Employee Tax Exemption Proof Submission Detail · exemption sub category

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission Detail · confidence high

On Employee Tax Exemption Proof Submission Detail, the link field `exemption_sub_category` is required. It refers to `Employee Tax Exemption Sub Category`.

**Refused when**

- The document requires a value for `exemption_sub_category` and rejects a missing value.

**Evidence** [employee_tax_exemption_proof_submission_detail.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission_detail/employee_tax_exemption_proof_submission_detail.py#L9-L9) `<module>`; [employee_tax_exemption_proof_submission_detail.json L16–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission_detail/employee_tax_exemption_proof_submission_detail.json#L16-L24) `<module>`

---

<a id="h-pay-run-tax-359"></a>

### H-PAY-RUN-TAX-359 · Employee Tax Exemption Proof Submission Detail · exemption category

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission Detail · confidence high

On Employee Tax Exemption Proof Submission Detail, the read only field `exemption_category` is required. Fetch its value from `exemption_sub_category.exemption_category`.

**Refused when**

- The document requires a value for `exemption_category` and rejects a missing value.

**Evidence** [employee_tax_exemption_proof_submission_detail.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission_detail/employee_tax_exemption_proof_submission_detail.py#L9-L9) `<module>`; [employee_tax_exemption_proof_submission_detail.json L25–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission_detail/employee_tax_exemption_proof_submission_detail.json#L25-L33) `<module>`

---

<a id="h-pay-run-tax-360"></a>

### H-PAY-RUN-TAX-360 · Employee Tax Exemption Proof Submission Detail · max amount

`data-model` · trigger `metadata` · applies to Employee Tax Exemption Proof Submission Detail · confidence high

On Employee Tax Exemption Proof Submission Detail, the currency field `max_amount` is required. It uses `currency` as its currency source. Fetch its value from `exemption_sub_category.max_amount`. It is read only.

**Refused when**

- The document requires a value for `max_amount` and rejects a missing value.

**Evidence** [employee_tax_exemption_proof_submission_detail.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission_detail/employee_tax_exemption_proof_submission_detail.py#L9-L9) `<module>`; [employee_tax_exemption_proof_submission_detail.json L34–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission_detail/employee_tax_exemption_proof_submission_detail.json#L34-L44) `<module>`

---
