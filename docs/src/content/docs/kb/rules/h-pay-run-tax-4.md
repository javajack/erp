---
title: "H-PAY-RUN-TAX: rules 373 to 492"
description: "Rule catalogue for Payroll runs, income tax, benefits, gratuity and payroll reports, part 4 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 6 for [Payroll runs, income tax, benefits, gratuity and payroll reports](/kb/payroll/h-pay-run-tax/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-run-tax-373"></a>

### H-PAY-RUN-TAX-373 · Gratuity · company

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the link field `company` is required. It refers to `Company`. Fetch its value from `employee.company`. It is read only.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L45–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L45-L53) `<module>`

---

<a id="h-pay-run-tax-374"></a>

### H-PAY-RUN-TAX-374 · Gratuity · posting date

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the date field `posting_date` must contain a date. The definition supplies no default date.

**Refused when**

- The document requires a value for `posting_date` and rejects a missing value.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L54–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L54-L59) `<module>`

---

<a id="h-pay-run-tax-375"></a>

### H-PAY-RUN-TAX-375 · Gratuity · current work experience

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the float field `current_work_experience` is optional. Its default is `0`. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L60–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L60-L66) `<module>`

---

<a id="h-pay-run-tax-376"></a>

### H-PAY-RUN-TAX-376 · Gratuity · amount

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the currency field `amount` is required. Its default is `0`. It is read only.

**Refused when**

- The document requires a value for `amount` and rejects a missing value.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L67–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L67-L74) `<module>`

---

<a id="h-pay-run-tax-377"></a>

### H-PAY-RUN-TAX-377 · Gratuity · status

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the select field `status` is optional. Its choices are `Draft`, `Unpaid`, `Paid`, `Submitted` and `Cancelled`. Its default is `Draft`. It is read only.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L75–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L75-L83) `<module>`

---

<a id="h-pay-run-tax-378"></a>

### H-PAY-RUN-TAX-378 · Gratuity · expense account

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the link field `expense_account` is required when `pay_via_salary_slip` is off. It refers to `Account`. Show it when `pay_via_salary_slip` is off.

**Conditions**

- The display condition is met when `pay_via_salary_slip` is off.
- The field becomes mandatory when `pay_via_salary_slip` is off.

**Refused when**

- When the mandatory condition holds, the form requires a value before saving.

**Porting notes**

- The conditional requirement (`mandatory_depends_on`) is checked by the browser form on save; the framework server check covers only fields flagged `reqd`, so API writes and imports are not blocked by this expression.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L84–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L84-L91) `<module>`; [save.js L144–157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L144-L157) `<module>`; [save.js L272–295](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L272-L295) `<module>`; [document.py L3125–3130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3125-L3130) `Document._get_missing_mandatory_fields`

---

<a id="h-pay-run-tax-379"></a>

### H-PAY-RUN-TAX-379 · Gratuity · mode of payment

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the link field `mode_of_payment` is required when `pay_via_salary_slip` is off. It refers to `Mode of Payment`. Show it when `pay_via_salary_slip` is off.

**Conditions**

- The display condition is met when `pay_via_salary_slip` is off.
- The field becomes mandatory when `pay_via_salary_slip` is off.

**Refused when**

- When the mandatory condition holds, the form requires a value before saving.

**Porting notes**

- The conditional requirement (`mandatory_depends_on`) is checked by the browser form on save; the framework server check covers only fields flagged `reqd`, so API writes and imports are not blocked by this expression.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L92–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L92-L99) `<module>`; [save.js L144–157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L144-L157) `<module>`; [save.js L272–295](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L272-L295) `<module>`; [document.py L3125–3130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3125-L3130) `Document._get_missing_mandatory_fields`

---

<a id="h-pay-run-tax-380"></a>

### H-PAY-RUN-TAX-380 · Gratuity · gratuity rule

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the link field `gratuity_rule` is required. It refers to `Gratuity Rule`.

**Refused when**

- The document requires a value for `gratuity_rule` and rejects a missing value.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L100–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L100-L106) `<module>`

---

<a id="h-pay-run-tax-381"></a>

### H-PAY-RUN-TAX-381 · Gratuity · employee name

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L112–118](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L112-L118) `<module>`

---

<a id="h-pay-run-tax-382"></a>

### H-PAY-RUN-TAX-382 · Gratuity · department

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the link field `department` is optional. It refers to `Department`. Fetch its value from `employee.department`. It is read only.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L123–130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L123-L130) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-383"></a>

### H-PAY-RUN-TAX-383 · Gratuity · designation

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the data field `designation` is optional. Fetch its value from `employee.designation`. It is read only.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L131–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L131-L137) `<module>`

---

<a id="h-pay-run-tax-384"></a>

### H-PAY-RUN-TAX-384 · Gratuity · amended from

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the link field `amended_from` is optional. It refers to `Gratuity`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L138–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L138-L146) `<module>`

---

<a id="h-pay-run-tax-385"></a>

### H-PAY-RUN-TAX-385 · Gratuity · paid amount

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the currency field `paid_amount` is optional. Its default is `0`. Show it when `pay_via_salary_slip` equals 0. It is read only. Exclude it when copying.

**Conditions**

- The display condition is met when `pay_via_salary_slip` equals 0.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L147–155](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L147-L155) `<module>`

---

<a id="h-pay-run-tax-386"></a>

### H-PAY-RUN-TAX-386 · Gratuity · payable account

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the link field `payable_account` is required when `pay_via_salary_slip` is off. It refers to `Account`. Show it when `pay_via_salary_slip` is off.

**Conditions**

- The display condition is met when `pay_via_salary_slip` is off.
- The field becomes mandatory when `pay_via_salary_slip` is off.

**Refused when**

- When the mandatory condition holds, the form requires a value before saving.

**Porting notes**

- The conditional requirement (`mandatory_depends_on`) is checked by the browser form on save; the framework server check covers only fields flagged `reqd`, so API writes and imports are not blocked by this expression.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L156–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L156-L163) `<module>`; [save.js L144–157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L144-L157) `<module>`; [save.js L272–295](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L272-L295) `<module>`; [document.py L3125–3130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3125-L3130) `Document._get_missing_mandatory_fields`

---

<a id="h-pay-run-tax-387"></a>

### H-PAY-RUN-TAX-387 · Gratuity · cost center

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the link field `cost_center` is optional. It refers to `Cost Center`.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L164–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L164-L169) `<module>`

---

<a id="h-pay-run-tax-388"></a>

### H-PAY-RUN-TAX-388 · Gratuity · pay via salary slip

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the check field `pay_via_salary_slip` is optional. Its default is `1`.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L170–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L170-L175) `<module>`

---

<a id="h-pay-run-tax-389"></a>

### H-PAY-RUN-TAX-389 · Gratuity · payroll date

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the date field `payroll_date` is required when `pay_via_salary_slip` is set. Show it when `pay_via_salary_slip` is set.

**Conditions**

- The display condition is met when `pay_via_salary_slip` is set.
- The field becomes mandatory when `pay_via_salary_slip` is set.

**Refused when**

- When the mandatory condition holds, the form requires a value before saving.

**Porting notes**

- The conditional requirement (`mandatory_depends_on`) is checked by the browser form on save; the framework server check covers only fields flagged `reqd`, so API writes and imports are not blocked by this expression.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L176–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L176-L182) `<module>`; [save.js L144–157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L144-L157) `<module>`; [save.js L272–295](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L272-L295) `<module>`; [document.py L3125–3130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3125-L3130) `Document._get_missing_mandatory_fields`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-390"></a>

### H-PAY-RUN-TAX-390 · Gratuity · salary component

`data-model` · trigger `metadata` · applies to Gratuity · confidence high

On Gratuity, the link field `salary_component` is required when `pay_via_salary_slip` is set. It refers to `Salary Component`. Show it when `pay_via_salary_slip` is set.

**Conditions**

- The display condition is met when `pay_via_salary_slip` is set.
- The field becomes mandatory when `pay_via_salary_slip` is set.

**Refused when**

- When the mandatory condition holds, the form requires a value before saving.

**Porting notes**

- The conditional requirement (`mandatory_depends_on`) is checked by the browser form on save; the framework server check covers only fields flagged `reqd`, so API writes and imports are not blocked by this expression.

**Evidence** [gratuity.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L13-L13) `<module>`; [gratuity.json L183–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.json#L183-L190) `<module>`; [save.js L144–157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L144-L157) `<module>`; [save.js L272–295](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L272-L295) `<module>`; [document.py L3125–3130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3125-L3130) `Document._get_missing_mandatory_fields`

---

<a id="h-pay-run-tax-391"></a>

### H-PAY-RUN-TAX-391 · Gratuity Applicable Component lifecycle

`data-model` · trigger `metadata` · applies to Gratuity Applicable Component · confidence high

Gratuity Applicable Component is a child table. The definition enables change tracking. The child definition grants no separate role rights. Quick entry is enabled. The definition enables grid editing.

**Evidence** [gratuity_applicable_component.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_applicable_component/gratuity_applicable_component.py#L9-L9) `<module>`; [gratuity_applicable_component.json L1–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_applicable_component/gratuity_applicable_component.json#L1-L10) `<module>`; [gratuity_applicable_component.json L12–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_applicable_component/gratuity_applicable_component.json#L12-L33) `<module>`

---

<a id="h-pay-run-tax-392"></a>

### H-PAY-RUN-TAX-392 · Gratuity Applicable Component · salary component

`data-model` · trigger `metadata` · applies to Gratuity Applicable Component · confidence high

On Gratuity Applicable Component, the link field `salary_component` is required. It refers to `Salary Component`.

**Refused when**

- The document requires a value for `salary_component` and rejects a missing value.

**Evidence** [gratuity_applicable_component.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_applicable_component/gratuity_applicable_component.py#L9-L9) `<module>`; [gratuity_applicable_component.json L11–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_applicable_component/gratuity_applicable_component.json#L11-L18) `<module>`

---

<a id="h-pay-run-tax-393"></a>

### H-PAY-RUN-TAX-393 · Gratuity Rule lifecycle

`naming` · trigger `metadata` · applies to Gratuity Rule · confidence high

Gratuity Rule is a standalone record without submission. The user supplies its name. The definition enables import. The definition enables change tracking. The row layout is dynamic.

**Evidence** [gratuity_rule.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L10-L10) `<module>`; [gratuity_rule.json L1–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L1-L24) `<module>`; [gratuity_rule.json L93–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L93-L138) `<module>`

---

<a id="h-pay-run-tax-394"></a>

### H-PAY-RUN-TAX-394 · Gratuity Rule roles

`permission` · trigger `permission` · applies to Gratuity Rule · confidence high

The Gratuity Rule definition grants HR Manager and HR User these rights at the base permission level. They may create, delete, email, export, print, read, report, share and write.

**Evidence** [gratuity_rule.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L10-L10) `<module>`; [gratuity_rule.json L107–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L107-L138) `<module>`

---

<a id="h-pay-run-tax-395"></a>

### H-PAY-RUN-TAX-395 · Gratuity Rule · disable

`data-model` · trigger `metadata` · applies to Gratuity Rule · confidence high

On Gratuity Rule, the check field `disable` is optional. Its default is `0`.

**Evidence** [gratuity_rule.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L10-L10) `<module>`; [gratuity_rule.json L25–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L25-L30) `<module>`

---

<a id="h-pay-run-tax-396"></a>

### H-PAY-RUN-TAX-396 · Gratuity Rule · calculate gratuity amount based on

`data-model` · trigger `metadata` · applies to Gratuity Rule · confidence high

On Gratuity Rule, the select field `calculate_gratuity_amount_based_on` is required. Its choices are `Current Slab` and `Sum of all previous slabs`.

**Refused when**

- The document requires a value for `calculate_gratuity_amount_based_on` and rejects a missing value.

**Evidence** [gratuity_rule.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L10-L10) `<module>`; [gratuity_rule.json L31–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L31-L38) `<module>`

---

<a id="h-pay-run-tax-397"></a>

### H-PAY-RUN-TAX-397 · Gratuity Rule · applicable earnings component

`data-model` · trigger `metadata` · applies to Gratuity Rule · confidence high

On Gratuity Rule, the table multiselect field `applicable_earnings_component` is required. It refers to `Gratuity Applicable Component`.

**Refused when**

- The document requires a value for `applicable_earnings_component` and rejects a missing value.

**Evidence** [gratuity_rule.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L10-L10) `<module>`; [gratuity_rule.json L39–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L39-L46) `<module>`

---

<a id="h-pay-run-tax-398"></a>

### H-PAY-RUN-TAX-398 · Gratuity Rule · gratuity rule slabs

`data-model` · trigger `metadata` · applies to Gratuity Rule · confidence high

On Gratuity Rule, the table field `gratuity_rule_slabs` is required. It refers to `Gratuity Rule Slab`.

**Refused when**

- The document requires a value for `gratuity_rule_slabs` and rejects a missing value.

**Evidence** [gratuity_rule.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L10-L10) `<module>`; [gratuity_rule.json L56–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L56-L63) `<module>`

---

<a id="h-pay-run-tax-399"></a>

### H-PAY-RUN-TAX-399 · Gratuity Rule · work experience calculation function

`data-model` · trigger `metadata` · applies to Gratuity Rule · confidence high

On Gratuity Rule, the select field `work_experience_calculation_function` is optional. Its choices are `Round off Work Experience`, `Take Exact Completed Years` and `Manual`. Its default is `Round off Work Experience`.

**Evidence** [gratuity_rule.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L10-L10) `<module>`; [gratuity_rule.json L64–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L64-L70) `<module>`

---

<a id="h-pay-run-tax-400"></a>

### H-PAY-RUN-TAX-400 · Gratuity Rule · total working days per year

`data-model` · trigger `metadata` · applies to Gratuity Rule · confidence high

On Gratuity Rule, the float field `total_working_days_per_year` is optional. Its default is `365`. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [gratuity_rule.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L10-L10) `<module>`; [gratuity_rule.json L71–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L71-L77) `<module>`

---

<a id="h-pay-run-tax-401"></a>

### H-PAY-RUN-TAX-401 · Gratuity Rule · minimum year for gratuity

`data-model` · trigger `metadata` · applies to Gratuity Rule · confidence high

On Gratuity Rule, the int field `minimum_year_for_gratuity` is optional. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [gratuity_rule.py L10–10](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L10-L10) `<module>`; [gratuity_rule.json L78–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L78-L83) `<module>`

---

<a id="h-pay-run-tax-402"></a>

### H-PAY-RUN-TAX-402 · Gratuity Rule Slab lifecycle

`data-model` · trigger `metadata` · applies to Gratuity Rule Slab · confidence high

Gratuity Rule Slab is a child table. The definition enables change tracking. The child definition grants no separate role rights. Quick entry is enabled. The definition enables grid editing.

**Evidence** [gratuity_rule_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule_slab/gratuity_rule_slab.py#L9-L9) `<module>`; [gratuity_rule_slab.json L1–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule_slab/gratuity_rule_slab.json#L1-L12) `<module>`; [gratuity_rule_slab.json L31–53](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule_slab/gratuity_rule_slab.json#L31-L53) `<module>`

---

<a id="h-pay-run-tax-403"></a>

### H-PAY-RUN-TAX-403 · Gratuity Rule Slab · fraction of applicable earnings

`data-model` · trigger `metadata` · applies to Gratuity Rule Slab · confidence high

On Gratuity Rule Slab, the float field `fraction_of_applicable_earnings` is required. It cannot be negative.

**Refused when**

- The document requires a value for `fraction_of_applicable_earnings` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [gratuity_rule_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule_slab/gratuity_rule_slab.py#L9-L9) `<module>`; [gratuity_rule_slab.json L13–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule_slab/gratuity_rule_slab.json#L13-L20) `<module>`

---

<a id="h-pay-run-tax-404"></a>

### H-PAY-RUN-TAX-404 · Gratuity Rule Slab · from year

`data-model` · trigger `metadata` · applies to Gratuity Rule Slab · confidence high

On Gratuity Rule Slab, the int field `from_year` is required. Its default is `0`. It is read only.

**Refused when**

- The document requires a value for `from_year` and rejects a missing value.

**Evidence** [gratuity_rule_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule_slab/gratuity_rule_slab.py#L9-L9) `<module>`; [gratuity_rule_slab.json L21–29](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule_slab/gratuity_rule_slab.json#L21-L29) `<module>`

---

<a id="h-pay-run-tax-405"></a>

### H-PAY-RUN-TAX-405 · Gratuity Rule Slab · to year

`data-model` · trigger `metadata` · applies to Gratuity Rule Slab · confidence high

On Gratuity Rule Slab, the int field `to_year` is required. Its default is `0`. It cannot be negative.

**Refused when**

- The document requires a value for `to_year` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [gratuity_rule_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule_slab/gratuity_rule_slab.py#L9-L9) `<module>`; [gratuity_rule_slab.json L30–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule_slab/gratuity_rule_slab.json#L30-L38) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-406"></a>

### H-PAY-RUN-TAX-406 · Income Tax Slab lifecycle

`naming` · trigger `metadata` · applies to Income Tax Slab · confidence high

Income Tax Slab is a submittable document. The user supplies its name. The definition enables import. The definition enables change tracking. The row layout is dynamic.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L1–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L1-L28) `<module>`; [income_tax_slab.json L126–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L126-L191) `<module>`

---

<a id="h-pay-run-tax-407"></a>

### H-PAY-RUN-TAX-407 · Income Tax Slab roles

`permission` · trigger `permission` · applies to Income Tax Slab · confidence high

The Income Tax Slab definition grants System Manager, HR Manager and HR User these rights at the base permission level. They may amend, cancel, create, delete, email, export, print, read, report, share, submit and write.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L139–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L139-L191) `<module>`

---

<a id="h-pay-run-tax-408"></a>

### H-PAY-RUN-TAX-408 · Income Tax Slab · effective from

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the date field `effective_from` is required.

**Refused when**

- The document requires a value for `effective_from` and rejects a missing value.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L29–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L29-L35) `<module>`

---

<a id="h-pay-run-tax-409"></a>

### H-PAY-RUN-TAX-409 · Income Tax Slab · allow tax exemption

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the check field `allow_tax_exemption` is optional. Its default is `0`.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L40–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L40-L46) `<module>`

---

<a id="h-pay-run-tax-410"></a>

### H-PAY-RUN-TAX-410 · Income Tax Slab · amended from

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the link field `amended_from` is optional. It refers to `Income Tax Slab`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L52–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L52-L60) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-411"></a>

### H-PAY-RUN-TAX-411 · Income Tax Slab · slabs

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the table field `slabs` is required. It refers to `Taxable Salary Slab`.

**Refused when**

- The document requires a value for `slabs` and rejects a missing value.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L61–67](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L61-L67) `<module>`

---

<a id="h-pay-run-tax-412"></a>

### H-PAY-RUN-TAX-412 · Income Tax Slab · disabled

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the check field `disabled` is optional. Its default is `0`. It can change after submission.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L68–74](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L68-L74) `<module>`

---

<a id="h-pay-run-tax-413"></a>

### H-PAY-RUN-TAX-413 · Income Tax Slab · standard tax exemption amount

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the currency field `standard_tax_exemption_amount` is optional. It uses `currency` as its currency source. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L75–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L75-L81) `<module>`

---

<a id="h-pay-run-tax-414"></a>

### H-PAY-RUN-TAX-414 · Income Tax Slab · company

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the link field `company` is optional. It refers to `Company`.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L82–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L82-L87) `<module>`

---

<a id="h-pay-run-tax-415"></a>

### H-PAY-RUN-TAX-415 · Income Tax Slab · other taxes and charges

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the table field `other_taxes_and_charges` is optional. It refers to `Income Tax Slab Other Charges`. The containing section is collapsible and its expansion depends on the table value.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L95–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L95-L100) `<module>`; [income_tax_slab.json L88–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L88-L94) `<module>`

---

<a id="h-pay-run-tax-416"></a>

### H-PAY-RUN-TAX-416 · Income Tax Slab · currency

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the link field `currency` is required. It refers to `Currency`. Fetch its value from `company.default_currency`. Hide this field in print.

**Refused when**

- The document requires a value for `currency` and rejects a missing value.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L101–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L101-L109) `<module>`

---

<a id="h-pay-run-tax-417"></a>

### H-PAY-RUN-TAX-417 · Income Tax Slab · tax relief limit

`data-model` · trigger `metadata` · applies to Income Tax Slab · confidence high

On Income Tax Slab, the currency field `tax_relief_limit` is optional. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [income_tax_slab.py L16–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L16-L16) `<module>`; [income_tax_slab.json L114–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.json#L114-L120) `<module>`

---

<a id="h-pay-run-tax-418"></a>

### H-PAY-RUN-TAX-418 · Income Tax Slab Other Charges lifecycle

`data-model` · trigger `metadata` · applies to Income Tax Slab Other Charges · confidence high

Income Tax Slab Other Charges is a child table. The definition enables change tracking. The child definition grants no separate role rights. Quick entry is enabled. The definition enables grid editing.

**Evidence** [income_tax_slab_other_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.py#L9-L9) `<module>`; [income_tax_slab_other_charges.json L1–16](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.json#L1-L16) `<module>`; [income_tax_slab_other_charges.json L57–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.json#L57-L79) `<module>`

---

<a id="h-pay-run-tax-419"></a>

### H-PAY-RUN-TAX-419 · Income Tax Slab Other Charges · description

`data-model` · trigger `metadata` · applies to Income Tax Slab Other Charges · confidence high

On Income Tax Slab Other Charges, the data field `description` is required.

**Refused when**

- The document requires a value for `description` and rejects a missing value.

**Evidence** [income_tax_slab_other_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.py#L9-L9) `<module>`; [income_tax_slab_other_charges.json L17–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.json#L17-L24) `<module>`

---

<a id="h-pay-run-tax-420"></a>

### H-PAY-RUN-TAX-420 · Income Tax Slab Other Charges · percent

`data-model` · trigger `metadata` · applies to Income Tax Slab Other Charges · confidence high

On Income Tax Slab Other Charges, the percent field `percent` is required. It cannot be negative.

**Refused when**

- The document requires a value for `percent` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [income_tax_slab_other_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.py#L9-L9) `<module>`; [income_tax_slab_other_charges.json L29–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.json#L29-L37) `<module>`

---

<a id="h-pay-run-tax-421"></a>

### H-PAY-RUN-TAX-421 · Income Tax Slab Other Charges · min taxable income

`data-model` · trigger `metadata` · applies to Income Tax Slab Other Charges · confidence high

On Income Tax Slab Other Charges, the currency field `min_taxable_income` is optional. It uses `currency` as its currency source. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [income_tax_slab_other_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.py#L9-L9) `<module>`; [income_tax_slab_other_charges.json L43–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.json#L43-L51) `<module>`

---

<a id="h-pay-run-tax-422"></a>

### H-PAY-RUN-TAX-422 · Income Tax Slab Other Charges · max taxable income

`data-model` · trigger `metadata` · applies to Income Tax Slab Other Charges · confidence high

On Income Tax Slab Other Charges, the currency field `max_taxable_income` is optional. It uses `currency` as its currency source. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [income_tax_slab_other_charges.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.py#L9-L9) `<module>`; [income_tax_slab_other_charges.json L56–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab_other_charges/income_tax_slab_other_charges.json#L56-L64) `<module>`

---

<a id="h-pay-run-tax-423"></a>

### H-PAY-RUN-TAX-423 · Payroll Employee Detail lifecycle

`data-model` · trigger `metadata` · applies to Payroll Employee Detail · confidence high

Payroll Employee Detail is a child table. Its document definition marks it read only. The definition enables change tracking. The child definition grants no separate role rights. Quick entry is enabled. The definition enables grid editing.

**Evidence** [payroll_employee_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.py#L8-L8) `<module>`; [payroll_employee_detail.json L1–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.json#L1-L15) `<module>`; [payroll_employee_detail.json L54–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.json#L54-L76) `<module>`

---

<a id="h-pay-run-tax-424"></a>

### H-PAY-RUN-TAX-424 · Payroll Employee Detail · employee

`data-model` · trigger `metadata` · applies to Payroll Employee Detail · confidence high

On Payroll Employee Detail, the link field `employee` is optional. It refers to `Employee`.

**Evidence** [payroll_employee_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.py#L8-L8) `<module>`; [payroll_employee_detail.json L16–23](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.json#L16-L23) `<module>`

---

<a id="h-pay-run-tax-425"></a>

### H-PAY-RUN-TAX-425 · Payroll Employee Detail · employee name

`data-model` · trigger `metadata` · applies to Payroll Employee Detail · confidence high

On Payroll Employee Detail, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [payroll_employee_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.py#L8-L8) `<module>`; [payroll_employee_detail.json L24–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.json#L24-L31) `<module>`

---

<a id="h-pay-run-tax-426"></a>

### H-PAY-RUN-TAX-426 · Payroll Employee Detail · department

`data-model` · trigger `metadata` · applies to Payroll Employee Detail · confidence high

On Payroll Employee Detail, the link field `department` is optional. It refers to `Department`. Fetch its value from `employee.department`. It is read only.

**Evidence** [payroll_employee_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.py#L8-L8) `<module>`; [payroll_employee_detail.json L36–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.json#L36-L44) `<module>`

---

<a id="h-pay-run-tax-427"></a>

### H-PAY-RUN-TAX-427 · Payroll Employee Detail · designation

`data-model` · trigger `metadata` · applies to Payroll Employee Detail · confidence high

On Payroll Employee Detail, the data field `designation` is optional. Fetch its value from `employee.designation`. It is read only.

**Evidence** [payroll_employee_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.py#L8-L8) `<module>`; [payroll_employee_detail.json L45–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.json#L45-L52) `<module>`

---

<a id="h-pay-run-tax-428"></a>

### H-PAY-RUN-TAX-428 · Payroll Employee Detail · is salary withheld

`data-model` · trigger `metadata` · applies to Payroll Employee Detail · confidence high

On Payroll Employee Detail, the check field `is_salary_withheld` is optional. Its default is `0`.

**Evidence** [payroll_employee_detail.py L8–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.py#L8-L8) `<module>`; [payroll_employee_detail.json L53–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_employee_detail/payroll_employee_detail.json#L53-L60) `<module>`

---

<a id="h-pay-run-tax-429"></a>

### H-PAY-RUN-TAX-429 · Payroll Entry lifecycle

`naming` · trigger `metadata` · applies to Payroll Entry · confidence high

Payroll Entry is a submittable document. The default naming expression is `HR-PRUN-.YYYY.-.#####`. The definition enables copying. Link Overtime Slip through `payroll_entry`. During normal insertion naming follows the before-insert event. A retained import name, an amendment name, a document naming rule or the controller can supply the name before the expression is used. The row layout is dynamic.

**Conditions**

- Use the expression only when no earlier step has assigned a name.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L1–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L1-L57) `<module>`; [payroll_entry.json L330–367](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L330-L367) `<module>`; [document.py L730–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L734) `Document.insert`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L193) `set_new_name`

---

<a id="h-pay-run-tax-430"></a>

### H-PAY-RUN-TAX-430 · Payroll Entry roles

`permission` · trigger `permission` · applies to Payroll Entry · confidence high

The Payroll Entry definition grants HR Manager these rights at the base permission level. They may cancel, create, delete, read, report, share, submit and write.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L350–367](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L350-L367) `<module>`

---

<a id="h-pay-run-tax-431"></a>

### H-PAY-RUN-TAX-431 · Payroll Entry · posting date

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the date field `posting_date` is required. Its default is `Today`.

**Refused when**

- The document requires a value for `posting_date` and rejects a missing value.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L58–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L58-L64) `<module>`

---

<a id="h-pay-run-tax-432"></a>

### H-PAY-RUN-TAX-432 · Payroll Entry · payroll frequency

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the select field `payroll_frequency` is required when `salary_slip_based_on_timesheet` equals 0. Its choices are blank, `Monthly`, `Fortnightly`, `Bimonthly`, `Weekly` and `Daily`.

**Conditions**

- The field becomes mandatory when `salary_slip_based_on_timesheet` equals 0.

**Refused when**

- When the mandatory condition holds, the form requires a value before saving.

**Porting notes**

- The conditional requirement (`mandatory_depends_on`) is checked by the browser form on save; the framework server check covers only fields flagged `reqd`, so API writes and imports are not blocked by this expression.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L65–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L65-L71) `<module>`; [save.js L144–157](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L144-L157) `<module>`; [save.js L272–295](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/save.js#L272-L295) `<module>`; [document.py L3125–3130](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3125-L3130) `Document._get_missing_mandatory_fields`

---

<a id="h-pay-run-tax-433"></a>

### H-PAY-RUN-TAX-433 · Payroll Entry · company

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `company` is required. It refers to `Company`. Remember the last selection.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L72–80](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L72-L80) `<module>`

---

<a id="h-pay-run-tax-434"></a>

### H-PAY-RUN-TAX-434 · Payroll Entry · branch

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `branch` is optional. It refers to `Branch`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L81–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L81-L87) `<module>`

---

<a id="h-pay-run-tax-435"></a>

### H-PAY-RUN-TAX-435 · Payroll Entry · department

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `department` is optional. It refers to `Department`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L88–93](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L88-L93) `<module>`

---

<a id="h-pay-run-tax-436"></a>

### H-PAY-RUN-TAX-436 · Payroll Entry · designation

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `designation` is optional. It refers to `Designation`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L94–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L94-L99) `<module>`

---

<a id="h-pay-run-tax-437"></a>

### H-PAY-RUN-TAX-437 · Payroll Entry · number of employees

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the int field `number_of_employees` is optional. It is read only.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L100–105](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L100-L105) `<module>`

---

<a id="h-pay-run-tax-438"></a>

### H-PAY-RUN-TAX-438 · Payroll Entry · employees

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the table field `employees` is optional. It refers to `Payroll Employee Detail`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L106–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L106-L110) `<module>`

---

<a id="h-pay-run-tax-439"></a>

### H-PAY-RUN-TAX-439 · Payroll Entry · validate attendance

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the check field `validate_attendance` is optional. Its default is `0`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L111–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L111-L116) `<module>`

---

<a id="h-pay-run-tax-440"></a>

### H-PAY-RUN-TAX-440 · Payroll Entry · salary slip based on timesheet

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the check field `salary_slip_based_on_timesheet` is optional. Its default is `0`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L121–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L121-L126) `<module>`

---

<a id="h-pay-run-tax-441"></a>

### H-PAY-RUN-TAX-441 · Payroll Entry · start date

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the date field `start_date` must contain a date. The definition supplies no default date.

**Refused when**

- The document requires a value for `start_date` and rejects a missing value.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L132–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L132-L137) `<module>`

---

<a id="h-pay-run-tax-442"></a>

### H-PAY-RUN-TAX-442 · Payroll Entry · end date

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the date field `end_date` must contain a date. The definition supplies no default date.

**Refused when**

- The document requires a value for `end_date` and rejects a missing value.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L138–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L138-L143) `<module>`

---

<a id="h-pay-run-tax-443"></a>

### H-PAY-RUN-TAX-443 · Payroll Entry · deduct tax for unsubmitted tax exemption proof

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the check field `deduct_tax_for_unsubmitted_tax_exemption_proof` is optional. Its default is `0`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L144–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L144-L149) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-444"></a>

### H-PAY-RUN-TAX-444 · Payroll Entry · cost center

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `cost_center` is required. It refers to `Cost Center`. Its default is `:Company`.

**Refused when**

- The document requires a value for `cost_center` and rejects a missing value.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L150–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L150-L157) `<module>`

---

<a id="h-pay-run-tax-445"></a>

### H-PAY-RUN-TAX-445 · Payroll Entry · project

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `project` is optional. It refers to `Project`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L158–163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L158-L163) `<module>`

---

<a id="h-pay-run-tax-446"></a>

### H-PAY-RUN-TAX-446 · Payroll Entry · payment account

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `payment_account` is optional. It refers to `Account`. Fetch its value from `bank_account.account`. It can change after submission.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L169–177](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L169-L177) `<module>`

---

<a id="h-pay-run-tax-447"></a>

### H-PAY-RUN-TAX-447 · Payroll Entry · amended from

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `amended_from` is optional. It refers to `Payroll Entry`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L178–186](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L178-L186) `<module>`

---

<a id="h-pay-run-tax-448"></a>

### H-PAY-RUN-TAX-448 · Payroll Entry · salary slips created

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the check field `salary_slips_created` is optional. Its default is `0`. It is read only. Hide it on the form. Exclude it when copying.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L187–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L187-L195) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-449"></a>

### H-PAY-RUN-TAX-449 · Payroll Entry · salary slips submitted

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the check field `salary_slips_submitted` is optional. Its default is `0`. It is read only. Hide it on the form. Exclude it when copying.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L196–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L196-L204) `<module>`

---

<a id="h-pay-run-tax-450"></a>

### H-PAY-RUN-TAX-450 · Payroll Entry · bank account

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `bank_account` is optional. It refers to `Bank Account`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L214–219](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L214-L219) `<module>`

---

<a id="h-pay-run-tax-451"></a>

### H-PAY-RUN-TAX-451 · Payroll Entry · currency

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `currency` is required. It refers to `Currency`. Show it when `company` is set.

**Conditions**

- The display condition is met when `company` is set.

**Refused when**

- The document requires a value for `currency` and rejects a missing value.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L220–228](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L220-L228) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-452"></a>

### H-PAY-RUN-TAX-452 · Payroll Entry · exchange rate

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the float field `exchange_rate` is required. Show it when `company` is set. Use 9 decimal places.

**Conditions**

- The display condition is met when `company` is set.

**Refused when**

- The document requires a value for `exchange_rate` and rejects a missing value.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L229–236](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L229-L236) `<module>`

---

<a id="h-pay-run-tax-453"></a>

### H-PAY-RUN-TAX-453 · Payroll Entry · payroll payable account

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `payroll_payable_account` is required. It refers to `Account`. Show it when `company` is set.

**Conditions**

- The display condition is met when `company` is set.

**Refused when**

- The document requires a value for `payroll_payable_account` and rejects a missing value.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L237–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L237-L244) `<module>`

---

<a id="h-pay-run-tax-454"></a>

### H-PAY-RUN-TAX-454 · Payroll Entry · failure details tab

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

Show the Failure Details tab only when the payroll status is Failed. The tab definition carries a collapse dependency on the error message, but layout creates a separate section without that dependency. The standard section collapse check therefore does not collapse this tab based on the error message.

**Conditions**

- The display condition is met when `status` equals Failed.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L245–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L245-L252) `<module>`; [layout.js L358–370](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L358-L370) `<module>`; [layout.js L505–524](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L524) `<module>`; [layout.js L733–743](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L733-L743) `<module>`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="h-pay-run-tax-455"></a>

### H-PAY-RUN-TAX-455 · Payroll Entry · error message

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the text editor field `error_message` is optional. Show it when `status` equals Failed. It is read only. Exclude it when copying.

**Conditions**

- The display condition is met when `status` equals Failed.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L253–260](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L253-L260) `<module>`

---

<a id="h-pay-run-tax-456"></a>

### H-PAY-RUN-TAX-456 · Payroll Entry · status

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the select field `status` is optional. Its choices are `Draft`, `Submitted`, `Cancelled`, `Queued` and `Failed`. It is read only. Hide this field in print.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L265–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L265-L272) `<module>`

---

<a id="h-pay-run-tax-457"></a>

### H-PAY-RUN-TAX-457 · Payroll Entry · grade

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the link field `grade` is optional. It refers to `Employee Grade`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L323–328](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L323-L328) `<module>`

---

<a id="h-pay-run-tax-458"></a>

### H-PAY-RUN-TAX-458 · Payroll Entry · overtime step

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

On Payroll Entry, the select field `overtime_step` is optional. Its choices are blank, `Create` and `Submit`.

**Evidence** [payroll_entry.py L41–41](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L41-L41) `<module>`; [payroll_entry.json L329–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L329-L334) `<module>`

---

<a id="h-pay-run-tax-459"></a>

### H-PAY-RUN-TAX-459 · Payroll Period lifecycle

`naming` · trigger `metadata` · applies to Payroll Period · confidence high

Payroll Period is a standalone record without submission. The user supplies its name. The definition enables import. The definition enables change tracking.

**Evidence** [payroll_period.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L14-L14) `<module>`; [payroll_period.json L1–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.json#L1-L18) `<module>`; [payroll_period.json L50–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.json#L50-L114) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-460"></a>

### H-PAY-RUN-TAX-460 · Payroll Period roles

`permission` · trigger `permission` · applies to Payroll Period · confidence high

The Payroll Period definition grants System Manager, HR Manager and HR User these rights at the base permission level. They may create, delete, email, export, print, read, report, share and write. The Payroll Period definition grants Employee these rights at the base permission level. They may email, export, print, read, report and share.

**Evidence** [payroll_period.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L14-L14) `<module>`; [payroll_period.json L63–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.json#L63-L114) `<module>`

---

<a id="h-pay-run-tax-461"></a>

### H-PAY-RUN-TAX-461 · Payroll Period · company

`data-model` · trigger `metadata` · applies to Payroll Period · confidence high

On Payroll Period, the link field `company` is required. It refers to `Company`.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [payroll_period.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L14-L14) `<module>`; [payroll_period.json L19–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.json#L19-L26) `<module>`

---

<a id="h-pay-run-tax-462"></a>

### H-PAY-RUN-TAX-462 · Payroll Period · start date

`data-model` · trigger `metadata` · applies to Payroll Period · confidence high

On Payroll Period, the date field `start_date` must contain a date. The definition supplies no default date.

**Refused when**

- The document requires a value for `start_date` and rejects a missing value.

**Evidence** [payroll_period.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L14-L14) `<module>`; [payroll_period.json L31–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.json#L31-L36) `<module>`

---

<a id="h-pay-run-tax-463"></a>

### H-PAY-RUN-TAX-463 · Payroll Period · end date

`data-model` · trigger `metadata` · applies to Payroll Period · confidence high

On Payroll Period, the date field `end_date` must contain a date. The definition supplies no default date.

**Refused when**

- The document requires a value for `end_date` and rejects a missing value.

**Evidence** [payroll_period.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L14-L14) `<module>`; [payroll_period.json L37–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.json#L37-L42) `<module>`

---

<a id="h-pay-run-tax-464"></a>

### H-PAY-RUN-TAX-464 · Payroll Period · periods

`data-model` · trigger `metadata` · applies to Payroll Period · confidence high

On Payroll Period, the table field `periods` is optional. It refers to `Payroll Period Date`. The containing section is hidden.

**Evidence** [payroll_period.py L14–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L14-L14) `<module>`; [payroll_period.json L49–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.json#L49-L54) `<module>`; [payroll_period.json L43–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.json#L43-L48) `<module>`

---

<a id="h-pay-run-tax-465"></a>

### H-PAY-RUN-TAX-465 · Payroll Period Date lifecycle

`data-model` · trigger `metadata` · applies to Payroll Period Date · confidence high

Payroll Period Date is a child table. The definition enables change tracking. The child definition grants no separate role rights. Quick entry is enabled. The definition enables grid editing.

**Evidence** [payroll_period_date.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period_date/payroll_period_date.py#L9-L9) `<module>`; [payroll_period_date.json L1–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period_date/payroll_period_date.json#L1-L11) `<module>`; [payroll_period_date.json L20–40](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period_date/payroll_period_date.json#L20-L40) `<module>`

---

<a id="h-pay-run-tax-466"></a>

### H-PAY-RUN-TAX-466 · Payroll Period Date · start date

`data-model` · trigger `metadata` · applies to Payroll Period Date · confidence high

On Payroll Period Date, the date field `start_date` is required.

**Refused when**

- The document requires a value for `start_date` and rejects a missing value.

**Evidence** [payroll_period_date.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period_date/payroll_period_date.py#L9-L9) `<module>`; [payroll_period_date.json L12–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period_date/payroll_period_date.json#L12-L18) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-467"></a>

### H-PAY-RUN-TAX-467 · Payroll Period Date · end date

`data-model` · trigger `metadata` · applies to Payroll Period Date · confidence high

On Payroll Period Date, the date field `end_date` is required.

**Refused when**

- The document requires a value for `end_date` and rejects a missing value.

**Evidence** [payroll_period_date.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period_date/payroll_period_date.py#L9-L9) `<module>`; [payroll_period_date.json L19–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period_date/payroll_period_date.json#L19-L25) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-468"></a>

### H-PAY-RUN-TAX-468 · Payroll Settings lifecycle

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

Payroll Settings is a singleton. The definition enables change tracking. The row layout is dynamic.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L1–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L1-L37) `<module>`; [payroll_settings.json L197–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L197-L234) `<module>`

---

<a id="h-pay-run-tax-469"></a>

### H-PAY-RUN-TAX-469 · Payroll Settings roles

`permission` · trigger `permission` · applies to Payroll Settings · confidence high

The Payroll Settings definition grants System Manager these rights at the base permission level. They may create, email, print, read, share and write. The Payroll Settings definition grants HR Manager these rights at the base permission level. They may read and write.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L213–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L213-L234) `<module>`

---

<a id="h-pay-run-tax-470"></a>

### H-PAY-RUN-TAX-470 · Payroll Settings · payroll based on

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the select field `payroll_based_on` is optional. Its choices are `Leave` and `Attendance`. Its default is `Leave`.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L38–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L38-L44) `<module>`

---

<a id="h-pay-run-tax-471"></a>

### H-PAY-RUN-TAX-471 · Payroll Settings · max working hours against timesheet

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the float field `max_working_hours_against_timesheet` is optional. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L45–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L45-L50) `<module>`

---

<a id="h-pay-run-tax-472"></a>

### H-PAY-RUN-TAX-472 · Payroll Settings · include holidays in total working days

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the check field `include_holidays_in_total_working_days` is optional. Its default is `0`.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L51–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L51-L57) `<module>`

---

<a id="h-pay-run-tax-473"></a>

### H-PAY-RUN-TAX-473 · Payroll Settings · disable rounded total

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the check field `disable_rounded_total` is optional. Its default is `0`.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L58–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L58-L64) `<module>`

---

<a id="h-pay-run-tax-474"></a>

### H-PAY-RUN-TAX-474 · Payroll Settings · daily wages fraction for half day

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the float field `daily_wages_fraction_for_half_day` is optional. Its default is `0.5`. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L65–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L65-L72) `<module>`

---

<a id="h-pay-run-tax-475"></a>

### H-PAY-RUN-TAX-475 · Payroll Settings · email salary slip to employee

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the check field `email_salary_slip_to_employee` is optional. Its default is `1`.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L73–79](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L73-L79) `<module>`

---

<a id="h-pay-run-tax-476"></a>

### H-PAY-RUN-TAX-476 · Payroll Settings · encrypt salary slips in emails

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the check field `encrypt_salary_slips_in_emails` is optional. Its default is `0`. Show it when `email_salary_slip_to_employee` equals 1.

**Conditions**

- The display condition is met when `email_salary_slip_to_employee` equals 1.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L80–87](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L80-L87) `<module>`

---

<a id="h-pay-run-tax-477"></a>

### H-PAY-RUN-TAX-477 · Payroll Settings · password policy

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the data field `password_policy` is optional. Show it when `encrypt_salary_slips_in_emails` equals 1.

**Conditions**

- The display condition is met when `encrypt_salary_slips_in_emails` equals 1.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L88–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L88-L95) `<module>`

---

<a id="h-pay-run-tax-478"></a>

### H-PAY-RUN-TAX-478 · Payroll Settings · consider unmarked attendance as

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the select field `consider_unmarked_attendance_as` is optional. Its choices are `Present` and `Absent`. Show it when `payroll_based_on` equals Attendance.

**Conditions**

- The display condition is met when `payroll_based_on` equals Attendance.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L96–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L96-L102) `<module>`

---

<a id="h-pay-run-tax-479"></a>

### H-PAY-RUN-TAX-479 · Payroll Settings · show leave balances in salary slip

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the check field `show_leave_balances_in_salary_slip` is optional. Its default is `0`.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L103–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L103-L108) `<module>`

---

<a id="h-pay-run-tax-480"></a>

### H-PAY-RUN-TAX-480 · Payroll Settings · process payroll accounting entry based on employee

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the check field `process_payroll_accounting_entry_based_on_employee` is optional. Its default is `0`.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L109–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L109-L115) `<module>`

---

<a id="h-pay-run-tax-481"></a>

### H-PAY-RUN-TAX-481 · Payroll Settings · consider marked attendance on holidays

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the check field `consider_marked_attendance_on_holidays` is optional. Its default is `0`. Show it when `include_holidays_in_total_working_days` is set.

**Conditions**

- The display condition is met when `include_holidays_in_total_working_days` is set.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L152–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L152-L159) `<module>`

---

<a id="h-pay-run-tax-482"></a>

### H-PAY-RUN-TAX-482 · Payroll Settings · sender

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the link field `sender` is optional. It refers to `Email Account`. Show it when `email_salary_slip_to_employee` is set.

**Conditions**

- The display condition is met when `email_salary_slip_to_employee` is set.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L160–166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L160-L166) `<module>`

---

<a id="h-pay-run-tax-483"></a>

### H-PAY-RUN-TAX-483 · Payroll Settings · sender email

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the data field `sender_email` is optional. Fetch its value from `sender.email_id`. Show it when `sender` is set. It is read only.

**Conditions**

- The display condition is met when `sender` is set.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L167–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L167-L174) `<module>`

---

<a id="h-pay-run-tax-484"></a>

### H-PAY-RUN-TAX-484 · Payroll Settings · email template

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the link field `email_template` is optional. It refers to `Email Template`. Show it when `email_salary_slip_to_employee` is set.

**Conditions**

- The display condition is met when `email_salary_slip_to_employee` is set.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L175–181](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L175-L181) `<module>`

---

<a id="h-pay-run-tax-485"></a>

### H-PAY-RUN-TAX-485 · Payroll Settings · create overtime slip

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the check field `create_overtime_slip` is optional. Its default is `0`.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L182–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L182-L188) `<module>`

---

<a id="h-pay-run-tax-486"></a>

### H-PAY-RUN-TAX-486 · Payroll Settings · sender copy

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the link field `sender_copy` is optional. It refers to `Email Account`. Show it when `email_salary_slip_to_employee` is set.

**Conditions**

- The display condition is met when `email_salary_slip_to_employee` is set.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L189–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L189-L195) `<module>`

---

<a id="h-pay-run-tax-487"></a>

### H-PAY-RUN-TAX-487 · Payroll Settings · mandatory benefit application

`data-model` · trigger `metadata` · applies to Payroll Settings · confidence high

On Payroll Settings, the check field `mandatory_benefit_application` is optional. Its default is `0`.

**Evidence** [payroll_settings.py L12–12](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L12-L12) `<module>`; [payroll_settings.json L196–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L196-L202) `<module>`

---

<a id="h-pay-run-tax-488"></a>

### H-PAY-RUN-TAX-488 · Retention Bonus lifecycle

`naming` · trigger `metadata` · applies to Retention Bonus · confidence high

Retention Bonus is a submittable document. The default naming expression is `HR-RTB-.YYYY.-.#####`. The definition enables import. The definition enables renaming. The definition enables change tracking. During normal insertion naming follows the before-insert event. A retained import name, an amendment name, a document naming rule or the controller can supply the name before the expression is used.

**Conditions**

- Use the expression only when no earlier step has assigned a name.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L1–27](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L1-L27) `<module>`; [retention_bonus.json L120–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L120-L193) `<module>`; [document.py L730–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L730-L734) `Document.insert`; [naming.py L154–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L154-L161) `set_new_name`; [naming.py L178–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L193) `set_new_name`

---

<a id="h-pay-run-tax-489"></a>

### H-PAY-RUN-TAX-489 · Retention Bonus roles

`permission` · trigger `permission` · applies to Retention Bonus · confidence high

The Retention Bonus definition grants System Manager, HR Manager and HR User these rights at the base permission level. They may cancel, create, delete, email, export, print, read, report, share, submit and write. The Retention Bonus definition grants Employee these rights at the base permission level. They may email, export, print, read, report and share.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L134–193](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L134-L193) `<module>`

---

<a id="h-pay-run-tax-490"></a>

### H-PAY-RUN-TAX-490 · Retention Bonus · company

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the link field `company` is required. It refers to `Company`.

**Refused when**

- The document requires a value for `company` and rejects a missing value.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L28–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L28-L34) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-491"></a>

### H-PAY-RUN-TAX-491 · Retention Bonus · employee

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the link field `employee` is required. It refers to `Employee`.

**Refused when**

- The document requires a value for `employee` and rejects a missing value.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L35–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L35-L42) `<module>`

---

<a id="h-pay-run-tax-492"></a>

### H-PAY-RUN-TAX-492 · Retention Bonus · bonus payment date

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the date field `bonus_payment_date` is required.

**Refused when**

- The document requires a value for `bonus_payment_date` and rejects a missing value.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L43–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L43-L49) `<module>`

---
