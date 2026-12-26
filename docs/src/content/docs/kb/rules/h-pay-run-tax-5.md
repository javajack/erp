---
title: "H-PAY-RUN-TAX: rules 493 to 622"
description: "Rule catalogue for Payroll runs, income tax, benefits, gratuity and payroll reports, part 5 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 6 for [Payroll runs, income tax, benefits, gratuity and payroll reports](/kb/payroll/h-pay-run-tax/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-pay-run-tax-493"></a>

### H-PAY-RUN-TAX-493 · Retention Bonus · bonus amount

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the currency field `bonus_amount` is required. It uses `currency` as its currency source. It cannot be negative.

**Refused when**

- The document requires a value for `bonus_amount` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L50–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L50-L57) `<module>`

---

<a id="h-pay-run-tax-494"></a>

### H-PAY-RUN-TAX-494 · Retention Bonus · amended from

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the link field `amended_from` is optional. It refers to `Retention Bonus`. It is read only. Exclude it when copying. Hide this field in print.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L58–66](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L58-L66) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-495"></a>

### H-PAY-RUN-TAX-495 · Retention Bonus · employee name

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the data field `employee_name` is optional. Fetch its value from `employee.employee_name`. It is read only.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L71–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L71-L77) `<module>`

---

<a id="h-pay-run-tax-496"></a>

### H-PAY-RUN-TAX-496 · Retention Bonus · department

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the link field `department` is optional. It refers to `Department`. Fetch its value from `employee.department`. It is read only.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L78–85](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L78-L85) `<module>`

---

<a id="h-pay-run-tax-497"></a>

### H-PAY-RUN-TAX-497 · Retention Bonus · date of joining

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the data field `date_of_joining` is optional. Fetch its value from `employee.date_of_joining`. It is read only.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L86–92](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L86-L92) `<module>`

---

<a id="h-pay-run-tax-498"></a>

### H-PAY-RUN-TAX-498 · Retention Bonus · salary component

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the link field `salary_component` is required. It refers to `Salary Component`.

**Refused when**

- The document requires a value for `salary_component` and rejects a missing value.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L93–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L93-L99) `<module>`

---

<a id="h-pay-run-tax-499"></a>

### H-PAY-RUN-TAX-499 · Retention Bonus · currency

`data-model` · trigger `metadata` · applies to Retention Bonus · confidence high

On Retention Bonus, the link field `currency` is required. It refers to `Currency`. Show it when `docstatus` equals 1 or `employee` is set. It is read only. Hide this field in print.

**Conditions**

- The display condition is met when `docstatus` equals 1 or `employee` is set.

**Refused when**

- The document requires a value for `currency` and rejects a missing value.

**Evidence** [retention_bonus.py L13–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.py#L13-L13) `<module>`; [retention_bonus.json L100–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/retention_bonus/retention_bonus.json#L100-L109) `<module>`

---

<a id="h-pay-run-tax-500"></a>

### H-PAY-RUN-TAX-500 · Taxable Salary Slab lifecycle

`data-model` · trigger `metadata` · applies to Taxable Salary Slab · confidence high

Taxable Salary Slab is a child table. The definition enables change tracking. The child definition grants no separate role rights. Quick entry is enabled. The definition enables grid editing.

**Evidence** [taxable_salary_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.py#L9-L9) `<module>`; [taxable_salary_slab.json L1–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.json#L1-L15) `<module>`; [taxable_salary_slab.json L54–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.json#L54-L72) `<module>`

---

<a id="h-pay-run-tax-501"></a>

### H-PAY-RUN-TAX-501 · Taxable Salary Slab · from amount

`data-model` · trigger `metadata` · applies to Taxable Salary Slab · confidence high

On Taxable Salary Slab, the currency field `from_amount` is required. It uses `currency` as its currency source. Its default is `0`. It cannot be negative.

**Refused when**

- The document requires a value for `from_amount` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [taxable_salary_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.py#L9-L9) `<module>`; [taxable_salary_slab.json L16–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.json#L16-L25) `<module>`

---

<a id="h-pay-run-tax-502"></a>

### H-PAY-RUN-TAX-502 · Taxable Salary Slab · to amount

`data-model` · trigger `metadata` · applies to Taxable Salary Slab · confidence high

On Taxable Salary Slab, the currency field `to_amount` is optional. It uses `currency` as its currency source. It cannot be negative.

**Refused when**

- A value below zero violates the field’s nonnegative constraint.

**Evidence** [taxable_salary_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.py#L9-L9) `<module>`; [taxable_salary_slab.json L26–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.json#L26-L33) `<module>`

---

<a id="h-pay-run-tax-503"></a>

### H-PAY-RUN-TAX-503 · Taxable Salary Slab · percent deduction

`data-model` · trigger `metadata` · applies to Taxable Salary Slab · confidence high

On Taxable Salary Slab, the percent field `percent_deduction` is required. Its default is `0`. It cannot be negative.

**Refused when**

- The document requires a value for `percent_deduction` and rejects a missing value.
- A value below zero violates the field’s nonnegative constraint.

**Evidence** [taxable_salary_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.py#L9-L9) `<module>`; [taxable_salary_slab.json L34–42](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.json#L34-L42) `<module>`

---

<a id="h-pay-run-tax-504"></a>

### H-PAY-RUN-TAX-504 · Taxable Salary Slab · condition

`data-model` · trigger `metadata` · applies to Taxable Salary Slab · confidence high

On Taxable Salary Slab, the code field `condition` is optional.

**Evidence** [taxable_salary_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.py#L9-L9) `<module>`; [taxable_salary_slab.json L43–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.json#L43-L48) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-505"></a>

### H-PAY-RUN-TAX-505 · Accrued Earnings Report access

`permission` · trigger `report:Accrued Earnings Report` · applies to Accrued Earnings Report · confidence high

The report is enabled against Employee Benefit Ledger. Its registered roles are System Manager, HR Manager and HR User. The report definition omits an automatic total row and does not request prepared execution.

**Evidence** [accrued_earnings_report.js L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.js#L4-L9) `<module>`; [accrued_earnings_report.json L1–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.json#L1-L35) `<module>`

---

<a id="h-pay-run-tax-506"></a>

### H-PAY-RUN-TAX-506 · Bank Remittance access

`permission` · trigger `report:Bank Remittance` · applies to Bank Remittance · confidence high

The report is enabled against Payroll Entry. Its registered roles are HR Manager. The report definition omits an automatic total row and does not request prepared execution.

**Evidence** [bank_remittance.js L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.js#L4-L9) `<module>`; [bank_remittance.json L1–25](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/bank_remittance/bank_remittance.json#L1-L25) `<module>`

---

<a id="h-pay-run-tax-507"></a>

### H-PAY-RUN-TAX-507 · Employee CTC Break-up access

`permission` · trigger `report:Employee CTC Break-up` · applies to Employee CTC Break-up · confidence high

The report is enabled against Salary Slip. Its registered roles are HR Manager, System Manager, HR User and Employee. The report definition omits an automatic total row and does not request prepared execution.

**Evidence** [employee_ctc_break_up.js L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.js#L4-L9) `<module>`; [employee_ctc_break_up.json L1–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.json#L1-L37) `<module>`

---

<a id="h-pay-run-tax-508"></a>

### H-PAY-RUN-TAX-508 · Income Tax Computation access

`permission` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

The report is enabled against Salary Slip. Its registered roles are Employee, HR User, HR Manager and Employee Self Service. The report definition omits an automatic total row and does not request prepared execution.

**Evidence** [income_tax_computation.js L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.js#L4-L9) `<module>`; [income_tax_computation.json L1–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.json#L1-L37) `<module>`

---

<a id="h-pay-run-tax-509"></a>

### H-PAY-RUN-TAX-509 · Income Tax Deductions access

`permission` · trigger `report:Income Tax Deductions` · applies to Income Tax Deductions · confidence high

The report is enabled against Salary Slip. Its registered roles are HR User, HR Manager, Employee and Employee Self Service. The report definition omits an automatic total row and does not request prepared execution.

**Evidence** [income_tax_deductions.js L4–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.js#L4-L8) `<module>`; [income_tax_deductions.json L1–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.json#L1-L36) `<module>`

---

<a id="h-pay-run-tax-510"></a>

### H-PAY-RUN-TAX-510 · Salary Payments Based On Payment Mode access

`permission` · trigger `report:Salary Payments Based On Payment Mode` · applies to Salary Payments Based On Payment Mode · confidence high

The report is enabled against Salary Slip. Its registered roles are HR User, HR Manager and Employee. The report definition omits an automatic total row and does not request prepared execution.

**Evidence** [salary_payments_based_on_payment_mode.js L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.js#L4-L9) `<module>`; [salary_payments_based_on_payment_mode.json L1–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_based_on_payment_mode/salary_payments_based_on_payment_mode.json#L1-L31) `<module>`

---

<a id="h-pay-run-tax-511"></a>

### H-PAY-RUN-TAX-511 · Salary Payments via ECS access

`permission` · trigger `report:Salary Payments via ECS` · applies to Salary Payments via ECS · confidence high

The report is enabled against Salary Slip. Its registered roles are HR Manager and HR User. The report definition omits an automatic total row and does not request prepared execution.

**Evidence** [salary_payments_via_ecs.js L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.js#L4-L9) `<module>`; [salary_payments_via_ecs.json L1–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.json#L1-L28) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-512"></a>

### H-PAY-RUN-TAX-512 · Salary Register access

`permission` · trigger `report:Salary Register` · applies to Salary Register · confidence high

The report is enabled against Salary Slip. Its registered roles are HR User and HR Manager. The report definition requests an automatic total row and does not request prepared execution.

**Evidence** [salary_register.js L4–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.js#L4-L9) `<module>`; [salary_register.json L1–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.json#L1-L28) `<module>`

---

<a id="h-pay-run-tax-513"></a>

### H-PAY-RUN-TAX-513 · Advanced assignment filter changes

`defaulting` · trigger `client` · applies to Bulk Salary Structure Assignment · confidence high

On filter changes retain only conditions with truthy values and pass the field, operator and value without the document type. Refresh employees. A zero filter value is discarded too.

**Conditions**

- Only truthy filter values survive.

**Evidence** [bulk_salary_structure_assignment.js L4–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L4-L8) `<module>`; [bulk_salary_structure_assignment.js L97–106](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L97-L106) `<module>`; [index.js L52–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L52-L70) `<module>`

---

<a id="h-pay-run-tax-514"></a>

### H-PAY-RUN-TAX-514 · Bulk form prerequisites

`validation` · trigger `client` · applies to Bulk Salary Structure Assignment · confidence high

Collect only employee, base and variable from each checked grid row and separately track employees with falsy base pay. Scan required controls except the temporary new name, reporting all missing labels together before checking the selection. With a valid selection, warn with a list of the flagged employee identifiers and require acceptance to continue, then ask for confirmation stating the number of checked employees. Skip that warning when all bases are truthy. Only confirmation sends the checked values with the form frozen.

**Conditions**

- Assignment requires all mandatory values and at least one checked row. A falsy base adds a warning before count confirmation.

**Refused when**

- List all missing required fields before continuing.
- Without checked rows request an employee selection.

**Evidence** [bulk_salary_structure_assignment.js L246–258](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L246-L258) `<module>`; [index.js L29–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L29-L50) `<module>`; [bulk_salary_structure_assignment.js L259–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L259-L299) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-515"></a>

### H-PAY-RUN-TAX-515 · Queued cancellation locking

`automation` · trigger `cancel` · applies to Payroll Entry · confidence high

For queued cancellation prefer the internal cancel action, check and lock the run and enqueue after commit with rollback unlocking. The worker reloads and unlocks before invoking the action. On exception roll back and comment with the last message or traceback. Notify of the update afterward.

**Conditions**

- More than 50 slips trigger the queued path.

**Refused when**

- A failed background action rolls back and records the error on the run.

**Evidence** [payroll_entry.py L146–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L146-L158) `PayrollEntry.cancel`; [document.py L2215–2242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2215-L2242) `<module>`; [document.py L3785–3801](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3785-L3801) `<module>`

---

<a id="h-pay-run-tax-516"></a>

### H-PAY-RUN-TAX-516 · Missing holiday assignments

`validation` · trigger `called-by:get_payroll_period_days` · applies to Payroll Period · confidence high

When holidays are excluded from period working days, request employee and company holiday ranges with exceptions enabled, retaining weekly holidays. The employee master supplies the company for this holiday lookup.

**Conditions**

- Holiday inclusion is off and there is no resolved range.

**Refused when**

- Stop with the employee, company, date and a request to assign a holiday list.

**Evidence** [payroll_period.py L73–77](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L73-L77) `get_payroll_period_days`; [utils.py L740–745](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L740-L745) `get_holiday_dates_for_employee`; [utils.py L748–764](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L748-L764) `get_holidays_for_employee`; [holiday_list.py L120–135](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L120-L135) `get_holiday_list_ranges_for_employee`; [holiday_list.py L162–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L162-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`

---

<a id="h-pay-run-tax-517"></a>

### H-PAY-RUN-TAX-517 · Withholding parent status

`state` · trigger `called-by:_update_salary_withholdings` · applies to Payroll Entry, Salary Withholding · confidence high

After cycle updates set submitted withholding to Released only if every cycle is released. Otherwise it remains Withheld. Draft and cancelled parents retain the status corresponding to their document state.

**Conditions**

- Only submitted parents depend on cycle flags.

**Evidence** [payroll_entry.py L1100–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1100-L1109) `PayrollEntry.make_bank_entry`; [salary_withholding.py L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L196-L208) `_update_salary_withholdings`; [salary_withholding.py L46–60](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_withholding/salary_withholding.py#L46-L60) `SalaryWithholding.set_status`

---

<a id="h-pay-run-tax-518"></a>

### H-PAY-RUN-TAX-518 · Prepare employee email

`automation` · trigger `called-by:email_salary_slip` · applies to Payroll Entry, Salary Slip · confidence high

Address the slip to the employee’s preferred email. Default to a period subject and attachment notice. If a template exists render its subject and response with slip fields. For encryption interpolate the policy using cached employee fields, displaying dates and datetimes in system format while retaining date attributes. Include a policy hint only in the default encrypted message.

**Conditions**

- Email is enabled. A configured template replaces both defaults and encryption requires the encryption switch.

**Settings**

- Payroll Settings `email_template` supplies content and `encrypt_salary_slips_in_emails` enables `password_policy`.

**Edge cases**

- The password is built whenever encryption is on, even when the employee turns out to have no email address, so a policy that cannot be filled in fails in that case too.

**Evidence** [payroll_entry.py L358–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L358-L361) `PayrollEntry.email_salary_slip`; [salary_slip.py L2314–2333](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2314-L2333) `SalarySlip.email_salary_slip`; [salary_slip.py L2593–2601](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2593-L2601) `<module>`; [salary_slip.py L2604–2629](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2604-L2629) `<module>`

---

<a id="h-pay-run-tax-519"></a>

### H-PAY-RUN-TAX-519 · Queue salary slip delivery

`automation` · trigger `called-by:email_salary_slip` · applies to Payroll Entry, Salary Slip · confidence high

With a recipient, attach the slip print named for the document with any password, use the configured sender and reference the slip. Hold future postings until posting date. Enqueue mail asynchronously on the short queue with timeout 300 outside tests and send directly in tests. Warn and skip if the employee has no email.

**Conditions**

- The batch email switch is enabled and a preferred address exists. Delay only for a future date.

**Settings**

- Payroll Settings `sender_email` supplies the sender.

**Evidence** [payroll_entry.py L358–361](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L358-L361) `PayrollEntry.email_salary_slip`; [salary_slip.py L2334–2353](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2334-L2353) `SalarySlip.email_salary_slip`

---

<a id="h-pay-run-tax-520"></a>

### H-PAY-RUN-TAX-520 · Purge queued slip mail

`state` · trigger `on_cancel, on_trash` · applies to Payroll Entry, Salary Slip · confidence high

On salary slip cancellation or deletion find unsent mail by exact slip reference and Not Sent status. Delete queue recipients before deleting those queue entries. On deletion attempt to reclaim the final series number only for the default naming series.

**Conditions**

- Only unsent matching mail is removed. A custom series skips series recovery.

**Evidence** [payroll_entry.py L162–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L162-L169) `PayrollEntry.delete_linked_salary_slips`; [salary_slip.py L281–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L281-L288) `SalarySlip.on_trash`; [salary_slip.py L246–254](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L254) `SalarySlip.on_cancel`; [salary_slip.py L256–267](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L256-L267) `SalarySlip.delete_unsent_emails`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-521"></a>

### H-PAY-RUN-TAX-521 · Timesheet hours alert

`defaulting` · trigger `validate` · applies to Payroll Settings, Salary Slip · confidence high

During slip validation a truthy maximum causes a warning for timesheet pay when total hours exceed the integer portion of the limit. Equal hours, a falsy maximum or ordinary payroll skip the warning. Validation continues.

**Conditions**

- Timesheet mode is enabled, the configured maximum is truthy and recorded hours exceed its integer conversion.

**Settings**

- Payroll Settings `max_working_hours_against_timesheet` sets the warning threshold.

**Evidence** [salary_slip.py L135–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L135-L169) `SalarySlip.validate`; [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [payroll_settings.json L45–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L45-L50) `<module>`

---

<a id="h-pay-run-tax-522"></a>

### H-PAY-RUN-TAX-522 · Leave balance snapshot

`defaulting` · trigger `validate` · applies to Payroll Settings, Salary Slip · confidence high

During slip validation clear the leave table even when display is disabled, its default. When enabled, check leave access and use the slip end as the balance date and the cutoff for taken and pending leave. Append each allocated type with allocated, expired, used, pending and available days. Use the integer system float precision or two places when falsy, following [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230). Expired days are the positive part of allocated less remaining and used, before rounding.

**Conditions**

- Leave display must be enabled. With no application supplied the user must be the employee login, the leave approver or have Employee read rights. Use the employee approver or the first indexed department leave approver.

**Settings**

- Payroll Settings `show_leave_balances_in_salary_slip` defaults off. System Settings `float_precision` controls the snapshot.

**Refused when**

- An unauthorized user receives a permission error before allocation lookup.

**Evidence** [salary_slip.py L157–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L157-L157) `SalarySlip.validate`; [salary_slip.py L2522–2541](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2522-L2541) `SalarySlip.add_leave_balances`; [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [payroll_settings.json L103–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L103-L108) `<module>`; [leave_application.py L1009–1052](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1009-L1052) `get_leave_details`; [leave_application.py L1573–1583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1573-L1583) `get_employee_leave_approver`; [leave_application.py L1601–1614](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1601-L1614) `validate_leave_access`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-523"></a>

### H-PAY-RUN-TAX-523 · Holiday denominator

`calculation` · trigger `called-by:get_working_days_details` · applies to Payroll Settings, Salary Slip · confidence high

Preview writes inclusive calendar days to working and payment days and returns. Otherwise resolve holidays even with inclusion enabled, before checking the payroll basis. Use submitted employee assignments with company fallback and earlier gap resolution as in [H-PAY-RUN-TAX-074](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-074). Inclusion keeps the full list of working dates and treats all holiday dates as full holidays for attendance filtering. With inclusion off, separately fetch half holidays, remove only full holidays from the date list and subtract one per full holiday and a fixed half per half holiday from the count. Zero adjusted days pass this check.

**Conditions**

- Only nonpreview calculations resolve holidays and require a payroll basis. Subtraction requires holiday inclusion off, the default.

**Settings**

- Payroll Settings `include_holidays_in_total_working_days` controls holiday removal.

**Refused when**

- If neither the employee nor the company has a resolvable list, stop and request a holiday assignment for the employee, company and date.
- A negative adjusted count stops calculation because holidays exceed the interval.
- A missing payroll basis requires configuring working days in payroll settings.

**Formula**

Working days = inclusive days − excluded full holidays − 0.5 × excluded half holidays.

**Evidence** [salary_slip.py L480–526](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L526) `SalarySlip.get_working_days_details`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [payroll_settings.json L38–44](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L38-L44) `<module>`; [payroll_settings.json L51–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L51-L57) `<module>`; [salary_slip.py L721–736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L721-L736) `SalarySlip.get_holidays_for_employee`; [salary_slip.py L738–756](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L738-L756) `SalarySlip.get_half_day_holidays_for_employee`; [holiday_list.py L8–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L8-L36) `get_holiday_dates_between`; [holiday_list.py L67–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L117) `get_holidays_in_ranges_map`; [holiday_list.py L120–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L120-L134) `get_holiday_list_ranges_for_employee`; [holiday_list.py L137–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L137-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L179–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L215) `fill_uncovered_dates_with_assigned_holiday_list`; [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`; [holiday_list.py L309–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L339) `build_effective_date_ranges_for_holiday_assignments`; [holiday_list.py L342–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L342-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-524"></a>

### H-PAY-RUN-TAX-524 · Attendance adjustments to payment days

`calculation` · trigger `called-by:get_working_days_details` · applies to Payroll Settings, Salary Slip · confidence high

Outside preview store calculated absence in Attendance mode and derive unpaid leave from attendance or otherwise from leave applications. Replace a falsy leave override with the calculation, but retain and warn on a different truthy override. Write unpaid leave and working days. If initial payable days are no greater than unpaid leave, set payment days to zero and skip all further absence deductions. Otherwise subtract unpaid leave and, in Attendance mode, subtract recorded absence and apply the adjustments below. Finally verify and add any positive correction even after the zero branch.

**Conditions**

- Preview bypasses adjustments. Absence deductions require Attendance and initial days greater than unpaid leave. Unmarked days count only under Absent. Half absences are independent of that setting. Only positive corrections require verification.

**Steps**

1. For Absent treatment add unmarked days to absence and subtract them from pay days. Falsy treatment defaults to Present.
2. Count submitted Half Day records with absent remainder for this employee within actual employment dates. Unless holiday inclusion and holiday attendance are both enabled, exclude only dates in the full holiday list. With inclusion off half holidays therefore still qualify.
3. Increase absence and reduce pay days by that count times the numeric wage fraction or 0.5 if falsy. No further floor applies.
4. Sum reversal days on submitted Payroll Corrections for this employee joined to slips matching both dates exactly. Use zero for a missing sum. Add the positive correction only on exact equality.

**Settings**

- Payroll Settings `daily_wages_fraction_for_half_day` falls back to 0.5. `consider_unmarked_attendance_as` defaults to Present and `consider_marked_attendance_on_holidays` requires holiday inclusion.

**Refused when**

- A mismatch stops calculation with proposed and actual reversal days, employee and dates.

**Formula**

Additional absence = eligible unmarked days + qualifying half absence count × daily wage fraction.

**Evidence** [payroll_settings.py L13–17](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L13-L17) `PayrollSettings.validate`; [salary_slip.py L480–499](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L480-L499) `SalarySlip.get_working_days_details`; [salary_slip.py L528–583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L583) `SalarySlip.get_working_days_details`; [salary_slip.py L605–621](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L605-L621) `SalarySlip.get_half_absent_days`; [salary_slip.py L501–515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L501-L515) `SalarySlip.get_working_days_details`; [salary_slip.py L121–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L121-L126) `SalarySlip.actual_start_date`; [salary_slip.py L128–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L128-L133) `SalarySlip.actual_end_date`; [salary_slip.py L2755–2783](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2755-L2783) `verify_lwp_days_corrected`; [payroll_settings.json L96–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L96-L102) `<module>`; [payroll_settings.json L152–159](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L152-L159) `<module>`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="h-pay-run-tax-525"></a>

### H-PAY-RUN-TAX-525 · Unmarked days for pay

`calculation` · trigger `called-by:get_unmarked_days` · applies to Payroll Settings, Salary Slip · confidence high

Deduct days before joining and after relief from working days, weighting excluded full holidays zero and half holidays by half. Subtract submitted attendance within actual dates excluding full holidays and halving counts on half holidays. When holidays are included also subtract holiday dates within actual dates. Count every submitted mark regardless of status, without deduplication. Count included holiday dates once each inside employment. Do not clamp a negative unmarked result. The payment calculation calls this only for Attendance with Absent treatment and initial pay days above unpaid leave.

**Conditions**

- The caller requests the count. Holiday inclusion uses full calendar days outside employment.

**Formula**

Unmarked = total working days − outside days − weighted marks − included holidays.

**Evidence** [salary_slip.py L585–603](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L585-L603) `SalarySlip.get_unmarked_days`; [salary_slip.py L623–655](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L623-L655) `SalarySlip._get_days_outside_period`; [salary_slip.py L657–666](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L657-L666) `SalarySlip._get_number_of_holidays`; [salary_slip.py L668–693](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L668-L693) `SalarySlip._get_marked_attendance_days`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L555–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L555-L571) `SalarySlip.get_working_days_details`; [payroll_settings.json L96–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L96-L102) `<module>`; [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`

---

<a id="h-pay-run-tax-526"></a>

### H-PAY-RUN-TAX-526 · Choose proof or declaration

`calculation` · trigger `called-by:compute_taxable_earnings_for_year and compute_income_tax_breakup` · applies to Payroll Entry, Salary Slip · confidence high

Force proof mode when the slip ends on or after period close. If the tax slab permits exemptions, take the submitted proof amount in proof mode or the submitted declaration total otherwise for that employee and period. Missing or falsy values yield zero without switching source. Add any standard exemption even when personal exemptions are disabled. Use one cached value without a company predicate. Convert a truthy standard amount numerically before addition. The tax breakdown shown on the slip reads the same total again and subtracts the standard exemption amount to show the declared part.

**Conditions**

- Only permitted personal relief uses documents. Period close overrides the run flag.

**Settings**

- Payroll Entry `deduct_tax_for_unsubmitted_tax_exemption_proof` selects proof mode.

**Formula**

Slip exemption = chosen personal total + standard slab amount.

**Evidence** [salary_slip.py L1002–1010](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1002-L1010) `SalarySlip.compute_taxable_earnings_for_year`; [salary_slip.py L2255–2280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2255-L2280) `SalarySlip.get_total_exemption_amount`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `Database.get_value`; [salary_slip.py L1088–1090](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1088-L1090) `SalarySlip.compute_income_tax_breakup`; [payroll_entry.py L280–293](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L280-L293) `PayrollEntry.create_salary_slips`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-527"></a>

### H-PAY-RUN-TAX-527 · Annual slip tax inputs

`calculation` · trigger `called-by:compute_taxable_earnings_for_year` · applies to Income Tax Slab, Salary Slip · confidence high

With selected tax components, a payroll period, structure and validated slab, sum nonflexible taxable earnings on submitted employee slips whose two dates each lie between period opening and this slip start inclusive. Add assignment opening earnings only for an assignment starting on or after period opening. Deduct nonflexible exempt deductions over the same interval only when permitted. Preserve prior, current and projected structured bases before exemptions by restoring their corresponding exempt deductions. Round the remaining factor to the nearest integer with even ties, subtract one and multiply full-cycle structured taxable pay by that result. Use payment-day values for current structured and supplemental pay, including future recurring supplements and permitted deduction offsets.

**Conditions**

- Annual calculation requires a tax component, payroll period and salary structure. Personal offsets require slab permission. Recurrence requires a truthy additional amount and recurring flag.

**Steps**

1. At or beyond period close force submitted proof mode before computing exemptions under [H-PAY-RUN-TAX-526](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-526). Set unclaimed taxable benefits to zero.
2. Sum submitted other income for the employee, period and company or use zero. Add prior, current and projected structured amounts, supplemental pay, other income and unclaimed benefits, then subtract exemptions.
3. Subtract only current supplements flagged for immediate full taxation to get the structured tax basis.

**Formula**

Structured basis = `total_taxable_earnings` − `current_additional_earnings_with_full_tax`.

**Evidence** [salary_slip.py L992–1029](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L992-L1029) `SalarySlip.compute_taxable_earnings_for_year`; [salary_slip.py L2282–2295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2282-L2295) `SalarySlip.get_income_form_other_sources`; [salary_slip.py L1736–1743](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1743) `SalarySlip.add_tax_components`; [salary_slip.py L1031–1063](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1031-L1063) `SalarySlip.compute_current_and_future_taxable_earnings`; [salary_slip.py L2033–2046](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2033-L2046) `SalarySlip.get_taxable_earnings_for_prev_period`; [salary_slip.py L2048–2051](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2048-L2051) `SalarySlip.get_opening_for`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L2112–2163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2112-L2163) `SalarySlip.get_taxable_earnings`; [salary_slip.py L2165–2190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2165-L2190) `SalarySlip.get_future_recurring_period`; [salary_slip.py L2192–2201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2192-L2201) `SalarySlip.get_future_recurring_additional_amount`; [salary_slip.py L2255–2280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2255-L2280) `SalarySlip.get_total_exemption_amount`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`; [salary_slip.py L1711–1739](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1711-L1739) `SalarySlip.add_tax_components`; [salary_slip.py L2009–2011](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2009-L2011) `SalarySlip.get_income_tax_slabs`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-528"></a>

### H-PAY-RUN-TAX-528 · Prior withholding

`calculation` · trigger `called-by:calculate_variable_tax` · applies to Income Tax Slab, Salary Slip · confidence high

Sum nonflexible variable tax deduction amounts for any supplied component on the employee’s submitted slips with both dates between period opening and current slip start inclusive. Include assignment opening tax only when the assignment starts on or after period opening. Use zero for missing values. A falsy component removes the component predicate and sums across qualifying components. No company, run, parent type or total-inclusion filter applies.

**Conditions**

- Both dates must fall in range and the submitted employee slip must have a nonflexible variable deduction. Match the component only when supplied. Opening credit requires assignment start at or after period opening.

**Formula**

Prior withholding = qualifying deduction sum + `tax_deducted_till_date`.

**Evidence** [salary_slip.py L1941–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1941-L1953) `SalarySlip.calculate_variable_tax`; [salary_slip.py L2048–2051](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2048-L2051) `SalarySlip.get_opening_for`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L2098–2110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2098-L2110) `SalarySlip.get_tax_paid_in_period`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-529"></a>

### H-PAY-RUN-TAX-529 · Spread annual tax

`calculation` · trigger `called-by:calculate_variable_tax` · applies to Income Tax Slab, Salary Slip · confidence high

Use the remaining period factor from slip start through the earlier of relief and period end. For monthly pay use the month offset, adding one if the end day reaches the start day. For other frequencies divide inclusive remaining days by inclusive slip days. Use actual slip evaluation data to compute annual structured slab tax, with zero tax and charges through the relief limit. An Additional Salary tax override supplies the current structured amount and keeps the share at one. Otherwise inspect the first matching deduction without a supplement or fall back to the component master. For payment-day dependence and nonzero integer working days use numeric paid days divided by those integer days, otherwise use one.

**Conditions**

- The slip has a payroll period. Proration requires no override, payment-day dependence and a nonzero integer denominator. Ordinary division requires a positive adjusted factor.

**Steps**

1. Replace the current cycle in the unrounded remaining factor by its payment share.
2. Without an override divide annual structured tax less prior withholding by that adjusted factor if positive, otherwise use zero. This intermediate amount precedes [H-PAY-RUN-TAX-530](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-530).

**Formula**

Ordinary current tax = (annual structured tax − prior withholding) / (`remaining_sub_periods` − 1 + payment day share) when denominator is positive.

**Evidence** [income_tax_slab.py L22–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L22-L31) `calculate_tax_by_tax_slab`; [salary_slip.py L1946–1978](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1946-L1978) `SalarySlip.calculate_variable_tax`; [salary_slip.py L927–937](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L927-L937) `SalarySlip.calculate_net_pay`; [payroll_period.py L99–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L137) `get_period_factor`; [utils.py L1083–1094](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1083-L1094) `get_exact_month_diff`; [salary_slip.py L1941–1945](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1941-L1945) `SalarySlip.calculate_variable_tax`; [salary_slip.py L1980–1996](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1980-L1996) `SalarySlip.calculate_variable_tax`; [salary_slip.py L2632–2651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2632-L2651) `get_salary_component_data`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-530"></a>

### H-PAY-RUN-TAX-530 · Tax additional earnings immediately

`calculation` · trigger `called-by:calculate_variable_tax` · applies to Income Tax Slab, Salary Slip · confidence high

For a truthy full tax addition recompute inclusive tax on the whole basis and subtract annual structured tax. Otherwise use zero difference. Add this difference only without a tax override. Floor current tax at zero and record it and its payment day weighted amount with the intermediate figures per component. Use numeric conversion without precision rounding. Save prior tax, annual and current structured tax, immediate additional tax, current tax and its weighted amount in the component map. A full-tax supplement still triggers recalculation under an override.

**Conditions**

- A full tax addition triggers recalculation and an override suppresses adding the difference.

**Formula**

Weighted tax = max(0, current structured amount + applicable difference) × payment day share.

**Evidence** [income_tax_slab.py L29–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L29-L43) `calculate_tax_by_tax_slab`; [salary_slip.py L1980–2007](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1980-L2007) `SalarySlip.calculate_variable_tax`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

---

<a id="h-pay-run-tax-531"></a>

### H-PAY-RUN-TAX-531 · Tax expression data precedence

`report` · trigger `called-by:get_data_for_eval (salary slip evaluation and variable tax, Income Tax Computation report) and _get_component_eval_context (assignment evaluation)` · applies to Income Tax Computation, Salary Slip, Salary Structure Assignment · confidence high

Start with zero component abbreviations and new slip defaults, replacing absent numeric defaults by zero. Overlay assignment then employee then slip excluding the slip’s cost to company. Finally overlay actual amounts by abbreviation in earnings, deductions and employer contribution order, substituting zero when falsy. Allowed globals include integer and float conversion, ordinary and configured rounding, date construction and conversion, month boundaries, ceiling, floor, minimum and maximum. If no assignment is attached, fetch the latest submitted one for the employee and structure effective by the actual start. A separate shallow copy receives default amounts by abbreviation instead of actual amounts. Assignment evaluation starts from the same shared context of defaults, assignment and employee, without the slip overlay, and sets its own cycle values ([H-PAY-RUN-TAX-600](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-600)).

**Conditions**

- Employee data overlays assignment only when present.

**Refused when**

- If no assignment matches, request an assignment effective by the employee’s actual start date.

**Evidence** [income_tax_computation.py L530–550](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L530-L550) `IncomeTaxComputationReport.get_data_for_eval`; [salary_slip.py L79–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L79-L81) `SalarySlip.__init__`; [salary_slip.py L1381–1404](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1381-L1404) `SalarySlip.get_data_for_eval`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`; [utils.py L57–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L57-L71) `<module>`; [utils.py L77–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L77-L86) `get_component_abbr_map`; [utils.py L89–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L89-L96) `get_salary_slip_field_defaults`; [utils.py L99–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L99-L115) `get_component_eval_context`; [salary_slip.py L896–918](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L896-L918) `SalarySlip.set_salary_structure_assignment`; [salary_structure_assignment.py L438–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L438-L456) `SalaryStructureAssignment._get_component_eval_context`

---

<a id="h-pay-run-tax-532"></a>

### H-PAY-RUN-TAX-532 · Periodic flexible benefit

`calculation` · trigger `called-by:add_employee_benefits` · applies to Employee Benefit Ledger, Salary Slip · confidence high

During the earnings pass after supplements, stop without a period. Prefer a submitted employee application for the period. If none exists and applications are optional, use the slip assignment. Stop without a parent. Join that parent’s detail rows to components flagged both flexible and accrual without an enabled filter, explicit ordering or deduplication. For each row divide annual allowance by the full period factor or take zero for a zero factor.

**Conditions**

- Only earnings with a period, eligible parent and matching details proceed. Day-dependent rows divide by integer working days without a zero guard. Component settings control the payout path and second rounding.

**Steps**

1. For Monthly use the original period month offset plus one if the end day reaches the opening day. Otherwise divide inclusive period days by inclusive slip days.
2. Prorate day-dependent amounts by numeric payment days over integer working days. Sum ledger amounts by component and transaction type for the employee, selected components and period without a company or date test. Missing totals are zero.
3. Apply [H-PAY-RUN-TAX-533](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-533) or [H-PAY-RUN-TAX-534](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-534) for closing or claim methods. Other methods retain the initial accrual. Round at Employee Benefit Detail amount precision, then optionally to whole units using [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230). Write the amount and accrual flag back before staging.

**Settings**

- Payroll Settings `mandatory_benefit_application` defaults off and prevents assignment fallback when enabled.
- Salary Component `round_to_the_nearest_integer` requests the second rounding.

**Refused when**

- A zero integer working-day divisor on a day-dependent row causes division failure.

**Formula**

Initial accrual = `yearly_amount` / `total_sub_periods` × applicable day share.

**Evidence** [salary_slip.py L1442–1476](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1442-L1476) `SalarySlip.add_employee_benefits`; [salary_slip.py L1518–1559](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1518-L1559) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1561–1578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1561-L1578) `SalarySlip._get_benefit_ledger_entries`; [salary_slip.py L2547–2578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2547-L2578) `get_benefits_details_parent`; [payroll_settings.json L196–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L196-L202) `<module>`; [payroll_period.py L99–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L137) `get_period_factor`; [utils.py L1083–1094](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1083-L1094) `get_exact_month_diff`; [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1580–1594](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1580-L1594) `SalarySlip._get_benefit_amount_and_transaction_type`; [salary_slip.py L1478–1515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1478-L1515) `SalarySlip.add_current_period_employee_benefits`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-533"></a>

### H-PAY-RUN-TAX-533 · End of period benefit payout

`calculation` · trigger `called-by:_get_final_period_benefit_payout` · applies to Employee Benefit Ledger, Salary Slip · confidence high

For a benefit that accrues and is paid at the end of the payroll period, the amounts of slip earnings rows of the same component that carry an Additional Salary are added to the payouts already in the ledger. The current cycle amount is reduced to the annual amount less prior accruals only when that remainder is strictly positive and smaller than the current amount. Before the period closes the result stays an accrual. When the slip end date reaches the period end date, the payout is prior accruals plus the current amount less the augmented payouts, floored at zero.

**Conditions**

- The payout method defers settlement to period close.

**Edge cases**

- A remainder of zero or below does not cap the current amount, so accrual continues at the full cycle share once the annual amount has already been reached.

**Formula**

Final payout = max(0, prior accrual + adjusted current amount − augmented paid total).

**Evidence** [employee_benefit_ledger.py L43–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L43-L54) `create_employee_benefit_ledger_entry`; [salary_slip.py L1522–1524](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1522-L1524) `SalarySlip.get_current_period_employee_benefit_amounts`; [salary_slip.py L1580–1618](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1580-L1618) `<module>`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-534"></a>

### H-PAY-RUN-TAX-534 · Claim accrual adjustment

`calculation` · trigger `called-by:_get_claim_based_benefit_payout` · applies to Employee Benefit Ledger, Salary Slip · confidence high

For pay on claim add matching supplemental earnings to prior payouts. Reduce the current amount by any excess of augmented payments over prior accruals. Cap at annual allowance less previous accruals only for a strictly positive smaller remainder. Keep as accrual unless final cycle and final payout enabled, then switch to payout.

**Conditions**

- Only the last cycle with `final_cycle_accrual_payout` enabled converts the balance to payment.

**Edge cases**

- The reduction for overpayment can make the current amount negative; it is then not capped, and unless the final payout floors it at zero the row is skipped as non-positive ([H-PAY-RUN-TAX-535](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-535)).

**Formula**

Final payment = max(0, prior accrual + adjusted current amount − augmented payouts).

**Evidence** [employee_benefit_ledger.py L43–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L43-L54) `create_employee_benefit_ledger_entry`; [salary_slip.py L1589–1594](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1589-L1594) `SalarySlip._get_benefit_amount_and_transaction_type`; [salary_slip.py L1620–1651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1620-L1651) `SalarySlip._get_claim_based_benefit_payout`; [salary_slip.py L1480–1482](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1480-L1482) `SalarySlip.add_current_period_employee_benefits`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-535"></a>

### H-PAY-RUN-TAX-535 · Stage benefit transactions

`posting` · trigger `called-by:calculate_component_amounts` · applies to Employee Benefit Ledger, Salary Slip · confidence high

Skip nonpositive or nonflexible periodic results. Append accruals to accrued benefits and update earnings for payouts. Stage corresponding ledger movements including the annual allowance. Independently stage nonzero supplemental earnings when tracking exists and either a claim references a flexible component or the component is an accrual component. Mark these payouts flexible only for claims. Describe periodic accruals as prorated and periodic payments as flexible payouts. For claim remarks interpolate the claim reference name, subject to the missing value in [H-PAY-RUN-TAX-603](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-603). Describe other supplemental payouts as accrual payments through Additional Salary. These supplemental rows omit the annual amount, so ledger insertion starts at zero and applies [H-PAY-RUN-TAX-029](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-029) for flexible rows. Persist the remarks with the movement.

**Conditions**

- Periodic results must be positive and flexible. Supplemental rows require tracking, earnings and a qualifying reference or component.

**Edge cases**

- The standard supplement query selects the reference type but omits `ref_docname`. Attribute lookup on that result supplies null, so the remark displays `None` in place of the claim identifier.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | Accrual increases available benefit | Payout reduces available benefit | Component amount without conversion | Deletion by slip reference on cancellation or deletion |

**Evidence** [employee_benefit_ledger.py L43–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L43-L54) `create_employee_benefit_ledger_entry`; [salary_slip.py L1478–1516](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1478-L1516) `SalarySlip.add_current_period_employee_benefits`; [salary_slip.py L1683–1709](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1683-L1709) `SalarySlip.add_additional_salary_components`; [employee_benefit_ledger.py L56–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L56-L73) `create_employee_benefit_ledger_entry`; [salary_slip.py L1653–1682](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1682) `SalarySlip.add_additional_salary_components`; [salary_slip.py L2632–2651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2632-L2651) `get_salary_component_data`; [additional_salary.py L302–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L302-L349) `get_additional_salaries`; [utils.py L145–178](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/query_builder/utils.py#L145-L178) `execute_query`; [database.py L356–373](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L356-L373) `Database.sql`; [database.py L517–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L517-L523) `Database.fetch_as_dict`; [frappedict.py L14–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L14-L23) `<module>`; [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L236–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L236-L244) `SalarySlip.create_benefits_ledger_entry`; [salary_slip.py L246–250](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L250) `SalarySlip.on_cancel`; [salary_slip.py L281–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L281-L288) `SalarySlip.on_trash`; [accrued_earnings_report.py L157–165](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/accrued_earnings_report/accrued_earnings_report.py#L157-L165) `get_data`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-536"></a>

### H-PAY-RUN-TAX-536 · Accounting registrations

`integration` · trigger `metadata` · applies to Payroll Entry, Gratuity, Payroll Period, Income Tax Slab · confidence high

Payroll Entry participates in period closing, accounting dimensions and audit trails. Gratuity participates in advance payable processing and audit trails. Company data exclusions include Payroll Period and Income Tax Slab.

**Edge cases**

- Gratuity is not in the list of accounting dimension document types.

**Evidence** [payroll_entry.py L81–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L81-L83) `PayrollEntry.on_submit`; [hooks.py L288–304](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L304) `<module>`; [hooks.py L401–410](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L401-L410) `<module>`

---

<a id="h-pay-run-tax-537"></a>

### H-PAY-RUN-TAX-537 · Related document links for payroll records

`integration` · trigger `client` · applies to Gratuity, Gratuity Rule, Payroll Entry, Payroll Period · confidence high

The record dashboards of payroll documents list related records. A Gratuity Rule lists gratuities that carry it in `gratuity_rule`. A Payroll Period lists tax exemption proof submissions and declarations linked by `payroll_period`. A Gratuity lists Payment Entry records by `reference_name` and Additional Salary records by `ref_docname`. A payroll run (Payroll Entry) lists salary slips linked by `payroll_entry` and journal entries that reference it by `reference_name`.

**Edge cases**

- The run dashboard declares a reference field mapping for Payment Entry, but Payment Entry is not among the documents it lists.

**Evidence** [gratuity_dashboard.py L4–11](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity_dashboard.py#L4-L11) `get_data`; [gratuity_rule_dashboard.py L4–8](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule_dashboard.py#L4-L8) `get_data`; [payroll_entry_dashboard.py L1–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry_dashboard.py#L1-L9) `get_data`; [payroll_period_dashboard.py L1–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period_dashboard.py#L1-L7) `get_data`

---

<a id="h-pay-run-tax-538"></a>

### H-PAY-RUN-TAX-538 · Indian declaration fields

`data-model` · trigger `called-by:setup` · applies to Employee Tax Exemption Declaration · India-specific · confidence high

Indian setup creates or updates company salary component links for basic pay, housing and arrears and adds monthly rent to declarations. A populated rent reveals the metro choice and read only structure allowance and annual and monthly relief. Uninstall requests removal of the regional fields.

**Conditions**

- The Indian setup applies. The extra declaration fields depend on monthly rent.

**Evidence** [employee_tax_exemption_declaration.py L40–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_declaration/employee_tax_exemption_declaration.py#L40-L57) `EmployeeTaxExemptionDeclaration.calculate_hra_exemption`; [setup.py L11–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L11-L14) `setup`; [setup.py L17–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L17-L24) `uninstall`; [setup.py L82–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L82-L116) `get_custom_fields`; [setup.py L117–167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L117-L167) `get_custom_fields`

---

<a id="h-pay-run-tax-539"></a>

### H-PAY-RUN-TAX-539 · Indian proof fields

`data-model` · trigger `called-by:setup` · applies to Employee Tax Exemption Proof Submission · India-specific · confidence high

The proof has a rent payment amount. When populated show metro choice, both rental dates and read only monthly rent, monthly exemption and eligible total. Otherwise hide those dependent fields.

**Conditions**

- Regional proof fields are installed and rent payment is populated.

**Evidence** [employee_tax_exemption_proof_submission.py L38–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_tax_exemption_proof_submission/employee_tax_exemption_proof_submission.py#L38-L54) `EmployeeTaxExemptionProofSubmission.calculate_hra_exemption`; [setup.py L168–232](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L168-L232) `get_custom_fields`

---

<a id="h-pay-run-tax-540"></a>

### H-PAY-RUN-TAX-540 · Indian threshold visibility

`data-model` · trigger `client` · applies to Income Tax Slab · India-specific · confidence high

The regional `marginal_relief_limit` currency field appears only for INR and a positive `tax_relief_limit`. This display restriction does not itself set the threshold.

**Conditions**

- Currency equals INR and `tax_relief_limit` exceeds zero.

**Evidence** [income_tax_slab.py L17–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/income_tax_slab/income_tax_slab.py#L17-L19) `IncomeTaxSlab.validate`; [setup.py L233–242](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L233-L242) `get_custom_fields`

---

<a id="h-pay-run-tax-541"></a>

### H-PAY-RUN-TAX-541 · Indian deduction report role record

`permission` · trigger `called-by:setup` · applies to Income Tax Deductions · India-specific · confidence high

Indian regional setup inserts a Custom Role for the Income Tax Deductions report, naming HR User, HR Manager and Employee, unless one already exists; the insert bypasses permissions. In the framework a Custom Role replaces the roles registered on the report, so after this setup the Employee Self Service role of the report definition no longer grants access by itself.

**Conditions**

- Indian setup runs and the report has no custom role record.

**Edge cases**

- An existing Custom Role is left unchanged.

**Evidence** [income_tax_deductions.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L14-L19) `execute`; [setup.py L11–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L11-L14) `setup`; [setup.py L246–255](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L246-L255) `add_custom_roles_for_reports`; [report.py L155–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L155-L166) `Report.is_permitted`; [income_tax_deductions.json L20–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.json#L20-L35) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="h-pay-run-tax-542"></a>

### H-PAY-RUN-TAX-542 · Standard Indian gratuity rule

`defaulting` · trigger `called-by:setup` · applies to Gratuity Rule · India-specific · confidence high

Indian setup inserts the rule Indian Standard Gratuity Rule, when the Gratuity Rule type exists and no record of that name does, ignoring permissions and mandatory fields. It sets the current slab basis, `minimum_year_for_gratuity` 5 and one band with both years 0 and a fraction of 15 / 26. It writes the rounding method into `work_experience_calculation_method`, but the field the calculation reads is `work_experience_calculation_function`, which therefore keeps its default, Round off Work Experience. No applicable earning component is added, so calculation is refused until one is ([H-PAY-RUN-TAX-088](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-088)).

**Conditions**

- The rule type exists and the named record is missing.

**Formula**

The fraction of applicable earnings is 15 / 26.

**Evidence** [gratuity_rule.py L11–13](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.py#L11-L13) `GratuityRule.validate`; [setup.py L11–14](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L11-L14) `setup`; [setup.py L258–281](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L258-L281) `create_gratuity_rule_for_india`; [gratuity_rule.json L63–70](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity_rule/gratuity_rule.json#L63-L70) `<module>`

---

<a id="h-pay-run-tax-543"></a>

### H-PAY-RUN-TAX-543 · Indian employee banking fields

`data-model` · trigger `called-by:setup` · applies to Salary Payments via ECS, Employee · India-specific · confidence high

Indian metadata adds employee PAN and provident fund account and makes IFSC and MICR visible for bank salary mode. The PAN and both routing identifiers are hidden in print.

**Conditions**

- Bank salary mode controls display of the routing identifiers.

**Evidence** [salary_payments_via_ecs.py L91–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_payments_via_ecs/salary_payments_via_ecs.py#L91-L109) `get_data`; [setup.py L42–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/regional/india/setup.py#L42-L81) `get_custom_fields`

---

<a id="h-pay-run-tax-544"></a>

### H-PAY-RUN-TAX-544 · Loan accrual at payroll end

`integration` · trigger `called-by:get_emp_and_working_day_details` · applies to Payroll Entry, Salary Slip, Loan Repayment · confidence high

With lending installed find submitted employee loans in the slip company marked for salary repayment with status other than Closed. For term loans process interest at slip end using product and loan identifier. If Loan Demand exists call the general accrual routine and then daily demand processing, otherwise call the term loan accrual routine alone. The initial detail loader clears the loan table if present. It reaches loan processing after the structure lookup even if no structure was found. Validation with existing earnings or deductions bypasses this loader.

**Conditions**

- The employee is present, lending is installed and a qualifying term loan exists. Demand processing depends on type availability.

**Evidence** [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [salary_slip.py L358–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L358-L387) `SalarySlip.get_emp_and_working_day_details`; [salary_slip_loan_utils.py L13–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L13-L21) `if_lending_app_installed`; [salary_slip_loan_utils.py L74–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L74-L86) `_get_loan_details`; [salary_slip_loan_utils.py L89–116](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L89-L116) `process_loan_interest_accrual_and_demand`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`

**Tests cited** `TestPayrollEntry.test_loan_with_settings_enabled`, `TestPayrollEntry.test_loan_repayment_value_date_for_future_payroll`

---

<a id="h-pay-run-tax-545"></a>

### H-PAY-RUN-TAX-545 · Salary loan schedule

`calculation` · trigger `called-by:calculate_net_pay` · applies to Payroll Entry, Salary Slip, Loan Repayment · confidence high

With lending installed reset repayment, principal and interest totals. If the slip has no loan rows load submitted nonclosed employee loans in this company flagged for salary repayment. Request balances at slip end and append rows for truthy payable amounts including interest, principal and accounts. Recompute the payable for every retained row at slip end and sum the three respective row amounts separately.

**Conditions**

- The lending integration is installed. Existing loan rows skip initial population but still undergo the balance check.

**Refused when**

- If a row pays more than due, refuse with the row, loan, proposed amount and payable balance.

**Edge cases**

- The interest and principal totals are summed from the row fields as they stand; lowering `total_payment` on a row does not recompute that row interest or principal.
- The comparison of `total_payment` with the payable balance applies no rounding.

**Formula**

Total repayment = sum of `total_payment`. Interest and principal each sum their own fields.

**Evidence** [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [salary_slip.py L944–947](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L944-L947) `SalarySlip.calculate_net_pay`; [salary_slip_loan_utils.py L24–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L24-L71) `set_loan_repayment`; [salary_slip_loan_utils.py L74–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L74-L86) `_get_loan_details`

**Tests cited** `TestPayrollEntry.test_loan_with_settings_enabled`, `TestPayrollEntry.test_loan_repayment_from_salary`, `TestPayrollEntry.test_loan_repayment_from_salary_with_employee_tagging`

**Audit** round 3 (after the re-read): faithful, then no-change-needed

---

<a id="h-pay-run-tax-546"></a>

### H-PAY-RUN-TAX-546 · Create loan repayments from slips

`integration` · trigger `on_submit` · applies to Payroll Entry, Salary Slip, Loan Repayment · confidence high

With lending installed, submit a normal repayment per nonzero loan payment with employee, company, product, loan, interest, principal and total. Use slip posting date and slip end as value date. Use the run payable when linked or company default otherwise. Save, submit and store the repayment identifier against the loan row. On slip cancellation cancel every linked repayment.

**Conditions**

- Lending is installed and the loan row has a truthy payment. Reversal requires a stored repayment identifier.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` is passed through. When off, suppress party requirements for submission and clear the bypass afterward.

**Porting notes**

- The reset follows submission without a finally block.

**Evidence** [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [salary_slip.py L197–201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L197-L201) `SalarySlip.on_submit`; [salary_slip.py L246–252](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L252) `SalarySlip.on_cancel`; [salary_slip_loan_utils.py L119–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L119-L158) `make_loan_repayment_entry`; [salary_slip_loan_utils.py L161–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L161-L169) `cancel_loan_repayment_entry`; [salary_slip_loan_utils.py L172–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L172-L180) `get_payroll_payable_account`; [loan_repayment.py L2750–2785](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2750-L2785) `create_repayment_entry`

**Tests cited** `TestPayrollEntry.test_loan_with_settings_enabled`, `TestPayrollEntry.test_loan_with_settings_disabled`, `TestPayrollEntry.test_loan_repayment_value_date_for_future_payroll`

---

<a id="h-pay-run-tax-547"></a>

### H-PAY-RUN-TAX-547 · Payroll loan principal and interest

`posting` · trigger `on_submit` · applies to Payroll Entry, Salary Slip, Loan Repayment · confidence high

For normal salary repayment with loan accounting enabled, use the payroll payable as payment account. Debit it for principal and interest separately when each is positive at configured currency precision, default two. Credit principal to the loan account and interest to interest receivable. Use the employee applicant on the credit and retain it on the debit only with employee accounting. Reversal uses the repayment voucher and current date.

**Conditions**

- The repayment is salary funded, loan accounting is enabled and each posted amount is positive at currency precision.

**Refused when**

- Normal repayment with positive interest requires the interest receivable account or posting stops.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| loan | Payroll payable | Loan principal and interest receivable accounts | Respective paid amounts in ledger and account currency | Cancel the linked repayment and reverse its voucher at current date. |

**Evidence** [payroll_entry.py L1152–1167](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1152-L1167) `PayrollEntry.process_loan_repayments_for_bank_entry`; [salary_slip_loan_utils.py L119–158](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L119-L158) `make_loan_repayment_entry`; [salary_slip_loan_utils.py L161–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip_loan_utils.py#L161-L169) `cancel_loan_repayment_entry`; [loan_repayment.py L2252–2256](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2252-L2256) `LoanRepayment.make_gl_entries`; [loan_repayment.py L2274–2286](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2274-L2286) `LoanRepayment.get_gl_map`; [loan_repayment.py L2300–2304](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2300-L2304) `LoanRepayment.get_gl_map`; [loan_repayment.py L2308–2312](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2308-L2312) `LoanRepayment.get_gl_map`; [loan_repayment.py L2540–2585](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2540-L2585) `LoanRepayment.add_gl_entry`; [loan_repayment.py L2606–2621](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2606-L2621) `LoanRepayment.get_payment_account`

**Tests cited** `TestPayrollEntry.test_loan_with_settings_enabled`, `TestPayrollEntry.test_loan_with_settings_disabled`, `TestPayrollEntry.test_loan_repayment_value_date_for_future_payroll`

---

<a id="h-pay-run-tax-548"></a>

### H-PAY-RUN-TAX-548 · Withheld slip status

`state` · trigger `validate` · applies to Payroll Entry, Salary Slip · confidence high

Look up unreleased submitted cycles by employee and exact slip dates. On a match store the first withholding and cycle identifiers. Otherwise clear the withholding parent. Cancelled slips remain Cancelled. On other slips a withholding takes priority over Draft or Submitted. On a miss the cycle field itself is left unchanged. The first match has no explicit ordering. Later in validation fill an empty current period only if a containing period exists.

**Conditions**

- Only an exact unreleased cycle sets withholding. Cancellation takes priority over it.

**Evidence** [payroll_entry.py L1956–1986](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1956-L1986) `get_salary_withholdings`; [salary_slip.py L135–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L135-L138) `SalarySlip.validate`; [salary_slip.py L174–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L174-L180) `SalarySlip.check_salary_withholding`; [salary_slip.py L290–299](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L290-L299) `SalarySlip.get_status`; [salary_slip.py L171–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L171-L172) `SalarySlip.validate`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`

---

<a id="h-pay-run-tax-549"></a>

### H-PAY-RUN-TAX-549 · Salary slip employment bounds

`validation` · trigger `validate` · applies to Payroll Entry, Salary Slip · confidence high

During draft insertion require ordered dates and a joining date no later than the slip end. A known relieving date must reach at least the start. Employment touching either boundary remains eligible. This validation also runs outside draft insertion. Resolve withholding and status and reject inactive employees before checking dates.

**Conditions**

- The slip is being validated. Compare relief only if present.

**Refused when**

- A reversed interval fails date ordering.
- Missing joining date requires setting it for the employee.
- Joining after slip end prevents creation for this period.
- Relief before slip start prevents creation for this period.
- An inactive employee stops validation with a link identifying the employee.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L139–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L139-L140) `SalarySlip.validate`; [salary_slip.py L301–313](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L301-L313) `SalarySlip.validate_dates`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `<module>`; [salary_slip.py L135–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L135-L140) `SalarySlip.validate`; [utils.py L858–868](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L858-L868) `validate_active_employee`

---

<a id="h-pay-run-tax-550"></a>

### H-PAY-RUN-TAX-550 · Salary slip duplication during insertion

`validation` · trigger `validate` · applies to Payroll Entry, Salary Slip · confidence high

Outside timesheet mode reject any other noncancelled slip with the same employee and both dates, additionally restricting to the same run if the new slip has a run. For timesheet pay instead inspect every linked timesheet for Payrolled status.

**Conditions**

- Ordinary pay uses matching dates and employee. Timesheet pay checks each supplied timesheet.

**Refused when**

- A live exact-date match reports an existing employee slip.
- A paid timesheet blocks reuse with employee and timesheet identification.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L318–349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L318-L349) `SalarySlip.check_existing`

---

<a id="h-pay-run-tax-551"></a>

### H-PAY-RUN-TAX-551 · Initial payable interval

`calculation` · trigger `called-by:get_payment_days` · applies to Payroll Settings, Salary Slip · confidence high

Use joining and relieving dates inside the interval to shorten the respective ends. Return zero if joining is after the interval. For excluded holidays subtract full days and half of half holidays within the shortened interval. Otherwise count calendar days. Full-date lists are cached by list and date range and fetched again on a falsy cache value. The separate half-day cache uses its own prefix and refetches only for null. Weekly holidays remain included in the lookups.

**Conditions**

- Only dates inside the slip shorten its range. Holiday removal requires holiday inclusion off.

**Refused when**

- Relief before slip start with employee status other than Left requires correcting employee status.
- If neither the employee nor the company has a resolvable list, stop and request a holiday assignment for the employee, company and date.

**Formula**

Initial days = actual end − actual start + 1 − excluded holiday count + 0.5 × excluded half holiday count.

**Evidence** [salary_slip.py L121–133](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L121-L133) `<module>`; [salary_slip.py L695–719](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L695-L719) `SalarySlip.get_payment_days`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L721–736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L721-L736) `SalarySlip.get_holidays_for_employee`; [salary_slip.py L738–756](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L738-L756) `SalarySlip.get_half_day_holidays_for_employee`; [holiday_list.py L8–36](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L8-L36) `get_holiday_dates_between`; [holiday_list.py L67–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L67-L117) `get_holidays_in_ranges_map`; [holiday_list.py L120–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L120-L134) `get_holiday_list_ranges_for_employee`; [holiday_list.py L137–176](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L137-L176) `get_holiday_list_ranges_for_employees`; [holiday_list.py L179–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L179-L215) `fill_uncovered_dates_with_assigned_holiday_list`; [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`; [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`; [holiday_list.py L281–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L281-L291) `throw_no_holiday_list_assigned`; [holiday_list.py L309–339](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L309-L339) `build_effective_date_ranges_for_holiday_assignments`; [holiday_list.py L342–393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L342-L393) `fill_employee_holiday_list_date_gaps_with_company_holiday_list`

---

<a id="h-pay-run-tax-552"></a>

### H-PAY-RUN-TAX-552 · Net pay wording

`defaulting` · trigger `called-by:set_net_total_in_words` · applies to Payroll Settings, Salary Slip · confidence high

With rounding disabled express net pay and base net pay in words using document and company currency respectively. Otherwise use the corresponding rounded totals.

**Conditions**

- The disable switch determines whether to use net values directly.

**Settings**

- Payroll Settings `disable_rounded_total` selects unrounded totals when enabled.

**Evidence** [payroll_settings.py L24–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L24-L26) `PayrollSettings.on_update`; [payroll_settings.py L28–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.py#L28-L45) `PayrollSettings.toggle_rounded_total`; [salary_slip.py L182–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L182-L188) `SalarySlip.set_net_total_in_words`; [salary_slip.py L315–316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L315-L316) `SalarySlip.is_rounding_total_disabled`

---

<a id="h-pay-run-tax-553"></a>

### H-PAY-RUN-TAX-553 · Claim search assignment prerequisite

`permission` · trigger `api:hrms.payroll.doctype.employee_benefit_claim.employee_benefit_claim.get_benefit_components` · applies to Employee Benefit Claim · confidence high

After checking Employee read access and finding both employee and date, select one submitted assignment for the employee starting on or before the date, latest start first without a tie breaker. Even an application cannot bypass this lookup. An absent assignment raises an employee and date error that the search logs before returning an empty list.

**Conditions**

- Employee and date are supplied and Employee read access is granted.

**Refused when**

- Read denial escapes the search as a permission error.
- No effective assignment produces a logged lookup error and no choices.

**Evidence** [employee_benefit_claim.py L175–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L175-L189) `get_benefit_components`; [employee_benefit_claim.py L213–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L213-L215) `get_benefit_components`; [employee_benefit_claim.py L218–235](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L218-L235) `get_salary_structure_assignment`

---

<a id="h-pay-run-tax-554"></a>

### H-PAY-RUN-TAX-554 · Claim search period miss

`defaulting` · trigger `api:hrms.payroll.doctype.employee_benefit_claim.employee_benefit_claim.get_benefit_components` · applies to Employee Benefit Claim · confidence high

After resolving the assignment, pass the supplied company through without requiring it or filling a default. Use the first company period containing the date inclusively, without explicit ordering. A missing period causes the name lookup to fail inside the handler, which logs the exception and returns no choices.

**Conditions**

- Employee and date are present and the assignment lookup succeeded.

**Evidence** [employee_benefit_claim.py L180–189](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L180-L189) `get_benefit_components`; [employee_benefit_claim.py L213–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L213-L215) `get_benefit_components`; [payroll_period.py L82–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L82-L96) `get_payroll_period`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-555"></a>

### H-PAY-RUN-TAX-555 · Claim search benefit source

`defaulting` · trigger `api:hrms.payroll.doctype.employee_benefit_claim.employee_benefit_claim.get_benefit_components` · applies to Employee Benefit Claim · confidence high

Look up one submitted Employee Benefit Application by employee and payroll period. Use its Employee Benefit Application Detail rows whenever found. If it is absent and applications are mandatory, return no choices. Otherwise use Employee Benefit Detail under the effective Salary Structure Assignment.

**Conditions**

- The period and assignment resolved. Assignment fallback requires no submitted application and optional applications.

**Settings**

- Payroll Settings `mandatory_benefit_application` defaults off and blocks fallback when enabled.

**Evidence** [employee_benefit_claim.py L188–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L188-L204) `get_benefit_components`; [salary_slip.py L2547–2578](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2547-L2578) `get_benefits_details_parent`; [payroll_settings.json L196–202](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L196-L202) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-556"></a>

### H-PAY-RUN-TAX-556 · Claim choice result shape

`integration` · trigger `api:hrms.payroll.doctype.employee_benefit_claim.employee_benefit_claim.get_benefit_components` · applies to Employee Benefit Claim · confidence high

Join the selected child records to Salary Component by component name and keep only rows under the chosen parent with the accrued claim-only or full-benefit claim method. Return raw single-column component identifiers, preserving duplicates without sorting. Ignore the requested document type, search field, text and paging. Do not filter enabled status, flexibility or accrual flags.

**Conditions**

- A benefit parent was found and the component joins to an allowed payout method.

**Evidence** [employee_benefit_claim.py L175–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L175-L178) `get_benefit_components`; [employee_benefit_claim.py L195–215](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_claim/employee_benefit_claim.py#L195-L215) `get_benefit_components`

---

<a id="h-pay-run-tax-558"></a>

### H-PAY-RUN-TAX-558 · Benefit ledger insert failures

`validation` · trigger `called-by:create_employee_benefit_ledger_entry` · applies to Salary Slip, Employee Benefit Ledger · confidence high

On slip submission insert each staged movement immediately using ordinary document creation, including create access, link checks and validation. A missing or non-earning component type fails the earning check. Numeric yearly benefit and movement amount must each be nonnegative. Any insertion error propagates and stops processing later components.

**Conditions**

- The caller supplies a nonempty movement collection.

**Refused when**

- Create denial or an invalid link prevents insertion with the corresponding permission or link error.
- An invalid component type requires an earning component.
- A negative yearly benefit is refused and the yearly field is identified.
- A negative movement amount is refused and the amount field is identified.

**Evidence** [employee_benefit_ledger.py L11–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L11-L18) `EmployeeBenefitLedger.validate`; [employee_benefit_ledger.py L21–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L21-L24) `create_employee_benefit_ledger_entry`; [employee_benefit_ledger.py L43–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L43-L54) `create_employee_benefit_ledger_entry`; [employee_benefit_ledger.py L73–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L73-L73) `create_employee_benefit_ledger_entry`; [employee_benefit_ledger.json L71–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L71-L76) `<module>`; [employee_benefit_ledger.json L94–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.json#L94-L100) `<module>`; [document.py L725–741](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L725-L741) `Document.insert`; [document.py L1087–1092](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1087-L1092) `Document._validate`; [document.py L1119–1139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1119-L1139) `Document._validate_non_negative`; [salary_slip.py L209–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L209-L210) `SalarySlip.on_submit`; [salary_slip.py L236–244](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L236-L244) `SalarySlip.create_benefits_ledger_entry`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-run-tax-559"></a>

### H-PAY-RUN-TAX-559 · Direct payroll date arguments

`defaulting` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_start_end_dates` · applies to Payroll Entry · confidence high

The caller must supply a frequency; start date and company default to null. The run method supplies its start date or posting date and its company, while the browser frequency change sends the posting date without a company. For Monthly, Bimonthly or an empty frequency with no start date, the fiscal year lookup is not restricted by date and returns rows with named fields, so taking the first element by position fails ([H-PAY-RUN-TAX-560](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-560)) and no month is ever selected.

**Conditions**

- Fiscal resolution runs only for Monthly, Bimonthly or the empty string.

**Refused when**

- Omitting the frequency causes an argument error before any calculation.

**Evidence** [payroll_entry.py L1270–1273](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1270-L1273) `PayrollEntry.set_start_end_dates`; [payroll_entry.py L1605–1623](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1605-L1623) `get_start_end_dates`; [payroll_entry.js L393–409](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L393-L409) `<module>`; [utils.py L86–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L86-L94) `get_fiscal_year`; [utils.py L109–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L109-L119) `get_fiscal_years`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="h-pay-run-tax-560"></a>

### H-PAY-RUN-TAX-560 · Payroll fiscal lookup failures

`validation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_start_end_dates` · applies to Payroll Entry · confidence high

Use the company-keyed cache of enabled years. With company supplied, prefer years assigned to it over unrestricted years and exclude other assignments. Within priority order by descending opening date. For a supplied date take the first inclusive match and load its opening date by identifier. With no date the unrestricted helper returns dictionaries keyed by field name, so indexing the first row by numeric position fails before month selection.

**Conditions**

- Monthly, empty-string and Bimonthly requests require a fiscal year.

**Refused when**

- An unmatched supplied date raises a fiscal year error identifying the date and any supplied company.
- An unavailable opening date raises a missing fiscal year error.
- Without a date a named dictionary has no positional key, and an empty year list instead leaves a false value that cannot be indexed.

**Evidence** [payroll_entry.py L1610–1613](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1610-L1613) `get_start_end_dates`; [payroll_entry.py L1662–1664](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1662-L1664) `get_month_details`; [payroll_entry.py L1686–1687](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1686-L1687) `get_month_details`; [utils.py L66–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L96) `get_fiscal_year`; [utils.py L99–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [frappedict.py L14–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L14-L25) `<module>`; [database.py L517–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L517-L523) `Database.fetch_as_dict`; [frappedict.py L14–23](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L14-L23) `<module>`

---

<a id="h-pay-run-tax-561"></a>

### H-PAY-RUN-TAX-561 · Fixed intervals with null start

`defaulting` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_start_end_dates` · applies to Payroll Entry · confidence high

Preserve a null start. Weekly and Fortnightly derive the end from the current datetime plus six and thirteen days respectively. Daily copies the null start to the end as well. These branches do not consult a fiscal year.

**Conditions**

- The caller supplies Weekly, Fortnightly or Daily with null start.

**Evidence** [payroll_entry.py L1605–1607](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1605-L1607) `get_start_end_dates`; [payroll_entry.py L1625–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1625-L1634) `get_start_end_dates`; [data.py L297–299](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L297-L299) `add_to_date`; [data.py L312–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L312-L322) `add_to_date`; [data.py L325–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L325-L327) `add_days`

---

<a id="h-pay-run-tax-562"></a>

### H-PAY-RUN-TAX-562 · Unsupported payroll date frequency

`validation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.get_start_end_dates` · applies to Payroll Entry · confidence high

Match the frequency with exact case. Monthly, Bimonthly, the empty string, Weekly, Fortnightly and Daily supply named start and end results. Any other value reaches the return with an unassigned end date.

**Conditions**

- The supplied frequency does not match a supported branch.

**Refused when**

- An unknown or mis-cased frequency raises an unbound local variable error instead of returning dates.

**Evidence** [payroll_entry.py L1605–1634](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1605-L1634) `get_start_end_dates`

---

<a id="h-pay-run-tax-563"></a>

### H-PAY-RUN-TAX-563 · Applicable tax column order

`report` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

Before the rounding lookup and employee loop, append translated Currency columns of width 140px with no options. Use explicit keys `income_tax_slab_based` first and `applicable_tax` last. Between them derive `other_taxes_and_charges` by lowercasing the charge label and replacing spaces with underscores.

**Evidence** [income_tax_computation.py L496–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L496-L505) `IncomeTaxComputationReport.get_applicable_tax`; [income_tax_computation.py L526–528](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L526-L528) `IncomeTaxComputationReport.get_applicable_tax`; [income_tax_computation.py L599–607](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L599-L607) `IncomeTaxComputationReport.add_column`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-564"></a>

### H-PAY-RUN-TAX-564 · Named slab loading failures

`validation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

A falsy slab identifier skips context generation and supplies zero for both tax and charges. A truthy identifier requires a cached document or database load. A failed load or context calculation interrupts the report and does not trigger that zero fallback.

**Conditions**

- Only a truthy slab identifier triggers loading.

**Refused when**

- A nonexistent named slab raises a missing document error identifying the slab.
- Failure to build the slip context propagates the underlying error.

**Edge cases**

- The population of [H-PAY-RUN-TAX-197](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-197) keeps only employees whose assignment names a slab, so the zero branch is a safeguard.

**Evidence** [income_tax_computation.py L507–520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L507-L520) `IncomeTaxComputationReport.get_applicable_tax`; [document.py L4110–4116](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4110-L4116) `get_cached_doc`; [document.py L547–551](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L547-L551) `Document.load_from_db`

---

<a id="h-pay-run-tax-566"></a>

### H-PAY-RUN-TAX-566 · Applicable tax field writes

`calculation` · trigger `report:Income Tax Computation` · applies to Income Tax Computation · confidence high

For every employee the report obtains tax and additional charges by passing the report `total_taxable_amount`, the slab document and the evaluation context of [H-PAY-RUN-TAX-208](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-208) to `calculate_tax_by_tax_slab`, or uses zero for both without a slab identifier. One rounding switch is read once for the whole report: `round_to_the_nearest_integer` of one enabled component marked `variable_based_on_taxable_salary`, without company or component type filter. When it is on, the inclusive tax and the charges are each rounded to whole units before subtraction ([H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230)). The report stores tax minus charges as `income_tax_slab_based`, the charges as `other_taxes_and_charges` and the inclusive tax as `applicable_tax`, overwriting earlier values, also when zero.

**Conditions**

- Rounding happens only when the switch is on.

**Settings**

- Salary Component `round_to_the_nearest_integer` switches whole-unit rounding of both amounts for all employees of the report.
- System Settings `rounding_method` chooses how halves are rounded.

**Edge cases**

- With several variable components, which one supplies the switch is not chosen by company or slab.

**Formula**

Slab tax = applicable tax - other taxes and charges.

**Evidence** [income_tax_computation.py L501–528](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_computation/income_tax_computation.py#L501-L528) `IncomeTaxComputationReport.get_applicable_tax`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Tests cited** `TestIncomeTaxComputation.test_report`

---

<a id="h-pay-run-tax-567"></a>

### H-PAY-RUN-TAX-567 · Deduction report column layout

`report` · trigger `report:Income Tax Deductions` · applies to Income Tax Deductions · confidence high

The Income Tax Deductions report returns these columns in order, whether or not there are rows: employee link (`employee`, width 200), employee name (`employee_name`, text, width 160), the PAN number (`pan_number`, text, width 140) only for an Indian company, income tax component (`it_comp`, text, width 170), income tax amount (`it_amount`, currency, width 140), gross pay (`gross_pay`, currency, width 140) and `posting_date` (date, width 140). Labels are translated.

**Conditions**

- The PAN column requires the Indian region ([H-PAY-RUN-TAX-214](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-214)).

**Evidence** [income_tax_deductions.py L22–63](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L22-L63) `get_columns`; [income_tax_deductions.py L14–19](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L14-L19) `execute`

**Tests cited** `TestIncomeTaxDeductions.test_report`, `TestIncomeTaxDeductions.test_report_shows_only_permitted_salary_slips`

---

<a id="h-pay-run-tax-571"></a>

### H-PAY-RUN-TAX-571 · Deduction report amounts have no row currency

`report` · trigger `report:Income Tax Deductions` · applies to Income Tax Deductions · confidence medium

The income tax amount and gross pay columns of the deduction report name the row field `currency` as their currency, but the report rows never contain that field. The values are the raw slip amounts, so their display currency is whatever the client uses when the field is missing.

**Open questions**

- Which currency the client formats these cells with is not established from the report code.

**Evidence** [income_tax_deductions.py L46–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L46-L59) `get_columns`; [income_tax_deductions.py L81–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/income_tax_deductions/income_tax_deductions.py#L81-L96) `get_data`

**Tests cited** `TestIncomeTaxDeductions.test_report`, `TestIncomeTaxDeductions.test_report_shows_only_permitted_salary_slips`

---

<a id="h-pay-run-tax-577"></a>

### H-PAY-RUN-TAX-577 · Salary register empty results

`report` · trigger `report:Salary Register` · applies to Salary Register · confidence high

When the slip selection of [H-PAY-RUN-TAX-221](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-221) is empty, the salary register returns an empty column list and an empty data list and does not look up components or joining dates.

**Conditions**

- No matching slips remain after selection.

**Evidence** [salary_register.py L26–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/salary_register/salary_register.py#L26-L28) `execute`

---

<a id="h-pay-run-tax-578"></a>

### H-PAY-RUN-TAX-578 · Allocation rows at slip end

`calculation` · trigger `validate` · applies to Payroll Settings, Salary Slip · confidence high

Group submitted, unexpired, non-unpaid Leave Ledger Entry rows for this employee by employee and type. Require Leave Allocation or Leave Adjustment starting by slip end. New leave must end on or after that date. For carried leave the ledger end must fall within the joined allocation or adjustment and the parent date bounds must cover the snapshot. Take earliest start and latest end, adding numeric new and carry sums for allocated days.

**Conditions**

- The leave snapshot is enabled and access is granted.

**Formula**

Allocated days = new days + carried days.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L2522–2531](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2522-L2531) `SalarySlip.add_leave_balances`; [leave_application.py L1015–1025](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1015-L1025) `get_leave_details`; [leave_application.py L1107–1183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1107-L1183) `get_leave_allocation_records`

---

<a id="h-pay-run-tax-579"></a>

### H-PAY-RUN-TAX-579 · Pending and used leave in payroll

`calculation` · trigger `validate` · applies to Payroll Settings, Salary Slip · confidence high

From allocation start through slip end, sum full requested days of Open employee applications for the type with either endpoint inside, defaulting to zero. For usage select overlapping submitted ledger rows for employee and type with negative leave or expired flag. Count signed amounts of contained encashments and applications, skipping expired allocation movements. Clip crossing applications and recompute their negative days. Negate the signed usage sum for the slip.

**Conditions**

- The leave snapshot is enabled and a type is allocated.

**Steps**

1. Only fractional ledger amounts trigger half-day lookup. Subtract half a day from inclusive clipped days for a fractional single day or if the half-day date remains within the clipped range.
2. If the leave type excludes holidays subtract the count of holiday rows over the clipped dates.

**Refused when**

- A failed leave access check raises a permission error.

**Formula**

Used days = negative of signed usage.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L2522–2541](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2522-L2541) `SalarySlip.add_leave_balances`; [leave_application.py L1015–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1015-L1043) `get_leave_details`; [leave_application.py L1186–1199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1186-L1199) `get_leaves_pending_approval_for_period`; [leave_application.py L1290–1349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1290-L1349) `get_leaves_for_period`; [leave_application.py L1352–1380](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1352-L1380) `get_leave_entries`; [leave_application.py L977–1005](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L977-L1005) `get_number_of_leave_days`; [leave_application.py L1384–1393](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1384-L1393) `get_holidays`

---

<a id="h-pay-run-tax-580"></a>

### H-PAY-RUN-TAX-580 · Available leave and carry expiry

`calculation` · trigger `validate` · applies to Payroll Settings, Salary Slip · confidence high

Use the display balance without the consumption cap. Add the first unordered signed expired noncarried submitted allocation movement for this employee and type starting within the allocation and ending strictly before cutoff, or zero. Normally combine that adjustment with allocated days and signed usage through the cutoff. If a submitted carry allocation for this employee and type ends between allocation start and cutoff, take one such expiry without sorting. With carried days present, split signed usage through expiry and from the next day through allocation end, moving any excess carry usage to new leave. Include unused carry through the expiry day only.

**Conditions**

- The enabled leave snapshot uses slip end as cutoff. Splitting requires both carry expiry and unused leave.

**Formula**

Split balance = new allocation + signed new usage + unexpired carry balance + manual expiry.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L2522–2541](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2522-L2541) `SalarySlip.add_leave_balances`; [leave_application.py L1017–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1017-L1043) `get_leave_details`; [leave_application.py L954–973](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L954-L973) `get_allocation_expiry_for_cf_leaves`; [leave_application.py L1080–1104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1080-L1104) `get_leave_balance_on`; [leave_application.py L1202–1248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1202-L1248) `get_remaining_leaves`; [leave_application.py L1251–1269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1251-L1269) `get_manually_expired_leaves`; [leave_application.py L1272–1287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1272-L1287) `get_new_and_cf_leaves_taken`

---

<a id="h-pay-run-tax-581"></a>

### H-PAY-RUN-TAX-581 · Leave application basis for payroll

`calculation` · trigger `called-by:get_working_days_details` · applies to Payroll Settings, Salary Slip · confidence high

For a populated basis other than Attendance, join approved submitted employee applications without a linked slip to unpaid or partially paid leave types overlapping the slip inclusively. Index each covered day, last returned match winning without explicit ordering. Walk working dates until after relief, skipping missing applications and full holidays excluded by the leave type. Count a half leave only with its flag and matching half date or a flagged single-day application. Apply the unpaid fraction and halve the result again on a half holiday if the type excludes holidays.

**Conditions**

- Outside preview a populated non-Attendance basis uses the working date list. Full holidays removed from that list never count.

**Refused when**

- A negative adjusted count stops calculation because holidays exceed the interval.
- A missing payroll basis requires configuring working days in payroll settings.

**Edge cases**

- The walk over dates does not skip days before the joining date, so approved unpaid leave dated before joining still counts.

**Formula**

Daily equivalent = (one minus half-day wage fraction for half leave, otherwise one) × (one minus numeric paid fraction for partially paid leave, otherwise one) × holiday weight.

**Evidence** [salary_slip.py L528–540](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L540) `SalarySlip.get_working_days_details`; [salary_slip.py L758–800](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L758-L800) `SalarySlip.calculate_lwp_or_ppl_based_on_leave_application`; [salary_slip.py L2667–2705](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2667-L2705) `get_lwp_or_ppl_for_date_range`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L494–525](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L494-L525) `SalarySlip.get_working_days_details`; [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`

---

<a id="h-pay-run-tax-582"></a>

### H-PAY-RUN-TAX-582 · Recorded absence and unpaid leave

`calculation` · trigger `called-by:get_working_days_details` · applies to Payroll Settings, Salary Slip · confidence high

For Attendance select submitted Absent, Half Day and On Leave records for this employee from slip start through actual end inclusive. Cache unpaid and partially paid leave types. Skip Half Day or On Leave with a supplied type outside the map. On a passed full holiday without the combined holiday attendance option, skip Absent and Half Day and skip leave whose type excludes holidays. Count Absent as absence and mapped On Leave as unpaid leave, weighted half on a passed half holiday. Mapped Half Day leave uses one minus the wage fraction without the holiday adjustment.

**Conditions**

- Only nonpreview Attendance payroll uses this selection. Both holiday switches must be enabled to consider marked absence on full holidays.

**Edge cases**

- An Absent row with an unmapped truthy leave type can fail the type lookup. Half Day with absent remainder is counted separately in [H-PAY-RUN-TAX-524](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-524).

**Formula**

Unpaid leave = sum of leave weights × respective unpaid shares. Partially paid leave uses one minus numeric pay fraction and other qualifying leave uses one.

**Evidence** [salary_slip.py L528–540](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L528-L540) `SalarySlip.get_working_days_details`; [salary_slip.py L802–813](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L802-L813) `SalarySlip.get_leave_type_map`; [salary_slip.py L815–834](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L815-L834) `SalarySlip.get_employee_attendance`; [salary_slip.py L836–894](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L836-L894) `SalarySlip.calculate_lwp_ppl_and_absent_days_based_on_attendance`; [salary_slip.py L75–75](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L75-L75) `<module>`; [salary_slip.py L494–499](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L494-L499) `SalarySlip.get_working_days_details`; [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`

---

<a id="h-pay-run-tax-583"></a>

### H-PAY-RUN-TAX-583 · Taxable component split

`calculation` · trigger `called-by:compute_taxable_earnings_for_year` · applies to Income Tax Slab, Salary Slip · confidence high

For taxable earnings use default amount for the full cycle unless there is an additional amount, then use the row amount. Treat falsy earning amounts as zero. For permitted exempt deductions use row amounts. For the payment-day pass instead apply [H-PAY-RUN-TAX-585](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-585) to both groups. Add the structured earning portions and subtract structured exempt deductions. Add taxable supplements and subtract exempt supplements including future recurring adjustments. Accumulate only the current taxable additions marked for full tax in the immediate tax field. The exemption subtotal adds each numeric structured deduction.

**Conditions**

- Only tax-applicable earnings count. Deductions require slab permission and the row exemption flag. A truthy recurring supplement triggers projection.

**Edge cases**

- In the full-cycle deduction pass subtraction precedes numeric conversion, so a null operand can fail.

**Formula**

Structured portion per row = amount − additional amount.

**Evidence** [payroll_period.py L99–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L99-L110) `get_period_factor`; [salary_slip.py L927–937](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L927-L937) `SalarySlip.calculate_net_pay`; [salary_slip.py L1031–1063](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1031-L1063) `SalarySlip.compute_current_and_future_taxable_earnings`; [salary_slip.py L2112–2163](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2112-L2163) `SalarySlip.get_taxable_earnings`; [payroll_period.py L111–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L111-L137) `get_period_factor`; [salary_slip.py L992–1010](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L992-L1010) `SalarySlip.compute_taxable_earnings_for_year`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

---

<a id="h-pay-run-tax-584"></a>

### H-PAY-RUN-TAX-584 · Recurring supplemental projection

`calculation` · trigger `called-by:compute_taxable_earnings_for_year` · applies to Income Tax Slab, Salary Slip · confidence high

Prefer the relieving date when present, otherwise read the cached supplement end, converting a missing end to today. Cap the date at period close. Compute month difference from slip start ignoring day numbers. If positive with the same calendar month number, subtract one. Multiply only a positive resulting count by the original full monthly supplement, even in the payment-day pass. Otherwise project zero.

**Conditions**

- The current additional amount is truthy and the row is recurring.

**Formula**

Month difference = year difference × 12 + end month − start month.

**Evidence** [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`; [salary_slip.py L2127–2154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2127-L2154) `SalarySlip.get_taxable_earnings`; [salary_slip.py L2165–2190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2165-L2190) `SalarySlip.get_future_recurring_period`; [salary_slip.py L2192–2201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2192-L2201) `SalarySlip.get_future_recurring_additional_amount`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="h-pay-run-tax-585"></a>

### H-PAY-RUN-TAX-585 · Payment-day amounts for gross pay, components and tax

`calculation` · trigger `called-by:get_amount_based_on_payment_days` · applies to Income Tax Slab, Salary Slip · confidence high

Begin with stored amount and additional amount. When both supplemental link and default amount are falsy, bypass proration and substitution. Otherwise prorate only with a structure, day dependence and nonzero integer working days, excluding rows with both a supplemental link and default. A timesheet wage additionally requires a slip starting before joining or ending after relief. Round the prorated supplement and prorated default separately at their own field precisions, then add them.

**Conditions**

- Called for gross earnings, eligible component updates and the payment-day tax pass. Proration requires the stated guards. Whole-unit rounding depends on the component setting.

**Steps**

1. When proration fails outside the initial bypass, zero both values for day-dependent non-timesheet rows with no paid days. Otherwise substitute a truthy supplement for a falsy amount unless both link and default are present.
2. Finally, even after bypass, round each output independently to whole units if the component requests it, using zero for falsy values and the method in [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230).

**Formula**

Proration factor = numeric payment days / integer working days.

**Evidence** [salary_slip.py L2118–2125](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2118-L2125) `SalarySlip.get_taxable_earnings`; [salary_slip.py L2140–2148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2140-L2148) `SalarySlip.get_taxable_earnings`; [salary_slip.py L2203–2253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2203-L2253) `SalarySlip.get_amount_based_on_payment_days`; [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L920–925](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L920-L925) `SalarySlip.calculate_net_pay`; [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`; [salary_slip.py L1907–1916](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1907-L1916) `SalarySlip.update_component_row`; [salary_slip.py L1918–1923](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1918-L1923) `SalarySlip.update_component_amount_based_on_payment_days`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

---

<a id="h-pay-run-tax-586"></a>

### H-PAY-RUN-TAX-586 · Select deductions for annual tax

`defaulting` · trigger `called-by:add_tax_components` · applies to Income Tax Slab, Salary Slip · confidence high

After structure and supplemental deductions, collect evaluated deductions with the variable tax flag equal to one, no formula and a numerically zero amount. Save all others separately. If none qualify, take every variable deduction already on the slip. Only if still empty on a new slip, take cached company tax components and show a blue alert even for an empty list.

**Conditions**

- A structure triggers deduction evaluation. Only new slips use the master fallback. The annual basis requires a nonempty selection, structure and payroll period.

**Steps**

1. Build the cache from enabled variable Salary Components left joined to account rows by parent, without explicit order, type restriction, limit or deduplication. Group names by account company, using the default bucket for a missing company.
2. Use the company bucket if present or the default bucket otherwise, falling back to an empty list. Reset the per-component tax map before calculating annual earnings.

**Evidence** [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`; [salary_slip.py L939–945](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L939-L945) `SalarySlip.calculate_net_pay`; [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1711–1739](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1711-L1739) `SalarySlip.add_tax_components`; [salary_slip.py L1754–1766](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1754-L1766) `SalarySlip.get_tax_components`; [salary_slip.py L1768–1798](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1768-L1798) `SalarySlip._fetch_tax_components_by_company`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

---

<a id="h-pay-run-tax-587"></a>

### H-PAY-RUN-TAX-587 · Check the assigned slab before computing annual income

`validation` · trigger `called-by:add_tax_components` · applies to Income Tax Slab, Salary Slip · confidence high

With selected tax components, a payroll period and a salary structure, require a slab on the attached assignment. Load it from cache and check whether the slab is disabled and then check its effective date. An effective date equal to period opening is valid. No slab submission or company check is made here.

**Conditions**

- Selection, period and structure must all exist. Date conversion uses today for a missing date.

**Refused when**

- A missing slab stops calculation and identifies the assignment requiring it.
- A disabled slab stops calculation and identifies the slab.
- A later effective date stops calculation and identifies period opening as the latest allowed date.

**Evidence** [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`; [salary_slip.py L939–945](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L939-L945) `SalarySlip.calculate_net_pay`; [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1736–1739](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1739) `SalarySlip.add_tax_components`; [salary_slip.py L2009–2031](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2009-L2031) `SalarySlip.get_income_tax_slabs`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

---

<a id="h-pay-run-tax-588"></a>

### H-PAY-RUN-TAX-588 · Resolve the first supplemental withholding

`state` · trigger `called-by:add_tax_components` · applies to Income Tax Slab, Salary Slip · confidence high

After the annual calculation gate, inspect the first variable deduction linked to Additional Salary. Read that document by name without a status filter and store its amount and the row component. With overwrite enabled, initialize that component in the map, calculate its override tax and return without rewriting the deduction or processing other components. Otherwise remove that row and proceed with the original selection. With no such row proceed directly.

**Conditions**

- The deduction pass checks for a linked variable row even if the annual calculation gate failed. Only the first match can override.

**Steps**

1. For each ordinary selection ensure a map entry exists. Without a period report the invalid dates and skip the calculation. Otherwise compute tax under [H-PAY-RUN-TAX-528](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-528) through [H-PAY-RUN-TAX-530](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-530).
2. For each populated entry fetch the component and update its deduction with current tax under [H-PAY-RUN-TAX-591](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-591).

**Edge cases**

- The override bypasses the missing-period warning and accesses the period start directly. A missing linked supplement also leaves a direct access to a nonexistent record.

**Evidence** [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`; [salary_slip.py L939–945](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L939-L945) `SalarySlip.calculate_net_pay`; [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1736–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1736-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1800–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1800-L1823) `SalarySlip.handle_additional_salary_tax_component`; [salary_slip.py L1930–1939](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1930-L1939) `SalarySlip.calculate_variable_based_on_taxable_salary`; [salary_slip.py L1941–1953](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1941-L1953) `SalarySlip.calculate_variable_tax`

---

<a id="h-pay-run-tax-589"></a>

### H-PAY-RUN-TAX-589 · Structure accruals on the slip

`calculation` · trigger `called-by:add_structure_component` · applies to Employee Benefit Ledger, Salary Slip · confidence high

At the start of the earnings pass clear accrued benefits and staged movements. Skip the separately calculated timesheet wage. For statistical or accrual rows, store the numeric result under the abbreviation in the default context. For day-dependent rows prorate by paid days over integer working days, substituting zero when working days are falsy, and write the rounded result at component precision to the actual context.

**Conditions**

- The earnings row is marked for accrual, its result is non-null and tracking exists. A false condition produces null.

**Steps**

1. Append component and amount to accrued benefits and stage a nonflexible accrual with a structure origin remark and no annual amount. Zero and negative results pass the non-null check.
2. Neither statistical nor accrual rows take the ordinary component insertion path.

**Formula**

Staged amount = evaluated amount × applicable day share, before the final context rounding.

**Evidence** [employee_benefit_ledger.py L43–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L43-L54) `create_employee_benefit_ledger_entry`; [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1294–1298](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1294-L1298) `SalarySlip.add_structure_components`; [salary_slip.py L1300–1351](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1300-L1351) `SalarySlip.add_structure_component`; [salary_slip.py L1406–1417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1406-L1417) `SalarySlip.eval_condition_and_formula`; [salary_slip.py L1352–1357](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1352-L1357) `SalarySlip.add_structure_component`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-run-tax-590"></a>

### H-PAY-RUN-TAX-590 · Match existing slip rows for benefits and deductions

`state` · trigger `called-by:update_component_row` · applies to Employee Benefit Ledger, Salary Slip · confidence high

For a periodic payout or ordinary tax update reuse the first same-component row without a supplement. For a supplement instead reuse the first same-component row with the same link or, if overwriting, an unlinked row encountered first. An overwrite removes other default rows and other rows for that same supplement, preserving distinct supplements.

**Conditions**

- Match only in the target table. Skip creation only when removal of zero rows is requested and both actual and default values are falsy.

**Steps**

1. If no row matches and creation is allowed, append a row with component and abbreviation, payment-day dependence, exclusions from totals and accounts, accrual, taxable, flexible benefit, variable tax and tax exemption flags.
2. Reused rows retain those flags. Apply the value update in [H-PAY-RUN-TAX-591](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-591).

**Evidence** [employee_benefit_ledger.py L43–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L43-L54) `create_employee_benefit_ledger_entry`; [salary_slip.py L1496–1515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1496-L1515) `SalarySlip.add_current_period_employee_benefits`; [salary_slip.py L1746–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1746-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1825–1877](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1825-L1877) `SalarySlip.update_component_row`; [salary_slip.py L2632–2651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2632-L2651) `get_salary_component_data`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-run-tax-591"></a>

### H-PAY-RUN-TAX-591 · Write actual and supplemental component amounts

`state` · trigger `called-by:update_component_row` · applies to Employee Benefit Ledger, Salary Slip · confidence high

For an overwrite store the numeric amount less the existing numeric default at additional-amount precision. For an additive supplement zero the default and use the full amount as additional. Both record recurrence, link and immediate taxation choice. Without a supplement use the supplied default or, if falsy, the amount, clear the additional amount to zero and take the immediate tax flag from component data.

**Conditions**

- A row was matched or created under [H-PAY-RUN-TAX-590](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-590). Only qualifying supplements and accrual rows bypass the payment adjustment.

**Steps**

1. Write the amount. Skip payment-day adjustment for an accrual component or a supplement referring to Arrear, Payroll Correction or Employee Benefit Claim.
2. Otherwise replace the amount with the first result of [H-PAY-RUN-TAX-585](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-585). Remove an exactly zero result only when requested. Write the final amount by abbreviation to a truthy evaluation map when supplied.

**Edge cases**

- The component data used for benefit payouts and tax rows does not include `deduct_full_tax_on_selected_payroll_date`, so a row written without an Additional Salary gets no value for that flag on those paths.

**Evidence** [employee_benefit_ledger.py L43–54](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/employee_benefit_ledger/employee_benefit_ledger.py#L43-L54) `create_employee_benefit_ledger_entry`; [salary_slip.py L1496–1515](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1496-L1515) `SalarySlip.add_current_period_employee_benefits`; [salary_slip.py L1746–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1746-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1879–1916](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1879-L1916) `SalarySlip.update_component_row`; [salary_slip.py L1918–1923](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1918-L1923) `SalarySlip.update_component_amount_based_on_payment_days`; [salary_slip.py L2203–2253](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2203-L2253) `SalarySlip.get_amount_based_on_payment_days`; [salary_slip.py L2632–2651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2632-L2651) `get_salary_component_data`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-run-tax-592"></a>

### H-PAY-RUN-TAX-592 · Gross, deductions and company amounts

`calculation` · trigger `called-by:calculate_net_pay` · applies to Salary Slip, Payroll Entry · confidence high

Compute structure earnings if assigned, then sum earnings using the payment-day calculation in [H-PAY-RUN-TAX-585](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-585). Compute structure deductions if assigned, then process loans, regional deductions, assigned employer contributions and regional employer contributions in that order. Round component amounts at their own amount precision and sum deductions using that precision. Exclude rows flagged out of totals from both sums and keep employer contributions outside net pay.

**Conditions**

- A structure controls component evaluation. Only a truthy hourly rate updates its base equivalent. Skip the tax breakdown only on request.

**Steps**

1. Multiply gross, total deduction, net and any hourly rate separately by the numeric exchange rate and round each at its corresponding base field precision. Use [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230) for conversion and rounding.
2. Round net and base net independently to whole units and apply base net precision again to the rounded base value. Render both totals in words in slip and company currency respectively using rounded totals unless rounding is disabled.
3. Compute the income tax breakdown unless suppressed.

**Settings**

- Payroll Settings `disable_rounded_total` defaults off and switches both amounts in words to the corresponding net amounts when enabled.

**Refused when**

- At submission a negative net stops the slip with a nonnegative pay requirement.

**Formula**

Net pay = numeric gross − (numeric deductions + numeric loan repayment).

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L920–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L920-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L965–968](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L965-L968) `SalarySlip.apply_regional_deductions`; [salary_slip.py L970–973](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L970-L973) `SalarySlip.apply_regional_employer_contributions`; [salary_slip.py L975–990](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L975-L990) `SalarySlip.set_net_pay`; [salary_slip.py L1925–1928](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1925-L1928) `SalarySlip.set_precision_for_component_amounts`; [salary_slip.py L2297–2312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2297-L2312) `SalarySlip.get_component_totals`; [salary_slip.py L182–188](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L182-L188) `SalarySlip.set_net_total_in_words`; [salary_slip.py L190–191](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L190-L191) `SalarySlip.on_update`; [salary_slip.py L193–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L193-L195) `SalarySlip.on_submit`; [salary_slip.py L315–316](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L315-L316) `SalarySlip.is_rounding_total_disabled`; [payroll_settings.json L58–64](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_settings/payroll_settings.json#L58-L64) `<module>`

**Tests cited** `TestPayrollEntry.test_multi_currency_payroll_entry`

---

<a id="h-pay-run-tax-593"></a>

### H-PAY-RUN-TAX-593 · Build overtime details for payroll

`state` · trigger `called-by:create_overtime_slips_for_employees` · applies to Payroll Entry, Overtime Slip · confidence high

When an overtime slip for the run is filled, attendance is queried only if both dates exist: submitted Present attendance of this employee within the inclusive dates with a non-empty overtime type, in no explicit order and without limit. A non-empty result replaces the detail table. For each record the duration is the actual overtime duration or 0, capped at the type maximum only when that maximum is greater than 0 (the maximum is read once per type), and a row with attendance reference, date, type, duration and standard hours is added only when the duration is greater than 0. The total duration is recomputed only when the table has rows, then the slip is saved.

**Conditions**

- Both dates are required to query attendance. An absent date skips the query. Only a nonempty detail table resets the total.

**Steps**

1. Sum non-null durations when details exist and save the slip even if no positive duration was appended.

**Refused when**

- Filling is refused for an employee with both dates set but no matching attendance, naming the employee and the period.

**Edge cases**

- Without both dates the attendance query is skipped.

**Evidence** [payroll_entry.py L1387–1401](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1387-L1401) `PayrollEntry.create_overtime_slips`; [overtime_slip.py L441–458](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L441-L458) `create_overtime_slips_for_employees`; [overtime_slip.py L98–108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L98-L108) `OvertimeSlip.get_emp_and_overtime_details`; [overtime_slip.py L110–140](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L110-L140) `OvertimeSlip.create_overtime_details_row_for_attendance`; [overtime_slip.py L142–168](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L142-L168) `OvertimeSlip.get_attendance_records`

---

<a id="h-pay-run-tax-594"></a>

### H-PAY-RUN-TAX-594 · Validate overtime before saving and submitting

`validation` · trigger `validate` · applies to Overtime Slip, Payroll Entry · confidence high

If neither date exists, look up the latest submitted structure assignment effective by posting date and use its frequency, posting date and employee company for payroll bounds. Otherwise keep the supplied dates. Check chronology, then search for any other noncancelled slip for the employee with inclusive overlap, without explicit ordering or limit. Reject repeated detail dates, including those linked to attendance.

**Conditions**

- The date lookup requires employee and posting date. Only rows without attendance references undergo the manual duration check against a truthy maximum cached by type.

**Refused when**

- Missing assignment prevents automatic dating and identifies the employee.
- A start after the end is rejected as reversed dates.
- Overlap blocks saving and links the first conflicting slip.
- A repeated date blocks saving and identifies the date.
- An unlinked duration above its type maximum is refused with the date and hours limit.

**Evidence** [payroll_entry.py L1387–1401](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1387-L1401) `PayrollEntry.create_overtime_slips`; [overtime_slip.py L441–458](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L441-L458) `create_overtime_slips_for_employees`; [payroll_entry.py L1411–1427](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1411-L1427) `PayrollEntry.submit_overtime_slips`; [overtime_slip.py L479–493](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L479-L493) `submit_overtime_slips_for_employees`; [overtime_slip.py L32–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L32-L33) `OvertimeSlip.on_submit`; [overtime_slip.py L22–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L22-L30) `OvertimeSlip.validate`; [overtime_slip.py L35–51](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L35-L51) `OvertimeSlip.validate_overlap`; [overtime_slip.py L53–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L53-L76) `OvertimeSlip.validate_overtime_date_and_duration`; [overtime_slip.py L78–95](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L78-L95) `OvertimeSlip.get_frequency_and_dates`; [salary_structure_assignment.py L554–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L554-L571) `get_assigned_salary_structure`

---

<a id="h-pay-run-tax-595"></a>

### H-PAY-RUN-TAX-595 · Overtime hourly rate

`calculation` · trigger `called-by:submit_overtime_slips_for_employees` · applies to Overtime Slip, Payroll Entry · confidence high

On submission skip calculation for empty details. Load all distinct referenced types by name and group Overtime Salary Component children by matching component-based type parent. For each detail use the fixed hourly rate for a fixed type, compute a rate from salary for a component type or use zero for other methods.

**Conditions**

- Component calculation builds and caches one slip on demand, even before checking whether components exist.

**Steps**

1. Select the latest submitted assignment by descending effective date on or before slip start for this employee, limited to one. With no date or employee or no match, no structure is returned. Request an ordinary salary slip with Employee read access and preview mode off for that structure with the start as posting date.
2. An empty component selection gives zero after slip construction. Otherwise sum slip earning amounts in the selected components excluding supplements.

**Refused when**

- Missing Employee read rights block the component-based slip calculation.

**Edge cases**

- There is no guard against dividing by zero standard hours. A missing type can fail the direct lookup.

**Formula**

Component hourly rate = selected earnings / max(slip payment days, 1) / detail standard hours.

**Evidence** [payroll_entry.py L1411–1427](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1411-L1427) `PayrollEntry.submit_overtime_slips`; [overtime_slip.py L479–493](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L479-L493) `submit_overtime_slips_for_employees`; [overtime_slip.py L32–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L32-L33) `OvertimeSlip.on_submit`; [overtime_slip.py L194–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L194-L227) `OvertimeSlip.get_overtime_component_amounts`; [overtime_slip.py L229–279](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L229-L279) `OvertimeSlip._bulk_load_overtime_types`; [overtime_slip.py L281–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L281-L292) `OvertimeSlip._get_applicable_hourly_rate`; [overtime_slip.py L294–312](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L294-L312) `OvertimeSlip._calculate_component_based_hourly_rate`; [overtime_slip.py L314–321](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L314-L321) `OvertimeSlip._make_salary_slip`; [salary_structure_assignment.py L554–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L554-L571) `get_assigned_salary_structure`; [salary_structure.py L371–414](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L414) `_make_salary_slip`; [salary_structure.py L348–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L348-L368) `make_salary_slip`

---

<a id="h-pay-run-tax-596"></a>

### H-PAY-RUN-TAX-596 · Submit the overtime supplement

`calculation` · trigger `called-by:submit_overtime_slips_for_employees` · applies to Overtime Slip, Payroll Entry, Additional Salary · confidence high

Submitting an overtime slip computes, for each detail row, duration times hourly rate ([H-PAY-RUN-TAX-595](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-595)) times a multiplier, and sums these by the overtime salary component of the type. The multiplier is `standard_multiplier`; on a weekly day off it is `weekend_multiplier` when the type applies to weekends, and on another holiday `public_holiday_multiplier` when it applies to public holidays. A rate of 0 or less, or an unknown type, contributes 0. For every component whose total is greater than 0 an Additional Salary is created and submitted for the slip company and employee, with that component, the total rounded to the System Settings `currency_precision` (2 when unset), `payroll_date` equal to the slip end date, `overwrite_salary_structure_amount` 0, and the Overtime Slip as reference. A component with a total of 0 or less creates nothing.

**Conditions**

- The slip is being submitted and has detail rows.

**Steps**

1. Round each qualifying total using [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230) at System Settings currency precision or two places if falsy. Submit a separate additive Additional Salary for the company, employee and component at overtime slip end with the slip type and name as reference.

**Settings**

- System Settings `currency_precision` sets the number of places. The overtime type separately enables weekend and public holiday rates.

**Refused when**

- Submission with detail rows is refused when no holiday list can be found for the employee or their company for the slip period.

**Edge cases**

- The holiday map keeps the last holiday row per date.

**Formula**

Component amount = sum of duration × hourly rate × multiplier.

**Evidence** [payroll_entry.py L1411–1427](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1411-L1427) `PayrollEntry.submit_overtime_slips`; [overtime_slip.py L479–493](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L479-L493) `submit_overtime_slips_for_employees`; [overtime_slip.py L32–33](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L32-L33) `OvertimeSlip.on_submit`; [overtime_slip.py L170–175](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L170-L175) `OvertimeSlip.process_overtime_slip`; [overtime_slip.py L177–192](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L177-L192) `OvertimeSlip.create_additional_salary`; [overtime_slip.py L194–227](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L194-L227) `OvertimeSlip.get_overtime_component_amounts`; [overtime_slip.py L323–347](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L323-L347) `OvertimeSlip.calculate_overtime_amount`; [overtime_slip.py L349–360](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L349-L360) `OvertimeSlip.get_holiday_map`; [overtime_slip.py L349–358](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/overtime_slip/overtime_slip.py#L349-L358) `OvertimeSlip.get_holiday_map`; [holiday_list.py L34–49](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L34-L49) `get_holiday_dates_between_range`; [holiday_list.py L171–174](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L171-L174) `get_holiday_list_ranges_for_employees`

---

<a id="h-pay-run-tax-597"></a>

### H-PAY-RUN-TAX-597 · Select a stored payroll exchange rate

`defaulting` · trigger `called-by:get_exchange_rate` · applies to Payroll Entry · confidence high

For differing populated currencies the browser requests the run-to-company rate. A missing currency gives no result. Validate each supplied currency against the cached master. The service returns one for identical valid currencies. For the payroll request use today, independently of the posting date.

**Conditions**

- Lookup requires both currencies. The browser supplies neither a date nor a buying or selling purpose.

**Steps**

1. For the ordered pair select one Currency Exchange dated through today, sorting by date then name, both descending. When stale rates are forbidden require the date to be strictly later than today less the allowed days.
2. Accept a non-null direct numeric rate including zero. Otherwise repeat in reverse and use the reciprocal only for a truthy result. If neither resolves continue to [H-PAY-RUN-TAX-598](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-598).

**Settings**

- Accounts Settings `allow_stale` defaults on. When off use `stale_days`, default one.

**Refused when**

- A non-string or unknown currency is rejected with its value.
- A date that cannot be resolved stops the rate lookup as invalid.

**Evidence** [payroll_entry.js L328–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L328-L359) `<module>`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [utils.py L100–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L100-L135) `get_exchange_rate`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [accounts_settings.json L202–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L202-L216) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-598"></a>

### H-PAY-RUN-TAX-598 · Exchange fallback for pegged currencies

`calculation` · trigger `called-by:get_exchange_rate` · applies to Payroll Entry · confidence high

After stored rates fail, return zero when the exchange service is disabled. Otherwise, if pegged conversion is enabled, load all Pegged Currency Details of Pegged Currencies keyed by source, keeping the last base and numeric ratio per source. Use a truthy derived rate or continue to [H-PAY-RUN-TAX-599](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-599).

**Conditions**

- There is no direct stored rate or usable reverse rate. Both service availability and the peg switch are required for implicit conversion.

**Steps**

1. For a single source pegged to target use its ratio. For a target pegged to source use its reciprocal. Unrelated single pegs give no direct result.

**Settings**

- Currency Exchange Settings `disabled` and Accounts Settings `allow_pegged_currencies_exchange_rates` both default off.

**Edge cases**

- Reciprocals have no guard against a zero ratio.

**Formula**

For two pegged currencies use reciprocal source ratio × base exchange rate × target ratio. The base rate is one for shared bases, otherwise obtained recursively for the same date. A falsy recursive rate gives no result.

**Evidence** [payroll_entry.js L328–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L328-L359) `<module>`; [utils.py L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L32) `get_pegged_currencies`; [utils.py L35–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L35-L63) `get_pegged_rate`; [utils.py L136–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L144) `get_exchange_rate`; [accounts_settings.json L601–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L601-L608) `<module>`; [currency_exchange_settings.json L85–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L85-L90) `<module>`

---

<a id="h-pay-run-tax-599"></a>

### H-PAY-RUN-TAX-599 · External payroll rate fallback

`integration` · trigger `called-by:get_exchange_rate` · applies to Payroll Entry · confidence high

After stored and applicable pegged lookups fail with the service enabled, check the cache by date and original ordered pair. A falsy cached value requires a system user to request the configured endpoint. Substitute date and currency codes into parameters and URL, replacing pegged codes by their bases and escaping URL substitutions. Apply the configured timeout or ten seconds.

**Conditions**

- Exchange service is enabled. Only a cache miss requires provider access.

**Steps**

1. Require HTTP success and traverse the configured result keys in order. Reject a boolean or any value that fails conversion to a positive finite number. Cache the converted rate before peg adjustment for six hours.
2. Recheck positive finiteness on use. With pegging enabled multiply by the target ratio then divide by the source ratio where present. Return the numeric result.

**Refused when**

- A non-system user needing provider access receives a permission error. Permission errors propagate.
- Other provider or conversion exceptions are logged and yield zero with a request for a manual exchange record.

**Evidence** [payroll_entry.js L328–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L328-L359) `<module>`; [utils.py L136–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L210) `get_exchange_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-600"></a>

### H-PAY-RUN-TAX-600 · Full cycle for assignment formulas

`report` · trigger `called-by:get_evaluated_components (salary slip component passes, Employee CTC Break-up, compensation breakup rows) and calculate_ctc_and_gross (assignment validation, job offer and promotion previews)` · applies to Salary Slip, Salary Structure Assignment, Employee CTC Break-up, Job Offer, Employee Promotion · confidence high

Every full-cycle evaluation of a Salary Structure Assignment's components uses one context. A salary slip, saved or previewed, evaluates the assignment it resolves for itself once per slip and takes its structure rows and their `default_amount` values from that result; the Employee CTC Break-up reuses the preview's rows or evaluates the selected assignment the same way; the breakup rows for job offers and promotions and the assignment's own cost and gross computation use it too. Build the assignment context under [H-PAY-RUN-TAX-531](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-531) before the slip overlay. Read the structure frequency from cache. For Monthly or empty frequency use the calendar month containing the assignment start. Bimonthly uses days one through fifteen for starts through day fifteen and day sixteen through month end otherwise. Other frequencies use the payroll date helper with assignment start and no company.

**Conditions**

- The CTC report evaluates the assignment itself only when the preview carries no evaluated mapping; a salary slip evaluates it only when it does not already hold evaluated components.

**Steps**

1. Set posting date to cycle end, working and paid days to the inclusive length, and unpaid leave, absence and unmarked days to zero. Evaluate earnings, deductions and employer contributions in order using one shared context. After earnings store gross excluding statistical and total-excluded rows. Run the regional contribution hook last.

**Evidence** [employee_ctc_break_up.py L114–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L114-L132) `SalaryBreakupReport.set_employer_contribution_details`; [salary_structure_assignment.py L278–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L278-L297) `SalaryStructureAssignment.get_evaluated_components`; [salary_structure_assignment.py L352–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L383) `SalaryStructureAssignment._evaluate_all_components`; [salary_structure_assignment.py L438–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L438-L456) `SalaryStructureAssignment._get_component_eval_context`; [salary_structure_assignment.py L458–474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L458-L474) `SalaryStructureAssignment._get_full_cycle_dates`; [salary_slip.py L1263–1266](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1263-L1266) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1278–1283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1278-L1283) `SalarySlip._set_evaluated_components`; [salary_slip.py L1285–1292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1285-L1292) `SalarySlip._get_ssa_doc`; [salary_slip.py L1294–1298](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1294-L1298) `SalarySlip.add_structure_components`; [salary_structure_assignment.py L101–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L101-L102) `SalaryStructureAssignment.validate`; [salary_structure_assignment.py L317–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L317-L327) `SalaryStructureAssignment.calculate_ctc_and_gross`; [utils.py L269–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L269-L272) `get_breakup_rows`; [job_offer.py L321–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L321-L334) `compute_compensation`; [employee_promotion.py L71–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L71-L81) `EmployeePromotion.get_revised_salary`; [employee_promotion.py L87–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L87-L94) `EmployeePromotion.get_revised_assignment`

**Tests cited** `TestEmployeeCTCBreakup.test_employer_contributions_section`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="h-pay-run-tax-601"></a>

### H-PAY-RUN-TAX-601 · Assignment component defaults

`report` · trigger `called-by:get_evaluated_components (salary slip component passes, Employee CTC Break-up, compensation breakup rows) and calculate_ctc_and_gross (assignment validation, job offer and promotion previews)` · applies to Salary Slip, Salary Structure Assignment, Employee CTC Break-up, Job Offer, Employee Promotion · confidence high

This is how every full-cycle assignment evaluation computes rows, whether for a salary slip, the CTC report, compensation breakups or the assignment's own cost figure. For each structure row normalize a truthy condition and formula by trimming outer whitespace and joining lines with spaces. Treat empty inputs as absent. If a supplied condition evaluates false, retain the row with a zero default and a failed condition flag without updating the shared abbreviation. Otherwise use the numeric fixed amount or, with formula mode and a formula, evaluate and round the result at row amount precision under [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230).

**Conditions**

- The report fallback uses these rows only when the evaluated preview map is absent. A formula requires both a met condition and the formula flag.

**Steps**

1. Write each met default by abbreviation even if zero. Copy the result, original numeric amount, condition outcome, normalized expressions, precision and component flags to a fresh evaluated row.

**Refused when**

- An unresolved name reports a possible missing field.
- A syntax failure reports malformed syntax.
- Other expression failures report an invalid formula or condition.

**Evidence** [employee_ctc_break_up.py L114–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/report/employee_ctc_break_up/employee_ctc_break_up.py#L114-L132) `SalaryBreakupReport.set_employer_contribution_details`; [salary_structure_assignment.py L291–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L291-L297) `SalaryStructureAssignment.get_evaluated_components`; [salary_structure_assignment.py L352–383](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L352-L383) `SalaryStructureAssignment._evaluate_all_components`; [salary_structure_assignment.py L476–540](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L476-L540) `SalaryStructureAssignment._evaluate_component_table`; [utils.py L39–45](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L39-L45) `sanitize_expression`; [salary_slip.py L1278–1283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1278-L1283) `SalarySlip._set_evaluated_components`; [salary_structure_assignment.py L101–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L101-L102) `SalaryStructureAssignment.validate`; [salary_structure_assignment.py L317–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L317-L327) `SalaryStructureAssignment.calculate_ctc_and_gross`; [utils.py L269–272](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L269-L272) `get_breakup_rows`; [job_offer.py L321–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/job_offer/job_offer.py#L321-L334) `compute_compensation`; [employee_promotion.py L71–81](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L71-L81) `EmployeePromotion.get_revised_salary`; [employee_promotion.py L87–94](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/employee_promotion/employee_promotion.py#L87-L94) `EmployeePromotion.get_revised_assignment`

**Tests cited** `TestEmployeeCTCBreakup.test_employer_contributions_section`

---

<a id="h-pay-run-tax-602"></a>

### H-PAY-RUN-TAX-602 · Evaluate the actual structure row

`calculation` · trigger `called-by:add_structure_component` · applies to Salary Slip, Payroll Entry · confidence high

After the timesheet wage exclusion evaluate the condition in the actual slip context. Return null when it fails. Otherwise use the fixed amount unless a formula and formula mode are both present, in which case evaluate at the row precision using [H-PAY-RUN-TAX-230](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-230). Write truthy results by abbreviation. Statistical or accrual rows follow [H-PAY-RUN-TAX-589](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-589).

**Conditions**

- Skip the separately processed timesheet wage. For an ordinary row, proceed for a truthy amount or for a non-null result with formula mode or with zero removal off and a falsy abbreviation value.

**Steps**

1. Read the zero removal flag from the cached component. When proceeding use the numeric full-cycle default unless its assignment condition failed. In that case reevaluate against the default context and convert the result to a number.
2. Write the default by abbreviation and update the slip row and actual context under [H-PAY-RUN-TAX-590](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-590) and [H-PAY-RUN-TAX-591](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-591). Otherwise skip the row.

**Refused when**

- An unknown name reports a possible missing field.
- Invalid syntax stops calculation with a syntax error.
- Other evaluation failures report an invalid condition or formula.

**Formula**

Actual amount = formula result at row precision when formula mode and expression are present, otherwise the fixed amount, subject to the row condition.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1294–1298](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1294-L1298) `SalarySlip.add_structure_components`; [salary_slip.py L1300–1379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1300-L1379) `SalarySlip.add_structure_component`; [salary_slip.py L1406–1440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1406-L1440) `SalarySlip.eval_condition_and_formula`

---

<a id="h-pay-run-tax-603"></a>

### H-PAY-RUN-TAX-603 · Select slip supplements and reject competing overrides

`validation` · trigger `called-by:add_additional_salary_components` · applies to Salary Slip, Additional Salary · confidence high

After the structure pass select all enabled submitted Additional Salary rows for this employee and the requested earning or deduction type. A recurring row must cover slip end inclusively. A nonrecurring row must have a payroll date within the inclusive slip interval. There is no company filter, ordering or pagination. Preserve all matches in result order unless a component has more than one overwrite. The selected fields include the reference type and omit the source document name. This affects the claim remark under [H-PAY-RUN-TAX-535](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-535).

**Conditions**

- The slip has a structure and is processing earnings or deductions. Employer contributions bypass this step. Duplicate detection considers overwrite rows only.

**Refused when**

- A second overwrite for the component stops processing and identifies the component and slip interval.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1653–1682](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1682) `SalarySlip.add_additional_salary_components`; [additional_salary.py L302–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/additional_salary/additional_salary.py#L302-L368) `get_additional_salaries`

**Tests cited** `TestPayrollEntry.test_employee_benefits_accruals_in_salary_slip`

---

<a id="h-pay-run-tax-604"></a>

### H-PAY-RUN-TAX-604 · Apply zero supplemental earnings or deductions

`state` · trigger `called-by:add_additional_salary_components` · applies to Salary Slip, Additional Salary · confidence high

Load each selected component by name. Honor the cached zero-removal switch only for components without variable tax. If enabled and the amount converts to zero, skip a non-overwriting supplement. Send an overwrite through row matching even for zero, allowing a structure amount to be displaced. Preserve zero variable-tax overrides for the tax decision.

**Conditions**

- The selection in [H-PAY-RUN-TAX-603](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-603) succeeds. Only nonzero supplements can stage benefit payouts.

**Steps**

1. Use [H-PAY-RUN-TAX-590](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-590) and [H-PAY-RUN-TAX-591](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-591) with the component flags, raw amount, recurrence indicator, supplement record and effective zero-removal flag.

**Settings**

- The component setting `remove_if_zero_valued` is ignored for variable tax.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L1258–1276](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1258-L1276) `SalarySlip.calculate_component_amounts`; [salary_slip.py L1653–1687](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1653-L1687) `SalarySlip.add_additional_salary_components`; [salary_slip.py L1800–1823](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1800-L1823) `SalarySlip.handle_additional_salary_tax_component`; [salary_slip.py L1825–1864](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1825-L1864) `SalarySlip.update_component_row`; [salary_slip.py L2632–2651](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2632-L2651) `get_salary_component_data`

---

<a id="h-pay-run-tax-605"></a>

### H-PAY-RUN-TAX-605 · Load the structure for a new run slip

`defaulting` · trigger `validate` · applies to Payroll Entry, Salary Slip · confidence high

When both earnings and deductions are empty and an employee is supplied, clear earnings, deductions, employer contributions and any loan table. If frequency is set and end missing derive both dates from start or posting date without company. Validate dates and calculate working days. Select one submitted assignment for this employee joined to an active submitted structure, latest assignment start first. Its start must be on or before at least one of slip start, slip end or joining.

**Conditions**

- Match the structure frequency only if supplied and the slip is not yet timesheet based. Selection adds no company, currency or payable predicate.

**Steps**

1. On a miss clear the structure and report the employee lacking an active structure. Otherwise store the structure, load assignment configuration and handle timesheets before mapping the structure onto the slip with normal permissions, cached mapping and no child mapping. Process the slip outside preview mode.
2. With existing earnings or deductions skip the initial loader and recalculate working days using the stored unpaid leave. In either case validation reloads the assignment before calculating net pay.
3. Finally run the loan interest accrual and demand hook for the slip, which acts only when the lending app is installed, whether or not a structure was found.

**Refused when**

- The separate assignment lookup requires the same employee and structure and one submitted assignment effective by actual start, latest first. Failure identifies the employee and required date, even if a later assignment matched the initial search.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L135–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L135-L152) `SalarySlip.validate`; [salary_slip.py L351–355](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L351-L355) `SalarySlip.get_date_details`; [salary_slip.py L357–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L357-L387) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L411–451](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L411-L451) `SalarySlip.check_sal_struct`; [salary_slip.py L896–918](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L896-L918) `SalarySlip.set_salary_structure_assignment`; [salary_slip.py L121–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L121-L126) `SalarySlip.actual_start_date`; [salary_slip.py L1278–1283](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1278-L1283) `SalarySlip._set_evaluated_components`; [salary_slip.py L1285–1292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1285-L1292) `SalarySlip._get_ssa_doc`; [salary_structure.py L348–368](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L348-L368) `make_salary_slip`; [salary_structure.py L371–414](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure/salary_structure.py#L371-L414) `_make_salary_slip`; [salary_slip.py L2370–2376](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2370-L2376) `SalarySlip.process_salary_structure`; [salary_slip.py L2378–2385](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2378-L2385) `SalarySlip.pull_emp_details`; [salary_slip.py L372–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L372-L387) `SalarySlip.get_emp_and_working_day_details`

**Tests cited** `TestPayrollEntry.test_payroll_entry`

---

<a id="h-pay-run-tax-606"></a>

### H-PAY-RUN-TAX-606 · Timesheet wages on initial loading

`calculation` · trigger `called-by:get_emp_and_working_day_details` · applies to Payroll Settings, Salary Slip · confidence high

Copy timesheet mode from the cached assigned structure as an integer. For timesheet pay store the wage component and replace the timesheet list with all employee timesheets starting within the inclusive slip interval in Submitted, Billed or Partially Billed status. Append each name and total hours without testing end date, company or document status separately and without explicit ordering or limit.

**Conditions**

- The initial structure lookup succeeds and the assigned structure enables timesheets. A missing configuration gives numeric zero for mode and rate.

**Steps**

1. Set numeric hourly rate and its unrounded product with numeric exchange rate. Missing hours and an empty sum count as zero. Replace the first matching wage earning amount or pass wages as both amount and default to the component update if absent.
2. Skip the same component in the later structure pass. A truthy hourly rate subsequently gets a base value rounded at base hourly rate precision.

**Formula**

Wages = numeric hourly rate × total working hours.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L376–387](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L376-L387) `SalarySlip.get_emp_and_working_day_details`; [salary_slip.py L389–409](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L389-L409) `SalarySlip.set_time_sheet`; [salary_slip.py L453–459](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L453-L459) `SalarySlip.add_timesheet_earning_component`; [salary_slip.py L461–478](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L461-L478) `SalarySlip.add_earning_for_hourly_wages`; [salary_structure_assignment.py L299–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L299-L315) `SalaryStructureAssignment.get_timesheet_config`; [salary_slip.py L1300–1306](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1300-L1306) `SalarySlip.add_structure_component`; [salary_slip.py L986–989](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L986-L989) `SalarySlip.set_net_pay`

**Audit** round 3 (after the re-read): faithful

---

<a id="h-pay-run-tax-607"></a>

### H-PAY-RUN-TAX-607 · Annual non-taxable earnings on the slip

`calculation` · trigger `called-by:compute_income_tax_breakup` · applies to Income Tax Slab, Salary Slip · confidence high

With a period, sum both the amount and, separately, additional amount of nonflexible nontaxable earning details on submitted employee slips with both dates between period opening and current start inclusive. Both sums contribute, even when a row contributes to both. Neither company nor exclusion from totals is checked. Empty sums become zero.

**Conditions**

- The tax breakdown is requested and a payroll period exists. The temporary copy skips its own tax breakdown.

**Steps**

1. For each current nontaxable earning add its truthy supplement alone and, only if linked and recurring, its future supplement under [H-PAY-RUN-TAX-584](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-584). Otherwise add its amount.
2. Recalculate a copy with paid days equal to working days. Sum its nontaxable earnings without supplemental links. Multiply that sum by the ceiling of remaining cycles less one.

**Porting notes**

- Future periods here use the ceiling of remaining cycles, while taxable pay uses nearest-integer rounding as in [H-PAY-RUN-TAX-527](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-527), and the future count has no floor at zero. Use one period count in a rebuild.

**Formula**

Non-taxable earnings = both historical sums + current amounts and supplements + projected supplements + projected ordinary amounts.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L960–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L960-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L1065–1097](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1097) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L1128–1148](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1128-L1148) `SalarySlip.compute_non_taxable_earnings`; [salary_slip.py L1150–1161](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1150-L1161) `SalarySlip.get_future_period_non_taxable_earnings`; [salary_slip.py L1163–1190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1163-L1190) `SalarySlip.get_non_taxable_earnings_for_current_period`; [salary_slip.py L2165–2190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2165-L2190) `SalarySlip.get_future_recurring_period`; [salary_slip.py L2192–2201](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2192-L2201) `SalarySlip.get_future_recurring_additional_amount`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

---

<a id="h-pay-run-tax-608"></a>

### H-PAY-RUN-TAX-608 · Annual pre-tax deduction projection

`calculation` · trigger `called-by:compute_annual_deductions_before_tax_calculation` · applies to Income Tax Slab, Salary Slip · confidence high

Sum nonflexible exempt deduction amounts from submitted employee slips with both dates between period opening and current start inclusive. Add every exempt deduction amount on the current slip. For each exempt deduction in the evaluated structure multiply the fixed amount by the ceiling of remaining cycles less one unless formula mode is enabled. In formula mode reevaluate the row for each integer offset from one up to but excluding that ceiling.

**Conditions**

- The slip has a period and a slab permitting exemptions. Formula projection runs only for positive offsets strictly below the ceiling.

**Steps**

1. For Monthly shift start, end and posting date independently by the offset in calendar months. For Weekly and Fortnightly shift both boundaries by six or thirteen days times the offset respectively and use the shifted start as posting date. Other nonmonthly frequencies except Daily use zero shift and post at start.
2. Overlay the three dates on a fresh copy of the current evaluation context for each offset. Evaluate condition and formula as in [H-PAY-RUN-TAX-602](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-602) and convert the result to a number, including zero for a failed condition.

**Refused when**

- Daily formula projection reads an unassigned local date and fails on its first iteration.
- An unknown name reports a possible missing field.
- Invalid syntax stops calculation with a syntax error.
- Other evaluation failures report an invalid condition or formula.

**Porting notes**

- Formula projection advances Weekly by six days and Fortnightly by thirteen days per step, not a full cycle, and the fixed-amount branch has no floor at zero for the future count.

**Formula**

Annual pre-tax deductions = prior + current + future exempt deductions, or zero for a falsy sum.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L960–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L960-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L1065–1097](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1097) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L2053–2096](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2053-L2096) `SalarySlip.get_salary_slip_details`; [salary_slip.py L1192–1221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1192-L1221) `SalarySlip.compute_annual_deductions_before_tax_calculation`; [salary_slip.py L1223–1247](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1223-L1247) `SalarySlip.get_amount_from_formula`; [salary_slip.py L1406–1440](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1406-L1440) `SalarySlip.eval_condition_and_formula`; [data.py L312–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L312-L322) `add_to_date`; [data.py L325–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L325-L327) `add_days`; [data.py L330–332](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L330-L332) `add_months`

---

<a id="h-pay-run-tax-609"></a>

### H-PAY-RUN-TAX-609 · Build the annual taxable amount used by reports

`calculation` · trigger `called-by:compute_income_tax_breakup` · applies to Income Tax Slab, Salary Slip · confidence high

Skip breakdown without a period. Otherwise zero standard exemption, declaration and pre-tax deductions. When prior taxable earnings have been initialized, compute cost to company from pre-exemption prior, current and projected structured bases plus current supplemental income, unclaimed taxable benefits and annual nontaxable earnings. Otherwise use zero cost. Add submitted employee other income for the same period and company or zero.

**Conditions**

- Net calculation requests a breakdown. Only an attached slab enables exemption fields and only an exemption-permitting slab populates standard exemption and pre-tax deductions separately.

**Steps**

1. With an exemption-permitting slab set the standard field and calculate [H-PAY-RUN-TAX-608](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-608). With any attached slab write the total from [H-PAY-RUN-TAX-526](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-526) less the populated standard field as declaration. Thus a standard amount can appear in the declaration field when personal exemptions are disabled.
2. Subtract annual nontaxable earnings and all three exemption fields without rounding or flooring.

**Formula**

Annual taxable amount = cost to company + other income − non-taxable earnings − pre-tax deductions − declaration − standard exemption.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L960–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L960-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L1065–1097](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1097) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1115–1126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1115-L1126) `SalarySlip.compute_ctc`; [salary_slip.py L2255–2280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2255-L2280) `SalarySlip.get_total_exemption_amount`; [salary_slip.py L2282–2295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2282-L2295) `SalarySlip.get_income_form_other_sources`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

---

<a id="h-pay-run-tax-610"></a>

### H-PAY-RUN-TAX-610 · Slip tax paid and outstanding

`calculation` · trigger `called-by:compute_income_tax_breakup` · applies to Income Tax Slab, Salary Slip · confidence high

For a requested breakdown with a payroll period store the sum of prior tax and current payment-day tax across the variable component map. An absent or empty map yields zero. Only when both annual and current structured tax attributes exist, store future tax and current month tax. Read current month tax from the slip payment-day tax attribute, defaulting to zero, without adding it again to the total.

**Conditions**

- A period and a requested breakdown are required. Missing structured tax attributes leave future, current month and total tax fields untouched.

**Edge cases**

- The structured and immediate tax values here are slip attributes from the last calculation. Paid-to-date combines component entries. No negative floor is applied to future tax.

**Formula**

Future tax = annual structured tax + immediate additional tax (default zero) − tax paid to date. Total tax = paid to date + future tax.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L145–152](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L145-L152) `SalarySlip.validate`; [salary_slip.py L960–963](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L960-L963) `SalarySlip.calculate_net_pay`; [salary_slip.py L1065–1067](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1065-L1067) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1099–1113](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1099-L1113) `SalarySlip.compute_income_tax_breakup`; [salary_slip.py L1249–1256](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1249-L1256) `SalarySlip.get_income_tax_deducted_till_date`; [salary_slip.py L1746–1752](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1746-L1752) `SalarySlip.add_tax_components`; [salary_slip.py L1980–2007](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L1980-L2007) `SalarySlip.calculate_variable_tax`

**Tests cited** `TestIncomeTaxSlab.test_surcharge_then_cess_reflected_in_salary_slip_tds`

---

<a id="h-pay-run-tax-611"></a>

### H-PAY-RUN-TAX-611 · Year and month balances during validation

`calculation` · trigger `validate` · applies to Salary Slip, Payroll Entry · confidence high

After net pay, use the containing payroll period or the company fiscal year for slip start under [H-PAY-RUN-TAX-560](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-560). For annual net and gross use permission-filtered submitted slips for this employee excluding this name, starting on or after period opening and ending strictly before period end. A later slip inside those bounds can count. For monthly net instead require start from the first day of the slip start month and end strictly before slip start.

**Conditions**

- A payroll period takes precedence over fiscal lookup. Neither aggregate adds a company or currency restriction.

**Refused when**

- A missing fiscal year for slip start blocks the fallback and identifies the date.

**Formula**

Each stored balance = numeric historical sum or zero, plus the corresponding current slip amount without rate conversion.

**Evidence** [salary_slip.py L151–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L151-L157) `SalarySlip.validate`; [salary_slip.py L2438–2460](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2438-L2460) `SalarySlip.compute_year_to_date`; [salary_slip.py L2462–2480](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2462-L2480) `SalarySlip.compute_month_to_date`; [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`; [payroll_period.py L83–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_period/payroll_period.py#L83-L96) `get_payroll_period`; [salary_slip.py L117–119](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L117-L119) `SalarySlip.payroll_period`; [utils.py L115–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L115-L143) `get_fiscal_years`

---

<a id="h-pay-run-tax-612"></a>

### H-PAY-RUN-TAX-612 · Component year balances

`calculation` · trigger `validate` · applies to Salary Slip, Payroll Entry · confidence high

For each current earning, deduction and employer contribution sum Salary Detail amounts joined by parent to other submitted slips of this employee matching the component. Use the annual boundaries of [H-PAY-RUN-TAX-611](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-611). This direct query adds no permission, company, parent type, child field or inclusion predicate. Write the numeric sum or zero plus this row’s own amount back to its year-to-date field.

**Conditions**

- The historical start is at least period opening and the historical end is strictly before period close. Exclude the current slip by name.

**Formula**

Component year amount = historical component sum + current row amount.

**Evidence** [payroll_entry.py L1719–1736](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1719-L1736) `create_salary_slips_for_employees`; [salary_slip.py L151–157](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L151-L157) `SalarySlip.validate`; [salary_slip.py L2482–2508](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2482-L2508) `SalarySlip.compute_component_wise_year_to_date`; [salary_slip.py L2510–2520](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2510-L2520) `SalarySlip.get_year_to_date_period`; [utils.py L48–48](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/utils.py#L48-L48) `<module>`

---

<a id="h-pay-run-tax-613"></a>

### H-PAY-RUN-TAX-613 · Bulk assignment completion notice

`automation` · trigger `client` · applies to Bulk Salary Structure Assignment · confidence high

When the form is refreshed it replaces any earlier listener for the `completed_bulk_salary_structure_assignment` realtime event. On that event a message box lists the failed employees with a link to the Error Log filtered by Salary Structure Assignment, and a table of each successful employee with the created document. The title is Success when nothing failed, Failure when only failures exist and Partial Success when both exist. The form is refreshed, which reloads the employee grid, only if at least one employee succeeded.

**Evidence** [bulk_salary_structure_assignment.js L10–20](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.js#L10-L20) `<module>`; [index.js L115–128](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L115-L128) `<module>`; [index.js L130–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L130-L178) `<module>`

---

<a id="h-pay-run-tax-614"></a>

### H-PAY-RUN-TAX-614 · Bulk assignment tool layout containers

`data-model` · trigger `metadata` · applies to Bulk Salary Structure Assignment · confidence high

Besides its data fields the tool defines two display-only HTML containers: `filter_list`, which hosts the advanced Employee filter builder, and `employees_html`, which hosts the selectable employee grid. The `quick_filters_section` and `advanced_filters_section` sections are declared collapsible, but once the employee grid is rendered the browser turns collapsing off for both.

**Evidence** [bulk_salary_structure_assignment.json L90–110](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L90-L110) `<module>`; [bulk_salary_structure_assignment.json L132–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.json#L132-L137) `<module>`; [index.js L52–59](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L52-L59) `<module>`; [index.js L85–96](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/public/js/utils/index.js#L85-L96) `<module>`; [bulk_salary_structure_assignment.py L18–18](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/bulk_salary_structure_assignment/bulk_salary_structure_assignment.py#L18-L18) `<module>`

---

<a id="h-pay-run-tax-615"></a>

### H-PAY-RUN-TAX-615 · Payroll Entry attendance gap panel

`data-model` · trigger `metadata` · applies to Payroll Entry · confidence high

Payroll Entry defines a display-only HTML field, `attendance_detail_html`, that stores no value. The browser fills it with the list of employees with unmarked attendance and empties it when attendance validation is off or there are no employee rows.

**Evidence** [payroll_entry.json L117–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.json#L117-L120) `<module>`; [payroll_entry.js L427–442](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L427-L442) `<module>`; [payroll_entry.js L517–523](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L517-L523) `<module>`

---

<a id="h-pay-run-tax-616"></a>

### H-PAY-RUN-TAX-616 · Tax slab condition help

`data-model` · trigger `metadata` · applies to Taxable Salary Slab · confidence high

Each tax band row carries a display-only HTML field, `html_6`, showing examples for the `condition` field: a test on the employee date of birth between two dates, a test on `gender`, and a test on the assignment `base` amount. The examples are help text and are not evaluated.

**Evidence** [taxable_salary_slab.json L53–57](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.json#L53-L57) `<module>`; [taxable_salary_slab.py L9–9](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/taxable_salary_slab/taxable_salary_slab.py#L9-L9) `<module>`

---

<a id="h-pay-run-tax-617"></a>

### H-PAY-RUN-TAX-617 · Gratuity cancellation writes reversal rows from rebuilt entries

`posting` · trigger `on_cancel` · applies to Gratuity · confidence medium

Cancelling a Gratuity tells the framework to ignore links from GL Entry, Payment Ledger Entry and Advance Payment Ledger Entry, rebuilds the two ledger rows from the current document and passes them to the ERPNext reversal, then refreshes the status to Cancelled. This happens on both payment routes. Because rows are supplied, the reversal does not read the stored entries: it swaps debit and credit on the rebuilt rows and writes them. Without the immutable ledger it first marks the stored entries of this voucher cancelled and writes the swapped rows as cancelled. With the immutable ledger the swapped rows are written as active entries dated on the cancellation day.

**Conditions**

- Runs on every cancellation, including a gratuity paid through payroll for which nothing was posted at submission. A truthy `amount` is required.

**Steps**

1. Set the ignored link types.
2. Rebuild the rows from the document.
3. Validate the accounting period, freeze date and period closing, then write the swapped rows.
4. Refresh the stored status.

**Settings**

- The immutable ledger setting chooses between cancelled marking and dated active reversal rows.

**Refused when**

- A zero or missing `amount` stops the cancellation.
- A rebuilt row without an `account` is refused when the reversal row is submitted, because a ledger entry requires an account.

**Edge cases**

- A gratuity paid through payroll whose `payable_account` and `expense_account` are filled gets reversal rows although no original rows exist; under the immutable ledger these are live entries.
- A gratuity paid through payroll with those accounts blank would hit the missing account refusal and so could not be cancelled.
- The rebuilt rows are not passed through the merging and cost center allocation used at posting.

**Porting notes**

- A re-implementation should decide whether cancellation of a payroll-paid gratuity should touch the ledger at all.

**Open questions**

- The failure of cancellation with blank accounts and the writing of unmatched reversal rows were read from the code and not executed.
- Whether a submitted Additional Salary referring to the gratuity blocks its cancellation through the framework link check was not traced.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Gratuity payable | Gratuity expense | Full gratuity | This is the reversal |

**Evidence** [gratuity.py L58–61](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L58-L61) `Gratuity.on_cancel`; [gratuity.py L63–65](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L63-L65) `Gratuity.create_gl_entries`; [gratuity.py L67–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/gratuity/gratuity.py#L67-L104) `Gratuity.get_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L742–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L742-L775) `make_reverse_gl_entries`; [general_ledger.py L804–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L804-L846) `make_reverse_gl_entries`; [general_ledger.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L463-L473) `make_entry`; [gl_entry.py L127–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L127-L131) `GLEntry.check_mandatory`; [gl_entry.py L83–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L83-L84) `GLEntry.validate`

---

<a id="h-pay-run-tax-618"></a>

### H-PAY-RUN-TAX-618 · Slip creation has no run state guard

`permission` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.create_salary_slips, called-by:on_submit` · applies to Payroll Entry · confidence high

The slip creation method accepts POST calls and requires write permission on the run, but tests neither the run document status nor its current `status` value, so the method itself does not stop a call on a draft or an already queued run. With an empty `employees` table it does nothing and leaves `status` unchanged. When it queues the work it sets `status` to Queued and shows a notice; the dispatch details are [H-PAY-RUN-TAX-118](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-118).

**Conditions**

- Write permission on the Payroll Entry.

**Refused when**

- A user without write permission on the run is refused.
- The only other message raised here is the non-blocking notice that creation has been queued, which refuses nothing.

**Edge cases**

- A second call while the run is queued can enqueue the worker again; the method has no lock or flag against it.

**Porting notes**

- A re-implementation should decide whether to require a submitted run.

**Open questions**

- Whether framework layers above the method restrict calls by document status was not traced.

**Evidence** [payroll_entry.py L271–311](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L271-L311) `PayrollEntry.create_salary_slips`; [payroll_entry.py L81–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L81-L83) `PayrollEntry.on_submit`

---

<a id="h-pay-run-tax-619"></a>

### H-PAY-RUN-TAX-619 · Preconditions and listing for submitting run slips

`permission` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.submit_salary_slips` · applies to Payroll Entry · confidence high

Submitting the slips of a run is a POST call that requires write permission on the run. It takes the draft slips of the run selected by [H-PAY-RUN-TAX-121](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-121), so drafts outside the run dates, already carrying a journal reference or of the other timesheet mode are left alone. With more than 30 of them, or when the `enqueue_payroll_entry` flag is set, the run status is written as Queued and the work is queued with a timeout of 3000; otherwise it runs within the request. The method itself does not check the run status or whether slips were created. The browser asks for confirmation first. The same list of draft slips is handed to the submission routine together with the run, with progress publishing switched off in both the queued and the direct path, even when the list is empty. When queued, the user is shown a non-blocking notice that submission will take a few minutes.

**Settings**

- The `enqueue_payroll_entry` flag forces queuing whatever the number of slips.

**Refused when**

- A user without write permission on the run is refused.

**Evidence** [payroll_entry.py L336–356](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L336-L356) `PayrollEntry.submit_salary_slips`; [payroll_entry.py L313–334](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L313-L334) `PayrollEntry.get_sal_slip_list`; [payroll_entry.js L456–471](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L456-L471) `<module>`

**Tests cited** `TestPayrollEntry.test_salary_slip_operation_queueing`, `TestPayrollEntry.test_accrual_for_manually_submitted_salary_slips`

---

<a id="h-pay-run-tax-620"></a>

### H-PAY-RUN-TAX-620 · Salary structures eligible for a run

`defaulting` · trigger `called-by:get_employee_list` · applies to Payroll Entry · confidence high

Before employees are selected, the run lists the salary structures that are submitted, marked active (`is_active` Yes), of the run company and currency, and with the same `salary_slip_based_on_timesheet` value as the run. The payroll frequency must also match, but only when the run is not timesheet based. When no structure qualifies the employee list is empty and no employee query is run. The filters that drive the selection are taken from the run: company, branch, department, designation, grade, currency, start and end dates, payable account (`payroll_payable_account`) and the timesheet mode, plus the payroll frequency only outside timesheet mode. Branch, department, designation and grade narrow the employees as described in [H-PAY-RUN-TAX-106](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-106).

**Evidence** [payroll_entry.py L1458–1478](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1458-L1478) `get_salary_structure`; [payroll_entry.py L1899–1907](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1899-L1907) `get_employee_list`; [payroll_entry.py L212–229](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L212-L229) `PayrollEntry.make_filters`; [payroll_entry.py L1889–1907](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1889-L1907) `get_employee_list`

---

<a id="h-pay-run-tax-621"></a>

### H-PAY-RUN-TAX-621 · Employees already paid for the exact period are removed

`defaulting` · trigger `called-by:get_employee_list` · applies to Payroll Entry · confidence high

After the employee query, the results are keyed by employee (the first column for tuple results), so duplicates collapse to the last one. Any employee with a submitted salary slip whose start and end dates equal those of the run is then removed. Company, run, structure, frequency and timesheet mode of that slip are not considered. Draft and cancelled slips do not remove anyone, and slips that only overlap the period do not either. Because removal happens after the limit and offset, a page of the employee picker can be shorter than requested. When no salary structure qualifies for the run ([H-PAY-RUN-TAX-620](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-620)), an empty list is returned before any employee is queried, so this removal does not run.

**Evidence** [payroll_entry.py L1588–1601](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1588-L1601) `remove_payrolled_employees`; [payroll_entry.py L1909–1926](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1909-L1926) `get_employee_list`; [payroll_entry.py L1899–1907](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1899-L1907) `get_employee_list`

---

<a id="h-pay-run-tax-622"></a>

### H-PAY-RUN-TAX-622 · Payment drafting prerequisites and missing duplicate guard

`validation` · trigger `api:hrms.payroll.doctype.payroll_entry.payroll_entry.PayrollEntry.make_bank_entry` · applies to Payroll Entry · confidence high

Drafting a payment is a POST call that requires write permission on the run and a filled `payment_account`. Once these pass, the per-employee payable totals are reset, the Payroll Settings value `process_payroll_accounting_entry_based_on_employee` is read, and the slip detail rows are selected for regular pay, or for withheld pay when `for_withheld_salaries` is passed. The server does not check the run document status, whether an accrual journal exists, or whether a payment journal already references the run or covers the slips. Calling it again therefore drafts a further journal for the same submitted slips. Only the browser prevents this, by hiding the regular payment button once any bank or cash journal references the run ([H-PAY-RUN-TAX-148](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-148)). When no payment account is set, the browser prompts for one and saves it before calling.

**Settings**

- Payroll Settings `process_payroll_accounting_entry_based_on_employee` decides whether per-employee payable totals are collected ([H-PAY-RUN-TAX-151](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-151)).

**Refused when**

- A user without write permission on the run is refused.
- Without a `payment_account` the call is refused, asking the user to set it on the linked run.

**Porting notes**

- A re-implementation should decide whether to add a server-side guard against paying twice.

**Evidence** [payroll_entry.py L1057–1109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1057-L1109) `PayrollEntry.make_bank_entry`; [payroll_entry.py L1111–1150](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1111-L1150) `PayrollEntry.get_salary_slip_details`; [payroll_entry.js L196–208](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L196-L208) `<module>`; [payroll_entry.js L474–497](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.js#L474-L497) `<module>`; [payroll_entry.py L1057–1074](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1057-L1074) `PayrollEntry.make_bank_entry`

**Tests cited** `TestPayrollEntry.test_bank_entry_without_payment_account`

---
